"""Deterministische scanner, PII-filter en aggregator voor opvolgingsmails.

Beperkt alle bestandsoperaties strikt tot:
`2. M2 (tussenstappen)/Antwoorden Opvolgingsmails`.
Gebruikt uitsluitend de Python-standaardbibliotheek.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path
from typing import Any

ALLOWED_BASE_DIR = (
    Path(__file__).resolve().parents[4]
    / "2. M2 (tussenstappen)"
    / "Antwoorden Opvolgingsmails"
).resolve()

SYNTHESE_FILENAME = "Synthese Antwoorden Opvolgingsmails.md"
IMAGE_EXTENSIONS = {".png", ".jpg", ".jpeg", ".webp", ".bmp", ".gif"}
IGNORED_ROOT_NAMES = {"desktop.ini", ".ds_store", "thumbs.db"}

META_PATTERN = re.compile(r"<!--\s*opvolgingsmails-meta:\s*(\{.*?\})\s*-->")
EMAIL_PATTERN = re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b")
PHONE_PATTERN = re.compile(
    r"(?<!\d)(?:\+32|0032|0)(?:[\s./-]*\d){8,9}(?!\d)"
)

SURNAME_STOPWORDS = {
    "van",
    "der",
    "den",
    "de",
    "het",
    "ter",
    "ten",
    "te",
    "la",
    "le",
    "du",
    "des",
    "op",
    "aan",
    "uit",
    "bij",
    "met",
    "voor",
    "tot",
    "over",
    "onder",
    "in",
    "en",
}

UNKNOWN_VALUES = {"", "onbekend", "niet vermeld", "n.v.t.", "nvt", "none", "null", "-"}


def validate_base_dir(candidate: str | None) -> Path:
    """Valideer dat de werkmap exact gelijk is aan ALLOWED_BASE_DIR."""
    target = ALLOWED_BASE_DIR if candidate is None else Path(candidate).resolve()
    if target != ALLOWED_BASE_DIR:
        raise PermissionError(
            f"Toegang geweigerd buiten '{ALLOWED_BASE_DIR}'. "
            f"Opgegeven pad: '{target}'."
        )
    if not target.is_dir():
        raise FileNotFoundError(f"Doelmap bestaat niet: '{target}'.")
    return target


def _natural_sort_key(text: str) -> list[Any]:
    return [
        int(part) if part.isdigit() else part.casefold()
        for part in re.split(r"(\d+)", text)
    ]


def _parse_folder_identity(folder_name: str) -> tuple[int | None, str]:
    """Herken optionele 'R#<id> - <Naam>' prefix of gewone '<Naam>'."""
    m = re.match(r"^\s*R#(\d+)\s*[-–—]\s*(.+?)\s*$", folder_name, re.IGNORECASE)
    if m:
        return int(m.group(1)), m.group(2).strip()
    return None, folder_name.strip()


def _make_stable_key(folder_name: str, respondent_id: int | None) -> str:
    """Genereer een stabiele, PII-vrije sleutel zonder achternaam."""
    if respondent_id is not None:
        return f"R#{respondent_id}"
    digest = hashlib.sha256(folder_name.strip().casefold().encode("utf-8")).hexdigest()[:8]
    return f"mail-{digest}"


def _parse_scalar(raw: str) -> Any:
    val = raw.strip()
    if not val or val.casefold() in {"null", "none", "~"}:
        return None
    if val.casefold() == "true":
        return True
    if val.casefold() == "false":
        return False
    if (val.startswith('"') and val.endswith('"')) or (
        val.startswith("'") and val.endswith("'")
    ):
        return val[1:-1]
    if re.fullmatch(r"-?\d+", val):
        return int(val)
    return val


def _parse_inline_list(raw: str) -> list[Any]:
    inner = raw.strip()[1:-1].strip()
    if not inner:
        return []
    items: list[Any] = []
    buf: list[str] = []
    in_quote: str | None = None
    for ch in inner:
        if in_quote:
            buf.append(ch)
            if ch == in_quote:
                in_quote = None
        else:
            if ch in {'"', "'"}:
                in_quote = ch
                buf.append(ch)
            elif ch == ",":
                items.append(_parse_scalar("".join(buf)))
                buf = []
            else:
                buf.append(ch)
    if buf:
        items.append(_parse_scalar("".join(buf)))
    return [i for i in items if i is not None]


def parse_frontmatter(md_text: str) -> tuple[dict[str, Any], str]:
    """Parse eenvoudige YAML-frontmatter (pure stdlib) + retourneer de body."""
    lines = md_text.splitlines()
    if not lines or lines[0].strip() != "---":
        return {}, md_text

    end_idx: int | None = None
    for idx in range(1, len(lines)):
        if lines[idx].strip() == "---":
            end_idx = idx
            break
    if end_idx is None:
        return {}, md_text

    meta: dict[str, Any] = {}
    current_list_key: str | None = None
    for line in lines[1:end_idx]:
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            continue
        if stripped.startswith("- ") and current_list_key is not None:
            item = _parse_scalar(stripped[2:])
            if item is not None:
                meta[current_list_key].append(item)
            continue
        if ":" in line:
            key, rest = line.split(":", 1)
            key = key.strip()
            val_raw = rest.strip()
            if not val_raw:
                meta[key] = []
                current_list_key = key
            elif val_raw.startswith("[") and val_raw.endswith("]"):
                meta[key] = _parse_inline_list(val_raw)
                current_list_key = None
            else:
                meta[key] = _parse_scalar(val_raw)
                current_list_key = None

    body = "\n".join(lines[end_idx + 1 :]).lstrip("\n")
    return meta, body


def parse_qa_blocks(body: str) -> tuple[list[dict[str, str]], str | None]:
    """Extraheer alle Vraag/Antwoord-blokken en optionele Extra opmerkingen."""
    qa_pairs: list[dict[str, str]] = []
    extra_lines: list[str] = []

    current_round = "Initiële opvolgingsmail"
    in_extra = False
    current_q_title: str | None = None
    current_section: str | None = None
    q_buf: list[str] = []
    a_buf: list[str] = []

    def flush_qa() -> None:
        nonlocal current_q_title, current_section, q_buf, a_buf
        if current_q_title is not None:
            vraag = "\n".join(q_buf).strip()
            antwoord = "\n".join(a_buf).strip()
            if vraag or antwoord:
                qa_pairs.append(
                    {
                        "ronde": current_round,
                        "titel": current_q_title,
                        "vraag": vraag,
                        "antwoord": antwoord,
                    }
                )
        current_q_title = None
        current_section = None
        q_buf = []
        a_buf = []

    for line in body.splitlines():
        stripped = line.strip()
        if stripped.startswith("## "):
            flush_qa()
            heading = stripped[3:].strip()
            if heading.casefold().startswith("extra opmerking"):
                in_extra = True
            else:
                in_extra = False
                if heading.casefold().startswith("vervolgreactie"):
                    current_round = heading
                elif heading.casefold().startswith("vragen en antwoorden"):
                    current_round = "Initiële opvolgingsmail"
            continue

        if in_extra:
            extra_lines.append(line.rstrip())
            continue

        if stripped.startswith("### "):
            flush_qa()
            current_q_title = stripped[4:].strip()
            current_section = None
            continue

        if current_q_title is not None:
            m_q = re.match(r"^\*\*Vraag:\*\*\s*(.*)$", stripped, re.IGNORECASE)
            if m_q:
                current_section = "vraag"
                if m_q.group(1).strip():
                    q_buf.append(m_q.group(1).strip())
                continue
            m_a = re.match(r"^\*\*Antwoord:\*\*\s*(.*)$", stripped, re.IGNORECASE)
            if m_a:
                current_section = "antwoord"
                if m_a.group(1).strip():
                    a_buf.append(m_a.group(1).strip())
                continue
            if current_section == "vraag":
                q_buf.append(line.rstrip())
            elif current_section == "antwoord":
                a_buf.append(line.rstrip())

    flush_qa()
    extra_text = "\n".join(extra_lines).strip() or None
    return qa_pairs, extra_text


def scrub_pii(text: str, full_name: str | None = None) -> tuple[str, list[str]]:
    """Verwijder e-mailadressen, telefoonnummers en achternaamtokens uit tekst."""
    warnings: list[str] = []
    cleaned = text

    if EMAIL_PATTERN.search(cleaned):
        cleaned = EMAIL_PATTERN.sub("[e-mail verwijderd]", cleaned)
        warnings.append("email_scrubbed")

    if PHONE_PATTERN.search(cleaned):
        cleaned = PHONE_PATTERN.sub("[telefoon verwijderd]", cleaned)
        warnings.append("phone_scrubbed")

    if full_name:
        tokens = [t for t in re.split(r"\s+", full_name.strip()) if t]
        surname_tokens = tokens[1:]
        if surname_tokens:
            full_surname = " ".join(surname_tokens)
            if len(full_surname) >= 3:
                full_pat = re.compile(
                    r"\b" + re.escape(full_surname) + r"\b", re.IGNORECASE
                )
                if full_pat.search(cleaned):
                    cleaned = full_pat.sub("[achternaam verwijderd]", cleaned)
                    warnings.append("surname_scrubbed")
            for tok in surname_tokens:
                tok_clean = tok.strip(".,;:()[]{}")
                if (
                    len(tok_clean) >= 3
                    and tok_clean.casefold() not in SURNAME_STOPWORDS
                ):
                    tok_pat = re.compile(
                        r"\b" + re.escape(tok_clean) + r"\b", re.IGNORECASE
                    )
                    if tok_pat.search(cleaned):
                        cleaned = tok_pat.sub("[achternaam verwijderd]", cleaned)
                        if "surname_scrubbed" not in warnings:
                            warnings.append("surname_scrubbed")

    return cleaned, warnings


def _find_subfolder_md(folder: Path) -> tuple[Path | None, str | None]:
    expected = folder / f"{folder.name}.md"
    if expected.is_file():
        return expected, None
    md_files = sorted(
        (p for p in folder.iterdir() if p.is_file() and p.suffix.lower() == ".md"),
        key=lambda p: _natural_sort_key(p.name),
    )
    if len(md_files) == 1:
        return (
            md_files[0],
            f"Afwijkende .md-naam in '{folder.name}': gevonden '{md_files[0].name}', verwacht '{expected.name}'.",
        )
    if len(md_files) > 1:
        return (
            None,
            f"Meerdere .md-bestanden zonder '{expected.name}' in '{folder.name}': {[p.name for p in md_files]}.",
        )
    return None, None


def run_scan(base_dir: Path) -> dict[str, Any]:
    """Scan alle respondent-submappen op onverwerkte of nieuw toegevoegde screenshots."""
    loose_files_in_root: list[str] = []
    for entry in sorted(base_dir.iterdir(), key=lambda p: _natural_sort_key(p.name)):
        if not entry.is_file():
            continue
        lower = entry.name.casefold()
        if (
            entry.name == SYNTHESE_FILENAME
            or lower in IGNORED_ROOT_NAMES
            or entry.name.startswith("~$")
        ):
            continue
        loose_files_in_root.append(entry.name)

    unprocessed_folders: list[dict[str, Any]] = []
    updated_folders: list[dict[str, Any]] = []
    up_to_date_folders: list[dict[str, Any]] = []
    empty_folders: list[dict[str, Any]] = []
    warnings: list[str] = []

    subdirs = sorted(
        (p for p in base_dir.iterdir() if p.is_dir()),
        key=lambda p: _natural_sort_key(p.name),
    )

    for folder in subdirs:
        images = sorted(
            (
                p
                for p in folder.iterdir()
                if p.is_file() and p.suffix.lower() in IMAGE_EXTENSIONS
            ),
            key=lambda p: _natural_sort_key(p.name),
        )
        md_path, md_warning = _find_subfolder_md(folder)
        if md_warning:
            warnings.append(md_warning)

        if md_path is None:
            if not images:
                empty_folders.append({"folder": folder.name})
            else:
                unprocessed_folders.append(
                    {
                        "folder": folder.name,
                        "expected_md_path": str(folder / f"{folder.name}.md"),
                        "screenshot_count": len(images),
                        "screenshots": [str(p) for p in images],
                    }
                )
            continue

        md_text = md_path.read_text(encoding="utf-8", errors="replace")
        fm, _ = parse_frontmatter(md_text)
        raw_processed = fm.get("processed_screenshots") or []
        if isinstance(raw_processed, str):
            raw_processed = [raw_processed]
        processed_list = [str(x).strip() for x in raw_processed if str(x).strip()]
        processed_lower = {x.casefold() for x in processed_list}
        disk_lower = {p.name.casefold() for p in images}

        missing_archived = [
            name for name in processed_list if name.casefold() not in disk_lower
        ]
        if missing_archived:
            warnings.append(
                f"Submap '{folder.name}': eerder verwerkte screenshot(s) niet meer gevonden op schijf: {missing_archived}."
            )

        new_images = [p for p in images if p.name.casefold() not in processed_lower]
        if new_images:
            updated_folders.append(
                {
                    "folder": folder.name,
                    "md_path": str(md_path),
                    "already_processed": processed_list,
                    "new_screenshot_count": len(new_images),
                    "new_screenshots": [str(p) for p in new_images],
                }
            )
        else:
            up_to_date_folders.append(
                {
                    "folder": folder.name,
                    "md_path": str(md_path),
                    "screenshot_count": len(images),
                }
            )

    return {
        "total_subfolders": len(subdirs),
        "unprocessed_folders": unprocessed_folders,
        "updated_folders": updated_folders,
        "up_to_date_folders": up_to_date_folders,
        "empty_folders": empty_folders,
        "loose_files_in_root": loose_files_in_root,
        "warnings": warnings,
    }


def _read_previous_meta(base_dir: Path) -> dict[str, Any]:
    synthese_path = base_dir / SYNTHESE_FILENAME
    if not synthese_path.is_file():
        return {}
    content = synthese_path.read_text(encoding="utf-8", errors="ignore")
    matches = META_PATTERN.findall(content)
    if not matches:
        return {}
    try:
        return json.loads(matches[-1])
    except Exception:
        return {}


def _clean_optional_field(val: Any) -> str | None:
    if val is None:
        return None
    txt = str(val).strip()
    if txt.casefold() in UNKNOWN_VALUES:
        return None
    return txt


def _build_label(
    respondent_id: int | None,
    voornaam: str,
    praktijk: str | None,
    rol: str | None,
) -> str:
    prefix = f"R#{respondent_id} (" if respondent_id is not None else ""
    suffix = ")" if respondent_id is not None else ""
    details = [p for p in (praktijk, rol) if p]
    if details:
        core = f"{voornaam} — {', '.join(details)}"
    else:
        core = voornaam
    return f"{prefix}{core}{suffix}"


def run_extract(base_dir: Path) -> dict[str, Any]:
    """Lees alle respondent-.md's uit, strip PII en bereken exacte aggregaties."""
    scan = run_scan(base_dir)
    pending_count = len(scan["unprocessed_folders"]) + len(scan["updated_folders"])

    records: list[dict[str, Any]] = []
    parse_errors: list[dict[str, str]] = []
    pii_scrub_warnings: list[dict[str, Any]] = []

    subdirs = sorted(
        (p for p in base_dir.iterdir() if p.is_dir()),
        key=lambda p: _natural_sort_key(p.name),
    )

    for folder in subdirs:
        md_path, _ = _find_subfolder_md(folder)
        if md_path is None:
            continue
        try:
            md_text = md_path.read_text(encoding="utf-8")
            fm, body = parse_frontmatter(md_text)
            qa_pairs_raw, extra_raw = parse_qa_blocks(body)
        except Exception as exc:
            parse_errors.append({"key": _make_stable_key(folder.name, None), "error": str(exc)})
            continue

        folder_rid, folder_full_name = _parse_folder_identity(folder.name)
        fm_rid = fm.get("respondent_id")
        respondent_id: int | None = (
            int(fm_rid)
            if isinstance(fm_rid, int)
            else (
                int(fm_rid)
                if isinstance(fm_rid, str) and fm_rid.strip().isdigit()
                else folder_rid
            )
        )
        full_name = str(fm.get("respondent_naam") or folder_full_name).strip()
        voornaam = (
            str(fm.get("voornaam")).strip()
            if fm.get("voornaam")
            else (full_name.split()[0] if full_name else "Onbekend")
        )
        # Garandeer enkel eerste token als voornaam
        voornaam = voornaam.split()[0] if voornaam else "Onbekend"

        praktijk = _clean_optional_field(fm.get("praktijk"))
        praktijk_norm = (
            re.sub(r"\s+", " ", praktijk).casefold() if praktijk is not None else None
        )
        rol = _clean_optional_field(fm.get("rol"))

        raw_software = fm.get("software") or []
        if isinstance(raw_software, str):
            raw_software = [raw_software]
        software = [
            s
            for s in (_clean_optional_field(item) for item in raw_software)
            if s is not None
        ]

        raw_shots = fm.get("processed_screenshots") or []
        if isinstance(raw_shots, str):
            raw_shots = [raw_shots]
        processed_count = len([x for x in raw_shots if str(x).strip()])

        key = _make_stable_key(folder.name, respondent_id)
        label = _build_label(respondent_id, voornaam, praktijk, rol)

        scrubbed_qa: list[dict[str, str]] = []
        resp_warnings: set[str] = set()
        for pair in qa_pairs_raw:
            q_clean, w_q = scrub_pii(pair["vraag"], full_name)
            a_clean, w_a = scrub_pii(pair["antwoord"], full_name)
            resp_warnings.update(w_q + w_a)
            scrubbed_qa.append(
                {
                    "ronde": pair["ronde"],
                    "titel": pair["titel"],
                    "vraag": q_clean,
                    "antwoord": a_clean,
                }
            )

        extra_clean: str | None = None
        if extra_raw:
            extra_clean, w_e = scrub_pii(extra_raw, full_name)
            resp_warnings.update(w_e)

        if resp_warnings:
            pii_scrub_warnings.append(
                {
                    "respondent_key": key,
                    "label": label,
                    "scrubbed": sorted(resp_warnings),
                }
            )

        records.append(
            {
                "respondent_key": key,
                "respondent_id": respondent_id,
                "voornaam": voornaam,
                "praktijk": praktijk,
                "praktijk_norm": praktijk_norm,
                "rol": rol,
                "software": software,
                "datum_antwoord": _clean_optional_field(fm.get("datum_antwoord")),
                "bijgewerkt_op": _clean_optional_field(fm.get("bijgewerkt_op")),
                "processed_screenshot_count": processed_count,
                "qa_count": len(scrubbed_qa),
                "qa_pairs": scrubbed_qa,
                "extra_opmerkingen": extra_clean,
                "label": label,
            }
        )

    records.sort(
        key=lambda r: (
            0 if r["respondent_id"] is not None else 1,
            r["respondent_id"] if r["respondent_id"] is not None else 0,
            r["voornaam"].casefold(),
            r["respondent_key"],
        )
    )

    practice_groups: dict[str, list[dict[str, Any]]] = {}
    for rec in records:
        if rec["praktijk_norm"] is not None:
            practice_groups.setdefault(rec["praktijk_norm"], []).append(rec)

    unique_practices_known = len(practice_groups)
    unknown_practice_respondents = sum(
        1 for rec in records if rec["praktijk_norm"] is None
    )
    multi_respondent_practices = [
        {
            "praktijk": grp[0]["praktijk"],
            "count": len(grp),
            "respondents": [r["label"] for r in grp],
        }
        for grp in practice_groups.values()
        if len(grp) > 1
    ]

    software_map: dict[str, dict[str, Any]] = {}
    for rec in records:
        for tool in rec["software"]:
            norm = tool.casefold()
            entry = software_map.setdefault(
                norm,
                {"tool": tool, "respondents": set(), "practices": set()},
            )
            entry["respondents"].add(rec["respondent_key"])
            if rec["praktijk_norm"] is not None:
                entry["practices"].add(rec["praktijk_norm"])

    total_resp = len(records)
    software_counts = sorted(
        [
            {
                "tool": entry["tool"],
                "count_respondents": len(entry["respondents"]),
                "pct_respondents": round((len(entry["respondents"]) / total_resp) * 100, 1)
                if total_resp
                else 0.0,
                "count_unique_practices_known": len(entry["practices"]),
            }
            for entry in software_map.values()
        ],
        key=lambda x: (-x["count_respondents"], x["tool"].casefold()),
    )

    prev_meta = _read_previous_meta(base_dir)
    prev_keys = set(prev_meta.get("respondents", []))
    prev_counts = prev_meta.get("screenshot_counts", {})
    all_keys = [r["respondent_key"] for r in records]
    current_counts = {
        r["respondent_key"]: r["processed_screenshot_count"] for r in records
    }

    new_keys = [k for k in all_keys if k not in prev_keys]
    updated_keys = [
        k
        for k in all_keys
        if k in prev_keys and current_counts.get(k, 0) > int(prev_counts.get(k, 0))
    ]

    return {
        "meta": {
            "total_respondents": total_resp,
            "unique_practices_known": unique_practices_known,
            "unknown_practice_respondents": unknown_practice_respondents,
            "multi_respondent_practices": multi_respondent_practices,
            "total_screenshots_processed": sum(
                r["processed_screenshot_count"] for r in records
            ),
            "total_qa_pairs": sum(r["qa_count"] for r in records),
            "is_initial": len(prev_keys) == 0,
            "all_keys": all_keys,
            "screenshot_counts": current_counts,
            "new_respondent_keys": new_keys,
            "updated_respondent_keys": updated_keys,
            "pending_folders_count": pending_count,
            "loose_files_in_root": scan["loose_files_in_root"],
            "pii_scrub_warnings": pii_scrub_warnings,
            "parse_errors": parse_errors,
        },
        "software_counts": software_counts,
        "respondents": records,
    }


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    if hasattr(sys.stderr, "reconfigure"):
        sys.stderr.reconfigure(encoding="utf-8")

    parser = argparse.ArgumentParser(
        description="Scan en extraheer opvolgingsmail-fiches binnen Antwoorden Opvolgingsmails."
    )
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument(
        "--scan",
        action="store_true",
        help="Detecteer onverwerkte submappen en nieuw toegevoegde screenshots.",
    )
    mode.add_argument(
        "--extract",
        action="store_true",
        help="Lees alle respondent-.md's uit, strip PII en exporteer geaggregeerde JSON.",
    )
    parser.add_argument(
        "--base-dir",
        default=None,
        help="Optioneel expliciet pad (wordt altijd gevalideerd tegen ALLOWED_BASE_DIR).",
    )
    args = parser.parse_args()

    try:
        base_dir = validate_base_dir(args.base_dir)
    except (PermissionError, FileNotFoundError) as exc:
        print(f"FOUT: {exc}", file=sys.stderr)
        return 2

    result = run_scan(base_dir) if args.scan else run_extract(base_dir)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
