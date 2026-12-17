"""Deterministische parser, opsplitser en aggregator voor MS Forms Excel-exports (.xlsx).

Beperkt alle bestandsoperaties strikt tot:
`2. M2 (tussenstappen)/Antwoorden MS Forms`.
"""

from __future__ import annotations

import argparse
from datetime import datetime, timedelta
import json
import re
import sys
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path
from typing import Any

ALLOWED_BASE_DIR = (
    Path(__file__).resolve().parents[4]
    / "2. M2 (tussenstappen)"
    / "Antwoorden MS Forms"
).resolve()

FOLDER_OPVOLGING = "1. Mee verder werken (opvolging)"
FOLDER_GEEN_OPVOLGING = "2. Enkel formulier (geen opvolging)"
SYNTHESE_FILENAME = "Synthese Antwoorden MS Forms.md"

V1_OPTIONS = [
    "Praktijkcoördinator",
    "Klinisch psycholoog",
    "Klinisch orthopedagoog",
    "Andere",
]
V2_OPTIONS = [
    "QIT Online",
    "Crossuite",
    "InnoPsy",
    "Vooral Word, e-mail en/of losse agenda-/documenttools",
    "Andere",
]
V3_OPTIONS = [
    "Diagnostische verslaggeving",
    "Aanmeldingen & intaketriage",
    "Dossier & terugkoppeling",
    "Een andere taak (hieronder kort toegelicht)",
]
V5_OPTIONS = [
    "Via e-mail",
    "Kort telefonisch of online gesprek (10–15 min)",
    "Eerste contact én vrijblijvend meedenken",
    "Enkel antwoorden (geen verdere opvolging)",
]

V1_STANDARD = V1_OPTIONS[:3]
V2_STANDARD = V2_OPTIONS[:4]

V3_PREFIX_MAP = [
    ("diagnostische verslaggeving", V3_OPTIONS[0]),
    ("aanmeldingen & intaketriage", V3_OPTIONS[1]),
    ("dossier & terugkoppeling", V3_OPTIONS[2]),
    ("een andere taak", V3_OPTIONS[3]),
]

V5_PREFIX_MAP = [
    ("via e-mail", V5_OPTIONS[0]),
    ("kort telefonisch of online gesprek", V5_OPTIONS[1]),
    ("graag een eerste contact", V5_OPTIONS[2]),
    ("eerste contact", V5_OPTIONS[2]),
    ("enkel mijn antwoorden", V5_OPTIONS[3]),
    ("enkel antwoorden", V5_OPTIONS[3]),
]

REQUIRED_COLUMNS: dict[str, tuple[str, ...]] = {
    "id": ("id",),
    "start_time": ("begintijd",),
    "end_time": ("tijd van voltooien",),
    "v1": ("wat is uw rol binnen de praktijk",),
    "v2": ("welke software gebruikt uw praktijk vandaag",),
    "v3": ("welke taken kosten in uw praktijk vandaag",),
    "v4": ("welk concreet knelpunt",),
    "v5": ("hoe wisselt u hierover het liefst",),
    "v6": ("voornaam + naam",),
    "v7": ("naam van de groepspraktijk",),
    "v8": ("e-mailadres (indien nodig)",),
    "v9": ("telefoonnummer (optioneel)",),
}

EXCEL_EPOCH = datetime(1899, 12, 30)
XLSX_MAIN_NS = {"m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main"}
XLSX_REL_NS = {"r": "http://schemas.openxmlformats.org/package/2006/relationships"}
DOC_REL_ATTR = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id"

META_PATTERN = re.compile(r"<!--\s*ms-forms-meta:\s*(\{.*?\})\s*-->")
FRONTMATTER_ID_PATTERN = re.compile(r"(?m)^respondent_id:\s*(\d+)\s*$")
FILENAME_ID_PATTERN = re.compile(r"^R#(\d+)\b")


def validate_base_dir(candidate: str | None) -> Path:
    """Valideer dat de doelmap exact binnen ALLOWED_BASE_DIR valt."""
    target = ALLOWED_BASE_DIR if candidate is None else Path(candidate).resolve()
    if target != ALLOWED_BASE_DIR:
        raise PermissionError(
            f"Toegang geweigerd buiten '{ALLOWED_BASE_DIR}'. "
            f"Opgegeven pad: '{target}'."
        )
    if not target.is_dir():
        raise FileNotFoundError(f"Doelmap bestaat niet: '{target}'.")
    return target


