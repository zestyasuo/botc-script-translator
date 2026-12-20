<script lang="ts">
  import { normalizeId } from '$lib/utils/ids';
  import type { ScriptMeta } from '$lib/utils/ids';

  let search = '';
  let picked: string[] = [];

  export function getIds(): string[] {
    return picked;
  }
  export function getSuggestedMetaName(): string | null {
    return null;
  }
  export function getMeta(): ScriptMeta | null {
    return null;
  }

  function addPicked() {
    const id = normalizeId(search);
    if (!id) return;
    if (!picked.includes(id)) picked = [...picked, id];
    search = '';
  }
  function removePicked(id: string) {
    picked = picked.filter(x => x !== id);
  }
</script>

<div class="flex flex-col items-center">
  <p class="text-sm text-zinc-600 text-center mb-3">
    Мини-конструктор: введи id роли (латиница), нажми «+». Добавленные роли ниже.
  </p>
  <div class="flex items-center gap-2">
    <input
      class="w-60 rounded-lg border border-zinc-300 bg-white px-3 py-2 outline-none focus:ring-2 focus:ring-indigo-500"
      placeholder="например: washerwoman"
      bind:value={search}
      on:keydown={(e) => (e.key === 'Enter' ? (e.preventDefault(), addPicked()) : null)}
    />
    <button
      class="rounded-lg bg-indigo-600 px-4 py-2 text-white hover:bg-indigo-700 active:scale-[0.99]"
      on:click={addPicked}
    >+</button>
  </div>

  {#if picked.length > 0}
    <div class="mt-4 max-w-2xl">
      <div class="flex flex-wrap justify-center gap-2">
        {#each picked as id (id)}
          <span class="inline-flex items-center gap-2 rounded-full bg-indigo-50 px-3 py-1 text-sm text-indigo-900 ring-1 ring-indigo-200">
            <code class="text-indigo-700">{id}</code>
            <button
              class="rounded-full bg-indigo-600 px-2 py-0.5 text-white hover:bg-indigo-700"
              on:click={() => removePicked(id)}
              aria-label="Удалить"
            >&times;</button>
          </span>
        {/each}
      </div>
    </div>
  {/if}
</div>
