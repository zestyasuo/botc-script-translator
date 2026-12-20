<script lang="ts">
  import type { Character } from "$lib/types";
  import { TEAM_LABEL_RU, groupByTeam, buildJinxPartners } from "$lib/normalize";

  import FabledStrip from "./FabledStrip.svelte";
  import GroupSection from "./GroupSection.svelte";

  export let title: string;
  export let characters: Character[] = [];

  const groups = groupByTeam(characters);
  const jinxMap = buildJinxPartners(characters);
  const partnersOf = (ch: Character) => jinxMap.get(ch.id) ?? [];

  const fabled = characters.filter((c) => c.team === "fabled");

  let showFlavor = false;
</script>

<svelte:head>
  <!-- Глобальные переменные типографики -->
  <link rel="stylesheet" href="/print.css" media="print" />
</svelte:head>

<section
  class="sheet-base print-root mx-auto max-w-[var(--sheet-max-w)]
         px-4 py-3 bg-stone-50 text-stone-900
         [background:radial-gradient(1100px_400px_at_50%_-100px,#faf6eb,transparent)_no-repeat]
         font-serif"
>
  <!-- Шапка -->
  <header class="relative flex items-center gap-[var(--gap-sm)] pb-[var(--gap-sm)]">
    <h1
      class="font-black tracking-wide text-stone-900 drop-shadow-[0_0_0.75px_#0002] text-xl-var"
    >
      {title}
    </h1>

    <div class="ml-auto flex items-center gap-[var(--gap-md)]">
      <!-- Переключатель флейвора (только экран) -->
      <label class="inline-flex items-center gap-2 text-sm-var text-stone-700 print-hidden">
        <input
          type="checkbox"
          bind:checked={showFlavor}
          class="h-4 w-4 accent-stone-700"
        />
        Показывать флейвор
      </label>

      {#if fabled.length}
        <FabledStrip {fabled} />
      {/if}
    </div>
  </header>

  <!-- декоративная линия -->
  <div class="mb-[var(--gap-sm)] h-[1px] w-full bg-gradient-to-r from-stone-300 via-stone-400 to-stone-300"></div>

  <!-- Группы -->
  {#each groups as g}
    <GroupSection
      teamLabel={TEAM_LABEL_RU[g.team]}
      items={g.items}
      {partnersOf}
      {showFlavor}
    />
  {/each}
</section>

<style>
</style>