def _normalize_header(text: str | None) -> str:
    if not text:
        return ""
    cleaned = text.replace("\u00a0", " ")
    return re.sub(r"\s+", " ", cleaned).strip().casefold()


def _find_source_xlsx(base_dir: Path) -> Path:
    """Zoek exact één MS Forms Excel-bestand (.xlsx) in de hoofdmap."""
    candidates = [
        p
        for p in sorted(base_dir.iterdir())
        if p.is_file()
        and p.suffix.lower() == ".xlsx"
        and not p.name.startswith("~$")
    ]
    if not candidates:
        raise FileNotFoundError(
            f"Geen MS Forms Excel-bestand (.xlsx) gevonden in '{base_dir}'."
        )
    if len(candidates) > 1:
        names = ", ".join(p.name for p in candidates)
        raise ValueError(
            f"Meerdere Excel-bestanden gevonden ({names}). "
            f"Laat exact één .xlsx-export in '{base_dir}' staan."
        )
    return candidates[0]


def _resolve_first_worksheet_path(z: zipfile.ZipFile) -> str:
    """Bepaal het interne ZIP-pad van het eerste werkblad (met fallback)."""
    default_path = "xl/worksheets/sheet1.xml"
    names = set(z.namelist())
    if "xl/workbook.xml" not in names or "xl/_rels/workbook.xml.rels" not in names:
        return default_path

    try:
        wb_root = ET.fromstring(z.read("xl/workbook.xml"))
        first_sheet = wb_root.find(".//m:sheets/m:sheet", XLSX_MAIN_NS)
        if first_sheet is None:
            return default_path
        rel_id = first_sheet.attrib.get(DOC_REL_ATTR)
        if not rel_id:
            return default_path

        rels_root = ET.fromstring(z.read("xl/_rels/workbook.xml.rels"))
        for rel in rels_root.findall("r:Relationship", XLSX_REL_NS):
            if rel.attrib.get("Id") == rel_id:
                target = rel.attrib.get("Target", "").lstrip("/")
                if not target:
                    break
                if not target.startswith("xl/"):
                    target = f"xl/{target}"
                if target in names:
                    return target
                break
    except Exception:
        return default_path

    return default_path


def _read_xlsx_rows(xlsx_path: Path) -> list[dict[str, str | None]]:
    """Lees alle gegevensrijen deterministisch uit een .xlsx-bestand (pure stdlib)."""
    with zipfile.ZipFile(xlsx_path) as z:
        shared_strings: list[str] = []
        if "xl/sharedStrings.xml" in z.namelist():
            ss_root = ET.fromstring(z.read("xl/sharedStrings.xml"))
            for si in ss_root.findall("m:si", XLSX_MAIN_NS):
                shared_strings.append(
                    "".join(t.text or "" for t in si.findall(".//m:t", XLSX_MAIN_NS))
                )

        sheet_path = _resolve_first_worksheet_path(z)
        sheet_root = ET.fromstring(z.read(sheet_path))

        raw_rows: list[dict[str, str | None]] = []
        for row_el in sheet_root.findall(".//m:sheetData/m:row", XLSX_MAIN_NS):
            row_dict: dict[str, str | None] = {}
            for cell_el in row_el.findall("m:c", XLSX_MAIN_NS):
                ref = cell_el.attrib.get("r", "")
                m_col = re.match(r"([A-Z]+)", ref)
                if not m_col:
                    continue
                col = m_col.group(1)
                cell_type = cell_el.attrib.get("t")
                v_el = cell_el.find("m:v", XLSX_MAIN_NS)
                is_el = cell_el.find("m:is", XLSX_MAIN_NS)

                val: str | None
                if cell_type == "s" and v_el is not None and v_el.text is not None:
                    val = shared_strings[int(v_el.text)]
                elif cell_type == "inlineStr" and is_el is not None:
                    val = "".join(
                        t.text or "" for t in is_el.findall(".//m:t", XLSX_MAIN_NS)
                    )
                elif cell_type == "b" and v_el is not None:
                    val = "TRUE" if v_el.text == "1" else "FALSE"
                elif v_el is not None:
                    val = v_el.text
                else:
                    val = None

                row_dict[col] = val
            if row_dict:
                raw_rows.append(row_dict)

    if not raw_rows:
        raise ValueError(f"Excel-bestand '{xlsx_path.name}' bevat geen rijen.")

    header_row = raw_rows[0]
    normalized_headers = {
        col: _normalize_header(val) for col, val in header_row.items()
    }

    col_map: dict[str, str] = {}
    missing_cols: list[str] = []
    for key, prefixes in REQUIRED_COLUMNS.items():
        matched_col: str | None = None
        for col, h_norm in normalized_headers.items():
            if any(h_norm.startswith(prefix) for prefix in prefixes):
                matched_col = col
                break
        if matched_col is None:
            missing_cols.append(f"{key} ({prefixes[0]})")
        else:
            col_map[key] = matched_col

    if missing_cols:
        raise ValueError(
            f"Ontbrekende verplichte kolommen in '{xlsx_path.name}': "
            f"{', '.join(missing_cols)}."
        )

    parsed_rows: list[dict[str, str | None]] = []
    for raw in raw_rows[1:]:
        mapped = {key: raw.get(col) for key, col in col_map.items()}
        id_val = (mapped.get("id") or "").strip()
        v6_val = (mapped.get("v6") or "").strip()
        if not id_val and not v6_val:
            continue
        parsed_rows.append(mapped)

    return parsed_rows


