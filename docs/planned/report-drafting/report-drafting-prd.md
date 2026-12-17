# Verslag opstellen: PRD

Doelgroep, productbrede succescijfers, de grenzen van de AI en de productbrede privacyregels staan in de [productbrede PRD](../../product/product-prd.md). De bronnen komen uit de [tijdlijn van de cliënt](../client-timeline/client-timeline-prd.md).

## Context

Een verslag schrijven kost uren. Een eindverslag vraagt 2 à 3 uur, terwijl de ouders vaak 1 uur betalen (R#7). Het meeste werk zit in kiezen wat uit de notities in het verslag hoort, en het herschrijven voor één ontvanger. Ouders willen warme, begrijpelijke taal. Een school wil weten wat werkt in de klas, zonder medische of familiale details. Een huisarts wil een halve pagina.

Behandelaars lossen dat vandaag op met een openbare chatbot, nadat ze met de hand namen weghaalden (een evolutieverslag ging zo van ongeveer 1 uur naar 15 minuten). De AI in bestaande dossierpakketten schrijft volgens respondenten "te klinisch", wisselt tussen de voornaam en "de cliënt", en laat niet toe om bij te sturen. Respondenten vragen ook om eigen titels en rubrieken (R#20).

Deze feature maakt van gekozen bronnen een concept per ontvanger, met bij elke alinea de bron, dat de behandelaar vrij bijstuurt, goedkeurt en exporteert.

## Gebruikers

**Doelgroep**: klinisch orthopedagogen en klinisch psychologen die met kinderen, jongeren en gezinnen werken in een Vlaamse groepspraktijk, als zelfstandige of in loondienst ([volledige ICP](../../product/product-prd.md#doelgroep)).

- **Behandelaar**: kiest sjabloon en bronnen, laat een concept maken, stuurt bij, keurt goed en exporteert.

## User stories

- Als behandelaar wil ik een sjabloon kiezen voor ouders of cliënt, school en CLB, of huisarts en de rubrieken aanpassen, zodat het verslag mijn structuur volgt.
- Als behandelaar wil ik de bronnen of de periode kiezen waarop het verslag steunt, zodat ik bepaal wat de AI gebruikt.
- Als behandelaar wil ik dat bronnen met gegevens over derden standaard wegblijven en dat ik ze alleen bewust kan toevoegen, zodat ik niets deel wat niet gedeeld mag worden.
- Als behandelaar wil ik een concept met bij elke alinea de bron, zodat ik fouten meteen zie.
- Als behandelaar wil ik in eigen woorden bijsturen, voor het hele verslag of één alinea, en een bijsturing ongedaan maken, zodat de toon klopt voor de ontvanger.
- Als behandelaar wil ik kiezen of het verslag de voornaam of "de cliënt" gebruikt, zodat het consequent is.
- Als behandelaar wil ik een melding krijgen als ik voor de ouders schrijf over een keuzebekwame jongere, zodat ik de toestemming van de jongere niet vergeet.
- Als behandelaar wil ik het verslag goedkeuren, de toestemming om te delen bevestigen en exporteren naar Word of PDF, zodat ik het via mijn eigen kanaal kan versturen.

## Scope

- **M3**: het sjabloon voor ouders of cliënt, bronnen kiezen, een AI-concept met bronverwijzingen en vervangen namen, zelf bewerken, goedkeuren en exporteren naar Word.
- **M4**: de sjablonen voor school en CLB en voor huisarts of verwijzer, rubrieken aanpassen en eigen sjablonen, vrij bijsturen en ongedaan maken, derdengegevens standaard uitsluiten, de melding bij een keuzebekwame jongere, de toestemming om te delen, en export naar PDF en het klembord.
- **Na M4**: het Functioneel Bilan en Agentschap Opgroeien, daarna FOD, de beveiligde deellink en sjablonen delen in de praktijk.

## Flow

1. De behandelaar opent een actieve cliënt en kiest "Nieuw verslag".
2. De behandelaar kiest een sjabloon: ouders of cliënt, school en CLB, huisarts of verwijzer, of een eigen sjabloon. Bij het sjabloon voor ouders of cliënt kiest de behandelaar aan wie het gericht is.
3. Wil de behandelaar, dan past die de rubrieken aan en bewaart ze als eigen sjabloon.
4. De behandelaar kiest of het verslag de voornaam of "de cliënt" gebruikt.
5. De behandelaar kiest de bronnen: een periode, losse bronnen, of beide.
6. De behandelaar vraagt het concept aan en krijgt per rubriek alinea's, elk met een verwijzing naar de bronnen.
7. De behandelaar klikt op een verwijzing om de bron te lezen, en stuurt bij met een instructie in eigen woorden, voor het geheel of voor één alinea.
8. De behandelaar bewerkt de tekst ook rechtstreeks en vult de aanvulplekken in.
9. De behandelaar kiest "Nagekeken en goedgekeurd" en bevestigt, waar nodig, de toestemming om te delen.
10. De behandelaar exporteert naar Word of PDF, of kopieert de tekst, en verstuurt zelf via het eigen kanaal.

```mermaid
flowchart TD
  A[Nieuw verslag] --> B[Sjabloon en rubrieken kiezen]
  B --> C[Naamgebruik en bronnen kiezen]
  C --> D[AI-concept met bronverwijzingen]
  D --> E[Bijsturen met eigen instructie of zelf bewerken]
  E --> F{Nog aanvulplekken open?}
  F -- ja --> E
  F -- nee --> G[Nagekeken en goedgekeurd, toestemming om te delen bevestigd]
  G --> H[Exporteren naar Word, PDF of klembord]
  G -- nieuwe wijziging --> D2[Terug naar concept] --> E
```

## Regels

### Sjablonen

- Er zijn drie standaardsjablonen, elk met eigen rubrieken en een eigen toon:
  - **Ouders of cliënt**: aanleiding, verloop van de begeleiding, wat goed gaat, waar we nog aan werken, tips voor thuis, verder verloop. Warm en begrijpelijk, zonder vakjargon zonder uitleg.
  - **School en CLB**: aanleiding, sterktes van de leerling, onderwijsbehoeften, wat helpt in de klas, afspraken. Handelingsgericht, zonder medische voorgeschiedenis of details over het gezin.
  - **Huisarts of verwijzer**: aanmelding en hulpvraag, verloop en evolutie, aandachtspunten, verder plan. Bondig en zakelijk, een halve tot één pagina.
- Een standaardsjabloon zelf verandert niet. Past de behandelaar rubrieken aan (hernoemen, toevoegen, verwijderen, herschikken), dan kan die het resultaat bewaren als eigen sjabloon, met een naam en hetzelfde type ontvanger.
- Een sjabloon heeft minstens één rubriek. Eigen sjablonen ziet alleen de behandelaar die ze maakte.

### Bronnen kiezen

- Een verslag steunt op minstens één bevestigde bron van die cliënt.
- Bronnen gemarkeerd als "bevat gegevens over derden" worden standaard niet meegenomen, ook niet als ze in de gekozen periode vallen.
- Een bron met gegevens over derden kan alleen per bron en met een extra bevestiging toegevoegd worden. Het verslag toont welke derdengegevens bewust werden toegevoegd.
- Een verslag maken kan alleen voor een actieve, niet-gearchiveerde cliënt.

### Melding bij een keuzebekwame minderjarige

- Bij een verslag voor ouders over een keuzebekwame minderjarige toont het product: "Deze jongere is keuzebekwaam. Voor dit verslag aan de ouders is toestemming van de jongere nodig."

### Het AI-concept

- Een concept aanvragen kan alleen als de toestemming voor AI-verwerking bij de cliënt gegeven is.
- De AI gebruikt alleen de gekozen bronnen en schrijft per rubriek van het sjabloon, in de toon van het type ontvanger.
- Elke alinea verwijst naar minstens één bron (type, datum en bij een sessienotitie het sessienummer), of bevat `[Aan te vullen door behandelaar]`.
- Een klik op een verwijzing toont de tekst van die bron.
- Het hele verslag gebruikt consequent de gekozen vorm: de voornaam of "de cliënt".
- Het concept bevat geen diagnoses, classificaties, risico-inschattingen, behandeladvies of kennis die niet in de bronnen staat.
- Namen en identificerende gegevens worden vervangen voor de AI ze ziet, en daarna teruggezet. De behandelaar ziet altijd de echte namen.
- Het concept draagt zichtbaar het label "AI-concept — na te kijken door behandelaar".
- Lukt het maken van een concept niet, dan ziet de behandelaar: "Het concept kon niet gemaakt worden. Probeer het opnieuw." De gekozen bronnen en instellingen blijven bewaard.

### Bijsturen en bewerken

- De behandelaar typt een vrije instructie, voor het hele verslag of voor één gekozen alinea. Snelknoppen zoals "warmer voor ouders" vullen de instructie in, maar de behandelaar kan altijd eigen woorden typen.
- Na het bijsturen gelden dezelfde regels als voor het concept: bronverwijzing of aanvulplek per alinea, consequente naam, geen diagnoses.
- Elke bijsturing kan ongedaan gemaakt worden, terug naar de versie ervoor.
- De behandelaar kan alle tekst rechtstreeks bewerken. Een alinea zonder bronverwijzing krijgt de markering "zonder bron".

### Goedkeuren

- Goedkeuren gebeurt met de actie "Nagekeken en goedgekeurd". Daarbij worden de datum en wie goedkeurde bewaard, en verdwijnt het AI-label.
- Goedkeuren kan niet zolang er nog een `[Aan te vullen door behandelaar]` in het verslag staat.
- Voor een verslag aan school, huisarts of verwijzer bevestigt de behandelaar bij het goedkeuren dat er toestemming is om te delen, met de datum en wie toestemde. Wie toestemt, volgt de keuzebekwaamheid zoals in de tijdlijn.
- Voor een verslag aan de ouders van een volwassene of een keuzebekwame minderjarige geldt dezelfde bevestiging. Bij een verslag aan de cliënt zelf, of aan de ouders van een niet-keuzebekwame minderjarige, is ze niet nodig.
- Elke wijziging na goedkeuring, door de behandelaar of de AI, zet het verslag terug op concept.

### Exporteren

- Exporteren naar Word of PDF en kopiëren naar het klembord kan alleen bij een goedgekeurd verslag.
- Het Word-bestand is bewerkbaar en heeft de rubrieken als titels, met bovenaan de naam van de praktijk en de datum van goedkeuring.
- De export bevat geen bronverwijzingen, labels of interne markeringen.
- Het product verstuurt nooit zelf een verslag.

### Verslagen terugvinden

- Elke cliënt heeft een lijst met verslagen, met type ontvanger, status (concept of goedgekeurd) en datum.
- Een goedgekeurd verslag blijft in het dossier bewaard en valt onder het inzagerecht.

## AI en privacy

- **AI**: maakt een concept uit de gekozen bronnen en stuurt het bij op instructie van de behandelaar. Altijd gelabeld, met bronverwijzingen, en pas na goedkeuring exporteerbaar.
- **Gegevens**: gezondheidsgegevens uit de gekozen bronnen, namen van cliënt en betrokken personen, en de toestemming om te delen.
- **Bescherming**: alleen met toestemming voor AI-verwerking. Namen vervangen vóór de AI ze ziet, verwerking via een Europese AI-dienst, en elke AI-actie gelogd zonder identificerende gegevens. Derdengegevens standaard uitgesloten. Toestemming om te delen per verslag (gedeeld beroepsgeheim). Menselijke goedkeuring verplicht (EU AI Act art. 14 en 50).

## Succescijfers

Streefwaarden zijn hypotheses die we op M3 bevestigen. We meten ze in de pilot op fictieve dossiers, en de veiligheid op een vaste reeks fictieve testdossiers.

| Laag       | Wat we meten                                                                                                                              | Streefwaarde          |
| :--------- | :---------------------------------------------------------------------------------------------------------------------------------------- | :-------------------- |
| Tijdswinst | Minuten van "Nieuw verslag" tot export, tegenover de eigen werkwijze van de behandelaar                                                   | Minstens 50% minder   |
| Kwaliteit  | Deel van de concepttekst dat na bewerking en bijsturing blijft staan                                                                      | Minstens 60%          |
| Kwaliteit  | Bijsturingen per verslag voor het goedgekeurd wordt                                                                                       | Gemiddeld hoogstens 3 |
| Veiligheid | Alinea's in een AI-concept zonder bronverwijzing of aanvulplek, en derdengegevens in een verslag die de behandelaar niet bewust toevoegde | 0                     |

## Buiten scope

- **Functioneel Bilan, Agentschap Opgroeien en FOD**: vaste officiële rubrieken die we eerst moeten nakijken; volgen na M4.
- **Psychodiagnostische verslagen**: productbrede non-goal.
- **Versturen of delen via een link**: het product verstuurt niet; de beveiligde deellink volgt na M4.
- **Een eigen Word-sjabloon opladen**: volgt later.
- **Sjablonen delen in de praktijk**: volgt na M4.
- **De eigen schrijfstijl laten leren uit eerdere verslagen**: niet nodig voor het kernmoment; vrij bijsturen dekt de nood.
- **Verslagen in een andere taal dan Nederlands**: niet gevraagd door de doelgroep.

## Open vragen

- Kloppen de standaardrubrieken voor de drie sjablonen? Te toetsen bij de pilot.
- Hoeveel bronnen of hoeveel tekst kan één verslag aan?
- Willen huisartsen de bronverwijzingen optioneel in de export zien?
- Moet de behandelaar een eigen voorbeeldtekst kunnen meegeven als stijlreferentie?
- Hoelang bewaren we conceptversies en bijsturingen van een verslag dat goedgekeurd is?
