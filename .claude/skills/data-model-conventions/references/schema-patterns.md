# Schema patterns

How models are written in [`schema.prisma`](../../../../apps/api/prisma/schema.prisma). New
models and fields follow the same patterns, so the schema reads as one design. The workflow
for a change (migration, `db:docs`, check script) is in [SKILL.md](../SKILL.md).

## Models

| Pattern       | Write                                                                                     | Example in v1                           |
| ------------- | ----------------------------------------------------------------------------------------- | --------------------------------------- |
| Id            | `id String @id @default(uuid())`                                                          | every product model                     |
| Table name    | `@@map("snake_case")`, model name in `PascalCase` singular                                | `TimelineEntry` → `timeline_entry`      |
| Timestamps    | `createdAt DateTime @default(now())` and, if rows change, `updatedAt DateTime @updatedAt` | `Client`; history rows only `createdAt` |
| Calendar date | `DateTime @db.Date` for a day without a time                                              | `birthDate`, `occurredOn`, `decidedOn`  |
| Order         | `position Int`, ordered by the API                                                        | `TemplateSection`, `Attachment`         |
| Foreign key   | `<name>Id String` plus the relation, and `@@index([<name>Id])`                            | `RelatedPerson.clientId`                |
| Link table    | composite `@@id([aId, bId])` when the pair is the identity                                | `ReportSource`, `SourceCitation`        |
| Unique pair   | `@@unique([aId, bId])` when the row also has its own id                                   | `CareRelationship`                      |
| Names         | English, from the glossary; the Flemish term goes in the UI                               | `CareRelationship` = behandelrelatie    |
| Sections      | a `// ─── Title ───` comment above each group of models                                   | `// ─── Timeline ───`                   |
| Comments      | only to explain _why_, one line above the field or model                                  | `nationalRegistryNumberEncrypted`       |

## State and history

- **State is a nullable timestamp**, not a boolean: `archivedAt`, `deactivatedAt`,
  `confirmedAt`, `approvedAt`. It tells both _whether_ and _since when_.
- **A status enum** only when there are more than two states or the states have names users
  see (`ReportStatus`, `ConsentStatus`).
- **History is append-only rows**: when users must be able to see earlier decisions or undo,
  add a row per change instead of updating one (`InformedConsent`, `ReportRevision`). The
  current value is the newest row.
- New booleans start with `is`, `has`, `should` or `contains` (`isPractitioner`,
  `containsThirdPartyData`). The better-auth fields keep their own names.

## onDelete

Choose it on purpose for every relation, following these rules:

| Relation                                              | onDelete             | Why                                                |
| ----------------------------------------------------- | -------------------- | -------------------------------------------------- |
| A child that has no meaning without its parent        | `Cascade`            | `Attachment` → entry, `ReportSection` → report     |
| Clinical data that a record or report relies on       | `Restrict`           | `TimelineEntry` → client, `SourceCitation` → entry |
| An audit or history link that must survive its target | `SetNull` (optional) | `AiAuditLog` → client, entry, report               |
| A reference to a `PracticeMembership`                 | default (Restrict)   | memberships are never deleted                      |

## Enums

- `UPPER_SNAKE_CASE` values, `PascalCase` name, defined above the models that use them.
- An enum that crosses to the website is mirrored in `packages/contracts` as a `z.enum` with
  exactly the same values and a `Schema` suffix:

  ```ts
  export const ConsentStatusSchema = z.enum(['GIVEN', 'REFUSED', 'WITHDRAWN']);
  ```

  Change both in the same commit. In code use `ConsentStatusSchema.enum.GIVEN` (website,
  contracts) or the Prisma enum `ConsentStatus.GIVEN` (API), never a bare string.

## What does not go in the schema

- Embeddings, vector columns or other derived copies of health data (ADR 0002).
- The mapping of replaced names during an AI call.
- Prompt or response text in `AiAuditLog`.
- Fields that no PRD asks for yet. Later-phase tables come with their own PRD and migration.
- Files: only metadata and a `storageKey` (`Attachment`); the bytes live in storage.