def _parse_excel_datetime(raw: str | None) -> datetime | None:
    """Converteer een Excel-datumserial (of ISO-string) naar datetime."""
    if raw is None:
        return None
    txt = str(raw).strip()
    if not txt:
        return None
    try:
        serial = float(txt)
        return EXCEL_EPOCH + timedelta(days=serial)
    except ValueError:
        pass
    for fmt in (
        "%Y-%m-%d %H:%M:%S",
        "%Y-%m-%dT%H:%M:%S",
        "%d-%m-%Y %H:%M:%S",
        "%d/%m/%Y %H:%M:%S",
    ):
        try:
            return datetime.strptime(txt, fmt)
        except ValueError:
            continue
    return None


def _format_duration(start_dt: datetime | None, end_dt: datetime | None) -> str | None:
    if start_dt is None or end_dt is None:
        return None
    total_seconds = max(0, int(round((end_dt - start_dt).total_seconds())))
    hours, rem = divmod(total_seconds, 3600)
    minutes, seconds = divmod(rem, 60)
    if hours > 0:
        return f"{hours:02d}:{minutes:02d}:{seconds:02d}"
    return f"{minutes:02d}:{seconds:02d}"


def _split_semicolon(raw: str | None) -> list[str]:
    if not raw:
        return []
    tokens: list[str] = []
    for part in str(raw).split(";"):
        cleaned = re.sub(r"\s+", " ", part.replace("\u00a0", " ")).strip()
        if cleaned:
            tokens.append(cleaned)
    return tokens


def _clean_single_line(raw: str | None) -> str | None:
    if raw is None:
        return None
    cleaned = re.sub(r"\s+", " ", str(raw).replace("\u00a0", " ")).strip()
    return cleaned or None


def _clean_phone(raw: str | None) -> str | None:
    cleaned = _clean_single_line(raw)
    if not cleaned:
        return None
    if re.fullmatch(r"\d+\.0+", cleaned):
        cleaned = cleaned.split(".", 1)[0]
    return cleaned


def _clean_multiline(raw: str | None) -> str | None:
    if raw is None:
        return None
    text = str(raw).replace("\r\n", "\n").replace("\r", "\n").replace("\u00a0", " ")
    lines = [line.rstrip() for line in text.split("\n")]
    combined = "\n".join(lines).strip()
    if not combined or combined.casefold().rstrip(".") == "niet beantwoord":
        return None
    return combined


def _parse_standard_with_other(
    raw: str | None, standard_options: list[str], canonical_order: list[str]
) -> tuple[list[str], str | None]:
    standard_lookup = {opt.casefold(): opt for opt in standard_options}
    selected: set[str] = set()
    other_parts: list[str] = []

    for tok in _split_semicolon(raw):
        key = tok.casefold()
        if key in standard_lookup:
            selected.add(standard_lookup[key])
        elif key == "andere":
            selected.add("Andere")
        else:
            selected.add("Andere")
            other_parts.append(tok)

    ordered = [opt for opt in canonical_order if opt in selected]
    other_text = "; ".join(other_parts) if other_parts else None
    return ordered, other_text


