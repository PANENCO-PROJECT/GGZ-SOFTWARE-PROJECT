---
name: vlaamse-ggz-domein
description: >-
  Domeinkennis over Vlaamse (multidisciplinaire) GGZ-groepspraktijken (klinisch psychologen,
  klinisch orthopedagogen en praktijkcoördinatoren), met verdieping op dossieropbouw,
  sessienotities, longitudinale synthese, terugkoppeling en externe/diagnostische verslaggeving.
  Gebruik deze skill bij het schrijven of reviewen van PRD's, user stories, Prisma-datamodellen,
  business logic, UI-teksten, AI-prompts, privacy-/rolregels en synthetische testdata.
---

# Vlaamse GGZ Domeinkennis (Groepspraktijken)

Deze skill leert de coding agent de klinische, juridische en organisatorische realiteit van **Vlaamse zelfstandige GGZ-groepspraktijken** (indicatief 4–25 behandelaren), zodat code, datamodel, UI en AI-features aansluiten bij het echte werkveld zonder Amerikaanse aannames of juridische fouten.

> **Geen overlap met technische regels:** Algemene stack- en codeconventies (Next.js, NestJS, Prisma, Zod, Tailwind, testing) staan in `.claude/rules/`. Deze skill voegt uitsluitend **zorgdomeinregels, Vlaamse terminologie en compliance-grenzen** toe.

---

## 1. Doelgroep & praktijkrealiteit

### Gebruikersrollen binnen een Vlaamse groepspraktijk

| Rol (NL)                       | Code-term (`GLOSSARY.md`) | Kernverantwoordelijkheid & toegangsgrens                                                                                                                                          |
| :----------------------------- | :------------------------ | :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Klinisch psycholoog**        | `ClinicalPsychologist`    | WUG-erkend zorgverlener (visum + erkenning + ComPsy); eigen behandelrelatie, dossierplicht, beroepsgeheim.                                                                        |
| **Klinisch orthopedagoog**     | `ClinicalOrthopedagogue`  | WUG-erkend zorgverlener (visum + erkenning); vaak sterke focus op kinderen/jongeren, context/ouders, diagnostiek & scholen.                                                       |
| **Consulent-psychiater**       | `ConsultantPsychiatrist`  | Arts; medische/psychiatrische diagnostiek, medicatie, MDT-validatie voor VAPH.                                                                                                    |
| **Praktijkcoördinator**        | `PracticeCoordinator`     | Beheert aanmeldingen, wachtlijst, ruimtes/planning en praktijkorganisatie. **Heeft géén automatisch inzicht in cliëntinhoud** van collega's zonder behandelrelatie.               |
| **Administratief medewerker**  | `AdministrativeAssistant` | Ondersteunt agenda, aanmeldingen en facturatie; ziet uitsluitend administratieve velden, nooit klinische sessie-inhoud.                                                           |
| **Niet-WUG behandelaar/coach** | `NonWugPractitioner`      | Bv. loopbaanbegeleider of coach in een multidisciplinaire praktijk; valt **niet** onder het medisch beroepsgeheim (art. 458 Sw.) en deelt dus niet automatisch medische dossiers. |

> **Schema v1 kent enkel:** een `PracticeMembership` met de vlaggen `isPractitioner` (behandelaar, met `Profession` `CLINICAL_PSYCHOLOGIST` of `CLINICAL_ORTHOPEDAGOGUE`) en `isPracticeAdmin` (praktijkbeheerder: beheert accounts, ziet geen cliënten). De andere rollen hierboven zijn domeintaal voor latere fasen. Zie de skill `data-model-conventions`.

### Organisatorische kernpatronen uit het Vlaamse werkveld

