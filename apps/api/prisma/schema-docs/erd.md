# ERD: Database schema v1

Generated from `apps/api/prisma/schema.prisma` by `pnpm db:docs`. Do not edit by hand.

```mermaid
erDiagram
  user {
    TEXT id PK
    TEXT name
    TEXT email UK
    BOOLEAN emailVerified
    TEXT image
    TEXT username UK
    TEXT displayUsername
    TIMESTAMP createdAt
    TIMESTAMP updatedAt
  }
  session {
    TEXT id PK
    TIMESTAMP expiresAt
    TEXT token UK
    TIMESTAMP createdAt
    TIMESTAMP updatedAt
    TEXT ipAddress
    TEXT userAgent
    TEXT userId FK
  }
  account {
    TEXT id PK
    TEXT accountId
    TEXT providerId
    TEXT userId FK
    TEXT accessToken
    TEXT refreshToken
    TEXT idToken
    TIMESTAMP accessTokenExpiresAt
    TIMESTAMP refreshTokenExpiresAt
    TEXT scope
    TEXT password
    TIMESTAMP createdAt
    TIMESTAMP updatedAt
  }
  verification {
    TEXT id PK
    TEXT identifier
    TEXT value
    TIMESTAMP expiresAt
    TIMESTAMP createdAt
    TIMESTAMP updatedAt
  }
  practice {
    TEXT id PK
    TEXT name
    TIMESTAMP createdAt
    TIMESTAMP updatedAt
  }
  practice_membership {
    TEXT id PK
    TEXT practiceId FK
    TEXT userId FK, UK
    BOOLEAN isPractitioner
    BOOLEAN isPracticeAdmin
    Profession profession
    BOOLEAN isWugRecognized
    BOOLEAN mustChangePassword
    TIMESTAMP deactivatedAt
    TIMESTAMP createdAt
    TIMESTAMP updatedAt
  }
  care_relationship {
    TEXT id PK
    TEXT practitionerId FK
    TEXT clientId FK
    TIMESTAMP createdAt
  }
  client {
    TEXT id PK
    TEXT practiceId FK
    TEXT firstName
    TEXT lastName
    DATE birthDate
    TEXT nationalRegistryNumberEncrypted
    MinorCompetenceStatus minorCompetence
    TIMESTAMP minorCompetenceAssessedAt
    NamingStyle namingStyle
    TIMESTAMP archivedAt
    TIMESTAMP createdAt
    TIMESTAMP updatedAt
  }
  related_person {
    TEXT id PK
    TEXT clientId FK
    RelatedPersonRole role
    TEXT name
    TEXT organisation
    TIMESTAMP createdAt
    TIMESTAMP updatedAt
  }
  informed_consent {
    TEXT id PK
    TEXT clientId FK
    ConsentType type
    ConsentStatus status
    ConsentGiver givenBy
    TEXT guardianId FK
    TEXT reportId FK, UK
    DATE decidedOn
    TEXT recordedById FK
    TIMESTAMP createdAt
  }
  timeline_entry {
    TEXT id PK
    TEXT clientId FK
    TEXT authorId FK
    TimelineEntryType type
    InputMode inputMode
    DATE occurredOn
    INTEGER sessionNumber
    TEXT content
    BOOLEAN containsThirdPartyData
    TIMESTAMP confirmedAt
    TIMESTAMP createdAt
    TIMESTAMP updatedAt
  }
  attachment {
    TEXT id PK
    TEXT timelineEntryId FK
    TEXT fileName
    TEXT mimeType
    INTEGER sizeBytes
    TEXT storageKey UK
    INTEGER position
    TIMESTAMP createdAt
  }
  report_template {
    TEXT id PK
    TEXT ownerId FK
    TEXT name
    RecipientType recipientType
    TIMESTAMP createdAt
    TIMESTAMP updatedAt
  }
  template_section {
    TEXT id PK
    TEXT templateId FK
    TEXT title
    INTEGER position
  }
  report {
    TEXT id PK
    TEXT clientId FK
    TEXT authorId FK
    TEXT templateId FK
    RecipientType recipientType
    Addressee addressee
    NamingStyle namingStyle
    ReportStatus status
    DATE periodFrom
    DATE periodTo
    TIMESTAMP approvedAt
    TEXT approvedById FK
    TIMESTAMP createdAt
    TIMESTAMP updatedAt
  }
  report_source {
    TEXT reportId PK, FK
    TEXT timelineEntryId PK, FK
    BOOLEAN includedDespiteThirdPartyData
  }
  report_section {
    TEXT id PK
    TEXT reportId FK
    TEXT title
    INTEGER position
  }
  report_paragraph {
    TEXT id PK
    TEXT sectionId FK
    INTEGER position
    TEXT text
    TIMESTAMP createdAt
    TIMESTAMP updatedAt
  }
  source_citation {
    TEXT paragraphId PK, FK
    TEXT timelineEntryId PK, FK
  }
  report_revision {
    TEXT id PK
    TEXT reportId FK
    TEXT paragraphId FK
    TEXT instruction
    JSONB previousContent
    TEXT createdById FK
    TEXT aiAuditLogId FK, UK
    TIMESTAMP createdAt
  }
  prompt_template {
    TEXT id PK
    TEXT key
    INTEGER version
    TEXT body
    TIMESTAMP createdAt
  }
  ai_audit_log {
    TEXT id PK
    AiAction action
    AiRunStatus status
    TEXT userId FK
    TEXT clientId FK
    TEXT timelineEntryId FK
    TEXT reportId FK
    TEXT promptTemplateId FK
    TEXT model
    TEXT region
    INTEGER replacedIdentifierCount
    INTEGER inputTokens
    INTEGER outputTokens
    INTEGER durationMs
    TEXT errorCode
    TIMESTAMP createdAt
  }
  user ||--o{ session : "userId"
  user ||--o{ account : "userId"
  practice ||--o{ practice_membership : "practiceId"
  user ||--o| practice_membership : "userId"
  practice_membership ||--o{ care_relationship : "practitionerId"
  client ||--o{ care_relationship : "clientId"
  practice ||--o{ client : "practiceId"
  client ||--o{ related_person : "clientId"
  client ||--o{ informed_consent : "clientId"
  related_person |o--o{ informed_consent : "guardianId"
  report |o--o| informed_consent : "reportId"
  practice_membership ||--o{ informed_consent : "recordedById"
  client ||--o{ timeline_entry : "clientId"
  practice_membership ||--o{ timeline_entry : "authorId"
  timeline_entry ||--o{ attachment : "timelineEntryId"
  practice_membership |o--o{ report_template : "ownerId"
  report_template ||--o{ template_section : "templateId"
  client ||--o{ report : "clientId"
  practice_membership ||--o{ report : "authorId"
  report_template |o--o{ report : "templateId"
  practice_membership |o--o{ report : "approvedById"
  report ||--o{ report_source : "reportId"
  timeline_entry ||--o{ report_source : "timelineEntryId"
  report ||--o{ report_section : "reportId"
  report_section ||--o{ report_paragraph : "sectionId"
  report_paragraph ||--o{ source_citation : "paragraphId"
  timeline_entry ||--o{ source_citation : "timelineEntryId"
  report ||--o{ report_revision : "reportId"
  report_paragraph |o--o{ report_revision : "paragraphId"
  practice_membership ||--o{ report_revision : "createdById"
  ai_audit_log |o--o| report_revision : "aiAuditLogId"
  practice_membership ||--o{ ai_audit_log : "userId"
  client |o--o{ ai_audit_log : "clientId"
  timeline_entry |o--o{ ai_audit_log : "timelineEntryId"
  report |o--o{ ai_audit_log : "reportId"
  prompt_template ||--o{ ai_audit_log : "promptTemplateId"
```