def _parse_mapped_options(
    raw: str | None,
    prefix_map: list[tuple[str, str]],
    canonical_order: list[str],
    field_label: str,
) -> list[str]:
    selected: set[str] = set()
    for tok in _split_semicolon(raw):
        key = tok.casefold()
        matched: str | None = None
        for prefix, canonical in prefix_map:
            if key.startswith(prefix):
                matched = canonical
                break
        if matched is None:
            raise ValueError(
                f"Onbekende optie in {field_label}: '{tok}'."
            )
        selected.add(matched)
    return [opt for opt in canonical_order if opt in selected]


def parse_excel_row(row: dict[str, str | None]) -> dict[str, Any]:
    """Parse één Excel-rij deterministisch naar een intern respondent-record."""
    raw_id = _clean_single_line(row.get("id"))
    if not raw_id:
        raise ValueError("Ontbrekend respondent-ID in Excel-rij.")
    try:
        respondent_id = int(float(raw_id))
    except ValueError as exc:
        raise ValueError(f"Ongeldig respondent-ID '{raw_id}'.") from exc

    start_dt = _parse_excel_datetime(row.get("start_time"))
    end_dt = _parse_excel_datetime(row.get("end_time"))
    completed_dt = end_dt or start_dt
    ingevuld_op = (
        completed_dt.strftime("%Y-%m-%d %H:%M:%S") if completed_dt else None
    )
    invultijd = _format_duration(start_dt, end_dt)

    rollen, rol_andere = _parse_standard_with_other(
        row.get("v1"), V1_STANDARD, V1_OPTIONS
    )
    software, software_andere = _parse_standard_with_other(
        row.get("v2"), V2_STANDARD, V2_OPTIONS
    )
    taken = _parse_mapped_options(
        row.get("v3"), V3_PREFIX_MAP, V3_OPTIONS, "V3 (taken)"
    )
    opvolging = _parse_mapped_options(
        row.get("v5"), V5_PREFIX_MAP, V5_OPTIONS, "V5 (opvolging)"
    )
    needs_followup = any(opt in opvolging for opt in V5_OPTIONS[:3])

    knelpunt_open = _clean_multiline(row.get("v4"))
    full_name = _clean_single_line(row.get("v6"))
    praktijk = _clean_single_line(row.get("v7")) or "Onbekend"
    email = _clean_single_line(row.get("v8"))
    phone = _clean_phone(row.get("v9"))

    return {
        "respondent_id": respondent_id,
        "ingevuld_op": ingevuld_op,
        "invultijd": invultijd,
        "rollen": rollen,
        "rol_andere": rol_andere,
        "software": software,
        "software_andere": software_andere,
        "taken": taken,
        "knelpunt_open": knelpunt_open,
        "opvolging": opvolging,
        "needs_followup": needs_followup,
        "_full_name_internal": full_name,
        "_email_internal": email,
        "_phone_internal": phone,
        "voornaam": full_name.split()[0] if full_name else f"Respondent{respondent_id}",
        "praktijk": praktijk,
    }


def _sanitize_filename(name: str) -> str:
    """Schoon verboden Windows-tekens op voor een veilige bestandsnaam."""
    cleaned = re.sub(r'[\\/:*?"<>|]+', " ", name)
    cleaned = re.sub(r"\s+", " ", cleaned).strip().rstrip(".")
    return cleaned


def _build_md_filename(parsed: dict[str, Any]) -> str:
    rid = parsed["respondent_id"]
    raw_name = parsed["_full_name_internal"] or f"Respondent {rid}"
    safe_name = _sanitize_filename(raw_name) or f"Respondent {rid}"
    return f"R#{rid} - {safe_name}.md"


def _yaml_escape(value: str) -> str:
    return value.replace("\\", "\\\\").replace('"', '\\"')


