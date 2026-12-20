<script lang="ts">
  import type { JinxPair } from "$lib/types";
  export let pairs: JinxPair[] = [];

  export let showHeaderWhenEmpty: boolean = false;

  export let minHeightClass: string = 'min-h-[260px]';

  export let printMinHeightClass: string = 'print:min-h-[100mm]';

  export let className: string = '';

  export let descriptionClass: string =
    'text-stone-800 leading-relaxed break-words [text-wrap:pretty]';

  const hasPairs = pairs.length > 0;
</script>

<section
  class={`sheet-base p-4 print:p-[10mm] text-stone-900 font-serif ${minHeightClass} ${printMinHeightClass} ${className}`}
>
  {#if hasPairs || showHeaderWhenEmpty}
    <header class="mb-3">
      <h1 class="m-0 text-xl font-bold">Сглазы</h1>
    </header>
  {/if}

  {#if hasPairs}
    <ul class="grid gap-2.5 list-none p-0 m-0">
      {#each pairs as p (p.a.id + '::' + p.b.id)}
        <li
          class="grid grid-cols-1 gap-3 gap-y-2 items-start py-2
                 md:[grid-template-columns:auto_1fr]
                 border-b border-dotted border-stone-200 [break-inside:avoid] print:border-none"
        >
          <!-- Левая «колонка»: пара иконок -->
          <div class="inline-flex items-center gap-2 md:mt-0">
            <div class="role-icon flex items-center justify-center">
              {#if p.a.image}
                <img
                  src={p.a.image}
                  alt={p.a.name}
                  loading="lazy"
                  class="max-w-full max-h-full object-contain grayscale-[10%]"
                />
              {:else}
                <div class="w-[22px] h-[22px] grid place-items-center rounded border border-stone-300 text-[12px] font-bold">?</div>
              {/if}
            </div>
            <span class="text-stone-400">—</span>
            <div class="role-icon flex items-center justify-center">
              {#if p.b.image}
                <img
                  src={p.b.image}
                  alt={p.b.name}
                  loading="lazy"
                  class="max-w-full max-h-full object-contain grayscale-[10%]"
                />
              {:else}
                <div class="w-[22px] h-[22px] grid place-items-center rounded border border-stone-300 text-[12px] font-bold">?</div>
              {/if}
            </div>
          </div>

          <!-- Правая «колонка»: текст сглаза -->
          <div
            class={descriptionClass}
            style="hyphens:auto;"
          >
            {#if p.text}
              {p.text}
            {:else}
              <span class="text-stone-500 italic">Описание сглаза отсутствует</span>
            {/if}
          </div>
        </li>
      {/each}
    </ul>
  {:else}
    <!-- Плейсхолдер: сохраняет место в сетке -->
    <div
      class="h-full w-full flex text-stone-400 italic
             border-none rounded-md
             print:border-none print:text-stone-300"
      aria-hidden="true"
    >
    </div>
  {/if}
</section>

<style>
  .role-icon {
    width: 32px;
    height: 32px;
  }

  /* При необходимости можно увеличить на печати */
  @media print {
    .role-icon {
      width: 20px;
      height: 20px;
    }
  }
</style>
