# Wetgeving & Compliance — Vlaamse GGZ-groepspraktijken (België)

Dit naslagwerk vat het actuele juridische en deontologische kader (2024–2026) samen voor softwareontwikkeling voor klinisch psychologen en klinisch orthopedagogen in Vlaanderen.

---

## 1. Beroepsstatuut & WUG (Wet van 10 mei 2015)

Klinisch psychologen en klinisch orthopedagogen zijn erkende gezondheidszorgbeoefenaars onder de **WUG** (Wet betreffende de uitoefening van de gezondheidszorgberoepen):

| Verplichting / instantie          | Wie reikt uit?                | Betekenis voor de praktijk & software                                                                                                                         |
| :-------------------------------- | :---------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| **Erkenning**                     | Vlaams Departement Zorg       | Bevestigt dat het masterdiploma voldoet aan de wettelijke vereisten.                                                                                          |
| **Visum** (_license to practice_) | FOD Volksgezondheid           | Wettelijke toelating om het gezondheidszorgberoep uit te oefenen (automatisch gekoppeld na erkenning). Optioneel profielveld voor behandelaar (`visaNumber`). |
| **ComPsy-registratie**            | Federale Psychologencommissie | Wettelijke titelbescherming van "psycholoog" + erkenningsnummer; vereist voor o.a. RIZIV-conventie (`compsyNumber`).                                          |
| **RIZIV-nummer**                  | RIZIV                         | Nodig voor geconventioneerde ELP/GPZ-zorg en officiële attesten (`rizivNumber`).                                                                              |

### Gevolg voor multidisciplinaire groepspraktijken

Binnen één groepspraktijk werken vaak zowel **WUG-zorgverleners** (klinisch psycholoog, klinisch orthopedagoog, psychiater, logopedist, diëtist) als **niet-WUG-collega's** (bv. loopbaanbegeleider, niet-erkende coach/counselor).

- **WUG-zorgverleners** zijn wettelijk verplicht een patiëntendossier bij te houden en gebonden door art. 458 Sw.
- **Niet-WUG-collega's** vallen **niet** onder het medisch beroepsgeheim en mogen dus nooit automatisch toegang krijgen tot medische/psychologische dossiers van WUG-collega's.

---

## 2. Patiëntendossier: Kwaliteitswet (2019) & Herziene Wet Patiëntenrechten (2024)

### Kwaliteitswet (Wet van 22 april 2019)

- **Art. 33 — Verplichte minimale inhoud van het patiëntendossier:**
  1. Identificatiegegevens patiënt (incl. **INSZ / rijksregisternummer**) en contactgegevens.
  2. Gegevens van de behandelende zorgverlener, huisarts en eventuele verwijzers.
  3. Aanmeldingsreden / hulpvraag en relevante (ontwikkelings)anamnese.
  4. Chronologische sessienotities, behandeldoelen, evolutie en tussentijdse evaluaties.
  5. Testresultaten, verslagen van multidisciplinair overleg (MDO), verwijsbrieven, attesten en externe adviezen.
- **Art. 35 — Bewaartermijn:**
  - Het patiëntendossier moet **minimaal 30 jaar en maximaal 50 jaar** bewaard worden vanaf het laatste patiëntencontact.
  - **Software-implicatie:** Gebruik archivering (`archivedAt` / soft-retention) i.p.v. harde verwijdering; voorzie langetermijn-terugvindbaarheid wanneer cliënten na enkele jaren opnieuw opstarten, en exporteerbaarheid van het volledige dossier als de praktijk stopt met de software.

### Herziene Wet Patiëntenrechten (in werking sinds 4 maart 2024; bevestigd Grondwettelijk Hof 2025)

> [!IMPORTANT]
> **Schrapping van "persoonlijke notities":** Onder de oude wet (2002) vielen persoonlijke notities van de psycholoog buiten het rechtstreekse inzagerecht. Sinds **4 maart 2024** is deze uitzondering in art. 9 **uitdrukkelijk geschrapt**. Alle notities in het kader van de zorgverlening maken integraal deel uit van het patiëntendossier en vallen in principe onder het **rechtstreekse inzagerecht en recht op afschrift**.

**Concrete implicaties voor datamodel, UI en AI-formulering:**

1. **Geen valse belofte van "verborgen notities":** Noem kladnotities of interne werkteksten nooit "juridisch afgeschermde persoonlijke notities". Help de behandelaar juist om **professioneel, feitelijk en transparant ("inzage-klaar")** te formuleren.
2. **Wél wettelijk afschermbaar — Gegevens over derden (`containsThirdPartyData`):**
   - Uitspraken van of vertrouwelijke informatie over derden (bv. een ex-partner, broer/zus, leerkracht of ander gezinslid) vallen onder de privacybescherming van derden en worden **uitgesloten** bij inzage door een andere partij.
   - Voorzie een expliciete markering op notitie- of paragraafniveau zodat een inzage-export deze fragmenten kan uitfilteren of redigeren.
3. **Wél wettelijk afschermbaar — Therapeutische exceptie (`therapeuticException`, latere fase: niet in schema v1):**
   - Enkel toepasbaar wanneer rechtstreekse kennisname een **klaarblijkelijk ernstig nadeel voor de gezondheid** van de cliënt zou veroorzaken.
   - Moet **tijdelijk en schriftelijk gemotiveerd** worden in het dossier (`reason`, `appliedAt`, `reviewDate`); ondersteun gedoseerde/gefaseerde vrijgave bij inzage.