def _render_respondent_md(
    parsed: dict[str, Any], target_map: int, source_excel_name: str
) -> str:
    """Genereer het volledige individuele Markdown-bestand voor één respondent."""
    rid = parsed["respondent_id"]
    full_name = parsed["_full_name_internal"] or f"Respondent {rid}"
    email = parsed["_email_internal"] or "Niet beantwoord"
    phone = parsed["_phone_internal"] or "Niet beantwoord"
    ingevuld_op = parsed["ingevuld_op"] or "Onbekend"
    invultijd = parsed["invultijd"] or "Onbekend"
    opvolging_bool = "true" if parsed["needs_followup"] else "false"
    map_label = (
        "Map 1 — Mee verder werken (opvolging)"
        if target_map == 1
        else "Map 2 — Enkel formulier (geen opvolging)"
    )

    lines: list[str] = [
        "---",
        f"respondent_id: {rid}",
        f"map: {target_map}",
        f"opvolging_gewenst: {opvolging_bool}",
        f'ingevuld_op: "{_yaml_escape(ingevuld_op)}"',
        f'invultijd: "{_yaml_escape(invultijd)}"',
        f'bron_excel: "{_yaml_escape(source_excel_name)}"',
        "---",
        "",
        f"# R#{rid} — {full_name}",
        "",
        "## Basis- & contactgegevens",
        f"- **Respondent-ID:** R#{rid}",
        f"- **Naam (V6):** {full_name}",
        f"- **Groepspraktijk (V7):** {parsed['praktijk']}",
        f"- **E-mailadres (V8):** {email}",
        f"- **Telefoonnummer (V9):** {phone}",
        f"- **Ingevuld op:** {ingevuld_op} *(duur: {invultijd})*",
        f"- **Opvolgingscategorie:** {map_label}",
        "",
        "## Antwoorden MS Forms",
        "",
        "### 1. Rol binnen de praktijk (V1)",
    ]

    if parsed["rollen"]:
        for rol in parsed["rollen"]:
            if rol == "Andere" and parsed["rol_andere"]:
                lines.append(f"- Andere: {parsed['rol_andere']}")
            else:
                lines.append(f"- {rol}")
    else:
        lines.append("- *Niet beantwoord.*")

    lines.extend(["", "### 2. Huidige software (V2)"])
    if parsed["software"]:
        for sw in parsed["software"]:
            if sw == "Andere" and parsed["software_andere"]:
                lines.append(f"- Andere: {parsed['software_andere']}")
            else:
                lines.append(f"- {sw}")
    else:
        lines.append("- *Niet beantwoord.*")

    lines.extend(["", "### 3. Taken die de meeste tijd of energie kosten (V3)"])
    if parsed["taken"]:
        for taak in parsed["taken"]:
            lines.append(f"- {taak}")
    else:
        lines.append("- *Niet beantwoord.*")

    lines.extend(["", "### 4. Knelpunt of wens (V4)"])
    if parsed["knelpunt_open"]:
        for q_line in parsed["knelpunt_open"].split("\n"):
            lines.append(f"> {q_line}" if q_line else ">")
    else:
        lines.append("*Niet beantwoord.*")

    lines.extend(["", "### 5. Voorkeur voor vervolgcontact (V5)"])
    if parsed["opvolging"]:
        for opt in parsed["opvolging"]:
            lines.append(f"- {opt}")
    else:
        lines.append("- *Niet beantwoord.*")

    lines.append("")
    return "\n".join(lines)


def _extract_md_respondent_id(md_path: Path) -> int | None:
    try:
        content = md_path.read_text(encoding="utf-8", errors="ignore")
    except OSError:
        content = ""
    m_fm = FRONTMATTER_ID_PATTERN.search(content)
    if m_fm:
        return int(m_fm.group(1))
    m_name = FILENAME_ID_PATTERN.match(md_path.stem)
    if m_name:
        return int(m_name.group(1))
    return None


def _index_existing_md_files(
    base_dir: Path,
) -> tuple[dict[int, dict[str, Any]], list[str]]:
    """Indexeer bestaande respondent-.md-bestanden in Map 1 & Map 2 + detecteer legacy PDF's."""
    existing: dict[int, dict[str, Any]] = {}
    legacy_pdfs: list[str] = []

    for root_item in sorted(base_dir.iterdir()):
        if root_item.is_file() and root_item.suffix.lower() == ".pdf":
            legacy_pdfs.append(root_item.name)

    for map_num, folder_name in (
        (1, FOLDER_OPVOLGING),
        (2, FOLDER_GEEN_OPVOLGING),
    ):
        folder = base_dir / folder_name
        if not folder.is_dir():
            continue
        for item in sorted(folder.iterdir()):
            if not item.is_file():
                continue
            suffix = item.suffix.lower()
            if suffix == ".pdf":
                legacy_pdfs.append(f"{folder_name}/{item.name}")
                continue
            if suffix != ".md":
                continue
            rid = _extract_md_respondent_id(item)
            if rid is not None and rid not in existing:
                existing[rid] = {
                    "map": map_num,
                    "folder": folder_name,
                    "path": item,
                    "relative_path": f"{folder_name}/{item.name}",
                }

    return existing, legacy_pdfs


