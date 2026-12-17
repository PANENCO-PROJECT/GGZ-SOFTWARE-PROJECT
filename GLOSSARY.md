# GLOSSARY — Vlaamse GGZ Domein- & Codetaal

Deze begrippenlijst legt de eenduidige mapping vast tussen **Vlaamse GGZ-terminologie** (voor UI, PRD's, verslagen en gebruikerscommunicatie) en **Engelse code-/datamodeltermen** (voor Prisma-modellen, TypeScript-types, API-contracts en tests — ook automatisch gebruikt door `.claude/skills/tdd/SKILL.md`).

---

## 1. Rollen & Organisatie

| Vlaamse term (UI / PRD)     | Code- / datamodelterm                    | Betekenis                                                                                                                                                                                |
| :-------------------------- | :--------------------------------------- | :--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Groepspraktijk              | `Practice`                               | Zelfstandige (multidisciplinaire) GGZ-groepspraktijk (doorgaans 4–25 behandelaren).                                                                                                      |
| Behandelaar                 | `Practitioner`                           | Zorgverlener binnen een praktijk met een directe behandelrelatie met cliënten. In het datamodel: een `PracticeMembership` met `isPractitioner`.                                          |
| Praktijkbeheerder           | `PracticeMembership` (`isPracticeAdmin`) | Beheert de accounts van een praktijk; ziet geen cliënten of klinische inhoud.                                                                                                            |
| Klinisch psycholoog         | `ClinicalPsychologist`                   | WUG-erkende psycholoog met visum (FOD), erkenning (Departement Zorg) en ComPsy-registratie.                                                                                              |
| Klinisch orthopedagoog      | `ClinicalOrthopedagogue`                 | WUG-erkende orthopedagoog met visum en erkenning; vaak gericht op kinderen/jongeren, context en diagnostiek.                                                                             |
| Consulent-psychiater        | `ConsultantPsychiatrist`                 | Arts-specialist betrokken bij diagnostiek, medicatie of MDT-validatie.                                                                                                                   |
| Praktijkcoördinator         | `PracticeCoordinator`                    | Beheert aanmeldingen, wachtlijst en praktijkorganisatie; geen automatisch inzicht in cliëntdossiers van collega's.                                                                       |
| Administratief medewerker   | `PracticeAdmin`                          | Ondersteunt agenda, aanmeldingen en facturatie zonder toegang tot klinische sessie-inhoud.                                                                                               |
| Niet-WUG behandelaar        | `NonWugPractitioner`                     | Collega zonder WUG-gezondheidszorgstatuut (bv. coach/loopbaanbegeleider); valt niet onder art. 458 Sw.                                                                                   |
| Cliënt / Patiënt            | `Client`                                 | Persoon in begeleiding of diagnostisch onderzoek (in Vlaamse GGZ-UI bij voorkeur _cliënt_; in wetgeving _patiënt_).                                                                      |
| Wettelijk vertegenwoordiger | `LegalGuardian`                          | Ouder(s) of voogd met ouderlijk gezag bij een niet-keuzebekwame minderjarige. In het datamodel: een `RelatedPerson` met rol `PARENT` of `GUARDIAN`.                                      |
| Verwijzer                   | `Referrer`                               | Huisarts, arts, CLB, school of andere hulpverlener die een cliënt aanmeldt of terugkoppeling ontvangt. In het datamodel: een `RelatedPerson` met rol `GP`, `SCHOOL` of `OTHER_REFERRER`. |
| Betrokken persoon           | `RelatedPerson`                          | Ouder, voogd, huisarts, school of verwijzer van een cliënt; nodig voor toestemming en om namen te vervangen vóór AI-verwerking.                                                          |

---

## 2. Traject, Dossier & Communicatie

| Vlaamse term (UI / PRD)                   | Code- / datamodelterm | Betekenis                                                                                                                                                                                            |
| :---------------------------------------- | :-------------------- | :--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Aanmelding                                | `IntakeRequest`       | Eerste contactvraag van een nieuwe cliënt of verwijzer vóór toewijzing aan een behandelaar.                                                                                                          |
| Intaketriage                              | `IntakeTriage`        | Beoordeling of hulpvraag past bij de praktijk en welke behandelaar geschikt is (voorkomt intake-mismatch).                                                                                           |
| Wachtlijst                                | `WaitlistEntry`       | Registratie van wachtende aanmeldingen wanneer een praktijk of behandelaar geen onmiddellijke capaciteit heeft.                                                                                      |
| Behandelrelatie                           | `CareRelationship`    | Formele koppeling tussen `Practitioner` en `Client` die toegang tot het dossier rechtvaardigt.                                                                                                       |
| Patiëntendossier                          | `ClientRecord`        | Het volledige, chronologische dossier van een cliënt (bewaartermijn 30–50 jaar onder Kwaliteitswet art. 35).                                                                                         |
| Intake / (Ontwikkelings)anamnese          | `IntakeAssessment`    | Eerste uitgebreide klacht-, context- en ontwikkelingsverkenning bij de start van een traject.                                                                                                        |
| Sessie / Consultatie                      | `Session`             | Individueel of gezins-/groepsgesprek op een bepaalde datum met volgnummer (`sessionNumber`).                                                                                                         |
| Bron / Tijdlijnitem                       | `TimelineEntry`       | Eén bron op de tijdlijn van een cliënt (sessienotitie, mail, sms, telefoonnotitie, document), met datum, manier van invoer en markering voor derdengegevens.                                         |
| Sessienotitie / Sessieverslag             | `SessionNote`         | Gestructureerde notitie bij een sessie; inzageplichtig onderdeel van het patiëntendossier (Wet Patiëntenrechten 2024). In het datamodel: een `TimelineEntry` met type `SESSION_NOTE`.                |
| Extern bericht / Mail-log                 | `ExternalMessage`     | Chronologisch gelogde e-mail, telefoonnotitie of bericht (cliënt, ouder, huisarts, school) gekoppeld aan het dossier. In het datamodel: een `TimelineEntry` met type `EMAIL`, `SMS` of `PHONE_NOTE`. |
| Bijlage                                   | `Attachment`          | Opgeladen Word- of PDF-bestand of foto bij een bron.                                                                                                                                                 |
| Behandeldoel                              | `TreatmentGoal`       | Concreet doel binnen het behandelplan met status (`ACTIVE`, `ACHIEVED`, `REVISED`) voor tussentijdse evaluatie.                                                                                      |
| Probleemsamenhang / Casusconceptualisatie | `CaseFormulation`     | Longitudinaal overzicht van hulpvraag, contextfactoren, patronen, sterktes en evolutie over meerdere sessies heen.                                                                                   |
| Opvolgtaak / Belofte                      | `FollowUpTask`        | Concrete actie die voortvloeit uit een sessie of mail (bv. huisarts bellen, vragenlijst opvolgen, oefening bezorgen).                                                                                |

---

## 3. Verslaggeving, Instanties & Beleidskaders

| Vlaamse term (UI / PRD)                 | Code- / datamodelterm                | Betekenis                                                                                                                                                                                             |
| :-------------------------------------- | :----------------------------------- | :---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Conceptverslag (AI)                     | `ReportDraft`                        | Door AI voorbereid, bewerkbaar concept met bronverwijzingen; nooit definitief zonder validatie. In het datamodel: een `Report` met status `DRAFT`; goedkeuren zet status `APPROVED` met `approvedAt`. |
| Verslagsjabloon                         | `ReportTemplate`                     | Standaard- of eigen sjabloon met rubrieken (`TemplateSection`) voor één type ontvanger (`RecipientType`).                                                                                             |
| Bijsturing                              | `ReportRevision`                     | Vrije instructie van de behandelaar aan de AI, voor het hele verslag of één alinea; kan ongedaan gemaakt worden.                                                                                      |
| Naamgebruik                             | `NamingStyle`                        | Of een verslag de voornaam (`FIRST_NAME`) of "de cliënt" (`CLIENT_LABEL`) gebruikt.                                                                                                                   |
| Evolutieverslag                         | `ProgressReport`                     | Tussentijds of afrondend verslag over het verloop en behaalde doelen (bv. voor ouders, cliënt of verwijzer).                                                                                          |
| Terugkoppelingsbrief                    | `FeedbackLetter`                     | Beknopte brief aan huisarts of verwijzer onder gedeeld beroepsgeheim en geïnformeerde toestemming.                                                                                                    |
| Functioneel Bilan (RIZIV)               | `FunctionalAssessment`               | Biopsychosociaal overzichtsdocument opgesteld na opstart binnen de RIZIV ELP/GPZ-conventie.                                                                                                           |
| ELP / GPZ-conventie                     | `ElpGpzConvention`                   | RIZIV-terugbetalingsregeling voor eerstelijns- (ELP) en gespecialiseerde (GPZ) psychologische zorg (gratis t.e.m. 23 jaar).                                                                           |
| Psychodiagnostisch verslag              | `DiagnosticReport`                   | Uitgebreide integratie van anamnese, observaties en genormeerde testen (WISC-V, WAIS-IV, BRIEF, SRS-2) volgens KCD/DSM-5-TR/ICF.                                                                      |
| Handelingsgericht advies (HGD / Prodia) | `SchoolAdvice`                       | Praktisch klasadvies gericht op onderwijsbehoeften (input voor school en CLB; zonder overbodige medische details).                                                                                    |
| CLB / GC-verslag / IAC-verslag          | `ClbReportType` (`GC`, `IAC`, `OV4`) | Officiële onderwijsverslagen onder het Vlaamse Decreet Leersteun; **uitsluitend het CLB** is bevoegd om deze op te maken.                                                                             |
| KCD / VAPH / MDT                        | `KcdVaphReferral`                    | Kwaliteitscentrum voor Diagnostiek (KCD), Vlaams Agentschap voor Personen met een Handicap (VAPH) en erkend Multidisciplinair Team (MDT) voor officiële VAPH-objectivering (Module A → VTC).          |
| Agentschap Opgroeien                    | `OpgroeienReport`                    | Vlaams agentschap (Kind en Gezin, Jongerenwelzijn, Integrale Jeugdhulp) waarvoor behandelaren intake- en therapieverloopverslagen schrijven.                                                          |
| FOD Sociale Zekerheid                   | `FodDisabilityReport`                | Federale instantie (DG Personen met een Handicap) waarvoor verslagen functionele beperkingen per puntencriterium onderbouwen.                                                                         |
| Mutualiteitsattest                      | `MutualInsuranceCertificate`         | Getuigschrift / aanwezigheidsattest voor gedeeltelijke terugbetaling via de aanvullende verzekering van het ziekenfonds.                                                                              |

---

## 4. Juridische, Privacy- & AI-begrippen

| Vlaamse term (UI / PRD)           | Code- / datamodelterm    | Betekenis                                                                                                                                                        |
| :-------------------------------- | :----------------------- | :--------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| INSZ / Rijksregisternummer        | `NationalRegistryNumber` | Uniek Belgisch identificatienummer (verplicht in patiëntendossier art. 33; in dev/test altijd 100% synthetisch).                                                 |
| Geïnformeerde toestemming         | `InformedConsent`        | Expliciete, traceerbare toestemming per doel (bv. delen met huisarts, audio-opname, AI-verwerking).                                                              |
| Gegevens over derden              | `containsThirdPartyData` | Markering voor uitspraken/info over derden (bv. ex-partner) die afgeschermd blijven bij inzage door een andere partij.                                           |
| Therapeutische exceptie           | `TherapeuticException`   | Tijdelijke, schriftelijk gemotiveerde afscherming van specifieke dossierpassages bij klaarblijkelijk ernstig nadeel voor de cliënt.                              |
| Keuzebekwaamheid (minderjarige)   | `MinorCompetenceStatus`  | Beoordeling (`COMPETENT` / `NOT_COMPETENT`, plus `ADULT` en `NOT_ASSESSED`) of een minderjarige zijn/haar patiëntenrechten en inzagerecht zelfstandig uitoefent. |
| Gedeeld beroepsgeheim             | `SharedSecrecyScope`     | Wettelijke afbakening (art. 458 Sw.) waardoor enkel noodzakelijke info gedeeld wordt binnen gedeelde zorg met toestemming.                                       |
| Pre-anonimisering (PII-scrubbing) | `PiiScrubbing`           | Lokale vervanging van identificerende gegevens door placeholders (`[CLIËNT]`, `[SCHOOL]`) vóór elke externe AI-call.                                             |
| Bronkoppeling (AI)                | `SourceCitation`         | Expliciete referentie van een AI-conceptparagraaf naar de onderliggende sessie, bijlage of vragenlijst (anti-hallucinatie).                                      |
| AI-auditlog                       | `AiAuditLog`             | Registratie van AI-verwerking (model, promptversie, tijdstip, gebruiker, validatiestatus) zonder ruwe PII op te slaan.                                           |
| Promptsjabloon                    | `PromptTemplate`         | Geversioneerde instructie aan het AI-model per actie; elke `AiAuditLog` verwijst naar de gebruikte versie.                                                       |
