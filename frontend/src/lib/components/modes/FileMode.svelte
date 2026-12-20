<script lang="ts">
  import { normalizeIdsFromAny } from '$lib/utils/ids';
  import type { ScriptMeta } from '$lib/utils/ids';

  let fileInput: HTMLInputElement | null = null;
  let fileContent = ''; // для предпросмотра
  let suggestedName: string | null = null;
  let suggestedMeta: ScriptMeta | null = null;

  export function getIds(): string[] {
    if (!fileContent) return [];
    try {
      const parsed = JSON.parse(fileContent);
      const { ids, suggestedName: name, meta } = normalizeIdsFromAny(parsed);
      suggestedName = name ?? null;
      suggestedMeta = meta ?? null;
      return ids;
    } catch {
      suggestedMeta = null;
      return [];
    }
  }

  export function getSuggestedMetaName(): string | null {
    return suggestedName;
  }

  export function getMeta(): ScriptMeta | null {
    return suggestedMeta;
  }

  async function onFilePicked(e: Event) {
    const input = e.target as HTMLInputElement;
    const file = input.files?.[0];
    if (!file) return;
    fileContent = await file.text();
  }
</script>

<div class="flex flex-col items-center">
  <p class="text-sm text-zinc-600 text-center mb-3">
    Загрузите JSON: массив id или формат переводчика
    <code class="bg-zinc-100 rounded px-1">[{"{id:'_meta',name:'...'}"},{"{id:'chef'}"},...]</code>
  </p>
  <input
    bind:this={fileInput}
    type="file"
    accept=".json,application/json"
    on:change={onFilePicked}
    class="block w-full max-w-md text-sm text-zinc-700 file:mr-3 file:rounded-lg file:border-0 file:bg-indigo-600 file:px-4 file:py-2 file:text-white file:cursor-pointer hover:file:bg-indigo-700"
  />
  {#if fileContent}
    <details class="mt-4 w-full max-w-2xl">
      <summary class="cursor-pointer text-sm text-zinc-700">Показать содержимое файла</summary>
      <pre class="mt-2 max-h-60 overflow-auto rounded-lg bg-white p-3 text-xs ring-1 ring-zinc-200">{fileContent}</pre>
    </details>
  {/if}
</div>