def run_sort(
    base_dir: Path, dry_run: bool, overwrite: bool = False
) -> dict[str, Any]:
    """Splits de MS Forms Excel-export op naar individuele .md-bestanden in Map 1 of Map 2."""
    xlsx_path = _find_source_xlsx(base_dir)
    raw_rows = _read_xlsx_rows(xlsx_path)
    existing_mds, legacy_pdfs = _index_existing_md_files(base_dir)

    created: list[dict[str, Any]] = []
    overwritten: list[dict[str, Any]] = []
    skipped_existing: list[dict[str, Any]] = []
    folder_mismatches: list[dict[str, Any]] = []
    errors: list[dict[str, Any]] = []
    seen_excel_ids: set[int] = set()

    for idx, raw_row in enumerate(raw_rows, start=2):
        try:
            parsed = parse_excel_row(raw_row)
        except Exception as exc:
            errors.append({"row": idx, "error": str(exc)})
            continue

        rid = parsed["respondent_id"]
        seen_excel_ids.add(rid)
        expected_map = 1 if parsed["needs_followup"] else 2
        target_folder = (
            FOLDER_OPVOLGING if expected_map == 1 else FOLDER_GEEN_OPVOLGING
        )
        target_name = _build_md_filename(parsed)
        dest_dir = base_dir / target_folder
        dest_path = dest_dir / target_name

        if rid in existing_mds:
            prev = existing_mds[rid]
            if not overwrite:
                skipped_existing.append(
                    {
                        "respondent_id": rid,
                        "existing_path": prev["relative_path"],
                        "status": "SKIPPED_EXISTING",
                    }
                )
                if prev["map"] != expected_map:
                    folder_mismatches.append(
                        {
                            "respondent_id": rid,
                            "current_map": prev["map"],
                            "expected_map_from_v5": expected_map,
                            "existing_path": prev["relative_path"],
                        }
                    )
                continue

            content = _render_respondent_md(parsed, expected_map, xlsx_path.name)
            if not dry_run:
                dest_dir.mkdir(exist_ok=True)
                dest_path.write_text(content, encoding="utf-8")
                if (
                    prev["path"].resolve() != dest_path.resolve()
                    and prev["path"].exists()
                ):
                    prev["path"].unlink()
            overwritten.append(
                {
                    "respondent_id": rid,
                    "destination": f"{target_folder}/{target_name}",
                    "previous_path": prev["relative_path"],
                    "status": "DRY_RUN_OVERWRITTEN" if dry_run else "OVERWRITTEN",
                }
            )
            continue

        content = _render_respondent_md(parsed, expected_map, xlsx_path.name)
        if not dry_run:
            dest_dir.mkdir(exist_ok=True)
            dest_path.write_text(content, encoding="utf-8")

        created.append(
            {
                "respondent_id": rid,
                "destination": f"{target_folder}/{target_name}",
                "status": "DRY_RUN_CREATED" if dry_run else "CREATED",
            }
        )

    orphan_md_files = [
        {
            "respondent_id": rid,
            "path": info["relative_path"],
        }
        for rid, info in sorted(existing_mds.items())
        if rid not in seen_excel_ids
    ]

    return {
        "dry_run": dry_run,
        "overwrite": overwrite,
        "source_excel": xlsx_path.name,
        "excel_rows_total": len(raw_rows),
        "indexed_existing_count": len(existing_mds),
        "created": created,
        "overwritten": overwritten,
        "skipped_existing": skipped_existing,
        "folder_mismatches": folder_mismatches,
        "orphan_md_files": orphan_md_files,
        "legacy_pdfs_present": legacy_pdfs,
        "errors": errors,
    }


def _normalize_practice(name: str) -> str:
    return re.sub(r"\s+", " ", name.strip()).casefold()


def _aggregate_question(
    records: list[dict[str, Any]],
    field: str,
    options: list[str],
    total_practices: int,
) -> list[dict[str, Any]]:
    """Bereken tellingen en percentages op respondent- én praktijkniveau."""
    total_resp = len(records)
    rows: list[dict[str, Any]] = []
    for opt in options:
        matched = [r for r in records if opt in r[field]]
        practices = {r["praktijk_norm"] for r in matched}
        rows.append(
            {
                "option": opt,
                "count_respondents": len(matched),
                "pct_respondents": round((len(matched) / total_resp) * 100, 1)
                if total_resp
                else 0.0,
                "count_unique_practices": len(practices),
                "pct_unique_practices": round(
                    (len(practices) / total_practices) * 100, 1
                )
                if total_practices
                else 0.0,
            }
        )
    return rows


