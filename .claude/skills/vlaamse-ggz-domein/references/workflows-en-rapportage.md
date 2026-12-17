# Praktijkworkflows, Rapportagekaders & Vlaams Software-ecosysteem

Dit referentiedocument beschrijft de concrete werkprocessen in Vlaamse GGZ-groepspraktijken, de belangrijkste externe rapportage-instanties en de bestaande software waarmee de oplossing moet samenleven of waartegen ze zich onderscheidt.

---

## 1. End-to-end cliënttraject in een Vlaamse groepspraktijk

```text
1. Aanmelding & triage  →  2. Intake & opstart  →  3. Lopende sessies (hybride)
       ↓                                                      ↓
   Wachtlijst /                                 4. Longitudinale dossieropbouw
   toewijzing                                      (overzicht & case-formulation)
                                                              ↓
                                                5. Terugkoppeling & externe verslagen
                                                   (huisarts, ouders, CLB, FOD/VAPH/Opgroeien)
```

### Stap 1 — Aanmelding, intaketriage & wachtlijst
- **Kanalen:** E-mail (algemeen of persoonlijk praktijkadres), webformulier, telefoon, open online agenda of doorverwijzer (huisarts, CLB, school).
- **Fricties uit de praktijk:**
  - Personalia (naam, geboortedatum, INSZ, adres, telefoon, mutualiteit, huisarts) worden vaak versnipperd aangeleverd en in 2–3 systemen dubbel overgetypt (agenda + patiëntendossier + inhoudelijk dossier).
  - Pre-intakevragenlijsten die cliënten zelf vooraf invullen (zoals bij QIT Online) nemen veel kopieerwerk weg.
  - Onvolledige hulpvraag leidt soms tot een **intake-mismatch** (pas na 60–90 min blijkt dat de problematiek niet past bij de praktijk of behandelaar).
  - Binnen groepspraktijken beheert de coördinator vaak aanmeldingen en wachtlijst (soms 6–18+ maanden bij kinderen/jongeren), zonder inzage te willen in verdere sessie-inhoud.

### Stap 2 — Intake, opstart & RIZIV ELP/GPZ-conventie
- **Intake & anamnese:** Uitvragen van hulpvraag, context, ontwikkelingsanamnese (bij kinderen vaak 2–3 uur met ouders), eventuele eerdere verslagen en behandeldoelen.
- **RIZIV ELP/GPZ-conventie (2025–2026):**
  - Eerstelijns (ELP) en gespecialiseerde (GPZ) psychologische zorg via regionale GGZ-netwerken.
  - **Kinderen & jongeren t.e.m. 23 jaar:** volledig **gratis** (geen remgeld; flexibele overlap 15–23 jaar tussen jongeren- en volwassenennetwerk). **24+ jaar:** laag remgeld.
  - Eerste sessie is rechtstreeks toegankelijk (zonder medisch voorschrift).
  - **Functioneel Bilan:** Biopsychosociaal overzichtsdocument opgesteld na de opstart door de geconventioneerde behandelaar (beschrijft gezondheidstoestand, moeilijkheden, sterktes/capaciteiten en medisch-psychosociale context). Dient als communicatie-instrument binnen het netwerk en wordt (mits toestemming) afgestemd met de huisarts.
  - Niet-geconventioneerde zorg: cliënt betaalt rechtstreeks (vaak direct na sessie via Bancontact/QR of op factuur) en krijgt een **mutualiteitsattest** voor gedeeltelijke terugbetaling via de aanvullende verzekering.

