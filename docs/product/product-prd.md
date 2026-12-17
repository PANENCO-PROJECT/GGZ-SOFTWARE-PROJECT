# Product: PRD (v1, M2)

Een AI-werkruimte voor Vlaamse GGZ-behandelaars die veel schriftelijk rapporteren over kinderen, jongeren en gezinnen. Dit document beschrijft het hele product. De feature-PRD's in `docs/planned/` werken elk deel uit en verwijzen hiernaar.

## Context en probleem

Klinisch orthopedagogen en klinisch psychologen in Vlaamse groepspraktijken verliezen veel tijd aan administratie. In Vlaanderen gaat naar schatting 20 tot 25% van hun werktijd naar indirect werk. Ons veldonderzoek (18 vragenlijsten uit 15 praktijken, 3 diepte-interviews, 4 opvolgingsmails) toont waar het knelt:

- **Het overzicht over de tijd heen ontbreekt.** 14 van de 18 respondenten (77,8%), alle 3 de geïnterviewden en 3 van de 4 mailrespondenten noemen dossieropbouw en terugkoppeling als grootste tijdvreter. Notities staan op papier, op een e-ink tablet of in Word, mails en sms'en zitten in de mailbox, en het dossierpakket bevat nog iets anders.
- **Een verslag op maat schrijven kost uren.** 9 van de 18 (50%) noemen verslaggeving. Een eindverslag kost 2 à 3 uur, terwijl de ouders vaak 1 uur betalen (R#7). Het meeste werk zit in kiezen wat erin moet en het herschrijven voor één ontvanger: ouders, school, huisarts of een instantie.
- **De huidige omwegen zijn onveilig of omslachtig.** Behandelaars halen met de hand namen weg en laten een openbare chatbot de tekst herschrijven (een evolutieverslag ging zo van ongeveer 1 uur naar 15 minuten, R#7). Ze kopiëren mails naar Word, bewaren ze als PDF en laden die op in het dossier.
- **De markt lost dit niet op.** Een losse sessie laten uittypen bieden de bekende Vlaamse dossierpakketten intussen allemaal aan. Geen enkele tool in België of Nederland bundelt notities over meerdere sessies heen tot een verslag per Vlaamse ontvanger, traceerbaar naar de bronnen, met een toon die je vrij kunt bijsturen.

Twee wettelijke feiten sturen het ontwerp. Sinds 4 maart 2024 vallen alle notities onder het inzagerecht: "persoonlijke notities" bestaan juridisch niet meer (bevestigd door het Grondwettelijk Hof in 2025). Een patiëntendossier moet 30 tot 50 jaar bewaard worden na het laatste contact (Kwaliteitswet).

## Doelgroep

**Wie (ICP):** klinisch orthopedagogen en klinisch psychologen die met kinderen, jongeren en gezinnen werken in een Vlaamse groepspraktijk, als zelfstandige of in loondienst, en die regelmatig schrijven voor ouders, school en CLB, de huisarts of instanties. Vlaanderen telt 11.942 erkende klinisch psychologen. België telt 2.999 erkende klinisch orthopedagogen, van wie ongeveer 95% in Vlaanderen.

**Twee persona's:**

- **De orthopedagoog in een kinderpraktijk.** Werkt met ouders en scholen, schrijft maandelijks evolutieverslagen en klasadviezen, en noteert tijdens de sessie op papier.
- **De jongerenpsycholoog met dossierpakket.** Gebruikt een bestaand dossierpakket waar ze tevreden over is, maar schrijft verslagen in Word en mist een overzicht dat mails en notities samenbrengt.

Behandelaars van volwassenen kunnen het product ook gebruiken, maar we ontwerpen er niet in de eerste plaats voor. Zij schrijven minder en bellen de huisarts vaker (R#10).

## Visie en positionering

Eén plek waar een behandelaar alle bronnen van een cliënt in tijdsvolgorde samenbrengt, en er in minuten een verslag uit haalt dat afgestemd is op de ontvanger, traceerbaar is naar de bronnen, en volledig onder eigen regie blijft.

- **Naast het bestaande dossierpakket, of als enige dossier.** Wie al een dossierpakket heeft, zet het goedgekeurde verslag als Word of PDF over. Wie in Word werkt, gebruikt het product als digitaal dossier.
- **Licht en gericht.** Agenda, facturatie, attesten en vragenlijstbibliotheken laten we aan andere tools over.
- **Regie bij de behandelaar.** De AI maakt concepten. De behandelaar kiest de bronnen, stuurt bij, keurt goed en verstuurt zelf.

```mermaid
flowchart LR
  A[Bronnen toevoegen] --> B[Tijdlijn van de cliënt]
  B --> C[Bronnen kiezen voor een verslag]
  C --> D[AI-concept met bronverwijzingen]
  D --> E[Vrij bijsturen en bewerken]
  E --> F{Goedgekeurd?}
  F -- nee --> E
  F -- ja --> G[Exporteren en zelf versturen]
```

## Scope per fase

| Fase                                                                                | Wat het product kan                                                                                                                                                                                                                                                                                                                           |
| :---------------------------------------------------------------------------------- | :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **M3 (26 februari 2027):** smalle keten die echt werkt                              | Inloggen, een cliënt aanmaken met toestemming voor AI-verwerking, bronnen typen of plakken, het sjabloon voor ouders, bronnen kiezen, een AI-concept met bronverwijzingen en vervangen namen, goedkeuren, exporteren naar Word.                                                                                                               |
| **M4 (26 maart 2027):** volledige MVP, online in een Europese testomgeving          | Alles van M3, plus: Word en PDF opladen, een foto van handgeschreven notities letterlijk laten overzetten, drie sjablonen met eigen rubrieken, vrij bijsturen, derdengegevens markeren, keuzebekwaamheid met meldingen, toestemmingen, de tijdlijn filteren en doorzoeken, archiveren, de praktijkbeheerder, export naar PDF en het klembord. |
| **Tussen M4 en M5:** iteraties met een pilot van behandelaars, op fictieve dossiers | Overzicht van de casus en de behandeldoelen, sessievoorbereiding, opvolgtaken, kort dictee na de sessie, beveiligde deellink voor ouders en school, sjablonen voor Functioneel Bilan en Agentschap Opgroeien (daarna FOD), therapeutische exceptie, derden markeren per passage, inzage-export, sjablonen delen in de praktijk.               |
| **M5 (21 mei 2027)**                                                                | Volledige online ingebruikname van de verfijnde versie.                                                                                                                                                                                                                                                                                       |
| **Later**                                                                           | Gedeelde zorg tussen collega's, een eigen Word-sjabloon opladen, verzenden via eHealthBox.                                                                                                                                                                                                                                                    |

## Buiten scope

- **Live opname van sessies in de therapiekamer:** behandelaars en cliënten ervaren een opname als een derde persoon in de kamer, en sessies laten uittypen bestaat al.
- **Emotie- of stemanalyse:** botst met de EU AI Act en met de beroepsethiek.
- **Diagnoses, classificaties, risico- of ernstscores en behandeladvies:** dat maakt het product een medisch hulpmiddel, en het hoort bij het klinisch redeneren van de behandelaar.
- **Inhoudelijke tips over een problematiek uit algemene vakkennis:** zelfde reden; de AI werkt alleen met wat in de eigen bronnen staat.
- **Zelf mails, berichten of verslagen versturen:** harde grens van de behandelaars zelf; versturen blijft altijd een menselijke handeling.
- **Notities laten uitwerken of aanvullen door AI:** notities zijn het dossier, en AI-toevoegingen zouden daar onopgemerkt fouten in brengen.
- **Agenda, facturatie, betalingen, mutualiteitsattesten en vragenlijstbibliotheken:** bestaande tools doen dit goed, en het zou het product zwaar maken.
- **Volledige psychodiagnostische verslagen laten genereren of inkorten:** diagnostici verzetten zich uitdrukkelijk tegen nuanceverlies in verslagen van 60 pagina's en meer.
- **Rechtstreekse koppeling met bestaande dossierpakketten:** die bieden geen open koppeling; export naar Word en PDF volstaat.
- **Een afgeschermde map voor "persoonlijke notities":** dat is onwettig sinds de wijziging van de Wet Patiëntenrechten in 2024.
- **Een doorstuuradres voor mails:** veel werk en extra veiligheidsrisico; tekst plakken dekt de meeste nood.
- **Inzage voor coördinator of beheerder in cliëntinhoud:** in strijd met het beroepsgeheim.

## User stories

Het hoofdverhaal van elke feature. De volledige user stories staan in de feature-PRD's.

- **[Toegang tot de praktijk](../planned/practice-access/practice-access-prd.md):** als behandelaar wil ik dat alleen ik mijn cliënten zie, en als praktijkbeheerder wil ik accounts beheren zonder cliënten te zien, zodat het beroepsgeheim gerespecteerd blijft.
- **[Tijdlijn van de cliënt](../planned/client-timeline/client-timeline-prd.md):** als behandelaar wil ik alle notities, mails, documenten en foto's van handgeschreven notities van een cliënt in tijdsvolgorde op één plek, zodat ik het overzicht over maanden en jaren heen behoud.
- **[Verslag opstellen](../planned/report-drafting/report-drafting-prd.md):** als behandelaar wil ik uit gekozen bronnen in enkele minuten een verslag op maat van ouders, school of huisarts, met bij elke alinea de bron en een toon die ik vrij bijstuur, zodat ik uren schrijfwerk bespaar zonder de regie te verliezen.

## AI-functies en grenzen

**Op M4 doet de AI drie dingen:**

1. **Handschrift letterlijk overzetten.** Van een foto naar tekst, zonder iets toe te voegen of te herformuleren. De behandelaar verbetert en bevestigt, en pas dan staat de tekst op de tijdlijn.
2. **Een conceptverslag opstellen.** Alleen uit de bronnen die de behandelaar koos, volgens het gekozen sjabloon, in de toon van de ontvanger.
3. **Vrij bijsturen.** De behandelaar geeft een instructie in eigen woorden, voor het geheel of voor één alinea. Snelknoppen mogen, maar zijn nooit de enige mogelijkheid.

**Regels voor elke AI-tekst:**

- Elke alinea verwijst naar de bron(nen) waarop ze steunt, met datum.
- Ontbrekende informatie wordt nooit verzonnen, maar verschijnt als `[Aan te vullen door behandelaar]`.
- Een verslag gebruikt consequent één vorm: de voornaam of "de cliënt".
- Geen diagnoses, classificaties, risico-inschattingen, behandeladvies of kennis van buiten de bronnen. Voorzichtige formulering zoals "in de sessies komen signalen naar voren die..." mag alleen als de bron dat zegt.
- Elk concept draagt zichtbaar het label "AI-concept — na te kijken door behandelaar" tot het goedgekeurd is (EU AI Act, art. 50).
- Exporteren en kopiëren kan pas na de expliciete actie "Nagekeken en goedgekeurd", en niet zolang er nog een `[Aan te vullen door behandelaar]` in staat (menselijk toezicht, EU AI Act art. 14). Een nieuwe AI-wijziging zet het verslag terug op concept.

**Beoogd gebruik.** Het product is administratieve en tekstuele ondersteuning voor zorgverleners: notities overzetten, bronnen ordenen en conceptteksten voorstellen die de behandelaar zelf nakijkt en goedkeurt. Het stelt geen diagnoses, maakt geen klinische inschattingen en neemt geen behandelbeslissingen. Het is geen medisch hulpmiddel in de zin van de MDR (beoordeeld volgens de Europese richtlijn MDCG 2019-11). Latere AI-functies, zoals het overzicht van de casus, volgen dezelfde grens.

## Privacy en GDPR

- **Rechtsgrond.** Gezondheidsgegevens verwerken voor zorgverlening onder beroepsgeheim (GDPR art. 9.2.h), aangevuld met uitdrukkelijke toestemming van de cliënt voor AI-verwerking.
- **Toestemming.** Per cliënt ligt vast of AI-verwerking mag, sinds wanneer en wie toestemde: de cliënt, de ouders, of de keuzebekwame jongere zelf. Zonder toestemming werken de AI-functies niet voor die cliënt, maar handmatig werken kan wel. Bij het goedkeuren van een verslag voor een externe ontvanger bevestigt de behandelaar dat er toestemming is om te delen.
- **Beroepsgeheim.** Een behandelaar ziet alleen cliënten met wie hij een behandelrelatie heeft. De praktijkbeheerder ziet geen cliëntinhoud en niet wie bij wie in behandeling is.
- **AI-verwerking.** Alleen via een Europese AI-dienst met verwerkersovereenkomst, die niets bewaart en niet traint op onze gegevens. Bij tekst worden namen en identificerende gegevens vóór elke AI-verwerking vervangen door neutrale aanduidingen, en daarna in onze eigen software teruggezet. Een foto van handschrift is de enige uitzondering: die gaat onbewerkt naar dezelfde Europese dienst om letterlijk overgezet te worden, en de behandelaar ziet dat vooraf.
- **Logboek.** Elke AI-actie wordt gelogd (wat, wanneer, door wie, met welk model en welke instructieversie), zonder namen of andere identificerende gegevens.
- **Inzagerecht.** Alle notities horen bij het dossier en vallen onder het inzagerecht. Bronnen met gegevens over derden zijn markeerbaar en worden standaard niet in verslagen opgenomen. De keuzebekwaamheid van minderjarigen bepaalt wie toestemt en wie verslagen krijgt. De therapeutische exceptie en de inzage-export volgen na M4.
- **Bewaren.** Een dossier wordt gearchiveerd, niet verwijderd, tot minstens 30 jaar na het laatste contact.
- **DPIA.** Vóór gebruik met echte cliëntgegevens maken we een gegevensbeschermingseffectbeoordeling.
- **Alleen fictieve gegevens.** Ontwikkeling, tests, demo's en de pilot werken uitsluitend met fictieve dossiers.

## Succescijfers

De streefwaarden zijn hypotheses. We bevestigen ze bij de scope freeze (M3) en meten ze in de pilot, op fictieve dossiers. Dit zijn de cijfers voor het product als geheel. Elke feature-PRD werkt deze lagen uit in eigen cijfers voor die feature.

| Laag       | Wat we meten                                                                                                                      | Streefwaarde         |
| :--------- | :-------------------------------------------------------------------------------------------------------------------------------- | :------------------- |
| Tijdswinst | Minuten per verslag met het product, tegenover de eigen werkwijze                                                                 | Minstens 50% minder  |
| Kwaliteit  | Deel van de concepttekst dat na bewerking blijft staan                                                                            | Minstens 60%         |
| Kwaliteit  | Alinea's met een bronverwijzing of een aanvulplek                                                                                 | 100%                 |
| Vertrouwen | Score van de behandelaar per verslag (1 tot 5)                                                                                    | Gemiddeld minstens 4 |
| Veiligheid | Echte namen of identificerende gegevens in wat naar de AI-dienst gaat en in het logboek, op een vaste reeks fictieve testdossiers | 0                    |
| Veiligheid | Diagnoses of risico-inschattingen in concepten                                                                                    | 0                    |
| Veiligheid | Derdengegevens in een verslag die de behandelaar niet bewust toevoegde                                                            | 0                    |
| Adoptie    | Behandelaars uit de doelgroep in de pilot                                                                                         | Minstens 5           |
| Adoptie    | Pilotgebruikers die het zouden gebruiken of betalen                                                                               | Minstens 3           |

## Features en afhankelijkheden

| Feature (M4)      | Wat het doet                                                                                                    | Hangt af van      |
| :---------------- | :-------------------------------------------------------------------------------------------------------------- | :---------------- |
| `practice-access` | Praktijk, accounts, behandelaar en praktijkbeheerder, toegang per behandelrelatie                               | –                 |
| `client-timeline` | Cliëntprofiel, betrokken personen, toestemming, bronnen toevoegen (ook handschrift), derdengegevens, archiveren | `practice-access` |
| `report-drafting` | Sjablonen, AI-concept met bronverwijzingen, bijsturen, goedkeuren, toestemming om te delen, export              | `client-timeline` |

Na M4 krijgen deze onderwerpen elk een eigen PRD: `case-overview` (overzicht van de casus, doelen, sessievoorbereiding, opvolgtaken), `share-link`, `formal-reports` (Functioneel Bilan, Agentschap Opgroeien, FOD), `record-access-export` (inzage-export en therapeutische exceptie), `template-sharing` en `post-session-dictation`.

## Open vragen

- Welke Europese AI-dienst en welk model gebruiken we? Te beslissen in de architectuur, op basis van kwaliteit in het Vlaams-Nederlands, handschriftherkenning en contractuele garanties.
- Bevestigen 3 à 5 extra gesprekken in de doelgroep de keuze voor dit segment?
- Hoe werven we minstens 5 behandelaars voor de pilot tussen M4 en M5?
- Welke officiële rubrieken gelden voor het Functioneel Bilan (per netwerk), Agentschap Opgroeien en de FOD-puntencriteria?
- Welke prijs en welk businessmodel kiezen we? Volgt uit het marktonderzoek voor M3.
- Welke naam krijgt het product?
