# Sjabloon: `Synthese Antwoorden MS Forms.md`

Gebruik onderstaande structuur exact bij het aanmaken of volledig herberekenen van `2. M2 (tussenstappen)/Antwoorden MS Forms/Synthese Antwoorden MS Forms.md`.

## Vaste regels bij het invullen
- **Alleen feitelijke MS Forms-data:** gebruik uitsluitend de JSON-output van `parse_and_sort_forms.py --extract`. Voeg géén informatie toe uit opvolgingsmails, telefoongesprekken of externe documenten.
- **Geen speculatieve secties:** voeg géén PRD-aanbevelingen, feature-roadmaps of opvolgvragen toe (dit document is een compact feitelijk onderzoeksrapport, delen 1–4 + bijlage V4).
- **Beperkte traceerbaarheid (GDPR):** gebruik bij citaten, `Andere`-toelichtingen en de bijlage uitsluitend het labelformaat uit `--extract`: `R#<id> (<Voornaam> — <Praktijk>, <Rol>)`. Vermeld **nooit** e-mailadressen, telefoonnummers of achternamen.
- **Exacte cijfers:** neem alle aantallen, percentages, unieke praktijken en kruistabellen letterlijk over uit de `--extract`-JSON.

---

## Markdown-sjabloon

```markdown
# Synthese Antwoorden MS Forms

- **Laatst bijgewerkt:** YYYY-MM-DD
- **Totaal respondenten ($n$):** <total_respondents> (<map_1_opvolging> in Map 1: opvolging | <map_2_geen_opvolging> in Map 2: enkel formulier)
- **Unieke praktijken ($m$):** <unique_practices_total>
- **Open vraag (V4) ingevuld:** <open_answers_filled>/<total_respondents> (<pct>%)

## Laatste update

<!-- Bij is_initial = true: -->
Initiële synthese op basis van alle <total_respondents> huidige MS Forms-antwoorden.

<!-- Bij is_initial = false: -->
- **Nieuwe antwoorden sinds vorige synthese:** <aantal nieuwe> (<komma-gescheiden lijst van R#-labels>)
- **Verschuivingen in rangorde of thema's:** <korte, feitelijke notitie: bv. "Rangorde van V3-taken bleef ongewijzigd" of "Thema X steeg van ... naar ... door R#...">

---

## 1. Kwantitatief profiel (V1, V2, V3 & V5)

> **Toelichting weging:** Elke respondent telt gelijk ($n = <total\_respondents>$). Omdat meerdere collega's uit dezelfde praktijk kunnen antwoorden, toont elke tabel ook het aantal unieke praktijken ($m = <unique\_practices\_total>$).
> *(Voeg indien van toepassing toe: Praktijken met meerdere respondenten: `<praktijk>` (`<count>`×); respondenten met meerdere opgegeven praktijken: `<label>`.)*

### V1. Rol binnen de praktijk *(meerdere keuzes mogelijk)*
| Optie | Respondenten ($n$ / %) | Unieke praktijken ($m$ / %) |
| :--- | :---: | :---: |
| Praktijkcoördinator | X (Y%) | Z (W%) |
| Klinisch psycholoog | X (Y%) | Z (W%) |
| Klinisch orthopedagoog | X (Y%) | Z (W%) |
| Andere | X (Y%) | Z (W%) |

- **Toelichting bij "Andere" (V1):** `<R#-label>`: `"<tekst>"` *(of "Geen.")*

### V2. Huidige software voor dossiers, agenda of vragenlijsten *(meerdere keuzes mogelijk)*
| Optie | Respondenten ($n$ / %) | Unieke praktijken ($m$ / %) |
| :--- | :---: | :---: |
| QIT Online | X (Y%) | Z (W%) |
| Crossuite | X (Y%) | Z (W%) |
| InnoPsy | X (Y%) | Z (W%) |
| Vooral Word, e-mail en/of losse agenda-/documenttools | X (Y%) | Z (W%) |
| Andere | X (Y%) | Z (W%) |

- **Toelichting bij "Andere" (V2):** `<R#-label>`: `"<tekst>"` *(of "Geen.")*

### V3. Taken die vandaag de meeste tijd of energie kosten *(meerdere keuzes mogelijk)*
| Taak | Respondenten ($n$ / %) | Unieke praktijken ($m$ / %) |
| :--- | :---: | :---: |
| Diagnostische verslaggeving | X (Y%) | Z (W%) |
| Aanmeldingen & intaketriage | X (Y%) | Z (W%) |
| Dossier & terugkoppeling | X (Y%) | Z (W%) |
| Een andere taak (hieronder kort toegelicht) | X (Y%) | Z (W%) |

