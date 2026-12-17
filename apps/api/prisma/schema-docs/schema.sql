-- CreateSchema
CREATE SCHEMA IF NOT EXISTS "public";

-- CreateEnum
CREATE TYPE "Profession" AS ENUM ('CLINICAL_PSYCHOLOGIST', 'CLINICAL_ORTHOPEDAGOGUE');

-- CreateEnum
CREATE TYPE "MinorCompetenceStatus" AS ENUM ('ADULT', 'COMPETENT', 'NOT_COMPETENT', 'NOT_ASSESSED');

-- CreateEnum
CREATE TYPE "NamingStyle" AS ENUM ('FIRST_NAME', 'CLIENT_LABEL');

-- CreateEnum
CREATE TYPE "RelatedPersonRole" AS ENUM ('PARENT', 'GUARDIAN', 'GP', 'SCHOOL', 'OTHER_REFERRER');

-- CreateEnum
CREATE TYPE "ConsentType" AS ENUM ('AI_PROCESSING', 'SHARING');

-- CreateEnum
CREATE TYPE "ConsentStatus" AS ENUM ('GIVEN', 'REFUSED', 'WITHDRAWN');

-- CreateEnum
CREATE TYPE "ConsentGiver" AS ENUM ('CLIENT', 'LEGAL_GUARDIAN');

-- CreateEnum
CREATE TYPE "TimelineEntryType" AS ENUM ('SESSION_NOTE', 'EMAIL', 'SMS', 'PHONE_NOTE', 'DOCUMENT', 'OTHER');

-- CreateEnum
CREATE TYPE "InputMode" AS ENUM ('MANUAL', 'DOCUMENT_UPLOAD', 'HANDWRITING_PHOTO');

-- CreateEnum
CREATE TYPE "RecipientType" AS ENUM ('CLIENT_OR_PARENTS', 'SCHOOL_CLB', 'GP_REFERRER');

-- CreateEnum
CREATE TYPE "Addressee" AS ENUM ('CLIENT', 'PARENTS');

-- CreateEnum
CREATE TYPE "ReportStatus" AS ENUM ('DRAFT', 'APPROVED');

-- CreateEnum
CREATE TYPE "AiAction" AS ENUM ('TRANSCRIBE_HANDWRITING', 'DRAFT_REPORT', 'REVISE_REPORT');

-- CreateEnum
CREATE TYPE "AiRunStatus" AS ENUM ('SUCCEEDED', 'FAILED');

-- CreateTable
CREATE TABLE "user" (
    "id" TEXT NOT NULL,
    "name" TEXT NOT NULL,
    "email" TEXT NOT NULL,
    "emailVerified" BOOLEAN NOT NULL,
    "image" TEXT,
    "username" TEXT,
    "displayUsername" TEXT,
    "createdAt" TIMESTAMP(3) NOT NULL,
    "updatedAt" TIMESTAMP(3) NOT NULL,

    CONSTRAINT "user_pkey" PRIMARY KEY ("id")
);

-- CreateTable
CREATE TABLE "session" (
    "id" TEXT NOT NULL,
    "expiresAt" TIMESTAMP(3) NOT NULL,
    "token" TEXT NOT NULL,
    "createdAt" TIMESTAMP(3) NOT NULL,
    "updatedAt" TIMESTAMP(3) NOT NULL,
    "ipAddress" TEXT,
    "userAgent" TEXT,
    "userId" TEXT NOT NULL,

    CONSTRAINT "session_pkey" PRIMARY KEY ("id")
);

-- CreateTable
CREATE TABLE "account" (
    "id" TEXT NOT NULL,
    "accountId" TEXT NOT NULL,
    "providerId" TEXT NOT NULL,
    "userId" TEXT NOT NULL,
    "accessToken" TEXT,
    "refreshToken" TEXT,
    "idToken" TEXT,
    "accessTokenExpiresAt" TIMESTAMP(3),
    "refreshTokenExpiresAt" TIMESTAMP(3),
    "scope" TEXT,
    "password" TEXT,
    "createdAt" TIMESTAMP(3) NOT NULL,
    "updatedAt" TIMESTAMP(3) NOT NULL,

    CONSTRAINT "account_pkey" PRIMARY KEY ("id")
);

