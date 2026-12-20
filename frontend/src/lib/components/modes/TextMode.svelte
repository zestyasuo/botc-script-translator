<script lang="ts">
  import { normalizeId, normalizeIdsFromAny } from '$lib/utils/ids';
  import type { ScriptMeta } from '$lib/utils/ids';

  let textInput = '';
  let suggestedName: string | null = null;
  let suggestedMeta: ScriptMeta | null = null;

  export function getIds(): string[] {
    const raw = textInput.trim();
    suggestedName = null;
    suggestedMeta = null;
    if (!raw) return [];
    if (raw.startsWith('[')) {
      try {
        const arr = JSON.parse(raw);
        const { ids, suggestedName: name, meta } = normalizeIdsFromAny(arr);
        suggestedName = name ?? null;
        suggestedMeta = meta ?? null;
        return ids;
      } catch {
        return [];
      }
    }
    return raw.split(/[,\s]+/).map(normalizeId).filter(Boolean);
  }

  export function getSuggestedMetaName(): string | null {
    return suggestedName;
  }

  export function getMeta(): ScriptMeta | null {
    return suggestedMeta;
  }
</script>

<div class="flex flex-col items-center">
  <p class="text-sm text-zinc-600 text-center mb-3">
    Вставьте JSON-массив или CSV (через запятую) с id персонажей.
  </p>
  <textarea
    bind:value={textInput}
    rows="8"
    class="w-full max-w-2xl rounded-lg border border-zinc-300 bg-white p-3 outline-none focus:ring-2 focus:ring-indigo-500"
    placeholder='Например: imp, chef, librarian'
  ></textarea>
</div>
