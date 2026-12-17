# Models and enums (schema v1)

What each table means and which rules apply to it. Fields and types are in
[`schema.prisma`](../../../../apps/api/prisma/schema.prisma). Every model has a `###` heading
and every enum a `- ` entry here; `scripts/check-schema.mjs` fails when one is missing.

PRDs referred to below: [practice access](../../../../docs/planned/practice-access/practice-access-prd.md),
[client timeline](../../../../docs/planned/client-timeline/client-timeline-prd.md),
[report drafting](../../../../docs/planned/report-drafting/report-drafting-prd.md),
[product](../../../../docs/product/product-prd.md).

## Login (better-auth)

Owned by better-auth. Don't change them; link product data to `PracticeMembership` instead.

### User

An account that can log in (username and password). Has at most one `membership`. Its `id`
is what `@CurrentUser()` returns.

### Session

A login session in a cookie. **Not** a therapy session (that is a `TimelineEntry` of type
`SESSION_NOTE`).

### Account

The password credential of a `User`.

### Verification

Short-lived tokens of better-auth.

## Practice and access

Rules: practice access PRD, "Regels".

### Practice

A group practice. Every account and every client belongs to exactly one practice.

### PracticeMembership

The account's role inside its practice, and the identity every clinical row points to.

- `isPractitioner` requires a `profession` and `isWugRecognized = true`.
- `isPracticeAdmin` manages accounts of the own practice and grants no client access.
- `mustChangePassword` blocks every action until the user picks a password.
- `deactivatedAt` set = cannot log in. Never deleted; the last active admin of a practice
  cannot be deactivated.

### CareRelationship

Links a practitioner (`PracticeMembership`) to a `Client`. The only thing that grants access
to a client. Created automatically for the practitioner who creates the client. Deleted with
the client (Cascade).

- `Profession`: `CLINICAL_PSYCHOLOGIST`, `CLINICAL_ORTHOPEDAGOGUE`. Other roles in the
  glossary are not in v1.

## Client

Rules: client timeline PRD, "Cliënt aanmaken en bijwerken" and "Toestemming voor AI-verwerking".

### Client

A person in care. First name, last name and birth date are required.

- `nationalRegistryNumberEncrypted`: optional, encrypted by the API, shown only on the
  profile, never in lists.
- `minorCompetence`: 18 or older is always `ADULT`; under 18 is never `ADULT` and starts as
  `NOT_ASSESSED`. `minorCompetenceAssessedAt` is updated on every change.
- `namingStyle`: the default for new reports.
- `archivedAt` set = archived: readable, not editable, can be unarchived.
- Cannot be deleted once it has timeline entries or reports (both relations are Restrict).

### RelatedPerson

A parent, guardian, GP, school or other referrer of a client. Used for consent by a guardian
and for replacing names before AI calls. `organisation` only for GP, school and referrer.

### InformedConsent

One row per consent decision, never updated, so the history stays visible.

- `AI_PROCESSING`: the newest row (by `createdAt`) is the current status. No rows = not asked
  yet. Only `GIVEN` allows AI.
- `SHARING`: the consent to share one report, linked through `reportId`, recorded when the
  report is approved.
- `givenBy` follows `minorCompetence`: `CLIENT` for adults and competent minors,
  `LEGAL_GUARDIAN` (with `guardianId`) for minors who are not competent. No consent can be
  recorded while a minor is `NOT_ASSESSED`.
- `decidedOn` is the date of the decision, `recordedBy` the practitioner who entered it.

- `MinorCompetenceStatus`: `ADULT`, `COMPETENT`, `NOT_COMPETENT`, `NOT_ASSESSED`.
- `NamingStyle`: `FIRST_NAME` or `CLIENT_LABEL` ("de cliënt"), used consistently in one report.
- `RelatedPersonRole`: `PARENT`, `GUARDIAN` (legal representatives), `GP`, `SCHOOL`,
  `OTHER_REFERRER` (referrers).
