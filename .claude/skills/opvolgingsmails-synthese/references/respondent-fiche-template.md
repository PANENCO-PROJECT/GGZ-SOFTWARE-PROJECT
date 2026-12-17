# Sjabloon: Individueel respondentbestand (`<Naam Respondent>.md`)

Gebruik onderstaande structuur wanneer je screenshots uit een submap `2. M2 (tussenstappen)/Antwoorden Opvolgingsmails/<Naam Respondent>/` omzet naar `<Naam Respondent>.md` (of aanvult met nieuwe screenshots).

## Transcriptieregels
1. **Lees elke afbeelding met `Read`** in natuurlijke bestandsnaamvolgorde (`01...`, `02...`).
2. **Getrouw overnemen:** neem zowel de gestelde vragen als de antwoorden letterlijk en volledig over uit de screenshots. Vul niets zelf aan en verzin geen ontbrekende context.
3. **Onleesbare delen:** markeer onleesbare woorden of afgesneden tekst expliciet als `[onleesbaar]`.
4. **Originele screenshots behouden:** verwijder of hernoem de afbeeldingsbestanden in de submap **nooit**; ze blijven staan als archief.
5. **Metadata uit de mail zelf:** vul `praktijk`, `rol` en `software` enkel in op basis van wat zichtbaar is in de screenshots of submapnaam (gebruik `"Onbekend"` of `[]` als iets niet vermeld wordt — zoek niets op buiten `Antwoorden Opvolgingsmails/`).
6. **Bij nieuwe screenshots in een bestaande submap:** overschrijf de eerdere rondes niet. Voeg onderaan een nieuwe sectie `## Vervolgreactie (YYYY-MM-DD)` toe, werk `bijgewerkt_op` bij en voeg de nieuwe bestandsnamen toe aan `processed_screenshots` in de YAML-frontmatter.

---

## Markdown-sjabloon

```markdown
---
respondent_naam: "<Volledige naam uit submapnaam of mail>"
voornaam: "<Enkel voornaam>"
respondent_id: null
praktijk: "<Praktijknaam zoals zichtbaar in mail, of Onbekend>"
rol: "<Rol/functie zoals zichtbaar in mail, of Onbekend>"
software:
  - "<Genoemde tool/software uit de mail (of gebruik software: [] indien niet vermeld)>"
datum_antwoord: "YYYY-MM-DD"
bijgewerkt_op: "YYYY-MM-DD"
processed_screenshots:
  - "01_vraag.png"
  - "02_antwoord.png"
---

# <Volledige naam>

## Context uit e-mail
- **Praktijk:** <Praktijknaam of Onbekend>
- **Rol:** <Rol of Onbekend>
- **Vermelde tools/software:** <Lijst of Niet vermeld>
- **Datum antwoord:** <YYYY-MM-DD of Onbekend>

## Vragen en antwoorden

### Vraag 1
**Vraag:** <Volledige vraag uit de screenshot>
**Antwoord:** <Volledig, getrouw antwoord van de respondent>

### Vraag 2
**Vraag:** <Volledige vraag uit de screenshot>
**Antwoord:** <Volledig, getrouw antwoord van de respondent>

## Extra opmerkingen
<Optionele vrije opmerkingen of nabranders buiten de genummerde vragen; laat deze sectie weg indien niet van toepassing.>
```

### Formaat bij later toegevoegde screenshots (2e mailronde)
Voeg onderaan het bestaande bestand toe (en voeg de nieuwe bestandsnamen toe aan `processed_screenshots` in de YAML-frontmatter):

```markdown
## Vervolgreactie (YYYY-MM-DD)

### Vraag 1
**Vraag:** <Eventuele vervolgvraag uit de nieuwe screenshot, of "Vrije vervolgreactie">
**Antwoord:** <Volledig antwoord uit de nieuwe screenshot>
```
