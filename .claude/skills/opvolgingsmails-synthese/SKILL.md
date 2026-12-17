---
name: opvolgingsmails-synthese
description: >-
  Scant respondent-submappen in `2. M2 (tussenstappen)/Antwoorden Opvolgingsmails` op
  onverwerkte of nieuw toegevoegde screenshots van opvolgingsmails, zet die visueel om naar
  `<Naam Respondent>.md` per submap en maakt of herberekent volledig het feitelijke
  synthesebestand `Synthese Antwoorden Opvolgingsmails.md`. Gebruik deze skill wanneer de
  gebruiker nieuwe opvolgingsmail-screenshots heeft geplaatst of vraagt om de synthese van
  opvolgingsmails te maken of bij te werken.
---

# Opvolgingsmails Synthese (Projectvak HIRB — KU Leuven × Panenco)

Deze workflow-skill verwerkt screenshots van verstuurde opvolgvragen en antwoorden uit `2. M2 (tussenstappen)/Antwoorden Opvolgingsmails/<Naam Respondent>/`, zet onverwerkte of nieuw toegevoegde screenshots om naar een geordend `.md`-bestand per respondent, en levert een volledig herberekende, gewogen feitelijke synthese op in `Synthese Antwoorden Opvolgingsmails.md`.

## Strikte scope- en privacyregels
1. **Enige toegestane datamap:** `2. M2 (tussenstappen)/Antwoorden Opvolgingsmails/` en haar respondent-submappen. Lees of wijzig **nooit** bestanden buiten deze map voor de synthese.
2. **Alleen antwoorden op opvolgingsmails:** verwerk géén informatie uit MS Forms, telefoongesprekken, `Opvolgmails_Respondenten_M2.md` of leadlijsten.
3. **Tweelagige privacyscheiding (GDPR):**
   - De **individuele respondent-`.md`** (`<Naam Respondent>/<Naam Respondent>.md`) bevat de volledige uitgeschreven Q&A en context uit de screenshots voor intern gebruik. Originele screenshots blijven ongemoeid als archief staan.
   - In **`Synthese Antwoorden Opvolgingsmails.md`** geldt strikt beperkte traceerbaarheid: gebruik uitsluitend het `label` uit `--extract` (`<Voornaam> — <Praktijk>, <Rol>` voor zover zichtbaar in de mail; met optionele `R#<id>` als die in de submapnaam stond). Vermeld **nooit** achternamen, e-mailadressen of telefoonnummers in `Synthese Antwoorden Opvolgingsmails.md`.
4. **Compacter feitelijk rapport:** houd het bij delen 1–3 + *Laatste update* uit het sjabloon; voeg géén speculatieve PRD-aanbevelingen of opvolgvragen toe.

## Hulpmiddelen in deze skill
- **Deterministische scanner, PII-filter & aggregator (pure Python stdlib):** [scripts/scan_followups.py](./scripts/scan_followups.py)
- **Sjabloon individueel respondentbestand:** [references/respondent-fiche-template.md](./references/respondent-fiche-template.md)
- **Sjabloon centrale synthese:** [references/synthese-template.md](./references/synthese-template.md)

---

## Stappenplan

### 1. Submappen scannen op onverwerkte of nieuwe screenshots
Voer het scanscript uit:
```bash
python "${CLAUDE_SKILL_DIR}/scripts/scan_followups.py" --scan
```
- Controleer de JSON-output:
  - `unprocessed_folders`: submappen met screenshots waar nog geen `<Naam Respondent>.md` bestaat.
  - `updated_folders`: submappen waar al een `.md` staat, maar één of meer nieuwe screenshots nog niet in `processed_screenshots` voorkomen.
  - Meld eventuele `loose_files_in_root`, `empty_folders` of `warnings` expliciet in je eindantwoord.

