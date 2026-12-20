<script lang="ts">
  import { goto } from "$app/navigation";
  import FileMode from "$lib/components/modes/FileMode.svelte";
  import TextMode from "$lib/components/modes/TextMode.svelte";
  import BuilderMode from "$lib/components/modes/BuilderMode.svelte";
  import FeaturedMode from "$lib/components/modes/FeaturedMode.svelte"
  import Spoiler from "./spoiler.svelte";
  import { saveAs, buildFilename } from "$lib/utils/download"; // <-- НОВОЕ
  import type { ScriptMeta } from "$lib/utils/ids";

  type Mode = "featured" | "file" | "text" | "builder" ;
  let mode: Mode = "featured";

  // ссылки на активные компоненты (одна из них будет установлена в bind:this)
  let fileRef: any, textRef: any, builderRef: any;

  // оформление страницы
  const pageBgClass = "bg-neutral-50";
  const baseTextClass = "text-base";
  const baseFontClass = "font-sans";

  // общее состояние
  let scriptName = "";
  let translated: any[] | null = null;
  let isLoading = false;
  let errorMsg = "";

  function buildMetaPayload(meta: ScriptMeta | null): ScriptMeta | { id: "_meta" } {
    const name = scriptName.trim();

    if (meta) {
      return name ? { ...meta, name, id: "_meta" } : { ...meta, id: "_meta" };
    }

    return name ? { id: "_meta", name } : { id: "_meta" };
  }

  function buildTranslatePayload(ids: string[], meta: ScriptMeta | null): any[] {
    const payload: any[] = [];
    payload.push(buildMetaPayload(meta));
    payload.push(...ids.map((id) => ({ id })));
    return payload;
  }

  function getActiveRef(): any {
    if (mode === "file") return fileRef;
    if (mode === "text") return textRef;
    return builderRef;
  }

  function getIdsAndMaybeAdoptName(): string[] {
    const ref = getActiveRef();
    if (!ref || typeof ref.getIds !== "function") return [];
    const ids = (ref.getIds() as string[]) || [];
    if (!scriptName && typeof ref.getSuggestedMetaName === "function") {
      const suggested = ref.getSuggestedMetaName();
      if (suggested) scriptName = suggested;
    }
    return ids;
  }

  function getActiveMeta(): ScriptMeta | null {
    const ref = getActiveRef();
    if (!ref || typeof ref.getMeta !== "function") return null;
    return ref.getMeta();
  }

  async function onGenerate() {
    translated = null;
    errorMsg = "";
    const ids = getIdsAndMaybeAdoptName();
    if (ids.length === 0) {
      errorMsg = "Добавьте хотя бы одного персонажа.";
      return;
    }
    const body = buildTranslatePayload(ids, getActiveMeta());

    isLoading = true;
    try {
      const resp = await fetch("/api/translate", {
        method: "POST",
        headers: { "content-type": "application/json" },
        body: JSON.stringify(body),
      });

      const raw = await resp.text();
      if (!resp.ok) {
        errorMsg = `Ошибка перевода: ${resp.status} ${raw}`;
        return;
      }

      let data: unknown = raw;
      try {
        data = JSON.parse(raw);
      } catch {}

      const filename = buildFilename(scriptName);
      saveAs(data, filename);
    } catch (e: any) {
      errorMsg = e?.message ?? "Сетевая ошибка";
    } finally {
      isLoading = false;
    }
  }

  function openPrint() {
    errorMsg = "";
    const ids = getIdsAndMaybeAdoptName();
    if (ids.length === 0) {
      errorMsg = "Добавьте хотя бы одного персонажа.";
      return;
    }
    const params = new URLSearchParams();
    params.set("ids", ids.join(","));
    const meta = buildMetaPayload(getActiveMeta());
    params.set("meta", JSON.stringify(meta));
    goto(`/print?${params.toString()}`);
  }
</script>

<main
  class={`min-h-screen ${pageBgClass} ${baseTextClass} ${baseFontClass} text-zinc-900`}