-- CreateTable
CREATE TABLE "verification" (
    "id" TEXT NOT NULL,
    "identifier" TEXT NOT NULL,
    "value" TEXT NOT NULL,
    "expiresAt" TIMESTAMP(3) NOT NULL,
    "createdAt" TIMESTAMP(3),
    "updatedAt" TIMESTAMP(3),

    CONSTRAINT "verification_pkey" PRIMARY KEY ("id")
);

-- CreateTable
CREATE TABLE "practice" (
    "id" TEXT NOT NULL,
    "name" TEXT NOT NULL,
    "createdAt" TIMESTAMP(3) NOT NULL DEFAULT CURRENT_TIMESTAMP,
    "updatedAt" TIMESTAMP(3) NOT NULL,

    CONSTRAINT "practice_pkey" PRIMARY KEY ("id")
);

-- CreateTable
CREATE TABLE "practice_membership" (
    "id" TEXT NOT NULL,
    "practiceId" TEXT NOT NULL,
    "userId" TEXT NOT NULL,
    "isPractitioner" BOOLEAN NOT NULL DEFAULT false,
    "isPracticeAdmin" BOOLEAN NOT NULL DEFAULT false,
    "profession" "Profession",
    "isWugRecognized" BOOLEAN NOT NULL DEFAULT false,
    "mustChangePassword" BOOLEAN NOT NULL DEFAULT true,
    "deactivatedAt" TIMESTAMP(3),
    "createdAt" TIMESTAMP(3) NOT NULL DEFAULT CURRENT_TIMESTAMP,
    "updatedAt" TIMESTAMP(3) NOT NULL,

    CONSTRAINT "practice_membership_pkey" PRIMARY KEY ("id")
);

-- CreateTable
CREATE TABLE "care_relationship" (
    "id" TEXT NOT NULL,
    "practitionerId" TEXT NOT NULL,
    "clientId" TEXT NOT NULL,
    "createdAt" TIMESTAMP(3) NOT NULL DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT "care_relationship_pkey" PRIMARY KEY ("id")
);

-- CreateTable
CREATE TABLE "client" (
    "id" TEXT NOT NULL,
    "practiceId" TEXT NOT NULL,
    "firstName" TEXT NOT NULL,
    "lastName" TEXT NOT NULL,
    "birthDate" DATE NOT NULL,
    "nationalRegistryNumberEncrypted" TEXT,
    "minorCompetence" "MinorCompetenceStatus" NOT NULL,
    "minorCompetenceAssessedAt" TIMESTAMP(3),
    "namingStyle" "NamingStyle" NOT NULL DEFAULT 'FIRST_NAME',
    "archivedAt" TIMESTAMP(3),
    "createdAt" TIMESTAMP(3) NOT NULL DEFAULT CURRENT_TIMESTAMP,
    "updatedAt" TIMESTAMP(3) NOT NULL,

    CONSTRAINT "client_pkey" PRIMARY KEY ("id")
);

-- CreateTable
CREATE TABLE "related_person" (
    "id" TEXT NOT NULL,
    "clientId" TEXT NOT NULL,
    "role" "RelatedPersonRole" NOT NULL,
    "name" TEXT NOT NULL,
    "organisation" TEXT,
    "createdAt" TIMESTAMP(3) NOT NULL DEFAULT CURRENT_TIMESTAMP,
    "updatedAt" TIMESTAMP(3) NOT NULL,

    CONSTRAINT "related_person_pkey" PRIMARY KEY ("id")
);