- `ConsentType`: `AI_PROCESSING`, `SHARING`.
- `ConsentStatus`: `GIVEN`, `REFUSED`, `WITHDRAWN`.
- `ConsentGiver`: `CLIENT`, `LEGAL_GUARDIAN`.

## Timeline

Rules: client timeline PRD, "Bronnen toevoegen" up to "Archiveren".

### TimelineEntry

One source on a client's timeline: a session note, mail, text message, phone note, document
or other.

- `occurredOn` defaults to today and is never in the future.
- `sessionNumber` only for `SESSION_NOTE`: the next number for that client, editable.
- `confirmedAt = null`: a handwriting transcription that waits for the practitioner. Hidden
  from the timeline and from reports until confirmed. Manual entries are confirmed at once.
- `containsThirdPartyData`: can be set and cleared at any time; excluded from reports by default.
- Deletable only while no approved report uses it (see access-and-privacy.md).

### Attachment

An uploaded Word or PDF file or a handwriting photo of a timeline entry. The file lives in
storage under `storageKey`; `position` keeps the order of photos. Deleted with its entry.

- `TimelineEntryType`: `SESSION_NOTE`, `EMAIL`, `SMS`, `PHONE_NOTE`, `DOCUMENT`, `OTHER`.
- `InputMode`: `MANUAL`, `DOCUMENT_UPLOAD`, `HANDWRITING_PHOTO`.

## Reports

Rules: report drafting PRD, "Regels".

### ReportTemplate

A set of sections for one recipient type. `ownerId = null`: one of the three standard
templates, never changed. Otherwise a template of one practitioner, visible only to them.

### TemplateSection

A section title of a template, ordered by `position`. A template has at least one.

### Report

A report about one client for one recipient type.

- `status`: `DRAFT` until "Nagekeken en goedgekeurd"; approving sets `approvedAt` and
  `approvedById`. Any later change sets it back to `DRAFT`.
- Cannot be approved while a paragraph still contains `[Aan te vullen door behandelaar]`.
- `addressee` only for `CLIENT_OR_PARENTS`.
- `sharingConsent` is required at approval for `SCHOOL_CLB`, `GP_REFERRER`, and for parents of
  an adult or a competent minor.
- `templateId` becomes null when a practitioner's template is deleted; the report keeps its
  own sections.
- Only for a client that is not archived. An approved report stays in the record.

### ReportSource

A timeline entry chosen as input for a report (at least one, all confirmed, same client).
`includedDespiteThirdPartyData` records that a third-party entry was added on purpose.

### ReportSection

A section of one report, copied from the template and then edited freely.

### ReportParagraph

A paragraph of a section. Has at least one citation or contains
`[Aan te vullen door behandelaar]`; without either, the UI marks it "zonder bron".

### SourceCitation

Links a paragraph to a timeline entry it is based on. The entry cannot be deleted while
cited (Restrict).

### ReportRevision

One free instruction to the AI, for the whole report (`paragraphId = null`) or one paragraph.
`previousContent` holds the sections, paragraphs and citations from before, so it can be
undone. Linked to the `AiAuditLog` of that call.

- `RecipientType`: `CLIENT_OR_PARENTS`, `SCHOOL_CLB`, `GP_REFERRER`. Each has one standard
  template and its own tone.
- `Addressee`: `CLIENT`, `PARENTS`.
- `ReportStatus`: `DRAFT`, `APPROVED`.

## AI

Rules: product PRD, "AI-functies en grenzen" and "Privacy en GDPR".

### PromptTemplate

A versioned instruction for one AI action (`key` + `version` unique). A version that a log
row refers to is never edited: add a new version.

### AiAuditLog

One row per AI call: action, status, who, which client/entry/report, prompt version, model,
region, number of replaced identifiers, tokens, duration and error code. Never prompt or
response text. Links to client, entry and report become null when those are deleted
(SetNull), so the log survives.

- `AiAction`: `TRANSCRIBE_HANDWRITING` (sets `timelineEntryId`), `DRAFT_REPORT` and
  `REVISE_REPORT` (set `reportId`).
- `AiRunStatus`: `SUCCEEDED`, `FAILED`.
