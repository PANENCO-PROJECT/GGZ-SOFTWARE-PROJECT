---
name: data-model-conventions
description: >-
  The data model of this product (Prisma schema v1: practice and access, clients, timeline,
  reports, AI audit) and the project-specific conventions that come with it: who may see
  which rows, what may never be deleted, consent and privacy checks, and the Prisma patterns
  for new models. Use when changing apps/api/prisma/schema.prisma, writing a migration, a
  Prisma query, a contract or an endpoint that touches practice, client, timeline, report or
  AI data, or when writing seed data or tests for that data.
---

# Data model and conventions

This skill explains what the tables of this product mean and which rules every query and
schema change must respect. General coding rules stay in `.claude/rules/` (`general.md`,
`api.md`, `testing.md`, ...): follow those, this skill only adds what is specific to this
product. Domain language and Flemish care law are in the `vlaamse-ggz-domein` skill.

## Source of truth

- [`apps/api/prisma/schema.prisma`](../../../apps/api/prisma/schema.prisma) is the only
  definition of the data model ([ADR 0002](../../../docs/adr/0002-product-prd-and-early-schema.md)).
  Read it for fields and types. This skill never copies field lists.
- The rules behind the tables come from the PRDs:
  [product](../../../docs/product/product-prd.md),
  [practice access](../../../docs/planned/practice-access/practice-access-prd.md),
  [client timeline](../../../docs/planned/client-timeline/client-timeline-prd.md) and
  [report drafting](../../../docs/planned/report-drafting/report-drafting-prd.md).
  When a PRD and this skill disagree, the PRD wins: fix the skill.
- `apps/api/prisma/schema-docs/` (SQL, DBML, ERD) is generated. Never edit it by hand.

## Core invariants

Every endpoint, query, seed and test keeps these true:

1. **Access goes through the care relationship.** A practitioner only sees clients they have
   a `CareRelationship` with. Everything under a client (timeline, reports, consents) inherits
   that check.
2. **The admin role grants no client access.** `isPracticeAdmin` manages accounts of the own
   practice only. Someone with both roles sees only their own clients.
3. **Archive, never delete.** Clients are archived (`archivedAt`), accounts are deactivated
   (`deactivatedAt`). Records are kept at least 30 years after the last contact.
4. **AI only with consent.** Every AI action needs a current `AI_PROCESSING` consent with
   status `GIVEN` for that client. Manual work never needs it.
5. **Third-party data stays out by default.** A `TimelineEntry` with `containsThirdPartyData`
   is left out of reports unless the practitioner adds it on purpose
   (`ReportSource.includedDespiteThirdPartyData`).
6. **The AI log holds no content.** `AiAuditLog` stores what happened, never prompt text,
   response text, names or health data.
7. **No derived copies of health data.** No embeddings or vector columns, and the list of
   replaced names lives only in memory during one AI call.
8. **Approval is human and fragile.** Only `APPROVED` reports can be exported. Any change
   after approval, by the practitioner or the AI, sets the report back to `DRAFT`.

## Gotchas

- `Session` is better-auth's login session. A therapy session is a `TimelineEntry` with type
  `SESSION_NOTE` and a `sessionNumber`.
- Clinical foreign keys point to `PracticeMembership`, not to `User`: authors, approvers,
  care relationships, consents and `AiAuditLog.userId`. Turn `@CurrentUser()` into a
  membership first (see [access-and-privacy.md](references/access-and-privacy.md)).
- `PracticeMembership.userId` is unique: one account belongs to exactly one practice.
- Consent is history: one row per decision. The current AI consent is the newest
  `AI_PROCESSING` row of the client, by `createdAt`.
- A `TimelineEntry` with `confirmedAt = null` is an unconfirmed handwriting transcription: it
  is not on the timeline and cannot be a report source.
- A `ReportTemplate` with `ownerId = null` is a standard template and never changes.
- An `InformedConsent` with a `reportId` is the sharing consent for that one report.
- The four better-auth tables (`User`, `Session`, `Account`, `Verification`) belong to
  better-auth. Don't add fields or relations to them beyond `User.membership`.

## Which reference to read

| When you...                                                       | Read                                                                 |
| ----------------------------------------------------------------- | -------------------------------------------------------------------- |
| need to know what a model or enum means and how it relates        | [references/models.md](references/models.md)                         |
| write a query, endpoint or test that reads or changes client data | [references/access-and-privacy.md](references/access-and-privacy.md) |
| add or change a model, field, enum or relation in `schema.prisma` | [references/schema-patterns.md](references/schema-patterns.md)       |

## Changing the schema

1. Check the change against the PRD of the feature. A table for a later phase (therapeutic
   exception, shared care, goals, case formulation, follow-up tasks, share link) comes with
   its own PRD and its own migration, not as a side effect of another slice.
2. Edit `schema.prisma` following [schema-patterns.md](references/schema-patterns.md).
3. `pnpm db:migration --name <what-changed>`: creates the migration and regenerates the
   Prisma client. Never write or edit migration SQL by hand.
4. `pnpm db:docs`: regenerates `schema-docs/` (SQL, DBML, ERD).
5. Describe each new model and enum in [references/models.md](references/models.md).
6. Run the check from the repo root:
   `node .claude/skills/data-model-conventions/scripts/check-schema.mjs`. It fails when a
   model or enum is missing from `models.md` or when `schema-docs/` is out of date.
7. Mirror changed enums in `packages/contracts` (see
   [schema-patterns.md](references/schema-patterns.md)).
8. Commit `schema.prisma`, the migration, `schema-docs/` and this skill's changes together.
