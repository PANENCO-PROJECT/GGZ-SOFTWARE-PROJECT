---
name: ms-forms-synthese
description: >-
  Verwerkt de MS Forms Excel-export (.xlsx) in `2. M2 (tussenstappen)/Antwoorden MS Forms`,
  splitst nieuwe respondenten op naar `R#<id> - <Voornaam Naam>.md` in map 1 (opvolging) of
  map 2 (enkel formulier) en maakt of herberekent volledig het feitelijke synthesebestand
  `Synthese Antwoorden MS Forms.md`. Gebruik deze skill wanneer de gebruiker een bijgewerkte
  MS Forms Excel-export heeft geplaatst of vraagt om de MS Forms-synthese te maken of bij te werken.
---

# MS Forms Synthese (Projectvak HIRB — KU Leuven × Panenco)

Deze workflow-skill verwerkt de officiële Microsoft Forms Excel-export (`.xlsx`) uit `2. M2 (tussenstappen)/Antwoorden MS Forms/`, splitst nieuwe respondenten op naar individuele Markdown-bestanden per map, en levert een volledig herberekende, gewogen feitelijke synthese op in `Synthese Antwoorden MS Forms.md` als basis voor latere PRD's.

## Strikte scope- en privacyregels
1. **Enige toegestane datamap:** `2. M2 (tussenstappen)/Antwoorden MS Forms/` (en haar twee submappen `1. Mee verder werken (opvolging)` en `2. Enkel formulier (geen opvolging)`), met **exact één `.xlsx`-export** in de hoofdmap als bron. Lees of wijzig **nooit** bestanden buiten deze map voor de synthese.
2. **Alleen MS Forms-antwoorden:** verwerk géén informatie uit opvolgingsmails, telefoongesprekken, notities of leadlijsten.
3. **Privacyscheiding (GDPR):**
   - De **individuele respondent-`.md`-bestanden** (`R#<id> - <Voornaam Naam>.md` in Map 1 en Map 2) bevatten de volledige MS Forms-velden (incl. naam, e-mailadres en telefoonnummer) als 1-op-1 vervanging van de oude PDF-exports, voor directe opvolging.
   - In **`Synthese Antwoorden MS Forms.md`** en bij alle citaten geldt strikt beperkte traceerbaarheid: gebruik uitsluitend het formaat `R#<id> (<Voornaam> — <Praktijk>, <Rol>)`. Vermeld **nooit** e-mailadressen, telefoonnummers of achternamen in `Synthese Antwoorden MS Forms.md`.
4. **Compacter feitelijk rapport:** houd het bij delen 1–4 + bijlage V4 uit het sjabloon; voeg géén speculatieve PRD-aanbevelingen of opvolgvragen toe.

## Hulpmiddelen in deze skill
- **Deterministisch Excel- & Markdown-script (pure Python stdlib):** [scripts/parse_and_sort_forms.py](./scripts/parse_and_sort_forms.py)
- **Vast synthese-sjabloon:** [references/synthese-template.md](./references/synthese-template.md)

---

## Stappenplan

### 1. Nieuwe antwoorden uit de Excel-bron opsplitsen en sorteren naar `.md`
Zorg dat er **exact één `.xlsx`-bestand** in `2. M2 (tussenstappen)/Antwoorden MS Forms/` staat (tijdelijke `~$`-lockbestanden worden automatisch genegeerd; bij `0` of `>1` `.xlsx`-bestanden stopt het script met een foutmelding).

Voer het sorteerscript uit op de hoofdmap:
```bash
python "${CLAUDE_SKILL_DIR}/scripts/parse_and_sort_forms.py" --sort
```
- Elke nieuwe respondent uit de Excel wordt automatisch uitgeschreven als `R#<id> - <Voornaam Naam>.md` in:
  - `1. Mee verder werken (opvolging)/` als minstens één opvolgingsoptie in V5 is aangevinkt;
  - `2. Enkel formulier (geen opvolging)/` als uitsluitend *"Enkel mijn antwoorden hierboven (geen verdere opvolging nodig)"* is aangevinkt.