### V5. Voorkeur voor vervolgcontact *(meerdere keuzes mogelijk)*
| Optie | Respondenten ($n$ / %) | Unieke praktijken ($m$ / %) |
| :--- | :---: | :---: |
| Via e-mail | X (Y%) | Z (W%) |
| Kort telefonisch of online gesprek (10–15 min) | X (Y%) | Z (W%) |
| Eerste contact én vrijblijvend meedenken | X (Y%) | Z (W%) |
| Enkel antwoorden (geen verdere opvolging) | X (Y%) | Z (W%) |

---

## 2. Kruisanalyses & segmentatie

### Pijnpunten (V3) × Rol (V1)
| Rol ($n$ in segment) | Diagnostische verslaggeving | Aanmeldingen & intaketriage | Dossier & terugkoppeling | Een andere taak |
| :--- | :---: | :---: | :---: | :---: |
| Praktijkcoördinator ($n=\dots$) | … | … | … | … |
| Klinisch psycholoog ($n=\dots$) | … | … | … | … |
| Klinisch orthopedagoog ($n=\dots$) | … | … | … | … |
| Andere ($n=\dots$) | … | … | … | … |

- *Feitelijke observaties:* 2–3 korte, strikt cijfermatige vaststellingen (geen speculatie).

### Pijnpunten (V3) × Huidige software (V2)
| Software ($n$ in segment) | Diagnostische verslaggeving | Aanmeldingen & intaketriage | Dossier & terugkoppeling | Een andere taak |
| :--- | :---: | :---: | :---: | :---: |
| QIT Online ($n=\dots$) | … | … | … | … |
| Crossuite ($n=\dots$) | … | … | … | … |
| InnoPsy ($n=\dots$) | … | … | … | … |
| Vooral Word / losse tools ($n=\dots$) | … | … | … | … |
| Andere ($n=\dots$) | … | … | … | … |

- *Feitelijke observaties:* 2–3 korte vaststellingen (bv. hoe pijnpunten verschillen tussen QIT Online-gebruikers en Word/losse tools).

### Vergelijking Map 1 (opvolging) vs. Map 2 (enkel formulier)
| Segment ($n$) | Diagnostische verslaggeving | Aanmeldingen & intaketriage | Dossier & terugkoppeling | Een andere taak |
| :--- | :---: | :---: | :---: | :---: |
| Map 1: Opvolging ($n=\dots$) | … | … | … | … |
| Map 2: Enkel formulier ($n=\dots$) | … | … | … | … |

- *Feitelijke observatie:* 1–2 zinnen over eventuele verschillen tussen beide groepen.

---

## 3. Gewogen thematische synthese van knelpunten & wensen (V3 + V4)

> Groepeer alle inhoudelijke signalen uit V3 (vinkjes) en V4 (open toelichting) in duidelijke thema's, gerangschikt van hoog naar laag gewicht. Maak steeds het onderscheid expliciet tussen **aantal vinkjes in V3** en **expliciete uitwerking in V4**.

### Thema 1: <Naam thema>
- **Gewicht:** X/<total_respondents> respondenten (Y%) | Z/<unique_practices_total> unieke praktijken *(specificeer hoeveel via V3-keuze en hoeveel expliciet in V4)*
- **Kern van het knelpunt / de wens:** <feitelijke samenvatting van de genoemde problemen en gewenste oplossingen zonder eigen interpretatie toe te voegen>
- **Representatieve citaten:**
  - `<R#-label>`: `"<letterlijk citaat uit V4>"`

*(Herhaal voor Thema 2, 3, ...)*

### Overige / individuele signalen (1× genoemd)
- **<Kort label signaal>** — `<R#-label>`: `"<letterlijk citaat of korte samenvatting uit V4/V1/V2>"`

---

## 4. Bijlage: Volledig overzicht open antwoorden (V4)

> Totaal ingevuld: <open_answers_filled> van <total_respondents> respondenten (<open_answers_empty> respondenten lieten V4 leeg).

- **<R#-label> — Software: `<software (+ software_andere)>` — Map <map>:**
  > <volledige, onbewerkte tekst uit V4>

<!-- ms-forms-meta: {"respondent_ids": [1, 2, ...], "updated": "YYYY-MM-DD", "total_respondents": 15} -->
```
