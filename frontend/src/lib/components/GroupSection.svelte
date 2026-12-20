<script lang="ts">
  import type { Character } from "$lib/types";
  import CharacterRow from "./CharacterRow.svelte";

  export let teamLabel: string;
  export let items: Character[] = [];

  // Функция приходит сверху, чтобы не пересчитывать мапу
  export let partnersOf: (ch: Character) => Character[];
  export let showFlavor: boolean = true;
</script>

<!-- Заголовок группы -->
<div class="mt-[var(--gap-md)] mb-[var(--gap-xs)] flex items-center gap-[var(--gap-sm)]">
  <span
    class="rounded-full border border-stone-300/70 bg-stone-100/70 px-3 py-0.5
           text-stone-800 font-semibold tracking-wide text-xs-var"
  >
    {teamLabel}
  </span>
  <div class="h-px flex-1 bg-stone-300/70"></div>
</div>

<!-- Список ролей -->
<ul class="grid grid-cols-1 gap-x-8 print-tight">
  {#each items as ch (ch.id)}
    <CharacterRow {ch} {partnersOf} {showFlavor} />
  {/each}
</ul>