4. **Minderjarigen & gescheiden ouders:**
   - **Keuzebekwame minderjarige** (beoordeeld door de behandelaar op basis van leeftijd en onderscheidingsvermogen): oefent het inzagerecht **zelfstandig** uit; ouders hebben géén automatisch inzagerecht zonder toestemming van de jongere.
   - **Niet-keuzebekwame minderjarige:** beide ouders met gezamenlijk ouderlijk gezag treden op als wettelijk vertegenwoordiger en hebben in principe inzagerecht — **behalve** voor gegevens die uitsluitend betrekking hebben op de andere ouder/derden of onder de therapeutische exceptie vallen.

---

## 3. Beroepsgeheim & Gedeeld Beroepsgeheim (Art. 458 Strafwetboek)

Elke WUG-behandelaar is strafrechtelijk gebonden door het beroepsgeheim. Informatie delen mag enkel onder strikte voorwaarden:

1. **Gedeelde zorgcontext:** De ontvanger is effectief betrokken bij de zorg voor dezelfde cliënt (bv. huisarts, consulent-psychiater of co-behandelaar).
2. **Geïnformeerde toestemming (`informedConsent`):** De cliënt (of wettelijke vertegenwoordiger) stemt expliciet in met het delen — leg toestemming per ontvanger/doel vast.
3. **Beroepsgeheim aan beide kanten:** Bij uitwisseling met niet-beroepsgeheimhouders (bv. leerkracht of school) geldt extra voorzichtigheid en strikte toestemming.
4. **Minimalisatieprincipe (need-to-know):** Deel uitsluitend wat noodzakelijk is voor de specifieke vraag (bv. huisarts krijgt beknopte klinische samenvatting, géén volledige sessietranscripties).
5. **Praktijkcoördinator zonder behandelrelatie:** Heeft geen recht op inzage in cliëntdossiers of zelfs geen zicht op wie bij wie in behandeling is, tenzij strikt noodzakelijk en gedekt door praktijkafspraken voor aanmelding/planning.

---

## 4. GDPR (Art. 9), EU AI Act (2024/1689) & MDR (2017/745)

### GDPR & Gezondheidsgegevens

- **Rechtsgrond:** Gezondheidsgegevens zijn bijzondere categorieën (art. 9(1) GDPR). Verwerking voor zorgverlening steunt op **art. 9(2)(h)** (verstrekken van gezondheidszorg onder beroepsgeheim), aangevuld met **expliciete geïnformeerde toestemming** voor optionele AI-stappen zoals audio-opname/transcriptie.
- **Technische waarborgen (Privacy-by-Design):**
  - **Pre-anonimisering (PII-scrubbing)** vóór LLM-verwerking: vervang namen (cliënt, ouders, school), geboortedata, adressen, telefoonnummers, e-mails en INSZ door vaste placeholders (bv. `[CLIËNT]`, `[OUDER_1]`, `[SCHOOL]`), en herstel die enkel lokaal na de AI-response.
  - **EU/EEA-dataresidentie & DPA (art. 28):** Verwerking uitsluitend op Europese enterprise-endpoints met contractuele **Zero Data Retention** en **No-Training**-clausule.
  - **Audio-hygiëne:** Indien spraakopname gebruikt wordt, sla ruwe audio niet permanent op maar wis het bestand direct na transcriptie (enkel de gevalideerde tekst blijft in het dossier).
  - **DPIA (art. 35):** Verplicht bij grootschalige AI-verwerking van gezondheidsgegevens (te documenteren in PRD/architectuur).

### MDR (EU 2017/745) & MDCG 2019-11 — De grens van medisch hulpmiddel (SaMD/MDSW)

| Toegestaan (administratieve/tekstuele ondersteuning — géén MDSW)                                    | Verboden zonder CE-markering (risico op MDR Klasse IIa/IIb + Hoog-risico AI) |
| :-------------------------------------------------------------------------------------------------- | :--------------------------------------------------------------------------- |
| Transcriberen, structureren en samenvatten van eigen notities van de behandelaar                    | Autonoom een DSM-5-TR-diagnose voorstellen of classificeren                  |
| Bestaande feiten/testscores herordenen in een door de behandelaar gekozen verslagsjabloon           | Zelfstandig symptoomernst, suïciderisico of urgentie berekenen/scoren        |
| Conceptbrieven voorstellen op basis van geselecteerde bronnen met volledige menselijke eindredactie | Automatisch beslissen over intake-uitsluiting of behandeltoewijzing          |
| Consistente opmaak, taalaanpassing (bv. toegankelijke taal voor ouders) en bronverwijzingen tonen   | Behandeladviezen als bindend klinisch voorschrift presenteren                |

### EU AI Act (Verordening 2024/1689)

- **Art. 50 — Transparantieplicht:**
  - Markeer AI-gegenereerde conceptverslagen en samenvattingen duidelijk in de UI en metadata (bv. `isAiDraft: true`, `reviewedByPractitionerAt`) tot de behandelaar de tekst inhoudelijk valideert.
  - Als een cliënt ooit rechtstreeks met een AI-component interacteert (bv. slimme aanmeldhulp), moet dit vooraf expliciet gemeld worden.
- **Emotieherkenning (art. 5(1)(f) & art. 50(3)):** Bouw **geen** emotieherkenning, stem-sentimentanalyse of gedragsprofilering in; dit triggert zware hoog-risico- en transparantieplichten en stuit op zware weerstand in de GGZ.
- **Art. 14 — Menselijk toezicht & tegengaan van _automation bias_:** Toon bij elk AI-concept expliciet de bronsessies/passages en verplicht een actieve beoordelingsstap ("Nakijken & goedkeuren") vóór opslaan in het formele dossier of export.
