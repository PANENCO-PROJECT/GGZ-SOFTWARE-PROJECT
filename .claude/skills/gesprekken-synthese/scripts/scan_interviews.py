"""Deterministische scanner, PII-filter en aggregator voor gesprekstranscripties.

Beperkt alle bestandsoperaties strikt tot:
`2. M2 (tussenstappen)/Antwoorden Gesprekken`.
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
    / "Antwoorden Gesprekken"
).resolve()

SYNTHESE_FILENAME = "Synthese Antwoorden Gesprekken.md"
AUDIO_EXTENSIONS = {
    ".mp3",
    ".m4a",
    ".wav",
    ".ogg",
    ".aac",
    ".flac",
    ".wma",
    ".mp4",
    ".webm",
}
IGNORED_ROOT_NAMES = {"desktop.ini", ".ds_store", "thumbs.db"}

META_PATTERN = re.compile(r"<!--\s*gesprekken-meta:\s*(\{.*?\})\s*-->")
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
    digest = hashlib.sha256(
        folder_name.strip().casefold().encode("utf-8")
    ).hexdigest()[:8]
    return f"gesprek-{digest}"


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


def _parse_transcript_body(body: str) -> dict[str, Any]:
    """Splits de body in context, belangrijkste inzichten en transcriptiesecties."""
    context_lines: list[str] = []
    inzichten: list[str] = []
    transcript_sections: list[dict[str, Any]] = []

    section_mode: str | None = None
    current_topic: dict[str, Any] | None = None

    def flush_topic() -> None:
        nonlocal current_topic
        if current_topic is not None:
            transcript_sections.append(current_topic)
        current_topic = None

    for line in body.splitlines():
        stripped = line.strip()
        if stripped.startswith("## "):
            flush_topic()
            heading = stripped[3:].strip().casefold()
            if heading.startswith("context"):
                section_mode = "context"
            elif "inzicht" in heading or "samenvatting" in heading:
                section_mode = "inzichten"
            elif "transcriptie" in heading:
                section_mode = "transcriptie"
            else:
                section_mode = None
            continue

        if section_mode == "context":
            if stripped.startswith("- "):
                context_lines.append(stripped[2:].strip())
        elif section_mode == "inzichten":
            if stripped.startswith("- "):
                inzichten.append(stripped[2:].strip())
        elif section_mode == "transcriptie":
            if stripped.startswith("### "):
                flush_topic()
                current_topic = {
                    "onderwerp": stripped[4:].strip(),
                    "beurten": [],
                }
            elif stripped and stripped != "---":
                if current_topic is None:
                    current_topic = {"onderwerp": "Algemeen", "beurten": []}
                m_turn = re.match(r"^\*\*([^*:]+):\*\*\s*(.*)$", stripped)
                if m_turn:
                    current_topic["beurten"].append(
                        {
                            "spreker": m_turn.group(1).strip(),
                            "tekst": m_turn.group(2).strip(),
                        }
                    )
                elif current_topic["beurten"]:
                    current_topic["beurten"][-1]["tekst"] += "\n" + stripped
                else:
                    current_topic["beurten"].append(
                        {"spreker": "Onbekend", "tekst": stripped}
                    )

    flush_topic()
    return {
        "context_punten": context_lines,
        "belangrijkste_inzichten": inzichten,
        "transcriptie_secties": transcript_sections,
    }


def _extract_surname_patterns(full_name: str | None) -> list[re.Pattern[str]]:
    patterns: list[re.Pattern[str]] = []
    if not full_name:
        return patterns
    tokens = [t for t in re.split(r"\s+", full_name.strip()) if t]
    surname_tokens = tokens[1:]
    if not surname_tokens:
        return patterns
    full_surname = " ".join(surname_tokens)
    if len(full_surname) >= 3:
        patterns.append(re.compile(r"\b" + re.escape(full_surname) + r"\b", re.IGNORECASE))
    for tok in surname_tokens:
        tok_clean = tok.strip(".,;:()[]{}")
        if len(tok_clean) >= 3 and tok_clean.casefold() not in SURNAME_STOPWORDS:
            patterns.append(
                re.compile(r"\b" + re.escape(tok_clean) + r"\b", re.IGNORECASE)
            )
    return patterns


def scrub_pii(
    text: str,
    respondent_full_name: str | None = None,
    interviewer_full_name: str | None = None,
) -> tuple[str, list[str]]:
    """Verwijder e-mails, telefoonnummers en achternaamtokens (respondent + interviewer)."""
    warnings: list[str] = []
    cleaned = text

    if EMAIL_PATTERN.search(cleaned):
        cleaned = EMAIL_PATTERN.sub("[e-mail verwijderd]", cleaned)
        warnings.append("email_scrubbed")

    if PHONE_PATTERN.search(cleaned):
        cleaned = PHONE_PATTERN.sub("[telefoon verwijderd]", cleaned)
        warnings.append("phone_scrubbed")

    for pat in _extract_surname_patterns(respondent_full_name):
        if pat.search(cleaned):
            cleaned = pat.sub("[achternaam verwijderd]", cleaned)
            if "respondent_surname_scrubbed" not in warnings:
                warnings.append("respondent_surname_scrubbed")

    for pat in _extract_surname_patterns(interviewer_full_name):
        if pat.search(cleaned):
            cleaned = pat.sub("[interviewer-achternaam verwijderd]", cleaned)
            if "interviewer_surname_scrubbed" not in warnings:
                warnings.append("interviewer_surname_scrubbed")

    return cleaned, warnings


def _normalize_speaker(
    speaker: str,
    respondent_full_name: str,
    voornaam: str,
    interviewer_full_name: str | None,
) -> str:
    sp_norm = speaker.strip().casefold()
    if interviewer_full_name:
        iv_first = interviewer_full_name.strip().split()[0].casefold()
        if sp_norm in {interviewer_full_name.strip().casefold(), iv_first, "interviewer"}:
            return "Interviewer"
    if sp_norm in {respondent_full_name.strip().casefold(), voornaam.casefold(), "respondent"}:
        return voornaam
    cleaned, _ = scrub_pii(speaker, respondent_full_name, interviewer_full_name)
    return cleaned


def run_scan(base_dir: Path) -> dict[str, Any]:
    """Scan alle respondent-submappen op .md-transcripties en audio-zonder-transcriptie."""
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

    ready_folders: list[dict[str, Any]] = []
    audio_only_folders: list[dict[str, Any]] = []
    empty_folders: list[dict[str, Any]] = []
    warnings: list[str] = []

    subdirs = sorted(
        (p for p in base_dir.iterdir() if p.is_dir()),
        key=lambda p: _natural_sort_key(p.name),
    )

    for folder in subdirs:
        md_files = sorted(
            (p for p in folder.iterdir() if p.is_file() and p.suffix.lower() == ".md"),
            key=lambda p: _natural_sort_key(p.name),
        )
        audio_files = sorted(
            (
                p
                for p in folder.iterdir()
                if p.is_file() and p.suffix.lower() in AUDIO_EXTENSIONS
            ),
            key=lambda p: _natural_sort_key(p.name),
        )

        if md_files:
            audio_names_lower = {p.name.casefold() for p in audio_files}
            for md_file in md_files:
                fm, _ = parse_frontmatter(
                    md_file.read_text(encoding="utf-8", errors="replace")
                )
                bron_audio = fm.get("bron_audio")
                if (
                    isinstance(bron_audio, str)
                    and bron_audio.strip()
                    and bron_audio.strip().casefold() not in audio_names_lower
                ):
                    warnings.append(
                        f"Submap '{folder.name}': bron_audio '{bron_audio}' uit '{md_file.name}' niet gevonden in de submap."
                    )
            ready_folders.append(
                {
                    "folder": folder.name,
                    "md_count": len(md_files),
                    "md_files": [p.name for p in md_files],
                    "audio_files_ignored": [p.name for p in audio_files],
                }
            )
        elif audio_files:
            audio_only_folders.append(
                {
                    "folder": folder.name,
                    "audio_files": [p.name for p in audio_files],
                    "warning": "Audiobestand(en) aanwezig zonder .md-transcriptie.",
                }
            )
            warnings.append(
                f"Submap '{folder.name}' bevat wel audio ({[p.name for p in audio_files]}) maar nog geen .md-transcriptie."
            )
        else:
            empty_folders.append({"folder": folder.name})

    return {
        "total_subfolders": len(subdirs),
        "ready_folders": ready_folders,
        "audio_only_folders": audio_only_folders,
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
    core = f"{voornaam} — {', '.join(details)}" if details else voornaam
    return f"{prefix}{core}{suffix}"


def _aggregate_attribute(
    records: list[dict[str, Any]],
    getter: Any,
    total_resp: int,
) -> list[dict[str, Any]]:
    bucket: dict[str, dict[str, Any]] = {}
    for rec in records:
        values = getter(rec)
        for val in values:
            norm = val.casefold()
            entry = bucket.setdefault(
                norm,
                {"label": val, "respondents": set(), "practices": set()},
            )
            entry["respondents"].add(rec["respondent_key"])
            if rec["praktijk_norm"] is not None:
                entry["practices"].add(rec["praktijk_norm"])
    return sorted(
        [
            {
                "name": entry["label"],
                "count_respondents": len(entry["respondents"]),
                "pct_respondents": round(
                    (len(entry["respondents"]) / total_resp) * 100, 1
                )
                if total_resp
                else 0.0,
                "count_unique_practices_known": len(entry["practices"]),
            }
            for entry in bucket.values()
        ],
        key=lambda x: (-x["count_respondents"], x["name"].casefold()),
    )


def run_extract(base_dir: Path) -> dict[str, Any]:
    """Lees alle gesprek-.md's uit, strip PII en bereken aggregaties + delta."""
    scan = run_scan(base_dir)
    records: list[dict[str, Any]] = []
    parse_errors: list[dict[str, str]] = []
    pii_scrub_warnings: list[dict[str, Any]] = []

    subdirs = sorted(
        (p for p in base_dir.iterdir() if p.is_dir()),
        key=lambda p: _natural_sort_key(p.name),
    )

    for folder in subdirs:
        md_files = sorted(
            (p for p in folder.iterdir() if p.is_file() and p.suffix.lower() == ".md"),
            key=lambda p: _natural_sort_key(p.name),
        )
        if not md_files:
            continue

        folder_rid, folder_full_name = _parse_folder_identity(folder.name)
        combined_hasher = hashlib.sha256()

        fm_merged: dict[str, Any] = {}
        all_context: list[str] = []
        all_inzichten: list[str] = []
        all_sections: list[dict[str, Any]] = []
        all_software: list[str] = []
        datums: list[str] = []
        vervolgcontact_ok: bool | None = None
        interviewer_name: str | None = None

        try:
            for md_file in md_files:
                raw_text = md_file.read_text(encoding="utf-8")
                combined_hasher.update(raw_text.encode("utf-8"))
                fm, body = parse_frontmatter(raw_text)
                parsed_body = _parse_transcript_body(body)

                for k, v in fm.items():
                    if v is not None and k not in fm_merged:
                        fm_merged[k] = v
                if fm.get("interviewer"):
                    interviewer_name = str(fm["interviewer"]).strip()
                if isinstance(fm.get("vervolgcontact_ok"), bool):
                    vervolgcontact_ok = fm["vervolgcontact_ok"]
                if fm.get("datum_gesprek"):
                    datums.append(str(fm["datum_gesprek"]).strip())

                raw_sw = fm.get("vermelde_software") or fm.get("software") or []
                if isinstance(raw_sw, str):
                    raw_sw = [raw_sw]
                for item in raw_sw:
                    cleaned_sw = _clean_optional_field(item)
                    if cleaned_sw and cleaned_sw.casefold() not in {
                        s.casefold() for s in all_software
                    }:
                        all_software.append(cleaned_sw)

                all_context.extend(parsed_body["context_punten"])
                all_inzichten.extend(parsed_body["belangrijkste_inzichten"])
                all_sections.extend(parsed_body["transcriptie_secties"])
        except Exception as exc:
            parse_errors.append(
                {"key": _make_stable_key(folder.name, folder_rid), "error": str(exc)}
            )
            continue

        fm_rid = fm_merged.get("respondent_id")
        respondent_id: int | None = (
            int(fm_rid)
            if isinstance(fm_rid, int)
            else (
                int(fm_rid)
                if isinstance(fm_rid, str) and fm_rid.strip().isdigit()
                else folder_rid
            )
        )
        full_name = str(fm_merged.get("respondent_naam") or folder_full_name).strip()
        voornaam = (
            str(fm_merged.get("voornaam")).strip()
            if fm_merged.get("voornaam")
            else (full_name.split()[0] if full_name else "Onbekend")
        )
        voornaam = voornaam.split()[0] if voornaam else "Onbekend"

        praktijk = _clean_optional_field(fm_merged.get("praktijk"))
        praktijk_norm = (
            re.sub(r"\s+", " ", praktijk).casefold() if praktijk is not None else None
        )
        rol = _clean_optional_field(fm_merged.get("rol"))

        key = _make_stable_key(folder.name, respondent_id)
        label = _build_label(respondent_id, voornaam, praktijk, rol)
        content_hash = combined_hasher.hexdigest()[:12]

        resp_warnings: set[str] = set()

        def _scrub(txt: str) -> str:
            c, w = scrub_pii(txt, full_name, interviewer_name)
            resp_warnings.update(w)
            return c

        # Filter context-lijnen die expliciet interviewer/respondent/bronaudio met volledige naam noemen
        clean_context: list[str] = []
        for item in all_context:
            low = item.casefold()
            if any(
                low.startswith(prefix)
                for prefix in ("**respondent:**", "**interviewer:**", "**bronaudio:**")
            ):
                continue
            clean_context.append(_scrub(item))

        clean_inzichten = [_scrub(item) for item in all_inzichten]
        clean_sections: list[dict[str, Any]] = []
        respondent_turns_count = 0
        for sec in all_sections:
            clean_turns = []
            for turn in sec["beurten"]:
                sp = _normalize_speaker(
                    turn["spreker"], full_name, voornaam, interviewer_name
                )
                if sp != "Interviewer":
                    respondent_turns_count += 1
                clean_turns.append(
                    {
                        "spreker": sp,
                        "tekst": _scrub(turn["tekst"]),
                    }
                )
            clean_sections.append(
                {
                    "onderwerp": _scrub(sec["onderwerp"]),
                    "beurten": clean_turns,
                }
            )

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
                "multi_praktijk": bool(praktijk and "/" in praktijk),
                "rol": rol,
                "datum_gesprek": datums[-1] if datums else None,
                "vermelde_software": all_software,
                "vervolgcontact_ok": vervolgcontact_ok,
                "transcript_file_count": len(md_files),
                "content_hash": content_hash,
                "context_punten": clean_context,
                "belangrijkste_inzichten": clean_inzichten,
                "transcriptie_secties": clean_sections,
                "aantal_onderwerpen": len(clean_sections),
                "aantal_respondent_beurten": respondent_turns_count,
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

    total_resp = len(records)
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

    rol_counts = _aggregate_attribute(
        records, lambda r: [r["rol"]] if r["rol"] else [], total_resp
    )
    software_counts = _aggregate_attribute(
        records, lambda r: r["vermelde_software"], total_resp
    )

    prev_meta = _read_previous_meta(base_dir)
    prev_keys = set(prev_meta.get("respondents", []))
    prev_hashes = prev_meta.get("content_hashes", {})
    all_keys = [r["respondent_key"] for r in records]
    current_hashes = {r["respondent_key"]: r["content_hash"] for r in records}

    new_keys = [k for k in all_keys if k not in prev_keys]
    updated_keys = [
        k
        for k in all_keys
        if k in prev_keys and prev_hashes.get(k) != current_hashes.get(k)
    ]

    return {
        "meta": {
            "total_respondents": total_resp,
            "total_transcript_files": sum(r["transcript_file_count"] for r in records),
            "unique_practices_known": unique_practices_known,
            "unknown_practice_respondents": unknown_practice_respondents,
            "multi_respondent_practices": multi_respondent_practices,
            "multi_practice_respondents": [
                r["label"] for r in records if r["multi_praktijk"]
            ],
            "vervolgcontact_ok_count": sum(
                1 for r in records if r["vervolgcontact_ok"] is True
            ),
            "is_initial": len(prev_keys) == 0,
            "all_keys": all_keys,
            "content_hashes": current_hashes,
            "new_respondent_keys": new_keys,
            "updated_respondent_keys": updated_keys,
            "audio_only_folders_count": len(scan["audio_only_folders"]),
            "audio_only_folders": [f["folder"] for f in scan["audio_only_folders"]],
            "loose_files_in_root": scan["loose_files_in_root"],
            "pii_scrub_warnings": pii_scrub_warnings,
            "parse_errors": parse_errors,
        },
        "rol_counts": rol_counts,
        "software_counts": software_counts,
        "respondents": records,
    }


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    if hasattr(sys.stderr, "reconfigure"):
        sys.stderr.reconfigure(encoding="utf-8")

    parser = argparse.ArgumentParser(
        description="Scan en extraheer gesprekstranscripties binnen Antwoorden Gesprekken."
    )
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument(
        "--scan",
        action="store_true",
        help="Scan submappen op .md-transcripties en audio zonder transcriptie.",
    )
    mode.add_argument(
        "--extract",
        action="store_true",
        help="Lees alle gesprek-.md's uit, strip PII en exporteer geaggregeerde JSON.",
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
