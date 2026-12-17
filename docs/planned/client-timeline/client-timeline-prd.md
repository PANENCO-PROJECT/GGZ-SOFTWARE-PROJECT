# Tijdlijn van de cliënt: PRD

Doelgroep, productbrede succescijfers en productbrede privacyregels staan in de [productbrede PRD](../../product/product-prd.md). Wie welke cliënt ziet, staat in [toegang tot de praktijk](../practice-access/practice-access-prd.md).

## Context

De informatie over een cliënt zit vandaag verspreid. Notities staan op papier of op een e-ink tablet, worden 's avonds uitgetypt in Word (10 à 15 minuten per sessie), en mails en sms'en van ouders, scholen of huisartsen blijven in de mailbox. Respondenten kopiëren mails naar Word, bewaren ze als PDF en laden die op, of typen sms'en over in het dossier. Bij een cliënt die na jaren terugkomt, is het vorige traject moeilijk terug te vinden.

Zonder één tijdlijn met alle bronnen kan geen enkel verslag steunen op het volledige verhaal. Deze feature brengt alles van één cliënt in tijdsvolgorde samen, met de gegevens die later nodig zijn om veilig en correct verslagen te maken: wie de betrokken personen zijn, of de cliënt keuzebekwaam is, en of AI-verwerking mag.

## Gebruikers

