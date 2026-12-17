# 0002: Productbrede PRD en een vroeg datamodel

## Context

Het projectvak vraagt bij milestone M2 een eerste versie van de PRD's en van het databaseschema, en bij M3 een scope freeze. Elke PRD moet het probleem, de doelgroep (ICP), scope en non-goals, user stories, AI-functies, succescijfers en privacy- en GDPR-aandachtspunten bevatten. Het schema moet als SQL DDL, migraties of DBML in de repository staan, met een gegenereerd ERD, en de code moet het exact volgen.

De docs-regels van deze repo kenden alleen plannen per feature (`docs/planned/<feature>/`, verwijderd na het bouwen), beschrijvingen van wat er vandaag bestaat (`docs/system/`) en ADR's. Een feature-PRD telt ongeveer 150 regels en heeft geen sectie voor AI of privacy. Productbrede onderdelen zoals de doelgroep, de non-goals, de succescijfers en de privacyregels zouden zo in elke feature-PRD herhaald worden, of nergens staan.

Het product verwerkt gezondheidsgegevens (GDPR art. 9) met AI. Elke feature moet daarom expliciet maken wat de AI doet en welke gegevens ze raakt.

## Options considered

- **De productbrede PRD als feature-map in `docs/planned/`.** Geen nieuwe regel nodig, maar die map wordt volgens de regels verwijderd bij het afronden en heeft geen slices.
- **Eén groot PRD-document voor alle features.** Eenvoudig om in te dienen, maar het breekt de grens van ongeveer 150 regels en past niet bij `/spec-epic` en `/build-slice`, die per feature werken.
- **De productbrede PRD buiten de repository**, in de gedeelde teammap. Dan kan Claude Code de scope niet lezen, terwijl elke volgende stap erop bouwt.
- **Een vaste map `docs/product/` voor de productbrede PRD**, met de feature-PRD's zoals voorheen in `docs/planned/`.
- **Het PRD-sjabloon uitbreiden** met een sectie "AI en privacy", of daarnaast ook met "Succescijfers". Zonder die tweede sectie voldoet een feature-PRD die apart gelezen wordt niet aan de vereisten van het projectvak.
- **Het schema eerst als DBML in de docs zetten** en pas bij het bouwen in Prisma, of **meteen in Prisma** als enige bron.

## Decision

1. `docs/product/product-prd.md` beschrijft het hele product: context, doelgroep, visie, scope per fase, non-goals, het hoofdverhaal (user story) van elke feature, AI-functies en grenzen, privacy en GDPR, succescijfers en open vragen. Het document leeft: de scope freeze (PRD v2) werkt hetzelfde bestand bij, en Git bewaart de eerdere versie.
2. Feature-PRD's blijven in `docs/planned/<feature>/`. Ze verwijzen voor doelgroep, productbrede succescijfers en productbrede privacyregels naar de productbrede PRD.
3. Het PRD-sjabloon krijgt een zin over de doelgroep onder "Gebruikers" en vier secties: **"User stories"**, **"Scope"** (wat de feature per fase levert), **"AI en privacy"** en **"Succescijfers"**. Elke feature-PRD bevat zo zelf alle onderdelen die het projectvak vraagt, ook als ze apart gelezen wordt. De productbrede PRD geeft per feature alleen het hoofdverhaal. De productbrede PRD bevat de succescijfers van het product als geheel. Elke feature-PRD voegt 2 à 4 meetbare cijfers toe die eigen zijn aan die feature, telkens gekoppeld aan een laag van de productbrede cijfers.
4. Het databaseschema v1 voor de scope van de MVP wordt al tijdens M2 geschreven in `apps/api/prisma/schema.prisma`, als enige bron. De SQL-migratie, een DBML-bestand en het ERD worden eruit gegenereerd en mee gecommit. Slices bouwen later op deze modellen verder in plaats van ze zelf toe te voegen.
5. Voor M2 komen er alleen PRD's en het schema. Architectuurdocumenten en slices per feature worden met `/spec-epic` geschreven vlak voor het bouwen.

## Consequences

- De productscope staat op één plek, en de feature-PRD's blijven kort.
- De docs-regels kennen nu vier mappen: `docs/product/`, `docs/planned/`, `docs/system/` en `docs/adr/`.
- Elke feature-PRD maakt in gewone taal duidelijk wat de AI doet, wat de gebruiker ziet en welke gegevens het raakt, en hoe we het succes van die feature meten. Die cijfers worden later de controles in de slices.
- Het schema bestaat vóór de code. Wanneer het bouwen tot andere modellen leidt, verandert het schema via een nieuwe migratie, en worden de DBML en het ERD opnieuw gegenereerd. Dat houdt het schema in lijn met de code, wat M3 vraagt.
- De AI-gegevens in v1 zijn de promptsjablonen (met versies), het AI-log zonder tekst of namen, en de bijsturingen van een verslag. Er zijn bewust geen embeddings: de AI krijgt alleen de bronnen die de behandelaar kiest, en zoeken gebeurt op een woord, zodat er geen afgeleide kopie van gezondheidsgegevens bijkomt. De lijst met vervangen namen bestaat alleen tijdens één AI-oproep en wordt nooit bewaard.
- Tabellen voor latere fasen (deellink, casusoverzicht en doelen, opvolgtaken, therapeutische exceptie, gedeelde zorg) staan niet in v1. Elk komt met een eigen PRD en een eigen migratie.
