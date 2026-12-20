<script lang="ts">
  import type { Character } from "$lib/types";
  export let ch: Character;
  export let partnersOf: (ch: Character) => Character[];
  export let showFlavor: boolean = true;

  const ps = partnersOf(ch);
</script>

<li
  class="grid grid-cols-[34px_1fr] gap-[var(--gap-sm)] py-[9px]
         border-b border-dotted border-stone-300/70 break-inside-avoid print-row"
>
  <!-- Иконка роли -->
  <div class="flex items-center justify-center"
       style="width: calc(34px * var(--scale)); height: calc(34px * var(--scale));">
    {#if ch.image}
      <img
        src={ch.image}
        alt={ch.name}
        class="object-contain grayscale-[18%]"
        loading="lazy"
        style="max-width: calc(42px * var(--scale)); max-height: calc(42px * var(--scale));"
      />
    {:else}
      <div
        class="grid place-items-center rounded border border-stone-300 font-bold text-stone-600"
        style="width: calc(42px * var(--scale)); height: calc(42px * var(--scale));
               font-size: var(--fs-xs);"
      >?</div>
    {/if}
  </div>

  <!-- Контент -->
  <div class="min-w-0">
    <div
      class="grid items-start gap-x-[var(--gap-sm)] gap-y-[calc(var(--gap-xs)*0.75)] grid-cols-1
             md:gap-y-0 md:[grid-template-columns:160px_1fr]"
    >
      <!-- ЛЕВАЯ КОЛОНКА -->
      <div class="flex min-w-0 flex-col">
        <span class="font-semibold text-stone-900 break-words whitespace-normal text-sm-var [text-wrap:balance]">
          {ch.name}
        </span>

        {#if ps.length > 0}
          <!-- Мобилка: свободный поток, переносятся; c md: компактная сетка 3x -->
          <div
            class="mt-[var(--gap-xs)] flex flex-wrap gap-[calc(6px*var(--scale))]
                   md:grid md:[grid-template-columns:repeat(3,_1fr)]"
          >
            {#each ps as p (p.id)}
              <span
                class="inline-flex items-center justify-center"
                style="width: calc(32px * var(--scale)); height: calc(32px * var(--scale));"
              >
                {#if p.image}
                  <img
                    src={p.image}
                    alt=""
                    class="object-contain grayscale-[10%]"
                    loading="lazy"
                    style="max-width: 100%; max-height: 100%;"
                  />
                {:else}
                  <span
                    class="grid place-items-center rounded border border-stone-300 font-bold text-stone-600"
                    style="width: 100%; height: 100%; font-size: var(--fs-xxs);"
                  >?</span>
                {/if}
              </span>
            {/each}
          </div>
        {/if}
      </div>

      <!-- ПРАВАЯ КОЛОНКА -->
      <div class="flex min-w-0 flex-col">
        {#if ch.ability}
          <span
            class="text-stone-800 text-sm-var leading-relaxed break-words
                   [text-wrap:pretty]"
            style="hyphens:auto;"
          >
            {ch.ability}
          </span>
        {/if}

        {#if ch.flavor && showFlavor}
          <span
            class="mt-[var(--gap-xs)] text-stone-600 italic text-xs-var leading-relaxed break-words [text-wrap:pretty]"
            style="hyphens:auto;"
          >
            {ch.flavor}
          </span>
        {/if}
      </div>
    </div>
  </div>
</li>