### Stap 3 — Lopende sessies & hybride notuleren
- **Werkwijzen tijdens de sessie:** Veel behandelaren kiezen bewust voor **analoge of lichte notities** tijdens het gesprek (papier/kladblok of e-ink tablet zoals reMarkable) om oogcontact en aanwezigheid te bewaren, en typen die pas nadien (10–15 min/sessie of 's avonds) uit in Word of het EPD. Anderen gebruiken korte steekwoorden, of experimenteren met audio-opname/transcriptie.
- **Terugkerende dagelijkse fricties:**
  - Repetitieve opmaak (bv. telkens handmatig `datum + sessienummer` typen, of foto's/scans van papieren tekeningen, probleemsamenhang en testen toevoegen).
  - **Kanaalversnippering:** E-mails en SMS'en van cliënten, ouders of scholen belanden niet automatisch in de chronologische sessielijn (workaround: mail kopiëren naar Word → PDF → uploaden).
  - **Opvolgacties:** Mondelinge beloftes uit sessies ("ik stuur oefening X door", "huisarts bellen", "openstaande vragenlijst checken") en lang niet-geziene cliënten vragen handmatige to-do-opvolging.

### Stap 4 — Longitudinale dossieropbouw & casusconceptualisatie *(kernknelpunt M2)*
- Losse sessiesamenvattingen bestaan al, maar over **maanden of jaren heen** verliezen behandelaren het totaaloverzicht.
- Specifieke behoeften:
  - **Casusconceptualisatie / probleemsamenhang:** Een levend overzicht van klachten, contextfactoren, behandeldoelen (behaald vs. lopend vs. nieuw) en keerpunten over alle sessies, mails en bijlagen heen.
  - **Meerjarige heropstart:** Cliënten keren soms na 2–5 jaar terug; het snel terugvinden en samenvatten van een eerder traject is cruciaal.
  - **Voorbereiding van een sessie of overleg:** Kort, feitelijk overzicht van de laatste sessies, openstaande afspraken en relevante aandachtspunten (zonder dwingende AI-voorschriften).

### Stap 5 — Terugkoppeling & externe verslaggeving (per ontvanger)

| Ontvanger / instantie | Doel & vereiste inhoud | Typische lengte & kenmerken | Verzendkanaal / GDPR-aandachtspunt |
| :--- | :--- | :--- | :--- |
| **Huisarts / verwijzer** | Beknopte terugkoppeling (aanmelding, evolutie, afsluiting, RIZIV Functioneel Bilan) onder **gedeeld beroepsgeheim** + toestemming. | Kort & bondig (½–1 p.); sommige psychologen bellen bewust liever (AI-overzicht dient dan als belvoorbereiding). | **eHealthBox**, **Doctolib Siilo** (niet elke huisarts zit erop), of versleuteld / via cliënt op papier. |
| **Ouders / cliënt** | Toegankelijk evolutie- of eindverslag; heldere uitleg en concrete handvatten zonder kil vakjargon. | 1–4 p. (evolutie/eind) of toegankelijke samenvatting van diagnostiek. | Selectief deelbaar portaal of beveiligde PDF/Word-export. |
| **School & CLB** *(Prodia / HGD / Decreet Leersteun)* | **Handelingsgericht advies** (wat werkt in de klas, onderwijsbehoeften) zonder overbodige medische of privégezinsdetails. **Let op:** enkel het **CLB** stelt het officiële **GC-verslag** (Gemeenschappelijk Curriculum), **IAC-verslag** (Individueel Aangepast Curriculum) of **OV4-verslag** op; een privépraktijk levert input/advies. | Gestructureerd volgens **HGD / Prodia**-logica (sterktes, knelpunten, concrete klasmaatregelen). | **Scholen mogen niet op Doctolib Siilo of eHealthBox** → vaak via ouders (op papier/versleuteld) met expliciete toestemming. |
| **Psychodiagnostiek (KCD / VAPH / arts)** | Uitgebreide integratie van ontwikkelingsanamnese, klasobservaties, vragenlijsten en genormeerde testen (**WISC-V, WAIS-IV, BRIEF, SRS-2**) conform **KCD-richtlijnen** (Kwaliteitscentrum voor Diagnostiek, A+/A-instrumenten) en **DSM-5-TR / ICF**. Voor **VAPH**-budgetten objectivatie door een erkend **MDT** (arts + psycholoog/pedagoog + sociaal werker) → Module A → **VTC**. | Zeer uitgebreid (vaak 15–65 p.); **nooit ongevraagd inkorten of nuanceringsverlies veroorzaken**; bronverwijzing per criterium verplicht. | Beveiligde export naar Word (`.docx`) zodat behandelaar volledig kan nabewerken met eigen sjabloonstructuur. |
| **Agentschap Opgroeien** | Volledig voortgangs-/therapieverslag (intakegegevens + verloop begeleiding) in kader van jeugdhulp / Integrale Jeugdhulp (IJH / A-document). | Gestructureerd chronologisch overzicht uit losse sessies; eigen rubrieken/titels gewenst. | Word/PDF-export na controle behandelaar. |
| **FOD Sociale Zekerheid** *(DG Personen met een Handicap)* | Onderbouwde beschrijving van functionele beperkingen en impact op zelfredzaamheid volgens specifieke **FOD-puntencriteria** (handicap-erkenning / tegemoetkomingen). | Gericht gestructureerd per criterium met concrete feitelijke voorbeelden uit het dossier. | Via cliënt / beveiligde export. |
| **Adviserend arts mutualiteit** *(bv. CM)* | Beknopt medisch-psychologisch attest of evolutieverslag bij arbeidsongeschiktheid of specifieke tegemoetkoming (soms enkel startdatum + sessielijst). | Strikt feitelijk en minimaal (beroepsgeheim). | Op papier via cliënt of eHealthBox. |

---

## 2. Vlaams GGZ-software- & eHealth-ecosysteem

Bij het ontwerpen van integraties, import/export en positionering moet de coding agent rekening houden met het bestaande landschap:

| Tool / infrastructuur | Gebruik in Vlaamse GGZ-praktijken | Wat gebruikers waarderen (behouden / respecteren) | Bekende hiaten & fricties |
| :--- | :--- | :--- | :--- |
| **QIT Online** | Meest gebruikte specifieke GGZ-EPD & vragenlijstplatform (>150 genormeerde vragenlijsten). | Heldere kernstructuur (niet *bloated*), cliënt-zelfinvulling van personalia & pre-intake, selectief delen met ouders/cliënten, mutualiteitssjablonen, automatische sessielijsten, recente sessie-opname/transcriptie. | Variabel prijsmodel (dossierkost per nieuwe cliënt + kosten per vragenlijst) als duur ervaren; geen geïntegreerd mail-/SMS-logboek; beperkt longitudinaal dossieroverzicht (*case-formulation*); AI-tekst te klinisch en niet iteratief bijstuurbaar; agenda-sync met Outlook stroef. |
| **Mediris** | Gedeeld medisch/praktijkdossier in multidisciplinaire groepspraktijken (vaak waar ook artsen werken). | Goed geordend, centraal en veilig (niets lokaal bewaren), betrouwbare automatische herinneringsmails (weinig no-shows). | Psychologen houden eigen sessienotities vaak apart in Word; dubbele agenda-invoer naast Google/Outlook Agenda; geen AI-dossiersynthese. |
| **Crossuite / InnoPsy** | Generiek paramedisch praktijkbeheer (Crossuite) of basis-EPD voor psychologen (InnoPsy). | Online agenda, facturatie, huisartsenselectie/eHealthBox. | Geen gespecialiseerde AI-ondersteuning voor longitudinale verslaggeving of diagnostische synthese; ontbrekend chronologisch mail-logboek. |
| **Rosa / SimplyBook.me / Outlook / Google Agenda** | Online afsprakenbeheer & automatische cliëntherinneringen. | Laagdrempelig plannen en no-shows vermijden. | Dubbele invoer van personalia en afspraken naast het EPD; handmatige herinvulling bij annulaties en handmatige telling van ruimte-uren. |
| **Doctolib Siilo** | Versleutelde zorgmessenger voor overleg met huisartsen/collega's. | Snel en GDPR-proof overleg met aangesloten artsen. | Losse chatbox (geen dossierkoppeling); niet alle huisartsen gebruiken het; **scholen/CLB mogen er niet op**. |
| **eHealthBox / CoZo / Vitalink** | Officiële Belgische/Vlaamse e-health-infrastructuur voor beveiligde brievenbus en gegevensdeling. | Wettelijk erkende, beveiligde overdracht naar artsen (vereist eHealth-certificaat / therapeutische relatie). | Hoogdrempelige aansluiting en voor zelfstandige psychologen niet verplicht zoals bij huisartsen (geen NIC/MyCareNet-blokkade). |
| **Mentalify** | Belgisch (Gents) samenwerkings- en communityplatform voor GGZ-professionals (verwijzingen, intervisie, verdere uitbouw). | Laagdrempelige, betaalbare samenwerking vanuit de sector zelf. | Belangrijk signaal van drukke markt: nieuwe software moet zich onderscheiden op echte tijdswinst, eenvoud en heldere, voorspelbare prijszetting. |
| **Word + Papier / reMarkable + E-mail** | Nog altijd de meest gebruikte combinatie (>60% werkt deels of grotendeels hiermee). | Maximale vrijheid, eigen sjablonen, warme analoge aanwezigheid tijdens sessies. | Hoge administratietijd (uittypen, scannen, anonimiseren voor externe AI, zoeken over losse bestanden, GDPR-risico bij lokaal opslaan of onversleuteld mailen). |

**Belangrijke ontwerpconclusie voor onze software:**
Voorzie altijd **vlotte in- en uitvoer** (met name bewerkbare **Word `.docx`-export** met aanpasbare titels/rubrieken, PDF-export en eenvoudig importeren/plakken van losse notities of e-mailfragmenten), zodat zowel praktijken zonder EPD als praktijken met QIT Online of Mediris direct waarde halen zonder dubbel overtypewerk.