### 2. Nieuwe screenshots visueel uitlezen en omzetten naar `<Naam Respondent>.md`
Lees [references/respondent-fiche-template.md](./references/respondent-fiche-template.md) voordat je `.md`-bestanden aanmaakt of bijwerkt.
- Voor elke map in `unprocessed_folders`:
  1. Open alle afbeeldingen onder `screenshots` in volgorde met `Read`.
  2. Schrijf `<Naam Respondent>/<Naam Respondent>.md` met volledige YAML-frontmatter (inclusief exacte bestandsnamen in `processed_screenshots`) en getrouw overgenomen vragen en antwoorden.
- Voor elke map in `updated_folders`:
  1. Lees de bestaande `<Naam Respondent>.md` en open alle afbeeldingen onder `new_screenshots` met `Read`.
  2. Vul de bestaande `.md` aan met een nieuwe sectie `## Vervolgreactie (YYYY-MM-DD)` (behoud eerdere rondes volledig), werk `bijgewerkt_op` bij en voeg de nieuwe bestandsnamen toe aan `processed_screenshots`.
- Verwijder of hernoem originele screenshots **nooit**.

### 3. Alle respondent-`.md`'s extraheren en `Synthese Antwoorden Opvolgingsmails.md` volledig opnieuw opbouwen
Voer het extractiescript uit:
```bash
python "${CLAUDE_SKILL_DIR}/scripts/scan_followups.py" --extract
```
1. Controleer dat `meta.pending_folders_count == 0` en `meta.parse_errors == []`. (Als `meta.total_respondents == 0`, maak dan géén lege synthese aan maar meld dat er nog geen verwerkbare opvolgingsmails in de map staan.)
2. Lees [references/synthese-template.md](./references/synthese-template.md).
3. Neem alle tellingen, unieke praktijken, software-overzichten en `label`-waarden **exact** over uit de `--extract`-JSON.
4. Cluster alle inhoudelijke signalen (knelpunten, wensen, concrete tijdsbesteding/cijfers, workarounds, aankoop-/adoptiepatronen, AI-randvoorwaarden/"no-go's") in gewogen thema's van hoog naar laag gewicht, met per thema:
   - exact gewicht in aantal/% respondenten én unieke bekende praktijken;
   - kernbevindingen, concrete cijfers/workarounds en expliciete **consensus vs. nuancering/tegenspraak**;
   - letterlijke korte citaten gelabeld met `<label>`.
5. Neem signalen die maar 1× genoemd zijn op in `### Overige / individuele signalen (1× genoemd)`.
6. Werk bovenaan **`## Laatste update`** bij op basis van `new_respondent_keys` en `updated_respondent_keys`.
7. Schrijf het resultaat naar `2. M2 (tussenstappen)/Antwoorden Opvolgingsmails/Synthese Antwoorden Opvolgingsmails.md` met onderaan de exacte verborgen metadata-footer (met uitsluitend de PII-vrije `all_keys` en `screenshot_counts` uit `--extract`):
   `<!-- opvolgingsmails-meta: {"respondents": [...], "screenshot_counts": {...}, "updated": "YYYY-MM-DD", "total_respondents": N} -->`.

### 4. Verplichte kwaliteitscheck vóór oplevering
Controleer vóór je afsluit:
- [ ] `scan_followups.py --scan` toont `0` onverwerkte en `0` bij te werken submappen.
- [ ] Originele screenshots in alle submappen zijn ongewijzigd bewaard.
- [ ] Elke verwerkte respondent komt voor in sectie 1, sectie 2 (thema's en/of `1× genoemd`) en sectie 3 (Q&A-bijlage).
- [ ] Geen enkel e-mailadres (`@`), telefoonnummer of achternaam in `Synthese Antwoorden Opvolgingsmails.md` (ook niet in de verborgen `opvolgingsmails-meta`-footer).
- [ ] Alleen het gevraagde feitelijke rapport (geen PRD-aanbevelingen of opvolgvragen toegevoegd).
- [ ] Verborgen `opvolgingsmails-meta`-footer aanwezig en exact gelijk aan `all_keys` en `screenshot_counts` uit `--extract`.
