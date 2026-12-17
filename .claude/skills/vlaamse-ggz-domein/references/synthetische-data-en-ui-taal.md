# Synthetische Data, Tone of Voice & UI-taalrichtlijnen

Gebruik deze richtlijnen telkens wanneer je UI-copy, AI-systeemprompts, verslagtemplates, testfixtures of database seed-scripts (`prisma/seed.ts`) schrijft.

---

## 1. Tone of voice per ontvanger & documenttype

AI-prompts moeten altijd expliciet de **doelgroep (`recipientType`)** meekrijgen en daar hun taalregister, detailniveau en privacyfilter op afstemmen:

| Outputtype / ontvanger                                                           | Gewenste toon & stijl                                                              | Wat wél opnemen                                                                                                     | Wat níét opnemen                                                                                                          |
| :------------------------------------------------------------------------------- | :--------------------------------------------------------------------------------- | :------------------------------------------------------------------------------------------------------------------ | :------------------------------------------------------------------------------------------------------------------------ |
| **Interne sessienotitie** (`SessionNote`)                                        | Feitelijk, beknopt, professioneel en **inzage-klaar** (Wet Patiëntenrechten 2024). | Datum, sessienummer, besproken thema's, observaties, werkpunten, concrete afspraken/to-do's.                        | Subjectieve waardeoordelen, schimpnamen, onnodige details over derden (of expliciet taggen als `containsThirdPartyData`). |
| **Probleemsamenhang / Casusconceptualisatie** (`CaseFormulation`)                | Gestructureerd, analytisch, neutraal en brongebonden.                              | Hulpvraag, uitlokkende/instandhoudende factoren, sterktes, behaalde & lopende behandeldoelen met sessiereferenties. | Ononderbouwde conclusies of nieuwe klachten die niet in de bronnotities staan.                                            |
| **Terugkoppeling huisarts** (`FeedbackLetter — GP`)                              | Bondig, zakelijk-klinisch, collegiaal.                                             | Startdatum, aard van de begeleiding, globale evolutie, relevante medische/contextuele aandachtspunten, vervolgplan. | Intieme therapiesessie-details, ruwe citaten over familieleden, ongevraagde neveninfo (schendt gedeeld beroepsgeheim).    |
| **Evolutie- / eindverslag ouders of cliënt** (`ProgressReport — Client/Parents`) | Warm, menselijk, helder en respectvol Nederlands (B1/B2-niveau).                   | Concrete vooruitgang, sterktes, begrijpelijke uitleg van knelpunten, haalbare tips voor thuis.                      | Kil diagnostisch jargon zonder uitleg, inconsistent schakelen tussen `"cliënt"` en de voornaam.                           |
| **Advies school / CLB** (`SchoolAdvice — HGD/Prodia`)                            | Constructief, handelingsgericht en praktisch.                                      | Onderwijsbehoeften, wat helpt in de klas, afstemming op leerdoelen, sterktes van de leerling.                       | Medische voorgeschiedenis, gezinsconflicten/echtscheidingsdetails, officiële GC-/IAC-beslissingen (enkel CLB is bevoegd). |
| **Formeel aanvraagverslag** (`OfficialReport — FOD / VAPH / Opgroeien`)          | Formeel, zorgvuldig onderbouwd, exact volgens de rubrieken van de instantie.       | Feitelijke voorbeelden per criterium, tijdslijn, gestandaardiseerde test- en observatiebronnen.                     | Speculatieve inschattingen zonder bronverwijzing; eigenhandig inkorten van vereiste diagnostische onderbouwing.           |

---

## 2. Verplichte AI-promptregels (anti-hallucinatie & consistentie)

Neem deze vaste principes op in elke prompt die klinische teksten verwerkt of genereert:

1. **Strikt brongebonden:** _"Gebruik uitsluitend feiten die expliciet voorkomen in de meegeleverde bronnen. Vul ontbrekende informatie nooit zelf aan; markeer hiaten met `[Aan te vullen door behandelaar]`."_
2. **Consistente aanspreking:** Leg vóór generatie vast of het verslag de voornaam (of placeholder `[VOORNAAM]`) gebruikt, en verbied het willekeurig afwisselen met `"de cliënt"` / `"patiënt"`.
3. **Geen diagnostische uitspraken door AI:** Gebruik voorzichtige, professionele formuleringen (bv. _"In de sessies en vragenlijsten komen signalen naar voren die wijzen op..."_) — nooit _"Op basis van de gegevens heeft de cliënt de diagnose X."_
4. **Iteratieve bijsturing ondersteunen:** Ontwerp prompts en UI zo dat de behandelaar gericht kan bijsturen (bv. _"maak paragraaf 2 warmer voor ouders"_, _"kort in tot max. een halve pagina voor de huisarts"_, _"gebruik mijn vaste rubrieken"_).
5. **PII-placeholders respecteren:** Prompts werken op gepseudonimiseerde invoer (`[CLIËNT]`, `[OUDER_1]`, `[SCHOOL]`, `[HUISARTS]`) en mogen placeholders nooit wijzigen of verwijderen zodat lokale de-pseudonimisering foutloos werkt.

---

## 3. Verboden termen & Amerikaanse anti-patronen