-- CreateTable
CREATE TABLE "informed_consent" (
    "id" TEXT NOT NULL,
    "clientId" TEXT NOT NULL,
    "type" "ConsentType" NOT NULL,
    "status" "ConsentStatus" NOT NULL,
    "givenBy" "ConsentGiver" NOT NULL,
    "guardianId" TEXT,
    "reportId" TEXT,
    "decidedOn" DATE NOT NULL,
    "recordedById" TEXT NOT NULL,
    "createdAt" TIMESTAMP(3) NOT NULL DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT "informed_consent_pkey" PRIMARY KEY ("id")
);

-- CreateTable
CREATE TABLE "timeline_entry" (
    "id" TEXT NOT NULL,
    "clientId" TEXT NOT NULL,
    "authorId" TEXT NOT NULL,
    "type" "TimelineEntryType" NOT NULL,
    "inputMode" "InputMode" NOT NULL,
    "occurredOn" DATE NOT NULL,
    "sessionNumber" INTEGER,
    "content" TEXT NOT NULL,
    "containsThirdPartyData" BOOLEAN NOT NULL DEFAULT false,
    "confirmedAt" TIMESTAMP(3),
    "createdAt" TIMESTAMP(3) NOT NULL DEFAULT CURRENT_TIMESTAMP,
    "updatedAt" TIMESTAMP(3) NOT NULL,

    CONSTRAINT "timeline_entry_pkey" PRIMARY KEY ("id")
);

-- CreateTable
CREATE TABLE "attachment" (
    "id" TEXT NOT NULL,
    "timelineEntryId" TEXT NOT NULL,
    "fileName" TEXT NOT NULL,
    "mimeType" TEXT NOT NULL,
    "sizeBytes" INTEGER NOT NULL,
    "storageKey" TEXT NOT NULL,
    "position" INTEGER NOT NULL,
    "createdAt" TIMESTAMP(3) NOT NULL DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT "attachment_pkey" PRIMARY KEY ("id")
);

-- CreateTable
CREATE TABLE "report_template" (
    "id" TEXT NOT NULL,
    "ownerId" TEXT,
    "name" TEXT NOT NULL,
    "recipientType" "RecipientType" NOT NULL,
    "createdAt" TIMESTAMP(3) NOT NULL DEFAULT CURRENT_TIMESTAMP,
    "updatedAt" TIMESTAMP(3) NOT NULL,

    CONSTRAINT "report_template_pkey" PRIMARY KEY ("id")
);

-- CreateTable
CREATE TABLE "template_section" (
    "id" TEXT NOT NULL,
    "templateId" TEXT NOT NULL,
    "title" TEXT NOT NULL,
    "position" INTEGER NOT NULL,

    CONSTRAINT "template_section_pkey" PRIMARY KEY ("id")
);

-- CreateTable
CREATE TABLE "report" (
    "id" TEXT NOT NULL,
    "clientId" TEXT NOT NULL,
    "authorId" TEXT NOT NULL,
    "templateId" TEXT,
    "recipientType" "RecipientType" NOT NULL,
    "addressee" "Addressee",
    "namingStyle" "NamingStyle" NOT NULL,
    "status" "ReportStatus" NOT NULL DEFAULT 'DRAFT',
    "periodFrom" DATE,
    "periodTo" DATE,
    "approvedAt" TIMESTAMP(3),
    "approvedById" TEXT,
    "createdAt" TIMESTAMP(3) NOT NULL DEFAULT CURRENT_TIMESTAMP,
    "updatedAt" TIMESTAMP(3) NOT NULL,

    CONSTRAINT "report_pkey" PRIMARY KEY ("id")
);

-- CreateTable
CREATE TABLE "report_source" (
    "reportId" TEXT NOT NULL,
    "timelineEntryId" TEXT NOT NULL,
    "includedDespiteThirdPartyData" BOOLEAN NOT NULL DEFAULT false,

    CONSTRAINT "report_source_pkey" PRIMARY KEY ("reportId","timelineEntryId")
);

