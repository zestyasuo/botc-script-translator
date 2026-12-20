<script lang="ts">
  import RolesSheet from "$lib/components/RolesSheet.svelte";
  import NightOrderSheet from "$lib/components/NightOrderSheet.svelte";
  import JinxesSheet from "$lib/components/JinxesSheet.svelte";
  import TeamComp from "$lib/components/TeamComp.svelte";
  import { normalize, buildJinxPairs } from "$lib/normalize";
  import type { Meta } from "$lib/types";
  import { saveAs, buildFilename } from "$lib/utils/download";
  import "../../app.css";

  export let data: {
    translated: any[] | null;
    error: string | null;
    pending: boolean;
    metaName?: string;
  };

  $: title = norm?.title ?? "Список персонажей";
  let norm = data.translated ? normalize(data.translated) : null;
  $: meta = (data.translated?.find((item) => item?.id === "_meta") as Meta | undefined) ?? null;
  $: backgroundUrl =
    meta && typeof meta.background === "string" && meta.background.length > 0
      ? meta.background
      : null;
  let showCustomBackground = true;
  $: jinxPairs = norm ? buildJinxPairs(norm.characters) : [];
  $: filenameBase = data.metaName?.trim() || norm?.title || "script";

  function downloadJson() {
    if (!data.translated) return;
    const filename = buildFilename(filenameBase);
    saveAs(data.translated, filename);
  }

  function openPrint() {
    window.print();
  }
</script>

<div class="no-print sticky top-0 z-50 bg-white/90 backdrop-blur supports-[backdrop-filter]:bg-white/60 border-b border-zinc-200">
  <div class="mx-auto max-w-4xl px-4 py-3 flex flex-col gap-2 sm:flex-row sm:items-center sm:justify-between">
    <div class="flex gap-2">
      <button
        class="rounded-lg bg-indigo-600 px-4 py-2 text-white font-semibold shadow hover:bg-indigo-700 disabled:opacity-60"
        on:click={downloadJson}
        disabled={!data.translated}
        aria-label="Скачать переведённый JSON"
        title="Скачать переведённый JSON"
      >
        Скачать JSON
      </button>
      <button
        class="rounded-lg bg-zinc-800 px-4 py-2 text-white font-semibold shadow hover:bg-black"
        on:click={openPrint}
        aria-label="Открыть диалог печати (можно сохранить в PDF)"
        title="Открыть диалог печати (можно сохранить в PDF)"
      >
        Печать / PDF
      </button>
    </div>

    {#if backgroundUrl}
      <label class="inline-flex items-center gap-2 text-sm text-zinc-700">
        <input
          type="checkbox"
          bind:checked={showCustomBackground}
          class="h-4 w-4 accent-stone-700"
        />
        Показывать кастомный фон
      </label>
    {/if}
  </div>
</div>

<section
  class:screen-meta-bg={!!backgroundUrl && showCustomBackground}
  style:padding="16px"
  style:background-image={backgroundUrl && showCustomBackground
    ? `linear-gradient(rgba(255, 255, 255, 0.58), rgba(255, 255, 255, 0.58)), url(${backgroundUrl})`
    : undefined}
  style:background-position={backgroundUrl && showCustomBackground ? "center top" : undefined}
  style:background-size={backgroundUrl && showCustomBackground ? "cover" : undefined}
  style:background-repeat={backgroundUrl && showCustomBackground ? "no-repeat" : undefined}
>
  <TeamComp />
  {#if data.error}
    <p style="color:#b00020">Ошибка: {data.error}</p>
  {:else if data.translated === null}
    <p>Параметры не переданы. Ожидаю <code>?ids=washerwoman,librarian,...</code> и опционально <code>&name=Trouble%20Brewing</code>.</p>
  {:else if norm}
    <RolesSheet {title} characters={norm.characters} />
    <div class="print-pagebreak"></div>
    <NightOrderSheet {title} characters={norm.characters} pairs={jinxPairs} />
    {#if jinxPairs.length}
      <div class="print-pagebreak"></div>
      <JinxesSheet pairs={jinxPairs} />
    {/if}
  {:else}
    <p>Не удалось подготовить данные для печати.</p>
  {/if}
</section>

<style>
  .screen-meta-bg {
    min-height: 100vh;
  }

  @media print {
    .no-print { display: none !important; }
    .screen-meta-bg {
      background-image: none !important;
    }
  }
</style>