Vermijd deze veelvoorkomende AI-fouten in UI-teksten, schema's en documentatie:

| Vermijd (VS / fout / juridisch onjuist)                | Gebruik in Vlaanderen (NL)                                                                    |
| :----------------------------------------------------- | :-------------------------------------------------------------------------------------------- |
| `HIPAA`, `PHI compliance`                              | `GDPR (art. 9)`, `Kwaliteitswet`, `Beroepsgeheim (art. 458 Sw.)`                              |
| `SSN` / `Social Security Number`                       | `INSZ` / `Rijksregisternummer` _(enkel synthetisch in dev/test!)_                             |
| `Insurance claim`, `Copay`, `CPT billing code`         | `Mutualiteitsattest`, `Remgeld` / `ELP/GPZ-conventie (RIZIV)`                                 |
| `Hidden personal notes (exempt from patient access)`   | `Interne werknotitie (inzageplichtig)` + vlaggen `Derdengegevens` / `Therapeutische exceptie` |
| `AI Diagnosis` / `Risk Score` / `Auto-triage decision` | `AI-conceptsamenvatting (ter validatie)` / `Aandachtspunten voor behandelaar`                 |
| `School IEP issued by therapist`                       | `Handelingsgericht klasadvies (input voor school & CLB)`                                      |
| `John Doe`, `Jane Smith`, `123 Main St, NY`            | Volledig fictieve Vlaamse voorbeelden (zie §4)                                                |

---

## 4. Richtlijnen voor 100% synthetische Vlaamse dummy-data

Gebruik **nooit** echte namen van cliënten, respondenten, teamleden of bestaande praktijken. Gebruik onderstaande sjablonen als basis voor `prisma/seed.ts`, geautomatiseerde tests en demo-omgevingen:

### Synthetische praktijk & team (fictief)

- **Praktijk:** `Groepspraktijk De Linden (Demo)` — `Kerkstraat 14, 3000 Leuven` _(fictief adres)_
- **Praktijkcoördinator / Klinisch psycholoog:** `Sofie Vermeulen` (`visum: 990001-DEMO`, `compsy: 9900001`, rol: `PracticeCoordinator` + `ClinicalPsychologist`; in schema v1 `isPractitioner` + `isPracticeAdmin`)
- **Klinisch orthopedagoog:** `Dries Van den Berg` (`visum: 990002-DEMO`, rol: `ClinicalOrthopedagogue`)
- **Klinisch psycholoog (volwassenen, ELP-geconventioneerd):** `Nora Claes` (`visum: 990003-DEMO`, `riziv: 7-99001-00-000`, rol: `ClinicalPsychologist`)
- **Administratief medewerker:** `Annelies De Vries` (rol: `AdministrativeAssistant`; in schema v1 een account met enkel `isPracticeAdmin` — geen toegang tot klinische notities)

### Synthetische cliëntcasussen (100% fictief)

1. **Casus 1 — Volwassen therapie & huisartsterugkoppeling (ELP/GPZ):**
   - Cliënt: `Karel De Smet` (geb. `1989-04-12`, fictief INSZ `89.04.12-001.00`, woonplaats `Heverlee`)
   - Verwijzer: `dr. Koenraad Maes` (huisarts, fictief)
   - Hulpvraag: Aanhoudende werkgerelateerde uitputting, piekeren en slaapproblemen sinds 6 maanden; opstart ELP-traject met nood aan RIZIV Functioneel Bilan en beknopte terugkoppeling aan huisarts.
2. **Casus 2 — Minderjarige, gescheiden ouders & schooladvies (orthopedagogiek):**
   - Cliënt: `Mila Bogaert` (geb. `2016-09-22`, 10 jaar, `minorCompetence: NOT_COMPETENT`, gezamenlijk ouderlijk gezag, gescheiden ouders)
   - Context: Aandachts- en planningsmoeilijkheden op school, prikkelbaarheid thuis; input uit anamnese, schoolobservatie en vragenlijsten; één notitie bevat gevoelige uitspraken van ouder 1 over ouder 2 (gemarkeerd als `containsThirdPartyData: true`).
   - Gewenste outputs: (a) warm evolutieverslag voor ouders, (b) handelingsgericht klasadvies (HGD/Prodia) als input voor leerkracht & CLB.
3. **Casus 3 — Keuzebekwame jongere (17 jaar, gratis ELP ≤23j):**
   - Cliënt: `Tibo Willems` (geb. `2009-02-15`, 17 jaar, `minorCompetence: COMPETENT`)
   - Context: Faalangst en sociale vermijding in het secundair onderwijs; oefent inzagerecht zelfstandig uit (ouders hebben geen automatische toegang zonder expliciete toestemming).

### Regels voor synthetische velden

- **Fictieve INSZ-nummers:** Gebruik altijd duidelijk ongeldige demo-patronen met `-001.00` of prefix `DEMO-` zodat ze nooit toevallig met een echt rijksregisternummer matchen.
- **Fictieve e-mails & telefoons:** Gebruik uitsluitend `.example` domeinen (bv. `sofie.vermeulen@delinden-demo.example`) en gereserveerde fictieve telefoonreeksen (`+32 16 00 00 01`).