-- CreateTable
CREATE TABLE "report_section" (
    "id" TEXT NOT NULL,
    "reportId" TEXT NOT NULL,
    "title" TEXT NOT NULL,
    "position" INTEGER NOT NULL,

    CONSTRAINT "report_section_pkey" PRIMARY KEY ("id")
);

-- CreateTable
CREATE TABLE "report_paragraph" (
    "id" TEXT NOT NULL,
    "sectionId" TEXT NOT NULL,
    "position" INTEGER NOT NULL,
    "text" TEXT NOT NULL,
    "createdAt" TIMESTAMP(3) NOT NULL DEFAULT CURRENT_TIMESTAMP,
    "updatedAt" TIMESTAMP(3) NOT NULL,

    CONSTRAINT "report_paragraph_pkey" PRIMARY KEY ("id")
);

-- CreateTable
CREATE TABLE "source_citation" (
    "paragraphId" TEXT NOT NULL,
    "timelineEntryId" TEXT NOT NULL,

    CONSTRAINT "source_citation_pkey" PRIMARY KEY ("paragraphId","timelineEntryId")
);

-- CreateTable
CREATE TABLE "report_revision" (
    "id" TEXT NOT NULL,
    "reportId" TEXT NOT NULL,
    "paragraphId" TEXT,
    "instruction" TEXT NOT NULL,
    "previousContent" JSONB NOT NULL,
    "createdById" TEXT NOT NULL,
    "aiAuditLogId" TEXT,
    "createdAt" TIMESTAMP(3) NOT NULL DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT "report_revision_pkey" PRIMARY KEY ("id")
);

-- CreateTable
CREATE TABLE "prompt_template" (
    "id" TEXT NOT NULL,
    "key" TEXT NOT NULL,
    "version" INTEGER NOT NULL,
    "body" TEXT NOT NULL,
    "createdAt" TIMESTAMP(3) NOT NULL DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT "prompt_template_pkey" PRIMARY KEY ("id")
);

-- CreateTable
CREATE TABLE "ai_audit_log" (
    "id" TEXT NOT NULL,
    "action" "AiAction" NOT NULL,
    "status" "AiRunStatus" NOT NULL,
    "userId" TEXT NOT NULL,
    "clientId" TEXT,
    "timelineEntryId" TEXT,
    "reportId" TEXT,
    "promptTemplateId" TEXT NOT NULL,
    "model" TEXT NOT NULL,
    "region" TEXT NOT NULL,
    "replacedIdentifierCount" INTEGER NOT NULL DEFAULT 0,
    "inputTokens" INTEGER,
    "outputTokens" INTEGER,
    "durationMs" INTEGER,
    "errorCode" TEXT,
    "createdAt" TIMESTAMP(3) NOT NULL DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT "ai_audit_log_pkey" PRIMARY KEY ("id")
);

-- CreateIndex
CREATE UNIQUE INDEX "user_email_key" ON "user"("email");

-- CreateIndex
CREATE UNIQUE INDEX "user_username_key" ON "user"("username");

-- CreateIndex
CREATE UNIQUE INDEX "session_token_key" ON "session"("token");

-- CreateIndex
CREATE INDEX "session_userId_idx" ON "session"("userId");

-- CreateIndex
CREATE INDEX "account_userId_idx" ON "account"("userId");

-- CreateIndex
CREATE INDEX "verification_identifier_idx" ON "verification"("identifier");

-- CreateIndex
CREATE UNIQUE INDEX "practice_membership_userId_key" ON "practice_membership"("userId");

-- CreateIndex
CREATE INDEX "practice_membership_practiceId_idx" ON "practice_membership"("practiceId");

-- CreateIndex
CREATE INDEX "care_relationship_clientId_idx" ON "care_relationship"("clientId");

-- CreateIndex
CREATE UNIQUE INDEX "care_relationship_practitionerId_clientId_key" ON "care_relationship"("practitionerId", "clientId");

-- CreateIndex
CREATE INDEX "client_practiceId_idx" ON "client"("practiceId");