- Bestaande `.md`-bestanden (herkend via `respondent_id` in de YAML-frontmatter of bestandsnaam) worden **ongemoeid gelaten** zodat eigen notities of handmatige mapverplaatsingen behouden blijven. Gebruik optioneel `--overwrite` enkel als alle `.md`-bestanden bewust opnieuw uit Excel gegenereerd moeten worden.
- Controleer de JSON-output en meld expliciet aan de gebruiker als een van deze lijsten niet leeg is: `errors`, `folder_mismatches`, `orphan_md_files` of `legacy_pdfs_present`.

### 2. Alle antwoorden deterministisch uit de Excel-bron uitlezen en voorberekenen
Voer het extractiescript uit:
```bash
python "${CLAUDE_SKILL_DIR}/scripts/parse_and_sort_forms.py" --extract
```
- Dit script leest alle antwoorden rechtstreeks en volledig (zonder afgekapt `"Andere"`-veld) uit het enige `.xlsx`-bestand, stript alle PII (achternamen, e-mailadressen en telefoonnummers), berekent aantallen/percentages per respondent én per unieke praktijk, stelt de kruistabellen op (`V3 × Rol`, `V3 × Software`, `Map 1 vs. Map 2`) en bepaalt via de metadata-comment in een eventuele eerdere synthese welke respondenten nieuw zijn (`new_respondent_ids`).
- Als `meta.missing_md_files`, `meta.folder_mismatches`, `meta.orphan_md_files` of `meta.parse_errors` niet leeg is, meld dit duidelijk in je eindantwoord (en draai bij `missing_md_files` eerst stap 1).

### 3. `Synthese Antwoorden MS Forms.md` volledig opnieuw opbouwen
1. Lees [references/synthese-template.md](./references/synthese-template.md).
2. Neem alle cijfers, labels, unieke praktijken en kruistabellen **exact** over uit de JSON-output van `--extract` (niet zelf herrekenen).
3. Cluster alle signalen uit V3 en V4 in gewogen thema's (gerangschikt van hoog naar laag gewicht), met voor elk thema:
   - het exacte gewicht in respondenten én unieke praktijken (plus onderscheid V3-vinkje vs. V4-uitwerking);
   - een feitelijke samenvatting zonder interpretatie;
   - letterlijke citaten in het formaat `R#<id> (<Voornaam> — <Praktijk>, <Rol>)`.
4. Neem signalen die maar 1× genoemd zijn op in `### Overige / individuele signalen (1× genoemd)` zodat geen enkele stem verloren gaat.
5. Werk bovenaan het blok **`## Laatste update`** bij (alle nieuw toegevoegde `R#`-labels + of rangordes of thema's verschoven zijn).
6. Schrijf het resultaat naar `2. M2 (tussenstappen)/Antwoorden MS Forms/Synthese Antwoorden MS Forms.md` en plaats onderaan de exacte metadata-footer:
   `<!-- ms-forms-meta: {"respondent_ids": [...], "updated": "YYYY-MM-DD", "total_respondents": N} -->`.

### 4. Verplichte kwaliteitscheck vóór oplevering
Controleer na het schrijven van `Synthese Antwoorden MS Forms.md`:
- [ ] Exact één `.xlsx`-bronbestand in de hoofdmap (en meld eventuele resterende `legacy_pdfs_present`).
- [ ] `meta.missing_md_files` is leeg (elke respondent uit de Excel heeft een `R#<id> - <Voornaam Naam>.md`-bestand in Map 1 of Map 2).
- [ ] `total_respondents` = aantal in Map 1 + aantal in Map 2.
- [ ] Alle ingevulde open antwoorden uit `open_answers` staan volledig in Bijlage 4 én zijn verwerkt in de thema's of `1× genoemd`.
- [ ] Geen enkel e-mailadres (`@`), telefoonnummer of achternaam in `Synthese Antwoorden MS Forms.md`.
- [ ] Alleen het gevraagde feitelijke rapport (geen PRD-aanbevelingen of opvolgvragen toegevoegd).
- [ ] Verborgen `ms-forms-meta`-footer aanwezig en kloppend met `all_respondent_ids`.