- **Hoge autonomie per behandelaar:** In Vlaamse groepspraktijken werken behandelaren meestal als zelfstandigen. Vaak kiest elke collega eigen tools; software wordt dus zelden top-down opgelegd en moet ook laagdrempelig per individuele behandelaar én in team werken.
- **Hybride toollandschap:** Vrijwel elke behandelaar combineert meerdere middelen naast elkaar (bv. papier/kladblok of reMarkable tijdens de sessie + Word voor externe verslagen + e-mail/SMS + eventueel een EPD zoals QIT Online, Mediris, Crossuite of InnoPsy, en een aparte agenda zoals Outlook/Google/Rosa).
- **Hoofdknelpunt (primaire focus):** Niet zozeer één losse sessiesamenvatting, maar het **overzicht bewaken over de tijd heen** (_longitudinale dossieropbouw_, _probleemsamenhang / case-formulation_), losse notities en e-mailverkeer chronologisch samenbrengen, en zonder eindeloos puzzelwerk **gerichte verslagen en terugkoppelingen** opstellen op maat van specifieke ontvangers (huisarts, ouders/cliënt, school/CLB, FOD, VAPH, Agentschap Opgroeien).

---

## 2. Harde domeinregels & absolute "no-go's"

Elke feature, datamodel-keuze, UI-flow en AI-prompt **moet** onderstaande regels respecteren:

1. **Human-in-the-Loop & MDR-grens (geen medisch hulpmiddel):**
   - AI ondersteunt uitsluitend **administratief en tekstueel** (structureren, samenvatten, conceptverslagen voorbereiden, bronsynthese).
   - AI stelt **nooit** zelfstandig een diagnose (geen DSM-5-TR-classificatie beslissen), kent geen klinische risicoscores/triage-eindbeslissingen toe en past geen emotieherkenning toe op stem/gezicht.
   - AI verstuurt **nooit** autonoom e-mails, berichten, afspraakvoorstellen of verslagen naar cliënten, ouders of verwijzers. Elke externe actie vereist expliciete controle en goedkeuring door de behandelaar.
2. **Evidence-grounding & behoud van klinische nuance:**
   - Elke AI-samenvatting of conceptparagraaf moet **traceerbaar** blijven naar onderliggende bronnen (sessiedatum, notitie, bijlage of vragenlijst) zodat de behandelaar hallucinaties direct herkent.
   - AI-concepten moeten altijd **bewerkbaar** én **iteratief bijstuurbaar** zijn (toon, lengte, doelgroep, structuur/titels).
   - **Nooit** ongevraagd klinische of diagnostische nuance wegsnijden: bij uitgebreide diagnostische verslagen blijft volledigheid cruciaal; gebruik consistente benaming (nooit door elkaar `"cliënt"` en de voornaam in één verslag).
3. **Wettelijk inzagerecht (Wet Patiëntenrechten 2024 & Kwaliteitswet):**
   - **Cruciaal (gewijzigd sinds 4 maart 2024):** De oude uitzondering voor _"persoonlijke notities"_ buiten het inzagerecht is in België **geschrapt** (bevestigd door het Grondwettelijk Hof in 2025). Bouw **nooit** een feature die beweert dat _"persoonlijke werkaantekeningen wettelijk onzichtbaar zijn bij inzage"_.
   - Ondersteun in datamodel en export wél de drie echte wettelijke beschermingsmechanismen:
     1. **Gegevens over derden** (`TimelineEntry.containsThirdPartyData`): expliciet markeerbaar zodat uitspraken van/over derden (bv. ex-partner bij echtscheiding) afgeschermd worden bij inzage.
     2. **Therapeutische exceptie** (`therapeuticException`, latere fase: niet in schema v1, zie ADR 0002): tijdelijk en gemotiveerd markeerbaar om specifieke passages bij inzage te doseren/af te schermen bij klaarblijkelijk ernstig nadeel voor de cliënt.
     3. **Keuzebekwaamheid van minderjarigen** (`minorCompetence`): onderscheid tussen keuzebekwame minderjarige (zelfstandig inzagerecht) en niet-keuzebekwame minderjarige (vertegenwoordiging door ouders met gezamenlijk gezag).
   - Bewaartermijn patiëntendossier (Kwaliteitswet art. 35): **minstens 30 jaar en maximaal 50 jaar** na het laatste contact (nooit hard-deleten na kortere termijn).