-- CreateIndex
CREATE INDEX "related_person_clientId_idx" ON "related_person"("clientId");

-- CreateIndex
CREATE UNIQUE INDEX "informed_consent_reportId_key" ON "informed_consent"("reportId");

-- CreateIndex
CREATE INDEX "informed_consent_clientId_type_idx" ON "informed_consent"("clientId", "type");

-- CreateIndex
CREATE INDEX "timeline_entry_clientId_occurredOn_idx" ON "timeline_entry"("clientId", "occurredOn");

-- CreateIndex
CREATE UNIQUE INDEX "attachment_storageKey_key" ON "attachment"("storageKey");

-- CreateIndex
CREATE INDEX "attachment_timelineEntryId_idx" ON "attachment"("timelineEntryId");

-- CreateIndex
CREATE INDEX "report_template_ownerId_idx" ON "report_template"("ownerId");

-- CreateIndex
CREATE INDEX "template_section_templateId_idx" ON "template_section"("templateId");

-- CreateIndex
CREATE INDEX "report_clientId_idx" ON "report"("clientId");

-- CreateIndex
CREATE INDEX "report_source_timelineEntryId_idx" ON "report_source"("timelineEntryId");

-- CreateIndex
CREATE INDEX "report_section_reportId_idx" ON "report_section"("reportId");

-- CreateIndex
CREATE INDEX "report_paragraph_sectionId_idx" ON "report_paragraph"("sectionId");

-- CreateIndex
CREATE INDEX "source_citation_timelineEntryId_idx" ON "source_citation"("timelineEntryId");

-- CreateIndex
CREATE UNIQUE INDEX "report_revision_aiAuditLogId_key" ON "report_revision"("aiAuditLogId");

-- CreateIndex
CREATE INDEX "report_revision_reportId_idx" ON "report_revision"("reportId");

-- CreateIndex
CREATE UNIQUE INDEX "prompt_template_key_version_key" ON "prompt_template"("key", "version");

-- CreateIndex
CREATE INDEX "ai_audit_log_clientId_idx" ON "ai_audit_log"("clientId");

-- CreateIndex
CREATE INDEX "ai_audit_log_userId_createdAt_idx" ON "ai_audit_log"("userId", "createdAt");

-- AddForeignKey
ALTER TABLE "session" ADD CONSTRAINT "session_userId_fkey" FOREIGN KEY ("userId") REFERENCES "user"("id") ON DELETE CASCADE ON UPDATE CASCADE;

-- AddForeignKey
ALTER TABLE "account" ADD CONSTRAINT "account_userId_fkey" FOREIGN KEY ("userId") REFERENCES "user"("id") ON DELETE CASCADE ON UPDATE CASCADE;

-- AddForeignKey
ALTER TABLE "practice_membership" ADD CONSTRAINT "practice_membership_practiceId_fkey" FOREIGN KEY ("practiceId") REFERENCES "practice"("id") ON DELETE RESTRICT ON UPDATE CASCADE;

-- AddForeignKey
ALTER TABLE "practice_membership" ADD CONSTRAINT "practice_membership_userId_fkey" FOREIGN KEY ("userId") REFERENCES "user"("id") ON DELETE RESTRICT ON UPDATE CASCADE;

-- AddForeignKey
ALTER TABLE "care_relationship" ADD CONSTRAINT "care_relationship_practitionerId_fkey" FOREIGN KEY ("practitionerId") REFERENCES "practice_membership"("id") ON DELETE RESTRICT ON UPDATE CASCADE;

-- AddForeignKey
ALTER TABLE "care_relationship" ADD CONSTRAINT "care_relationship_clientId_fkey" FOREIGN KEY ("clientId") REFERENCES "client"("id") ON DELETE CASCADE ON UPDATE CASCADE;

-- AddForeignKey
ALTER TABLE "client" ADD CONSTRAINT "client_practiceId_fkey" FOREIGN KEY ("practiceId") REFERENCES "practice"("id") ON DELETE RESTRICT ON UPDATE CASCADE;

