import { readFileSync, writeFileSync } from 'node:fs';
import { resolve } from 'node:path';
import { Parser, importer } from '@dbml/core';

type Schema = ReturnType<typeof Parser.parse>['schemas'][number];
type Table = Schema['tables'][number];
type Ref = Schema['refs'][number];

// Turns prisma/schema-docs/schema.sql (generated from schema.prisma) into DBML and a Mermaid ERD.
const DOCS_DIR = resolve(__dirname, 'schema-docs');
const sql = readFileSync(resolve(DOCS_DIR, 'schema.sql'), 'utf8');

function indexedColumns(table: Table, kind: 'pk' | 'unique'): Set<string> {
  const columns = table.indexes
    .filter((index) => index[kind] && (kind === 'pk' || index.columns.length === 1))
    .flatMap((index) => index.columns.map((column) => String(column.value)));
  return new Set(columns);
}

function foreignKeyColumns(refs: Ref[], tableName: string): Set<string> {
  const columns = refs
    .flatMap((ref) => ref.endpoints)
    .filter(
      (endpoint) =>
        endpoint.tableName === tableName &&
        endpoint.relation !== '1' &&
        endpoint.relation !== '0..1',
    )
    .flatMap((endpoint) => endpoint.fieldNames);
  return new Set(columns);
}

function entityBlock(table: Table, refs: Ref[]): string {
  const primary = indexedColumns(table, 'pk');
  const unique = indexedColumns(table, 'unique');
  const foreign = foreignKeyColumns(refs, table.name);
  const lines = table.fields.map((field) => {
    const keys = [
      primary.has(field.name) && 'PK',
      foreign.has(field.name) && 'FK',
      unique.has(field.name) && 'UK',
    ];
    const type = String(field.type.type_name).replace(/\W.*$/, '');
    return `    ${type} ${field.name} ${keys.filter(Boolean).join(', ')}`.trimEnd();
  });
  return [`  ${table.name} {`, ...lines, '  }'].join('\n');
}

function relationLine(ref: Ref, tables: Table[]): string {
  const parent = ref.endpoints.find(
    (endpoint) => endpoint.relation === '1' || endpoint.relation === '0..1',
  );
  const child = ref.endpoints.find((endpoint) => endpoint !== parent);
  if (!parent || !child) {
    throw new Error(`Relation ${ref.name} has no parent and child side`);
  }
  const childTable = tables.find((table) => table.name === child.tableName);
  const isOneToOne =
    childTable !== undefined &&
    child.fieldNames.every((name) => indexedColumns(childTable, 'unique').has(name));
  const parentMark = parent.relation === '1' ? '||' : '|o';
  const childMark = isOneToOne ? 'o|' : 'o{';
  return `  ${parent.tableName} ${parentMark}--${childMark} ${child.tableName} : "${child.fieldNames.join(', ')}"`;
}

function mermaidErd(): string {
  const schema = Parser.parse(sql, 'postgres').schemas[0];
  if (!schema) {
    throw new Error('schema.sql contains no tables');
  }
  const { tables, refs } = schema;
  const body = [
    ...tables.map((table) => entityBlock(table, refs)),
    ...refs.map((ref) => relationLine(ref, tables)),
  ];
  const intro =
    '# ERD: Database schema v1\n\nGenerated from `apps/api/prisma/schema.prisma` by `pnpm db:docs`. Do not edit by hand.\n';
  return `${intro}\n\`\`\`mermaid\nerDiagram\n${body.join('\n')}\n\`\`\`\n`;
}

writeFileSync(resolve(DOCS_DIR, 'schema.dbml'), importer.import(sql, 'postgres'));
writeFileSync(resolve(DOCS_DIR, 'erd.md'), mermaidErd());
console.log(`Schema docs written to ${DOCS_DIR}`);