4. **Beroepsgeheim & strikte toegangscontrole (art. 458 Sw. + GDPR art. 9):**
   - Standaard ziet een behandelaar **enkel de dossiers van eigen cliënten** (behandelrelatie). Delen binnen de groepspraktijk gebeurt enkel expliciet bij gedeelde zorg (`sharedCareConsent`, latere fase: niet in schema v1) en uitsluitend met collega's gebonden door het beroepsgeheim.
   - Gezondheidsgegevens vallen onder GDPR art. 9: **pre-anonimisering (PII-scrubbing)** vóór elke externe LLM-aanroep, Europese enterprise-endpoints met **Zero Data Retention / No-Training**, en expliciete geïnformeerde toestemming vóór elke audio-opname of AI-verwerking (audio na transcriptie direct wissen).
   - **Geen echte cliëntdata in code, tests of demo's:** werk uitsluitend met 100% synthetische Vlaamse dummy-data.
5. **EU AI Act transparantie (art. 50):**
   - Label elk AI-gegenereerd concept duidelijk in de UI als _AI-concept — na te kijken door behandelaar_ en log AI-acties (promptversie, model, tijdstip, validatiestatus) voor auditbaarheid.

---

## 3. Verdiepende referenties (lees gericht op basis van je taak)

Laad onderstaande bestanden **on-demand** zodat de context scherp en licht blijft:

| Wanneer je werkt aan...                                                                                                                                                                          | Lees eerst                                                                                 |
| :----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :----------------------------------------------------------------------------------------- |
| Wetgeving, WUG-statuten, inzagerecht (2024), bewaartermijnen, beroepsgeheim, GDPR, EU AI Act of MDR-grenzen                                                                                      | [references/wetgeving-en-compliance.md](./references/wetgeving-en-compliance.md)           |
| User flows, schermen, intake/RIZIV Functioneel Bilan, longitudinale dossieropbouw, externe verslagtemplates (huisarts, CLB/Prodia, VAPH/KCD, Opgroeien, FOD) of integratie met Vlaamse pakketten | [references/workflows-en-rapportage.md](./references/workflows-en-rapportage.md)           |
| UI-teksten, AI-promptontwerp, tone of voice per ontvanger, verboden termen of realistische Vlaamse dummy-/seed-data                                                                              | [references/synthetische-data-en-ui-taal.md](./references/synthetische-data-en-ui-taal.md) |
| Naamgeving van Prisma-modellen, TypeScript-types, API-endpoints, testcases of UI-labels                                                                                                          | `GLOSSARY.md` (in de project-root)                                                         |
| Wat de tabellen betekenen, toegangsregels in queries, schemawijzigingen en migraties                                                                                                             | de skill `data-model-conventions`                                                          |

---

## 4. Verplichte kwaliteitschecklist vóór oplevering

Controleer bij elke PRD, schema-wijziging, UI-pagina, AI-prompt of seed-script:

- [ ] **Vlaamse GGZ-terminologie:** Alle UI-labels en outputteksten gebruiken correcte Vlaamse termen uit `GLOSSARY.md` (geen Amerikaanse termen zoals _HIPAA_, _SSN_, _copay_ of _insurance claim_).
- [ ] **Geen misleidende juridische claims:** Geen "verborgen persoonlijke notities buiten inzagerecht"; wél ondersteuning voor _derdengegevens_, _therapeutische exceptie_, _toestemming_ en 30-jaar bewaarlogica waar relevant.
- [ ] **Rol- en behandelrelatie-isolatie:** Praktijkcoördinatoren, administratief medewerkers en niet-betrokken collega's krijgen nooit zomaar leesrechten op klinische sessienotities.
- [ ] **Human-in-the-Loop gewaarborgd:** AI maakt uitsluitend bewerkbare concepten met duidelijke _AI-concept_-aanduiding en bronkoppeling; nul autonome diagnoses of verzendingen.
- [ ] **Ontvanger-specifieke toon & dataminimalisatie:** Externe verslagen tonen per ontvanger (huisarts vs. ouders vs. school/CLB vs. FOD/VAPH/Opgroeien) enkel relevante informatie in de juiste toon.
- [ ] **100% synthetische data:** Alle voorbeelden, fixtures en `seed.ts`-records zijn volledig fictief en vrij van echte cliënt- of respondentgegevens.
