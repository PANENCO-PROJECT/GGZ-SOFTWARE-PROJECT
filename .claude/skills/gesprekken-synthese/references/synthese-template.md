# Sjabloon: `Synthese Antwoorden Gesprekken.md`

Gebruik onderstaande structuur exact bij het aanmaken of volledig herberekenen van `2. M2 (tussenstappen)/Antwoorden Gesprekken/Synthese Antwoorden Gesprekken.md`.

## Vaste regels bij het invullen
- **Alleen gesprekstranscripties:** gebruik uitsluitend de JSON-output van `scan_interviews.py --extract`. Voeg géén data toe uit MS Forms, opvolgingsmails of externe bestanden.
- **Geen speculatieve secties:** voeg géén PRD-aanbevelingen, feature-roadmaps of opvolgvragen toe (dit document is een compact feitelijk onderzoeksrapport).
- **Beperkte traceerbaarheid (GDPR):** gebruik bij alle vermeldingen, citaten en in de bijlage uitsluitend het `label` uit `--extract` (bv. `R#7 (Ellen — Kinderpraktijk Camino / ..., Klinisch orthopedagoog)`). Vermeld **nooit** achternamen (ook niet van de interviewer), e-mailadressen of telefoonnummers.
- **Citaten rechtstreeks uit de transcriptie:** haal alle letterlijke citaten uit de sprekersbeurten van de respondent in `transcriptie_secties` (nooit uit interviewer-vragen en niet parafraseren binnen aanhalingstekens).
- **Exacte cijfers:** neem alle aantallen, percentages, rollen, unieke praktijken en software-tellingen letterlijk over uit `--extract`.

---

## Markdown-sjabloon

```markdown
# Synthese Antwoorden Gesprekken

- **Laatst bijgewerkt:** YYYY-MM-DD
- **Totaal respondenten ($n$):** <total_respondents> (<total_transcript_files> verwerkte transcripties)
- **Unieke praktijken ($m$):** <unique_practices_known> *(indien unknown_practice_respondents > 0: + <unknown_practice_respondents> zonder vermelde praktijknaam)*
- **Bereid tot vervolgcontact / prototype-feedback:** <vervolgcontact_ok_count>/<total_respondents>

## Laatste update

<!-- Bij is_initial = true: -->
Initiële synthese op basis van alle <total_respondents> huidige gesprekstranscripties.

<!-- Bij is_initial = false: -->
- **Nieuwe gesprekken sinds vorige synthese:** <aantal nieuwe> (<labels van new_respondent_keys, of "Geen">)
- **Bijgewerkte transcripties:** <aantal bijgewerkte> (<labels van updated_respondent_keys, of "Geen">)
- **Verschuivingen in rangorde of thema's:** <korte, puur feitelijke notitie>

---

## 1. Overzicht respondenten, rollen & vermelde software

> **Toelichting weging:** Elke geïnterviewde telt gelijk ($n = <total\_respondents>$). Waar praktijkinfo bekend is, toont elk thema ook het aantal unieke praktijken ($m = <unique\_practices\_known>$).
> *(Voeg indien van toepassing toe: Praktijken met meerdere respondenten: `<praktijk>` (`<count>`×); respondenten actief over meerdere praktijken: `<label>`.)*

| Respondent (beperkt traceerbaar) | Datum | Vermelde software/tools | Vervolgcontact / prototype-feedback | Besproken hoofdonderwerpen |
| :--- | :---: | :--- | :---: | :--- |
| `<label>` | `YYYY-MM-DD` | `<vermelde_software>` | Ja / Nee / Onbekend | `<3–5 kernwoorden>` |

**Overzicht rollen:**
- **<rol>:** X/<total_respondents> respondenten (Y%) | Z/<unique_practices_known> unieke praktijken

**Overzicht vermelde software/tools (op basis van gesprekken):**
- **<tool>:** X/<total_respondents> respondenten (Y%) | Z/<unique_practices_known> unieke praktijken

---

## 2. Gewogen thematische synthese

> Groepeer alle inhoudelijke signalen uit de gesprekken (knelpunten, wensen, concrete tijdsbestedingen/cijfers, prijs-/koopbereidheid, workarounds, GDPR-/inzagerecht-frictie en AI-houding/grenzen) in duidelijke thema's, gerangschikt van hoog naar laag gewicht. Onderbouw elk thema met korte, letterlijke citaten uit de uitspraken van de respondent in de volledige transcriptie.

### Thema 1: <Naam thema>
- **Gewicht:** X/<total_respondents> respondenten (Y%) | Z/<unique_practices_known> unieke bekende praktijken
- **Kernbevindingen, cijfers, prijs/koopbereidheid & workarounds:** <feitelijke samenvatting zonder eigen speculatie>
- **Consensus vs. nuancering/tegenspraak:** <benoem expliciet waar geïnterviewden hetzelfde ervaren en waar ervaringen of voorkeuren uiteenlopen>
- **Representatieve citaten (uit transcriptie):**
  - `<label>`: `"<letterlijk citaat van de respondent zonder PII>"`

*(Herhaal voor Thema 2, 3, ...)*

### Overige / individuele signalen (1× genoemd)
- **<Kort label signaal>** — `<label>`: `"<letterlijk citaat uit transcriptie of beknopte feitelijke weergave>"`

---

## 3. Bijlage: Compact overzicht kerninzichten per gesprek

> Beknopte weergave per gesprek op basis van de transcriptie en kernpunten (zonder de volledige transcripties te herhalen en zonder PII).

### `<label>`
- **Datum gesprek:** `YYYY-MM-DD` | **Vervolgcontact:** Ja / Nee / Onbekend
- **Vermelde software/tools:** `<vermelde_software>`
- **Context:** <korte context zonder PII>
- **Kerninzichten & concrete cijfers:**
  - <punt 1>
  - <punt 2>

<!-- gesprekken-meta: {"respondents": ["..."], "content_hashes": {"...": "..."}, "updated": "YYYY-MM-DD", "total_respondents": 2} -->
```