-- AddForeignKey
ALTER TABLE "related_person" ADD CONSTRAINT "related_person_clientId_fkey" FOREIGN KEY ("clientId") REFERENCES "client"("id") ON DELETE CASCADE ON UPDATE CASCADE;

-- AddForeignKey
ALTER TABLE "informed_consent" ADD CONSTRAINT "informed_consent_clientId_fkey" FOREIGN KEY ("clientId") REFERENCES "client"("id") ON DELETE CASCADE ON UPDATE CASCADE;

-- AddForeignKey
ALTER TABLE "informed_consent" ADD CONSTRAINT "informed_consent_guardianId_fkey" FOREIGN KEY ("guardianId") REFERENCES "related_person"("id") ON DELETE SET NULL ON UPDATE CASCADE;

-- AddForeignKey
ALTER TABLE "informed_consent" ADD CONSTRAINT "informed_consent_reportId_fkey" FOREIGN KEY ("reportId") REFERENCES "report"("id") ON DELETE CASCADE ON UPDATE CASCADE;

-- AddForeignKey
ALTER TABLE "informed_consent" ADD CONSTRAINT "informed_consent_recordedById_fkey" FOREIGN KEY ("recordedById") REFERENCES "practice_membership"("id") ON DELETE RESTRICT ON UPDATE CASCADE;

-- AddForeignKey
ALTER TABLE "timeline_entry" ADD CONSTRAINT "timeline_entry_clientId_fkey" FOREIGN KEY ("clientId") REFERENCES "client"("id") ON DELETE RESTRICT ON UPDATE CASCADE;

-- AddForeignKey
ALTER TABLE "timeline_entry" ADD CONSTRAINT "timeline_entry_authorId_fkey" FOREIGN KEY ("authorId") REFERENCES "practice_membership"("id") ON DELETE RESTRICT ON UPDATE CASCADE;

-- AddForeignKey
ALTER TABLE "attachment" ADD CONSTRAINT "attachment_timelineEntryId_fkey" FOREIGN KEY ("timelineEntryId") REFERENCES "timeline_entry"("id") ON DELETE CASCADE ON UPDATE CASCADE;

-- AddForeignKey
ALTER TABLE "report_template" ADD CONSTRAINT "report_template_ownerId_fkey" FOREIGN KEY ("ownerId") REFERENCES "practice_membership"("id") ON DELETE SET NULL ON UPDATE CASCADE;

-- AddForeignKey
ALTER TABLE "template_section" ADD CONSTRAINT "template_section_templateId_fkey" FOREIGN KEY ("templateId") REFERENCES "report_template"("id") ON DELETE CASCADE ON UPDATE CASCADE;

-- AddForeignKey
ALTER TABLE "report" ADD CONSTRAINT "report_clientId_fkey" FOREIGN KEY ("clientId") REFERENCES "client"("id") ON DELETE RESTRICT ON UPDATE CASCADE;

-- AddForeignKey
ALTER TABLE "report" ADD CONSTRAINT "report_authorId_fkey" FOREIGN KEY ("authorId") REFERENCES "practice_membership"("id") ON DELETE RESTRICT ON UPDATE CASCADE;

-- AddForeignKey
ALTER TABLE "report" ADD CONSTRAINT "report_templateId_fkey" FOREIGN KEY ("templateId") REFERENCES "report_template"("id") ON DELETE SET NULL ON UPDATE CASCADE;

-- AddForeignKey
ALTER TABLE "report" ADD CONSTRAINT "report_approvedById_fkey" FOREIGN KEY ("approvedById") REFERENCES "practice_membership"("id") ON DELETE SET NULL ON UPDATE CASCADE;

-- AddForeignKey
ALTER TABLE "report_source" ADD CONSTRAINT "report_source_reportId_fkey" FOREIGN KEY ("reportId") REFERENCES "report"("id") ON DELETE CASCADE ON UPDATE CASCADE;

