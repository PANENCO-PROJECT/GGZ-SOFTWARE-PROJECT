---
name: gesprekken-synthese
description: >-
  Scant respondent-submappen in `2. M2 (tussenstappen)/Antwoorden Gesprekken` op
  gesprekstranscripties (`.md`), negeert audiobronbestanden (met waarschuwing bij audio
  zonder transcriptie) en maakt of herberekent volledig het feitelijke synthesebestand
  `Synthese Antwoorden Gesprekken.md`. Gebruik deze skill wanneer de gebruiker nieuwe of
  bijgewerkte gesprekstranscripties heeft geplaatst of vraagt om de synthese van de
  gesprekken te maken of bij te werken.
---

# Gesprekken Synthese (Projectvak HIRB — KU Leuven × Panenco)

Deze workflow-skill verwerkt gesprekstranscripties (`.md`) uit `2. M2 (tussenstappen)/Antwoorden Gesprekken/<Naam Respondent>/` en levert een volledig herberekende, gewogen feitelijke synthese op in `Synthese Antwoorden Gesprekken.md` als derde pijler naast de MS Forms- en opvolgingsmails-synthese.

## Strikte scope- en privacyregels
1. **Enige toegestane datamap:** `2. M2 (tussenstappen)/Antwoorden Gesprekken/` en haar respondent-submappen. Lees of wijzig **nooit** bestanden buiten deze map voor de synthese.
2. **Alleen gesprekstranscripties (`.md`), geen audio:** verwerk géén informatie uit MS Forms, opvolgingsmails of externe documenten. Audiobronbestanden (`.mp3`, `.m4a`, `.wav`, enz.) worden genegeerd en blijven ongemoeid; meld enkel een waarschuwing als een submap wel audio maar nog geen `.md`-transcriptie bevat.
3. **Beperkte traceerbaarheid (GDPR):** gebruik in `Synthese Antwoorden Gesprekken.md` uitsluitend het `label` uit `--extract` (bv. `R#7 (Ellen — ..., Klinisch orthopedagoog)`). Vermeld **nooit** achternamen (ook niet van de interviewer), e-mailadressen of telefoonnummers — en zet nooit achternamen in de verborgen metadata-footer.
4. **Compacter feitelijk rapport:** houd het bij delen 1–3 + *Laatste update* uit het sjabloon (met compacte kerninzichten-bijlage, zonder volledige transcripties te kopiëren en zonder speculatieve PRD-aanbevelingen of opvolgvragen).

## Hulpmiddelen in deze skill
- **Deterministische scanner, PII-filter & aggregator (pure Python stdlib):** [scripts/scan_interviews.py](./scripts/scan_interviews.py)
- **Vast synthese-sjabloon:** [references/synthese-template.md](./references/synthese-template.md)

---

## Stappenplan

### 1. Submappen scannen op transcripties en ontbrekende bestanden
Voer het scanscript uit:
```bash
python "${CLAUDE_SKILL_DIR}/scripts/scan_interviews.py" --scan
```
- Controleer de JSON-output:
  - `ready_folders`: submappen met één of meer `.md`-transcripties.
  - `audio_only_folders`: submappen die wel audio bevatten maar nog geen `.md`-transcriptie — meld deze expliciet als waarschuwing aan de gebruiker (de skill transcribeert zelf geen audio).
  - Meld ook eventuele `empty_folders`, `loose_files_in_root` of `warnings`.

### 2. Alle gesprekstranscripties deterministisch uitlezen en PII strippen
Voer het extractiescript uit:
```bash
python "${CLAUDE_SKILL_DIR}/scripts/scan_interviews.py" --extract
```
- Dit script leest alle `.md`-transcripties uit, stript e-mailadressen, telefoonnummers en achternamen (zowel van respondent als interviewer), normaliseert sprekerslabels, berekent exacte tellingen voor rollen, unieke praktijken, vermelde software en vervolgcontact-bereidheid, en bepaalt via content-hashes welke gesprekken nieuw (`new_respondent_keys`) of bijgewerkt (`updated_respondent_keys`) zijn sinds de vorige synthese.
- Controleer dat `meta.parse_errors == []`. Als `meta.total_respondents == 0`, maak dan géén lege synthese aan maar meld dat er nog geen verwerkbare `.md`-transcripties staan.

### 3. `Synthese Antwoorden Gesprekken.md` volledig opnieuw opbouwen
1. Lees [references/synthese-template.md](./references/synthese-template.md).
2. Neem alle tellingen, unieke praktijken, rollen, software-overzichten en `label`-waarden **exact** over uit de `--extract`-JSON.
3. Lees naast `belangrijkste_inzichten` ook de volledige `transcriptie_secties` uit de JSON zodat nuances, concrete tijds-/kostencijfers, prijsgrenzen en **letterlijke citaten** altijd rechtstreeks uit de uitspraken van de respondent komen (citeer nooit interviewer-vragen).
4. Cluster alle signalen in gewogen thema's (van hoog naar laag gewicht), met per thema:
   - exact gewicht in aantal/% respondenten én unieke bekende praktijken;
   - feitelijke kernbevindingen, concrete cijfers, prijs-/koopbereidheid en workarounds;
   - expliciete **consensus vs. nuancering/tegenspraak**;
   - korte letterlijke citaten uit de transcriptie met `<label>`.
5. Neem signalen die maar 1× genoemd zijn op in `### Overige / individuele signalen (1× genoemd)`.
6. Vul `## 3. Bijlage: Compact overzicht kerninzichten per gesprek` in zonder de volledige transcripties te herhalen.
7. Werk bovenaan **`## Laatste update`** bij op basis van `new_respondent_keys` en `updated_respondent_keys`.
8. Schrijf het resultaat naar `2. M2 (tussenstappen)/Antwoorden Gesprekken/Synthese Antwoorden Gesprekken.md` met onderaan de exacte verborgen metadata-footer:
   `<!-- gesprekken-meta: {"respondents": [...], "content_hashes": {...}, "updated": "YYYY-MM-DD", "total_respondents": N} -->`.

### 4. Verplichte kwaliteitscheck vóór oplevering
Controleer na het schrijven van `Synthese Antwoorden Gesprekken.md`:
- [ ] Elke submap uit `ready_folders` is verwerkt en eventuele `audio_only_folders` zijn gemeld.
- [ ] Elke geïnterviewde komt voor in sectie 1, sectie 2 (thema's en/of `1× genoemd`) en sectie 3 (kerninzichten-bijlage).
- [ ] Alle citaten in sectie 2 zijn letterlijke uitspraken van de respondent uit de transcriptie.
- [ ] Geen enkel e-mailadres (`@`), telefoonnummer of achternaam (respondent of interviewer) in `Synthese Antwoorden Gesprekken.md` (ook niet in de verborgen `gesprekken-meta`-footer).
- [ ] Alleen het gevraagde feitelijke rapport (geen PRD-aanbevelingen of opvolgvragen toegevoegd).
- [ ] Verborgen `gesprekken-meta`-footer aanwezig en exact gelijk aan `all_keys` en `content_hashes` uit `--extract`.