>
  <div class="mx-auto max-w-3xl px-4 py-10">
    <h1 class="text-2xl font-bold text-center">Конструктор скриптов</h1>
    <p class="text-center text-sm text-zinc-600 mt-2">
      Выберите режим ввода (файл / текст / конструктор), затем нажмите <b
        >Сгенерировать</b
      >
      или <b>Открыть версию для печати</b>.
    </p>

    <!-- Название скрипта -->
    <div class="mt-8 flex flex-col items-center">
      <label for="script-name" class="text-sm text-zinc-700 mb-1"
        >Название скрипта (опционально)</label
      >
      <input
        id="script-name"
        class="w-full max-w-md rounded-lg border border-zinc-300 bg-white px-3 py-2 outline-none focus:ring-2 focus:ring-indigo-500"
        placeholder="Например: Trouble Brewing (RU)"
        bind:value={scriptName}
      />
    </div>

    <!-- Вкладки -->
    <div class="mt-8 flex justify-center">
      <div
        class="inline-flex rounded-xl bg-white p-1 shadow-md ring-1 ring-zinc-200"
      >
        <button
          class={`px-4 py-2 rounded-lg transition ${mode === "featured" ? "bg-indigo-600 text-white" : "text-zinc-700 hover:bg-zinc-100"}`}
          on:click={() => (mode = "featured")}>Рекомендуемые</button
        >
        <button
          class={`px-4 py-2 rounded-lg transition ${mode === "file" ? "bg-indigo-600 text-white" : "text-zinc-700 hover:bg-zinc-100"}`}
          on:click={() => (mode = "file")}>Файл</button
        >
        <button
          class={`px-4 py-2 rounded-lg transition ${mode === "text" ? "bg-indigo-600 text-white" : "text-zinc-700 hover:bg-zinc-100"}`}
          on:click={() => (mode = "text")}>Текст</button
        >
        <!-- <button
          class={`px-4 py-2 rounded-lg transition ${mode === "builder" ? "bg-indigo-600 text-white" : "text-zinc-700 hover:bg-zinc-100"}`}
          on:click={() => (mode = "builder")}>Конструктор</button
        > -->

      </div>
    </div>

    <!-- Панели -->
    <section class="mt-8">
      {#if mode === "featured"}
        <FeaturedMode />
      {:else if mode === "file"}
        <FileMode bind:this={fileRef} />
      {:else if mode === "text"}
        <TextMode bind:this={textRef} />
      {:else if mode === "builder"}
        <BuilderMode bind:this={builderRef} />
      {/if}
    </section>

    <!-- Кнопки действий -->
    <div class="mt-10 flex flex-col items-center gap-3">
      <button
        class="w-full max-w-md rounded-xl bg-indigo-600 px-6 py-3 text-white font-semibold shadow hover:bg-indigo-700 active:scale-[0.99] disabled:opacity-60"
        on:click={onGenerate}
        disabled={isLoading}
      >
        {isLoading ? "Генерация…" : "Скачать переведённый JSON"}
      </button>

      <button
        class="w-full max-w-md rounded-xl bg-zinc-800 px-6 py-3 text-white font-semibold shadow hover:bg-black active:scale-[0.99]"
        on:click={openPrint}
      >
        Открыть версию для печати
      </button>
    </div>

    {#if errorMsg}
      <div class="mt-6 text-center text-sm text-red-600">{errorMsg}</div>
    {/if}

    {#if translated}
      <details class="mt-6">
        <summary class="cursor-pointer text-sm text-zinc-700"
          >Показать результат перевода (сырой JSON)</summary
        >
        <pre
          class="mt-2 max-h-80 overflow-auto rounded-lg bg-white p-3 text-xs ring-1 ring-zinc-200">{JSON.stringify(
            translated,
            null,
            2
          )}</pre>
      </details>
    {/if}
    <Spoiler />
  </div>
</main>
