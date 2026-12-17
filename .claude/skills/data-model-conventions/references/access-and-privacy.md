# Access and privacy in queries

How API code reads and changes client data. General API rules (feature folders, DTOs,
`PrismaService`, Nest exceptions) are in `.claude/rules/api.md` and `auth.md`. The rules
below come from the [practice access](../../../../docs/planned/practice-access/practice-access-prd.md),
[client timeline](../../../../docs/planned/client-timeline/client-timeline-prd.md) and
[report drafting](../../../../docs/planned/report-drafting/report-drafting-prd.md) PRDs.

## 1. From logged-in user to membership

`@CurrentUser()` gives a better-auth `User`. Clinical rows point to `PracticeMembership`, so
every route that touches practice data starts by loading the membership:

```ts
const membership = await this.prisma.practiceMembership.findUnique({
  where: { userId: user.id },
});
if (!membership || membership.deactivatedAt) {
  throw new ForbiddenException(
    'Je account is niet actief. Neem contact op met je praktijkbeheerder.',
  );
}
```

- No membership or a deactivated one: no access at all.
- `mustChangePassword = true`: only the password change is allowed.
- Routes for clients, timeline and reports also need `membership.isPractitioner`.
- Routes for accounts need `membership.isPracticeAdmin` and only touch memberships with the
  same `practiceId`.

Write this lookup once in the first domain that needs it. When a second domain needs it,
move it to a shared place outside `domains/` (`general.md`: no shared helper before that).

## 2. Every client query is scoped by the care relationship

Never look up a client, or anything under it, by id alone. Put the care relationship in the
`where`:

```ts
const client = await this.prisma.client.findFirst({
  where: { id: clientId, careRelationships: { some: { practitionerId: membership.id } } },
});
if (!client) {
  throw new NotFoundException('Deze cliënt bestaat niet of je hebt er geen toegang toe.');
}
```

- The same `NotFoundException` and message for "does not exist" and "no access": the API
  never reveals that a client exists.
- Rows under a client (`TimelineEntry`, `Report`, `InformedConsent`, `RelatedPerson`, ...)
  are filtered through their client in the same way:
  `where: { id, client: { careRelationships: { some: { practitionerId: membership.id } } } }`.
- Lists only return the practitioner's own clients. No counts or hints about colleagues'
  clients, also not for an admin.
- Creating a client creates the `CareRelationship` for the creator in the same `create`
  (nested write).

## 3. Archived clients are read-only

Any create or update under a client with `archivedAt` set is refused with a
`ConflictException` ("Dit dossier is gearchiveerd. Haal het eerst uit het archief."). Reading
stays allowed. New reports are only for clients that are not archived.

## 4. Consent before AI

Before any AI call for a client:

```ts
const consent = await this.prisma.informedConsent.findFirst({
  where: { clientId, type: ConsentType.AI_PROCESSING },
  orderBy: { createdAt: 'desc' },
});
if (consent?.status !== ConsentStatus.GIVEN) {
  throw new ForbiddenException('Er is geen toestemming voor AI-verwerking bij deze cliënt.');
}
```

- Recording consent: refuse while `minorCompetence` is `NOT_ASSESSED`; `givenBy` must match
  the competence (`CLIENT` or `LEGAL_GUARDIAN` with a `guardianId` of role `PARENT` or
  `GUARDIAN`).
- Consent rows are only created, never updated or deleted.
- Use the Prisma enums (`ConsentType.AI_PROCESSING`), never bare strings (`general.md`).

## 5. What the AI may get and what is logged

- Only the sources the practitioner picked, only confirmed entries, never third-party entries
  unless added on purpose.
- Replace names and identifiers (client, related persons, national registry number) before
  the call; keep the mapping in a local variable only, never in the database or the log.
  Handwriting photos are the one exception and go unchanged (the user is warned first).
- Write one `AiAuditLog` row per call, also when it fails (`status: FAILED`, `errorCode`).
  Store counts and ids, never text.

## 6. Sensitive fields

- `nationalRegistryNumberEncrypted` is encrypted before it is stored and decrypted only for
  the client profile. List contracts don't contain it at all.
- Seed data and tests use fictional people only. Never real clients, respondents or
  practices.

## 7. Deleting

| What                                         | Rule                                                                                                                                                                                              |
| -------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `PracticeMembership`                         | Never deleted, only `deactivatedAt`. Not the last active admin of a practice.                                                                                                                     |
| `Client`                                     | Archive instead. Delete only without timeline entries and reports (the database refuses it otherwise; turn that into a clear message).                                                            |
| `TimelineEntry`                              | Only while no `APPROVED` report uses it. Remove its `ReportSource` and `SourceCitation` rows of draft reports first, in one transaction: those relations are Restrict and would block the delete. |
| `InformedConsent`                            | Never.                                                                                                                                                                                            |
| `AiAuditLog`                                 | Never.                                                                                                                                                                                            |
| Standard `ReportTemplate` (`ownerId = null`) | Never changed or deleted.                                                                                                                                                                         |

## 8. Tests

Journey tests (`.claude/rules/testing.md`) for client data always include one refusal: a
second practitioner in the same practice gets `404` on the first practitioner's client, and
an admin without the practitioner role gets no client at all.
