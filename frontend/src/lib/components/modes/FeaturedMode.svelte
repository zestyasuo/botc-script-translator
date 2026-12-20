<script lang="ts">
  import { scriptPresets } from "$lib/scripts/presets";

  let query = "";

  $: normalizedQuery = query.trim().toLocaleLowerCase("ru");
  $: filteredPresets = normalizedQuery
    ? scriptPresets.filter((preset) =>
        [
          preset.label,
          preset.name,
          preset.author,
          preset.description,
          preset.sourceUrl,
          preset.ids.join(" "),
        ]
          .filter(Boolean)
          .join(" ")
          .toLocaleLowerCase("ru")
          .includes(normalizedQuery)
      )
    : scriptPresets;

  function hrefFor(slug: string): string {
    return `/${slug}`;
  }
</script>

<div class="space-y-4">
  <div class="space-y-2">
    <label class="block text-sm font-medium text-zinc-800" for="featured-search">
      Рекомендуемые скрипты
    </label>
    <div class="relative">
      <span
        class="pointer-events-none absolute inset-y-0 left-3 flex items-center text-zinc-400"
        aria-hidden="true">⌕</span
      >
      <input
        id="featured-search"
        class="w-full rounded-lg border border-zinc-300 bg-white py-2.5 pr-3 pl-9 text-zinc-900 shadow-sm outline-none transition placeholder:text-zinc-400 focus:border-indigo-500 focus:ring-2 focus:ring-indigo-200"
        type="search"
        bind:value={query}
        placeholder="Название, автор, персонаж или ссылка"
        autocomplete="off"
      />
    </div>
    <p class="text-xs text-zinc-500">
      Найдено: {filteredPresets.length} из {scriptPresets.length}
    </p>
  </div>

  {#if filteredPresets.length > 0}
    <ul class="grid gap-2 sm:grid-cols-2 lg:grid-cols-3">
      {#each filteredPresets as preset}
      <li>
        <a
          class="flex h-full flex-col rounded-lg border border-zinc-200 bg-white p-3 shadow-sm transition hover:border-indigo-300 hover:shadow-md active:translate-y-[1px]"
          href={hrefFor(preset.slug)}
          target="_blank"
          rel="noopener noreferrer"
        >
          <span class="flex items-start justify-between gap-3">
            <span class="text-sm font-semibold text-indigo-700">
              {#if preset.icon}<span aria-hidden="true">{preset.icon}</span>{/if}
              {preset.label}
            </span>
            <span class="text-zinc-400" aria-hidden="true">↗</span>
          </span>
          {#if preset.author}
            <span class="mt-1 text-xs text-zinc-500">Автор: {preset.author}</span>
          {/if}
          {#if preset.description}
            <span class="mt-1.5 text-xs text-zinc-600">{preset.description}</span>
          {/if}
        </a>
      </li>
      {/each}
    </ul>
  {:else}
    <p class="rounded-lg border border-dashed border-zinc-300 px-4 py-8 text-center text-sm text-zinc-500">
      Ничего не найдено. Попробуйте название, автора или ID персонажа.
    </p>
  {/if}
</div>
