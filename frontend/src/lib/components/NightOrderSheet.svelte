<script lang="ts">
  import type { Character, JinxPair } from "$lib/types";
  import { pickFirstNight, pickOtherNights } from "$lib/normalize";
  import CharacterItem from "./print/CharacterItem.svelte";
  import JinxesSheet from "./JinxesSheet.svelte";

  export let title: string;
  export let characters: Character[] = [];

  export let pairs: JinxPair[] = [];
  const left = pickFirstNight(characters);
  const right = pickOtherNights(characters);
</script>

<section class="sheet-base font-[var(--font-body)]">
  <header class="sheet-header">
    <h1 class="sheet-title">{title}</h1>
    <div class="ml-4 pb-[2px] text-stone-700">Порядок ночных действий</div>
  </header>

  <div class="sheet-decor-line"></div>

  <div class="grid grid-cols-1 gap-6 md:grid-cols-3 print:grid-cols-3">
    <div>
      <div class="mb-2">
        <span class="heading-pill">Первая ночь</span>
      </div>
      <ul>
        {#each left as ch (ch.id)}
          <CharacterItem {ch} />
        {/each}
      </ul>
    </div>
    <JinxesSheet
      {pairs}
      descriptionClass="text-stone-800 text-sm-var leading-relaxed break-words [text-wrap:pretty]"
    />
    <div>
      <div class="mb-2">
        <span class="heading-pill">Последующие ночи</span>
      </div>
      <ul>
        {#each right as ch (ch.id)}
          <CharacterItem {ch} />
        {/each}
      </ul>
    </div>
  </div>
</section>
