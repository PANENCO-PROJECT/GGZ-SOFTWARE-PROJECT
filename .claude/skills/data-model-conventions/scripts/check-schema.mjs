// Checks that every model and enum in schema.prisma is described in references/models.md,
// and that apps/api/prisma/schema-docs/schema.sql matches the current schema.
// Run from the repo root: node .claude/skills/data-model-conventions/scripts/check-schema.mjs
import { execSync } from 'node:child_process';
import { readFileSync } from 'node:fs';
import { dirname, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';

const SKILL_DIR = resolve(dirname(fileURLToPath(import.meta.url)), '..');
const REPO_ROOT = resolve(SKILL_DIR, '../../..');
const SCHEMA = resolve(REPO_ROOT, 'apps/api/prisma/schema.prisma');
const SCHEMA_SQL = resolve(REPO_ROOT, 'apps/api/prisma/schema-docs/schema.sql');
const MODELS_DOC = resolve(SKILL_DIR, 'references/models.md');

function namesOf(kind, schema) {
  return [...schema.matchAll(new RegExp(`^${kind} (\\w+) \\{`, 'gm'))].map((match) => match[1]);
}

function missingFromModelsDoc() {
  const schema = readFileSync(SCHEMA, 'utf8');
  const doc = readFileSync(MODELS_DOC, 'utf8');
  const missingModels = namesOf('model', schema).filter(
    (name) => !new RegExp(`^### ${name}$`, 'm').test(doc),
  );
  const missingEnums = namesOf('enum', schema).filter(
    (name) => !new RegExp(`^- \`${name}\`:`, 'm').test(doc),
  );
  return [...missingModels.map((n) => `model ${n}`), ...missingEnums.map((n) => `enum ${n}`)];
}

function isSchemaSqlCurrent() {
  const generated = execSync(
    'pnpm --filter @app/api exec prisma migrate diff --from-empty --to-schema prisma/schema.prisma --script',
    { cwd: REPO_ROOT, encoding: 'utf8', stdio: ['ignore', 'pipe', 'inherit'] },
  );
  const normalize = (sql) => sql.replace(/\r\n/g, '\n').trim();
  return normalize(generated) === normalize(readFileSync(SCHEMA_SQL, 'utf8'));
}

const missing = missingFromModelsDoc();
const isSqlCurrent = isSchemaSqlCurrent();

for (const item of missing) {
  console.error(`Missing in references/models.md: ${item}`);
}
if (!isSqlCurrent) {
  console.error('apps/api/prisma/schema-docs is out of date: run `pnpm db:docs`.');
}
if (missing.length > 0 || !isSqlCurrent) {
  process.exit(1);
}
console.log('Data model check passed: models.md and schema-docs match schema.prisma.');