-- AddForeignKey
ALTER TABLE "report_source" ADD CONSTRAINT "report_source_timelineEntryId_fkey" FOREIGN KEY ("timelineEntryId") REFERENCES "timeline_entry"("id") ON DELETE RESTRICT ON UPDATE CASCADE;

-- AddForeignKey
ALTER TABLE "report_section" ADD CONSTRAINT "report_section_reportId_fkey" FOREIGN KEY ("reportId") REFERENCES "report"("id") ON DELETE CASCADE ON UPDATE CASCADE;

-- AddForeignKey
ALTER TABLE "report_paragraph" ADD CONSTRAINT "report_paragraph_sectionId_fkey" FOREIGN KEY ("sectionId") REFERENCES "report_section"("id") ON DELETE CASCADE ON UPDATE CASCADE;

-- AddForeignKey
ALTER TABLE "source_citation" ADD CONSTRAINT "source_citation_paragraphId_fkey" FOREIGN KEY ("paragraphId") REFERENCES "report_paragraph"("id") ON DELETE CASCADE ON UPDATE CASCADE;

-- AddForeignKey
ALTER TABLE "source_citation" ADD CONSTRAINT "source_citation_timelineEntryId_fkey" FOREIGN KEY ("timelineEntryId") REFERENCES "timeline_entry"("id") ON DELETE RESTRICT ON UPDATE CASCADE;

-- AddForeignKey
ALTER TABLE "report_revision" ADD CONSTRAINT "report_revision_reportId_fkey" FOREIGN KEY ("reportId") REFERENCES "report"("id") ON DELETE CASCADE ON UPDATE CASCADE;

-- AddForeignKey
ALTER TABLE "report_revision" ADD CONSTRAINT "report_revision_paragraphId_fkey" FOREIGN KEY ("paragraphId") REFERENCES "report_paragraph"("id") ON DELETE SET NULL ON UPDATE CASCADE;

-- AddForeignKey
ALTER TABLE "report_revision" ADD CONSTRAINT "report_revision_createdById_fkey" FOREIGN KEY ("createdById") REFERENCES "practice_membership"("id") ON DELETE RESTRICT ON UPDATE CASCADE;

-- AddForeignKey
ALTER TABLE "report_revision" ADD CONSTRAINT "report_revision_aiAuditLogId_fkey" FOREIGN KEY ("aiAuditLogId") REFERENCES "ai_audit_log"("id") ON DELETE SET NULL ON UPDATE CASCADE;

-- AddForeignKey
ALTER TABLE "ai_audit_log" ADD CONSTRAINT "ai_audit_log_userId_fkey" FOREIGN KEY ("userId") REFERENCES "practice_membership"("id") ON DELETE RESTRICT ON UPDATE CASCADE;

-- AddForeignKey
ALTER TABLE "ai_audit_log" ADD CONSTRAINT "ai_audit_log_clientId_fkey" FOREIGN KEY ("clientId") REFERENCES "client"("id") ON DELETE SET NULL ON UPDATE CASCADE;

-- AddForeignKey
ALTER TABLE "ai_audit_log" ADD CONSTRAINT "ai_audit_log_timelineEntryId_fkey" FOREIGN KEY ("timelineEntryId") REFERENCES "timeline_entry"("id") ON DELETE SET NULL ON UPDATE CASCADE;

-- AddForeignKey
ALTER TABLE "ai_audit_log" ADD CONSTRAINT "ai_audit_log_reportId_fkey" FOREIGN KEY ("reportId") REFERENCES "report"("id") ON DELETE SET NULL ON UPDATE CASCADE;

-- AddForeignKey
ALTER TABLE "ai_audit_log" ADD CONSTRAINT "ai_audit_log_promptTemplateId_fkey" FOREIGN KEY ("promptTemplateId") REFERENCES "prompt_template"("id") ON DELETE RESTRICT ON UPDATE CASCADE;
