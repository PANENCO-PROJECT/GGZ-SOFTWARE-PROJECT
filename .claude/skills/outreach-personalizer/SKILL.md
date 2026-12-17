---
name: outreach-personalizer
description: >-
  Personaliseert de M1 outreach-blueprints (Blueprint 1 eerste contact en Blueprint 2 follow-up)
  op maat van een specifieke Vlaamse groepspraktijk uit de leadlijst en publieke website-info.
  Gebruik deze skill wanneer de gebruiker vraagt om een outreach-mail op te stellen, aan te passen
  of te personaliseren voor één of meerdere praktijken.
---

# Outreach Personalizer (Projectvak HIRB — KU Leuven × Panenco)

Deze workflow-skill zet de vaste M1-blueprints om in een nauwkeurig gepersonaliseerde, kant-en-klare e-mail voor een specifieke Vlaamse (multidisciplinaire) groepspraktijk, zonder de verplichte vak- en GDPR-ankers te verliezen.

## Bronbestanden in de workspace
- **Blueprints & vaste ankers:** [references/blueprints.md](./references/blueprints.md)
- **Leadlijst & huidige status:** `Deliverables/Milestone 1/Leadlijst & Logsheet - Projectvak HIRB.xlsx` (enkel lokaal lezen; nooit in Git-repo committen).

## Stappenplan

### 1. Verzamel context over de gevraagde praktijk
1. Zoek de praktijk op in `Leadlijst & Logsheet - Projectvak HIRB.xlsx` (noteer: `#`, `Naam`, `Praktijk`, `Provincie`, `Functie`, `E-mail`, `Website/URL`, `Status`).
2. Voer indien mogelijk een gerichte websearch uit (`site:<domein>`) op de praktijkwebsite om publieke details te verifiëren:
   - **Coördinator / oprichter(s):** Als de Excel enkel *"Praktijkcoördinator (algemeen onthaal)"* vermeldt, check de team-/over-ons-pagina voor echte namen.
   - **Doelgroep:** Kinderen & jongeren, (jong-)volwassenen, of beide?
   - **Zorgaanbod & disciplines:** Enkel therapie/coaching, ook psychodiagnostiek (ASS/ADHD/leerstoornissen), ELP/GPZ-conventie, multidisciplinair (bv. diëtist, logopedie, psychiater, loopbaancoach), groepstherapie?
   - **Teamgrootte & vestigingen:** Aantal behandelaren en locatie(s).

### 2. Kies het juiste blueprint & de onderwerpregel
- **Blueprint 1** bij eerste contact (`Status = Nog niet gecontacteerd`).
  - Kies **Optie A** (vraag/pijnpunt-gericht) of **Optie B** (onderzoeks-gericht), of geef beide indien de gebruiker nog A/B-test.
- **Blueprint 2** bij opvolging na 4 à 5 werkdagen zonder reactie (verstuurd als *Reply* op de eerste mail).

### 3. Personaliseer gericht (zonder aannames te verzinnen)
Pas uitsluitend onderstaande elementen aan op basis van geverifieerde informatie:
1. **Aanspreking:** Gebruik bij voorkeur de voor- en achternaam van de coördinator (bv. *"Beste Mark,"* of *"Beste Mark en Katleen,"*). Als er geen specifieke naam gevonden is, gebruik *"Beste coördinator en team van [Praktijk],"*.
2. **Praktijkherkenning (1 korte zin):** Verwijs subtiel en feitelijk naar hun realiteit (bv. de coördinatie van een team van ~23 professionals in Gent, meerdere vestigingen, of hun combinatie van disciplines). Overdrijf niet met vleierij.
3. **Inhoudelijke voorbeeldpistes afstemmen op de doelgroep (cruciaal!):**
   - **Doelgroep = (jong-)volwassenen / therapie & coaching (geen kinderdiagnostiek):**
     *Gebruik NOOIT voorbeelden over school, Prodia, Leersteun of ouders.* Focus op:
     - Aanmeldingen en interne intake-matching binnen een groter/multidisciplinair team;
     - Sessieverslagen, dossieropsplitsing volgens de Kwaliteitswet en beknopte terugkoppeling naar de huisarts (of RIZIV ELP/GPZ-bilan).
   - **Doelgroep = kinderen & jongeren / diagnostiek:**
     Focus op:
     - Verslagsynthese bij psychodiagnostiek (anamnese, CLB/schoolverslagen, testscores zoals WISC-V/BRIEF omzetten voor KCD/VAPH, Prodia/Leersteun en ouders);
     - Pre-intaketriage bij aanmeldingen.
   - **Doelgroep = breed / gemengd (kinderen + volwassenen, therapie + diagnostiek):**
     Combineer kort het triage-/intakevraagstuk binnen een team met verslag-/dossierwerk (diagnostiek of huisartsencommunicatie).
4. **Afzender:** Indien opgegeven welk teamlid verstuurt (Seppe, Victor of Rune), gebruik diens naam als eerste in de groet of voeg optioneel *(namens Seppe Teerlinck, Victor Peeters & Rune Saboo)* toe. Behoud altijd de volledige driekoppige ondertekening uit de blueprint.

### 4. Kwaliteits- en conformiteitscheck (verplicht vóór output)
Controleer of elk van deze vaste ankers uit [references/blueprints.md](./references/blueprints.md) aanwezig blijft:
- [ ] Transparante academische framing: studenten *Handelsingenieur in de Beleidsinformatica* (KU Leuven) i.s.m. *Panenco* (o.a. *QIT Online*).
- [ ] Privacy-by-Design expliciet benoemd (lokale anonimisering vóór AI-verwerking, Europese servers met Zero Data Retention).
- [ ] Open onderzoeksscope expliciet benadrukt (we luisteren naar waar zíj tijd verliezen; scope staat nog open).
- [ ] Dubbel verzoek: (1) volledige mail + link naar `https://praktijkonderzoek-ggz-kuleuven.netlify.app` integraal doorsturen naar behandelaren (1-minuut-formulier), én (2) optioneel zelf kort antwoorden / gesprek van 10–15 min.
- [ ] Verplichte GDPR-PS met link naar `https://praktijkonderzoek-ggz-kuleuven.netlify.app/#privacyverklaring`.
- [ ] Geen onjuiste doelgroeptermen (bv. geen "school/ouders" voor een volwassenenpraktijk).

## Outputformaat
Lever per praktijk altijd:
1. **Korte praktijkfiche & personalisatiekeuzes** (gevonden coördinator, doelgroep/aanbod, welke voorbeelden zijn aangepast en waarom).
2. **Klaar-om-te-versturen e-mail** (`Aan`, `Onderwerp`, `Tekst`).
3. **Logsheet-update** (exacte velden om in `Leadlijst & Logsheet - Projectvak HIRB.xlsx` in te vullen: `Datum eerste contact` / `Status` / `Volgende actie`).