**Doelgroep**: klinisch orthopedagogen en klinisch psychologen die met kinderen, jongeren en gezinnen werken in een Vlaamse groepspraktijk, als zelfstandige of in loondienst ([volledige ICP](../../product/product-prd.md#doelgroep)).

- **Behandelaar**: maakt cliënten aan, voegt bronnen toe, markeert gegevens over derden, legt toestemming vast en archiveert dossiers.

## User stories

- Als behandelaar wil ik een cliënt aanmaken met de betrokken personen (ouders, school, huisarts) en de keuzebekwaamheid, zodat verslagen later weten wie wat mag krijgen.
- Als behandelaar wil ik vastleggen of en door wie toestemming voor AI-verwerking gegeven is, zodat ik alleen AI gebruik waar dat mag.
- Als behandelaar wil ik notities, mails en sms'en typen of plakken met datum en type, zodat alles in tijdsvolgorde op één plek staat.
- Als behandelaar wil ik dat het sessienummer en de datum automatisch bovenaan een sessienotitie staan, zodat ik ze niet telkens zelf moet typen.
- Als behandelaar wil ik Word- en PDF-documenten opladen, zodat oudere verslagen en dossiers erbij horen.
- Als behandelaar wil ik een foto van mijn handgeschreven notities letterlijk laten overzetten en nakijken, zodat ik niet meer hoef uit te typen.
- Als behandelaar wil ik een bron markeren als "bevat gegevens over derden", zodat die niet zomaar in een verslag terechtkomt.
- Als behandelaar wil ik de tijdlijn filteren en doorzoeken, zodat ik snel terugvind wat er gebeurde, ook bij een cliënt die na jaren terugkomt.
- Als behandelaar wil ik een afgerond dossier archiveren en later terughalen, zodat het bewaard blijft zonder mijn lijst met actieve cliënten te vullen.

## Scope

- **M3**: een cliënt aanmaken, toestemming voor AI-verwerking vastleggen, en bronnen typen of plakken met type, datum en sessienummer.
- **M4**: betrokken personen en keuzebekwaamheid, Word en PDF opladen, de foto van handschrift, derdengegevens markeren, filteren en zoeken, en archiveren.
- **Na M4**: kort dictee na de sessie, derden markeren per passage, de therapeutische exceptie en de inzage-export.

## Flow

1. De behandelaar maakt een cliënt aan: voornaam, achternaam, geboortedatum en optioneel het rijksregisternummer.
2. De behandelaar legt de keuzebekwaamheid vast en kiest of verslagen standaard de voornaam of "de cliënt" gebruiken.
3. De behandelaar voegt betrokken personen toe: ouders of voogd, huisarts, school en andere verwijzers.
4. De behandelaar legt vast of er toestemming is voor AI-verwerking, en wie die gaf.
5. De behandelaar voegt een bron toe door te kiezen hoe: typen of plakken, een Word- of PDF-document opladen, of een foto van handgeschreven notities.
6. Bij een foto ziet de behandelaar eerst de melding over de verwerking, bevestigt die, en krijgt de overgezette tekst naast de foto te zien.
7. De behandelaar verbetert de tekst waar nodig en bevestigt. Pas dan staat de bron op de tijdlijn.
8. De behandelaar kiest het type bron en de datum. Bij een sessienotitie vult het product het volgende sessienummer in.
9. Bevat de bron uitspraken van of over derden, dan markeert de behandelaar die.
10. De behandelaar bekijkt de tijdlijn, filtert op type of periode, of zoekt op een woord.
11. Bij het einde van een traject archiveert de behandelaar de cliënt. Komt de cliënt terug, dan haalt de behandelaar het dossier uit het archief.

```mermaid
flowchart TD
  A[Cliënt aanmaken met profiel en betrokken personen] --> B[Toestemming voor AI vastleggen]
  B --> C{Hoe bron toevoegen?}
  C -- typen of plakken --> F[Type, datum en sessienummer]
  C -- Word of PDF --> F
  C -- foto van handschrift --> D{AI-toestemming en melding bevestigd?}
  D -- nee --> X[Overzetten niet mogelijk]
  D -- ja --> E[AI zet letterlijk over, behandelaar verbetert en bevestigt]
  E --> F
  F --> G[Bron op de tijdlijn, eventueel gemarkeerd als derdengegevens]
  G --> H{Traject afgerond?}
  H -- ja --> I[Cliënt archiveren]
  I -- cliënt komt terug --> G
```

## Regels

### Cliënt aanmaken en bijwerken

- Voornaam, achternaam en geboortedatum zijn verplicht. Het rijksregisternummer is optioneel en wordt alleen op het profiel getoond, nooit in lijsten.
- De keuzebekwaamheid is één van: volwassene, minderjarig en keuzebekwaam, minderjarig en niet keuzebekwaam, of nog niet beoordeeld.
- Een cliënt van 18 jaar of ouder is altijd volwassene. Een cliënt jonger dan 18 kan nooit volwassene zijn en start als "nog niet beoordeeld".
- Bij elke wijziging van de keuzebekwaamheid wordt de datum bewaard, en het profiel toont de datum van de laatste beoordeling.
- Wordt een cliënt 18, dan toont het profiel dat de cliënt nu volwassene is.
- Betrokken personen hebben een rol (ouder, voogd, huisarts, school of andere verwijzer) en een naam. Bij huisarts, school en verwijzer kan ook een organisatie ingevuld worden.

### Toestemming voor AI-verwerking

- De status is één van: nog niet gevraagd, gegeven, geweigerd of ingetrokken. Bij elke wijziging worden de datum en wie de toestemming gaf of weigerde bewaard.
- Wie toestemt, hangt af van de keuzebekwaamheid: de cliënt zelf bij een volwassene of een keuzebekwame minderjarige, een ouder of voogd bij een niet-keuzebekwame minderjarige.
- Zolang de keuzebekwaamheid van een minderjarige "nog niet beoordeeld" is, kan geen toestemming vastgelegd worden.
- Zonder gegeven toestemming zijn alle AI-functies voor die cliënt uitgeschakeld, met de uitleg "Er is geen toestemming voor AI-verwerking bij deze cliënt." Bronnen typen, plakken en opladen blijft mogelijk.

### Bronnen toevoegen

- Elke bron heeft een type (sessienotitie, mail, sms, telefoonnotitie, document of andere), een datum en een tekst.
- De datum is standaard vandaag, mag in het verleden liggen, maar niet in de toekomst.
- Een sessienotitie krijgt automatisch het volgende sessienummer van die cliënt. De behandelaar kan het aanpassen. Elke sessienotitie toont bovenaan de datum en het sessienummer.
- Bij een opgeladen Word- of PDF-document wordt de tekst automatisch uitgelezen, en het originele bestand blijft bij de bron bewaard.
- Bevat een PDF geen leesbare tekst (bijvoorbeeld een scan of een export van een e-ink tablet), dan stelt het product voor om hem als handschrift te laten overzetten.

### Foto van handgeschreven notities

- Overzetten kan alleen als de toestemming voor AI-verwerking gegeven is.
- Vóór het overzetten ziet de behandelaar de melding: "Deze foto wordt onbewerkt verwerkt door een Europese AI-dienst om de tekst over te zetten. Namen op een foto worden vooraf niet vervangen." Pas na bevestiging start het overzetten.
- Eén bron kan meerdere foto's bevatten, in de volgorde die de behandelaar kiest.
- De AI zet de tekst letterlijk over: niets toevoegen, niets herformuleren. Onleesbare woorden verschijnen als `[onleesbaar]`.
- De overgezette tekst draagt het label "AI-overzetting — na te kijken" en staat naast de foto, tot de behandelaar bevestigt.
- Een niet-bevestigde overzetting staat niet op de tijdlijn en kan niet gebruikt worden in een verslag. De behandelaar kan ze ook weggooien.
- De foto's blijven na bevestiging bij de bron bewaard.

### Gegevens over derden

- Elke bron kan gemarkeerd worden als "bevat gegevens over derden". De markering is op de tijdlijn zichtbaar en kan altijd weer weggehaald worden.
- Wat de markering betekent voor verslagen, staat in de PRD van het verslag.

### Tijdlijn bekijken

- De tijdlijn toont alle bevestigde bronnen van één cliënt, de nieuwste bovenaan.
- De behandelaar kan filteren op type bron en op periode, en zoeken op een woord in de tekst van de bronnen.
- Bij elke bron zijn het type, de datum, de manier van invoer en de datum van de laatste wijziging zichtbaar.

### Bronnen wijzigen en verwijderen

- De behandelaar kan de tekst, het type, de datum en de markering van een bron wijzigen.
- Een bron kan alleen verwijderd worden zolang ze in geen enkel goedgekeurd verslag gebruikt is. Zo kan een bron die bij de verkeerde cliënt terechtkwam, weggehaald worden.

### Archiveren

- Een gearchiveerde cliënt verdwijnt uit de lijst met actieve cliënten, maar blijft vindbaar via de filter "gearchiveerd".
- Een gearchiveerd dossier kan bekeken worden, maar niet aangevuld, tot de behandelaar het uit het archief haalt.
- De datum van het laatste contact is de datum van de recentste sessienotitie.
- Een cliënt met bronnen of verslagen kan niet verwijderd worden. Een cliënt zonder bronnen en zonder verslagen wel, bijvoorbeeld als hij per vergissing werd aangemaakt.

## AI en privacy

- **AI**: zet een foto van handgeschreven notities letterlijk om naar tekst, alleen met toestemming en na de melding. Het resultaat is gelabeld en staat pas na bevestiging door de behandelaar in het dossier. Geen andere AI in deze feature.
- **Gegevens**: identificatiegegevens van de cliënt (naam, geboortedatum, optioneel rijksregisternummer), namen van betrokken personen, en gezondheidsgegevens in de bronnen, ook over derden.
- **Bescherming**: toegang alleen via de behandelrelatie. Toestemming voor AI-verwerking, afgestemd op de keuzebekwaamheid. Een foto is het enige dat onbewerkt naar de Europese AI-dienst gaat, en de behandelaar ziet dat vooraf. Gegevens over derden zijn markeerbaar met het oog op het inzagerecht. Dossiers worden gearchiveerd, nooit verwijderd, zodra er bronnen zijn (bewaarplicht van minstens 30 jaar).

## Succescijfers

Streefwaarden zijn hypotheses die we op M3 bevestigen. We meten ze in de pilot op fictieve dossiers, en de letterlijkheid van het overzetten op een vaste reeks testfoto's.

| Laag       | Wat we meten                                                                                                                              | Streefwaarde        |
| :--------- | :---------------------------------------------------------------------------------------------------------------------------------------- | :------------------ |
| Tijdswinst | Tijd om een handgeschreven sessienotitie op de tijdlijn te krijgen (van foto tot bevestigd), tegenover uittypen (vandaag 10 à 15 minuten) | Hoogstens 3 minuten |
| Kwaliteit  | Deel van de woorden in een overzetting dat de behandelaar moet verbeteren                                                                 | Hoogstens 10%       |
| Veiligheid | Overzettingen waarin de AI tekst toevoegt of herformuleert, op de testfoto's                                                              | 0                   |
| Adoptie    | Pilotgebruikers die minstens één bron via een foto van handschrift toevoegen                                                              | Minstens 3 van de 5 |

## Buiten scope

- **Kort dictee na de sessie**: volgt na M4.
- **Een doorstuuradres voor mails**: veel werk en extra veiligheidsrisico; plakken dekt de meeste nood.
- **Live opname van sessies**: productbrede non-goal.
- **Notities laten uitwerken of aanvullen door AI**: productbrede non-goal; bronnen blijven zoals de behandelaar ze schreef.
- **Derden markeren per passage in plaats van per bron**: volgt na M4. Tot dan kan een gevoelige passage als aparte bron opgeslagen worden.
- **Therapeutische exceptie en inzage-export**: volgen na M4 in een eigen PRD.
- **Vragenlijsten die de cliënt vooraf zelf invult, en het overnemen van personalia uit andere tools**: geen deel van het kernmoment.
- **Een volledige wijzigingshistoriek per bron**: in M4 tonen we alleen de datum van de laatste wijziging.
- **Dossiers definitief verwijderen na de bewaartermijn**: pas relevant over 30 jaar.

## Open vragen

- Hoeveel foto's en hoe grote bestanden laten we per bron toe?
- Telt alleen een sessienotitie als laatste contact, of ook een mail of telefoonnotitie?
- Vraagt de Kwaliteitswet een volledige historiek van wijzigingen aan sessienotities?
- Moet de behandelaar bij de keuzebekwaamheid een korte motivering noteren?
- Willen behandelaars het rijksregisternummer echt in dit product bewaren, of houden ze dat in hun dossierpakket?