def _build_crosstab(
    records: list[dict[str, Any]], row_field: str, row_keys: list[str]
) -> dict[str, dict[str, Any]]:
    """Kruis een segment (rol, software of map) tegen de pijnpunten in V3."""
    matrix: dict[str, dict[str, Any]] = {}
    for key in row_keys:
        if row_field == "map":
            subset = [r for r in records if str(r["map"]) == key]
        else:
            subset = [r for r in records if key in r[row_field]]
        matrix[key] = {
            "n_segment": len(subset),
            "taken": {
                task: sum(1 for r in subset if task in r["taken"])
                for task in V3_OPTIONS
            },
        }
    return matrix


def _read_previous_meta(base_dir: Path) -> list[int]:
    """Lees eerder verwerkte respondent_ids uit Synthese Antwoorden MS Forms.md."""
    synthese_path = base_dir / SYNTHESE_FILENAME
    if not synthese_path.is_file():
        return []
    content = synthese_path.read_text(encoding="utf-8", errors="ignore")
    matches = META_PATTERN.findall(content)
    if not matches:
        return []
    try:
        data = json.loads(matches[-1])
        return [int(x) for x in data.get("respondent_ids", [])]
    except Exception:
        return []


def _format_roles_for_label(rec: dict[str, Any]) -> str:
    parts = [r for r in rec["rollen"] if r != "Andere"]
    if "Andere" in rec["rollen"]:
        parts.append(rec["rol_andere"] or "Andere")
    return ", ".join(parts) if parts else "Onbekende rol"


