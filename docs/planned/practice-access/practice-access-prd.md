# Toegang tot de praktijk: PRD

Doelgroep, productbrede succescijfers en productbrede privacyregels staan in de [productbrede PRD](../../product/product-prd.md).

## Context

Vandaag kan iedereen met een account alles in de app zien, en er bestaat maar één account. Voor een product met gezondheidsgegevens van cliënten is dat onaanvaardbaar.

Behandelaars zijn gebonden door het beroepsgeheim (art. 458 Strafwetboek). Een collega zonder behandelrelatie, ook de coördinator, heeft geen recht op inzage in een dossier. Een coördinator uit ons onderzoek noemt zelfs een overzicht van wie bij wie in behandeling is "een inbraak op de privacy van de cliënt".

Tegelijk werken behandelaars in een groepspraktijk, als zelfstandige of in loondienst, en iemand moet accounts kunnen aanmaken en stopzetten. Deze feature regelt wie het product mag gebruiken en wie wat ziet. Ze is de basis voor de tijdlijn en de verslagen.

## Gebruikers

**Doelgroep**: klinisch orthopedagogen en klinisch psychologen die met kinderen, jongeren en gezinnen werken in een Vlaamse groepspraktijk, als zelfstandige of in loondienst ([volledige ICP](../../product/product-prd.md#doelgroep)).

- **Praktijkbeheerder**: maakt accounts aan voor behandelaars en zet ze stop. Ziet geen enkele cliënt.
- **Behandelaar**: klinisch psycholoog of klinisch orthopedagoog. Logt in en werkt alleen met de eigen cliënten.
- **Productteam**: zet in de pilot een nieuwe praktijk op met een eerste praktijkbeheerder.

## User stories

- Als praktijkbeheerder wil ik accounts voor behandelaars aanmaken, zodat collega's het product kunnen gebruiken zonder dat iemand zichzelf kan registreren.
- Als praktijkbeheerder wil ik het account van een vertrokken collega stopzetten, zodat die niet meer kan inloggen terwijl de dossiers bewaard blijven.
- Als praktijkbeheerder wil ik geen cliënten of behandelrelaties zien, zodat het beroepsgeheim gerespecteerd blijft.
- Als behandelaar wil ik bij mijn eerste login een eigen wachtwoord kiezen, zodat alleen ik mijn wachtwoord ken.
- Als behandelaar wil ik alleen mijn eigen cliënten zien, zodat ik zeker ben dat collega's mijn dossiers niet zien.
- Als coördinator die ook behandelaar is, wil ik met één account beide rollen hebben, zonder dat de beheerdersrol mij toegang geeft tot cliënten van collega's.

## Scope

- **M3**: inloggen met gebruikersnaam en wachtwoord, zoals vandaag. De demo draait met één account.
- **M4**: de praktijk, de rollen behandelaar en praktijkbeheerder, accounts aanmaken en stopzetten, het eigen wachtwoord bij de eerste login, en toegang tot een cliënt alleen via de behandelrelatie.
- **Later**: gedeelde zorg tussen collega's.

## Flow

1. Het productteam zet een praktijk op met een naam en een eerste praktijkbeheerder.
2. De praktijkbeheerder logt in en ziet de lijst met accounts van de praktijk.
3. De praktijkbeheerder maakt een account aan voor een behandelaar: naam, e-mailadres, gebruikersnaam, beroep, bevestiging van de erkenning als gezondheidszorgberoep, en een startwachtwoord.
4. De praktijkbeheerder bezorgt de gebruikersnaam en het startwachtwoord aan de behandelaar.
5. De behandelaar logt voor het eerst in en moet meteen een eigen wachtwoord kiezen.
6. De behandelaar ziet de eigen cliëntenlijst, die leeg is bij de start.
7. Maakt de behandelaar een cliënt aan, dan ontstaat automatisch een behandelrelatie tussen die behandelaar en die cliënt. Het aanmaken zelf staat in de PRD van de tijdlijn.
8. Vertrekt een behandelaar, dan zet de praktijkbeheerder het account stop. De dossiers blijven bewaard.

```mermaid
flowchart TD
  A[Productteam zet praktijk op met eerste beheerder] --> B[Beheerder maakt account voor behandelaar]
  B --> C[Behandelaar logt in met startwachtwoord]
  C --> D[Behandelaar kiest eigen wachtwoord]
  D --> E[Behandelaar ziet alleen eigen cliënten]
  E --> F{Behandelaar vertrekt?}
  F -- nee --> E
  F -- ja --> G[Beheerder zet account stop]
  G --> H[Dossiers blijven bewaard, niemand logt nog in met dat account]
```

## Regels

### Praktijk en accounts

- Elk account hoort bij precies één praktijk.
- Er is geen manier om zelf een account aan te maken. Alleen een praktijkbeheerder maakt accounts aan in de eigen praktijk.
- Een account heeft de rol behandelaar, de rol praktijkbeheerder, of beide.
- Een account met de rol behandelaar heeft een beroep (klinisch psycholoog of klinisch orthopedagoog) en een bevestigde erkenning als gezondheidszorgberoep. Zonder die twee kan de rol behandelaar niet toegekend worden.
- Een gebruikersnaam is uniek in het hele product.
- Wie voor het eerst inlogt met een startwachtwoord, kan niets anders doen voor er een eigen wachtwoord gekozen is.

### Accounts stopzetten

- Een account wordt stopgezet, nooit verwijderd.
- Met een stopgezet account kan niemand inloggen. Wie op dat moment ingelogd is, wordt bij de volgende actie uitgelogd.
- Een stopgezet account kan opnieuw geactiveerd worden door een praktijkbeheerder van dezelfde praktijk.
- Een praktijkbeheerder kan het laatste actieve beheerdersaccount van de praktijk niet stopzetten.
- Stopzetten verwijdert of verplaatst geen cliënten, bronnen of verslagen.

### Wat een behandelaar ziet

- Een behandelaar ziet alleen cliënten met wie die behandelaar een behandelrelatie heeft.
- Een behandelaar ziet niet welke cliënten collega's hebben, ook niet hoeveel.
- Een cliënt die een behandelaar aanmaakt, krijgt automatisch een behandelrelatie met die behandelaar.
- Probeert een behandelaar een cliënt te openen zonder behandelrelatie (bijvoorbeeld via een gekopieerde link), dan krijgt die de melding "Deze cliënt bestaat niet of je hebt er geen toegang toe." Het product verraadt niet of de cliënt bestaat.

### Wat een praktijkbeheerder ziet

- Een praktijkbeheerder ziet de accounts van de eigen praktijk: naam, gebruikersnaam, e-mailadres, rollen, beroep en of het account actief is.
- Een praktijkbeheerder ziet geen cliënten, geen bronnen, geen verslagen, en niet hoeveel cliënten een behandelaar heeft.
- Heeft iemand beide rollen, dan geeft de rol praktijkbeheerder geen extra toegang tot cliënten. Die persoon ziet alleen de eigen cliënten, zoals elke behandelaar.
- Een praktijkbeheerder ziet geen accounts van andere praktijken.

## AI en privacy

- **AI**: geen AI in deze feature.
- **Gegevens**: accountgegevens van behandelaars en beheerders (naam, e-mailadres, gebruikersnaam, rollen, beroep, erkenning), en welke behandelaar een behandelrelatie heeft met welke cliënt. Geen gezondheidsgegevens.
- **Bescherming**: alles is standaard dicht. Toegang tot een cliënt volgt alleen uit een behandelrelatie (beroepsgeheim, art. 458 Strafwetboek). De beheerdersrol geeft nooit toegang tot cliëntinhoud, en ook niet tot wie bij wie in behandeling is.

## Succescijfers

Streefwaarden zijn hypotheses die we op M3 bevestigen. Veiligheid meten we op een vaste reeks testgevallen met fictieve accounts en cliënten, de rest in de pilot.

| Laag       | Wat we meten                                                                                  | Streefwaarde        |
| :--------- | :-------------------------------------------------------------------------------------------- | :------------------ |
| Veiligheid | Pogingen van een behandelaar om een cliënt zonder behandelrelatie te openen, die slagen       | 0                   |
| Veiligheid | Cliëntgegevens of behandelrelaties die een praktijkbeheerder te zien krijgt                   | 0                   |
| Veiligheid | Inlogpogingen met een stopgezet account die slagen                                            | 0                   |
| Adoptie    | Tijd van een nieuw account tot de eerste eigen login van de behandelaar, met eigen wachtwoord | Hoogstens 5 minuten |

## Buiten scope

- **Gedeelde zorg tussen collega's**: een co-behandelaar toegang geven vraagt toestemming en afbakening; volgt later met een eigen PRD.
- **Dossiers overdragen bij vertrek**: vraagt dezelfde regels als gedeelde zorg; volgt later.
- **Accounts voor collega's zonder erkenning als gezondheidszorgberoep** (bijvoorbeeld coaches): zij vallen niet onder het medisch beroepsgeheim en horen niet in dit dossier.
- **Coördinatietaken zoals aanmeldingen, wachtlijst of planning**: buiten de scope van het product.
- **Eén account in meerdere praktijken**: in de pilot volstaat één account per praktijk.
- **Zelf een praktijk aanmaken**: in de pilot zet het productteam praktijken op.
- **Sjablonen delen binnen de praktijk**: volgt na M4.

## Open vragen

- Willen we een tweede stap bij het inloggen (bijvoorbeeld een code via een app, of itsme)? Gezondheidsgegevens pleiten ervoor, maar het verhoogt de drempel in de pilot.
- Na hoeveel minuten zonder activiteit moet een behandelaar automatisch uitgelogd worden?
- Wie krijgt toegang tot de dossiers van een behandelaar die vertrekt of overlijdt, gezien de bewaarplicht van minstens 30 jaar?
- Hoe gaan we om met een behandelaar die in meerdere praktijken werkt (één account per praktijk, of later één account voor alle praktijken)?
