export function normalizeId(s: string): string {
  return s.trim().toLowerCase().replace(/[^a-z0-9_]/g, '');
}

export type ScriptMeta = Record<string, unknown> & { id: '_meta'; name?: string };

// Принимаем либо массив строк, либо "скрипт" [{id:"_meta",name:"..."},{id:"chef"},...]
export function normalizeIdsFromAny(input: unknown): { ids: string[]; suggestedName?: string; meta?: ScriptMeta } {
  if (!Array.isArray(input)) return { ids: [] };

  if (input.length > 0 && typeof input[0] === 'string') {
    return { ids: (input as string[]).map(normalizeId).filter(Boolean) };
  }

  const ids: string[] = [];
  let suggestedName: string | undefined;
  let meta: ScriptMeta | undefined;
  for (const x of input as any[]) {
    if (x && typeof x === 'object') {
      if (x.id === '_meta') {
        meta = { ...(x as Record<string, unknown>), id: '_meta' };
        if (x.name && !suggestedName) suggestedName = String(x.name);
      }
      if (x.id && x.id !== '_meta') ids.push(normalizeId(String(x.id)));
    }
    if (x && typeof x === 'string') {
      ids.push(normalizeId(x))
    }
  }
  return { ids, suggestedName, meta };
}