def run_extract(base_dir: Path) -> dict[str, Any]:
    """Lees alle respondenten rechtstreeks uit de Excel-bron en bereid PII-vrije aggregaties voor."""
    xlsx_path = _find_source_xlsx(base_dir)
    raw_rows = _read_xlsx_rows(xlsx_path)
    existing_mds, legacy_pdfs = _index_existing_md_files(base_dir)

    records: list[dict[str, Any]] = []
    parse_errors: list[dict[str, Any]] = []
    folder_mismatches: list[dict[str, Any]] = []
    missing_md_files: list[dict[str, Any]] = []
    seen_excel_ids: set[int] = set()

    for idx, raw_row in enumerate(raw_rows, start=2):
        try:
            parsed = parse_excel_row(raw_row)
        except Exception as exc:
            parse_errors.append({"row": idx, "error": str(exc)})
            continue

        rid = parsed["respondent_id"]
        seen_excel_ids.add(rid)
        expected_map = 1 if parsed["needs_followup"] else 2

        if rid not in existing_mds:
            missing_md_files.append(
                {
                    "respondent_id": rid,
                    "expected_map": expected_map,
                }
            )
        elif existing_mds[rid]["map"] != expected_map:
            folder_mismatches.append(
                {
                    "respondent_id": rid,
                    "current_map": existing_mds[rid]["map"],
                    "expected_map_from_v5": expected_map,
                }
            )

        praktijk_norm = _normalize_practice(parsed["praktijk"])
        sanitized = {
            "respondent_id": rid,
            "voornaam": parsed["voornaam"],
            "praktijk": parsed["praktijk"],
            "praktijk_norm": praktijk_norm,
            "multi_praktijk": "/" in parsed["praktijk"],
            "map": expected_map,
            "invultijd": parsed["invultijd"],
            "rollen": parsed["rollen"],
            "rol_andere": parsed["rol_andere"],
            "software": parsed["software"],
            "software_andere": parsed["software_andere"],
            "taken": parsed["taken"],
            "knelpunt_open": parsed["knelpunt_open"],
            "opvolging": parsed["opvolging"],
        }
        sanitized["label"] = (
            f"R#{sanitized['respondent_id']} "
            f"({sanitized['voornaam']} — {sanitized['praktijk']}, "
            f"{_format_roles_for_label(sanitized)})"
        )
        records.append(sanitized)

    records.sort(key=lambda r: r["respondent_id"])

    orphan_md_files = [
        {"respondent_id": rid, "map": info["map"]}
        for rid, info in sorted(existing_mds.items())
        if rid not in seen_excel_ids
    ]

    practice_groups: dict[str, list[dict[str, Any]]] = {}
    for rec in records:
        practice_groups.setdefault(rec["praktijk_norm"], []).append(rec)

    unique_practices_total = len(practice_groups)
    multi_respondent_practices = [
        {
            "praktijk": grp[0]["praktijk"],
            "count": len(grp),
            "respondents": [r["label"] for r in grp],
        }
        for grp in practice_groups.values()
        if len(grp) > 1
    ]

    all_ids = [r["respondent_id"] for r in records]
    prev_ids = _read_previous_meta(base_dir)
    new_ids = [rid for rid in all_ids if rid not in set(prev_ids)]

    open_answers = [
        {
            "respondent_id": r["respondent_id"],
            "label": r["label"],
            "map": r["map"],
            "software": r["software"],
            "software_andere": r["software_andere"],
            "taken": r["taken"],
            "text": r["knelpunt_open"],
        }
        for r in records
        if r["knelpunt_open"] is not None
    ]

    return {
        "meta": {
            "source_excel": xlsx_path.name,
            "total_respondents": len(records),
            "map_1_opvolging": sum(1 for r in records if r["map"] == 1),
            "map_2_geen_opvolging": sum(1 for r in records if r["map"] == 2),
            "unique_practices_total": unique_practices_total,
            "multi_respondent_practices": multi_respondent_practices,
            "multi_practice_respondents": [
                r["label"] for r in records if r["multi_praktijk"]
            ],
            "open_answers_filled": len(open_answers),
            "open_answers_empty": len(records) - len(open_answers),
            "is_initial": len(prev_ids) == 0,
            "previous_respondent_ids": prev_ids,
            "new_respondent_ids": new_ids,
            "all_respondent_ids": all_ids,
            "missing_md_files": missing_md_files,
            "folder_mismatches": folder_mismatches,
            "orphan_md_files": orphan_md_files,
            "legacy_pdfs_count": len(legacy_pdfs),
            "parse_errors": parse_errors,
        },
        "counts": {
            "v1_rollen": _aggregate_question(
                records, "rollen", V1_OPTIONS, unique_practices_total
            ),
            "v1_andere_details": [
                {
                    "respondent_id": r["respondent_id"],
                    "label": r["label"],
                    "text": r["rol_andere"],
                }
                for r in records
                if r["rol_andere"]
            ],
            "v2_software": _aggregate_question(
                records, "software", V2_OPTIONS, unique_practices_total
            ),
            "v2_andere_details": [
                {
                    "respondent_id": r["respondent_id"],
                    "label": r["label"],
                    "text": r["software_andere"],
                }
                for r in records
                if r["software_andere"]
            ],
            "v3_taken": _aggregate_question(
                records, "taken", V3_OPTIONS, unique_practices_total
            ),
            "v5_opvolging": _aggregate_question(
                records, "opvolging", V5_OPTIONS, unique_practices_total
            ),
        },
        "crosstabs": {
            "taken_by_rol": _build_crosstab(records, "rollen", V1_OPTIONS),
            "taken_by_software": _build_crosstab(records, "software", V2_OPTIONS),
            "taken_by_folder": _build_crosstab(records, "map", ["1", "2"]),
        },
        "open_answers": open_answers,
        "respondents": records,
    }


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    if hasattr(sys.stderr, "reconfigure"):
        sys.stderr.reconfigure(encoding="utf-8")

    parser = argparse.ArgumentParser(
        description="Splits MS Forms Excel-export op naar .md-bestanden en extraheer geaggregeerde JSON."
    )
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument(
        "--sort",
        action="store_true",
        help="Splits nieuwe respondenten uit de Excel-bron op naar R#<id> - <Voornaam Naam>.md in map 1 of map 2.",
    )
    mode.add_argument(
        "--extract",
        action="store_true",
        help="Lees alle respondenten rechtstreeks uit de Excel-bron en exporteer PII-vrije JSON naar stdout.",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Alleen bij --sort: toon geplande acties zonder bestanden aan te maken of te wijzigen.",
    )
    parser.add_argument(
        "--overwrite",
        action="store_true",
        help="Alleen bij --sort: regenereer ook reeds bestaande respondent-.md-bestanden.",
    )
    parser.add_argument(
        "--base-dir",
        default=None,
        help="Optioneel expliciet pad (wordt altijd gevalideerd tegen ALLOWED_BASE_DIR).",
    )
    args = parser.parse_args()

    try:
        base_dir = validate_base_dir(args.base_dir)
        if args.sort:
            result = run_sort(base_dir, dry_run=args.dry_run, overwrite=args.overwrite)
        else:
            result = run_extract(base_dir)
    except (PermissionError, FileNotFoundError, ValueError) as exc:
        print(f"FOUT: {exc}", file=sys.stderr)
        return 2

    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
