# Agent Skills van het team

Het projectvak vraagt minstens drie eigen Agent Skills: domeinkennis van de doelgroep,
datamodel en codeconventies, en minstens één workflow-skill. Dit overzicht toont welke skills
we zelf schreven en hoe ze het werk versnellen. Claude Code laadt een skill zelf zodra een taak
past bij de beschrijving bovenaan in `SKILL.md`. Je hoeft hem dus niet op te roepen.

## Eigen skills

| Skill                      | Soort                       | Wat ze doet                                                                                                                                                 | Hoe ze het werk versnelt                                                                                                                                                                                                          |
| -------------------------- | --------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `vlaamse-ggz-domein`       | Domeinkennis                | Rollen, wetgeving (patiëntenrechten, beroepsgeheim, GDPR, EU AI Act), verslagtypes en Vlaamse terminologie van GGZ-groepspraktijken, met `GLOSSARY.md`.     | We hoeven de context niet in elk gesprek opnieuw uit te leggen. PRD v1 en schema v1 zijn ermee geschreven, zonder Amerikaanse termen en zonder de verouderde regel over "persoonlijke notities".                                  |
| `data-model-conventions`   | Datamodel en codeconventies | Betekenis van elke tabel in schema v1, toegangsregels voor queries, wat nooit verwijderd mag worden, Prisma-patronen en de stappen bij een schemawijziging. | Elke slice die cliëntgegevens raakt, krijgt dezelfde toegangs- en privacycontroles zonder dat we ze opnieuw uitleggen. Het controlescript meldt meteen wanneer de schema-documentatie (SQL, DBML, ERD) achterloopt op het schema. |
| `ms-forms-synthese`        | Workflow (discovery)        | Verwerkt de Excel-export van MS Forms tot één fiche per respondent en een herberekende synthese.                                                            | Eén opdracht na elke nieuwe export in plaats van handmatig tellen. Leverde de cijfers over de 18 respondenten in de PRD.                                                                                                          |
| `gesprekken-synthese`      | Workflow (discovery)        | Maakt uit de uitgeschreven gesprekken een gewogen synthese met citaten en filtert achternamen en contactgegevens weg.                                       | Elk nieuw gesprek wordt in één stap meegenomen. De synthese van de 3 gesprekken is een bron van de PRD.                                                                                                                           |
| `opvolgingsmails-synthese` | Workflow (discovery)        | Zet screenshots van opvolgingsmails om naar tekst per respondent en herberekent de synthese.                                                                | Geen overtypen van screenshots meer. De 4 mailrespondenten staan op dezelfde manier in de PRD als de andere bronnen.                                                                                                              |
| `outreach-personalizer`    | Workflow (leadgeneratie)    | Personaliseert de twee outreach-mails (eerste contact en follow-up) voor één praktijk uit de leadlijst, op basis van de publieke website.                   | Een persoonlijke mail per praktijk in één stap, wat het contacteren van minstens 15 leads haalbaar maakte.                                                                                                                        |

Alle eigen skills houden persoonsgegevens buiten de repository: alleen respondentcodes (`R#7`)
en fictieve dummydata.

## Skills uit de starter-repo

De andere mappen in `.claude/skills/` (`build-slice`, `spec-epic`, `create-api-endpoint`,
`code-review`, `tdd`, ...) kwamen mee met de starter-repo van Panenco, of uit open source (zie
[THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)). We gebruiken ze, maar schreven ze niet zelf.
