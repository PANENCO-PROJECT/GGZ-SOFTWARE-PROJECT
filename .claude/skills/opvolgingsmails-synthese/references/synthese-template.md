# Sjabloon: `Synthese Antwoorden Opvolgingsmails.md`

Gebruik onderstaande structuur exact bij het aanmaken of volledig herberekenen van `2. M2 (tussenstappen)/Antwoorden Opvolgingsmails/Synthese Antwoorden Opvolgingsmails.md`.

## Vaste regels bij het invullen
- **Alleen opvolgingsmails:** gebruik uitsluitend de JSON-output van `scan_followups.py --extract`. Voeg géén data toe uit MS Forms, telefoongesprekken of externe bestanden.
- **Geen speculatieve secties:** voeg géén PRD-aanbevelingen, feature-roadmaps of opvolgvragen toe (dit document is een compact feitelijk onderzoeksrapport).
- **Beperkte traceerbaarheid (GDPR):** gebruik bij alle vermeldingen, citaten en in de bijlage uitsluitend het `label` uit `--extract` (bv. `Vincent — Groepspraktijk Blink, Klinisch psycholoog` of `R#11 (Vincent — Groepspraktijk Blink, Klinisch psycholoog)`). Vermeld **nooit** achternamen, e-mailadressen of telefoonnummers.
- **Exacte cijfers:** neem alle aantallen, percentages, unieke praktijken en software-tellingen letterlijk over uit `--extract`.

---

## Markdown-sjabloon

```markdown
# Synthese Antwoorden Opvolgingsmails

- **Laatst bijgewerkt:** YYYY-MM-DD
- **Totaal respondenten ($n$):** <total_respondents>
- **Unieke praktijken ($m$):** <unique_practices_known> *(indien unknown_practice_respondents > 0: + <unknown_practice_respondents> respondent(en) zonder vermelde praktijknaam in de mail)*
- **Totaal verwerkte Q&A-paren / screenshots:** <total_qa_pairs> Q&A's (<total_screenshots_processed> screenshots)

## Laatste update

<!-- Bij is_initial = true: -->
Initiële synthese op basis van alle <total_respondents> huidige opvolgingsmails.

<!-- Bij is_initial = false: -->
- **Nieuwe antwoorden sinds vorige synthese:** <aantal nieuwe> (<labels van new_respondent_keys, of "Geen">)
- **Bijgewerkte antwoorden (extra screenshots):** <aantal bijgewerkte> (<labels van updated_respondent_keys, of "Geen">)
- **Verschuivingen in rangorde of thema's:** <korte, puur feitelijke notitie>

---

## 1. Overzicht respondenten & onderwerpdekking

> **Toelichting weging:** Elke respondent telt gelijk ($n = <total\_respondents>$). Waar praktijkinfo bekend is uit de mail, toont elk thema ook het aantal unieke praktijken ($m = <unique\_practices\_known>$).
> *(Voeg indien van toepassing toe: Praktijken met meerdere respondenten: `<praktijk>` (`<count>`×).)*

| Respondent (beperkt traceerbaar) | Vermelde software/tools | Vragen beantwoord | Besproken hoofdonderwerpen |
| :--- | :--- | :---: | :--- |
| `<label>` | `<software of "Niet vermeld">` | `<qa_count>` | `<2–4 kernwoorden>` |

*(Optioneel als ≥2 respondenten software noemden: compacte opsomming van genoemde software/tools met aantallen uit `software_counts`.)*

---

## 2. Gewogen thematische synthese

> Groepeer alle inhoudelijke signalen uit de opvolgingsmails (knelpunten, wensen, tijdsbestedingen/cijfers, workarounds, aankoop-/adoptiepatronen en AI-randvoorwaarden/"no-go's") in heldere thema's, gerangschikt van hoog naar laag gewicht. Omdat de vragen per respondent gepersonaliseerd zijn, vermeld waar relevant ook expliciet **consensus vs. nuanceringen of tegenspraak**.

### Thema 1: <Naam thema>
- **Gewicht:** X/<total_respondents> respondenten (Y%) | Z/<unique_practices_known> unieke bekende praktijken
- **Kernbevindingen, cijfers & workarounds:** <feitelijke samenvatting van genoemde knelpunten, concrete tijdsbesteding/frequentie, huidige workarounds of wensen — zonder eigen speculatie>
- **Consensus vs. nuancering/tegenspraak:** <benoem expliciet waar respondenten hetzelfde ervaren en waar antwoorden verschillen of elkaar tegenspreken>
- **Representatieve citaten:**
  - `<label>`: `"<letterlijk citaat zonder PII>"`

*(Herhaal voor Thema 2, 3, ...)*

### Overige / individuele signalen (1× genoemd)
- **<Kort label signaal>** — `<label>`: `"<letterlijk citaat of beknopte feitelijke weergave>"`

---

## 3. Bijlage: Beknopt Q&A-overzicht per respondent

### `<label>`
- **Vermelde tools/software:** `<software of "Niet vermeld">`
- **V1:** *<gestelde vraag>* → <feitelijk antwoord zonder PII>
- **V2:** *<gestelde vraag>* → <feitelijk antwoord zonder PII>
*(Voeg bij meerdere mailrondes de ronde-aanduiding toe; neem eventuele `extra_opmerkingen` op als apart bulletpunt.)*

<!-- opvolgingsmails-meta: {"respondents": ["..."], "screenshot_counts": {"...": 2}, "updated": "YYYY-MM-DD", "total_respondents": 1} -->
```
