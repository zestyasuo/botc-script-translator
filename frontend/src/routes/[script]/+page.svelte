<script lang="ts">
  import PrintView from "$lib/components/PrintView.svelte";

  export let data: {
    translated: any[] | null;
    error: string | null;
    pending: boolean;
    metaName?: string;
    preset?: {
      label: string;
      name: string;
      slug: string;
    };
  };
</script>

<svelte:head>
  <title>{data.metaName ?? data.preset?.label ?? "BOTC script"}</title>
  <meta
    name="description"
    content={`Перевод и печатная версия скрипта ${data.metaName ?? data.preset?.label ?? ""}`.trim()}
  />
  <link rel="canonical" href={`/${data.preset?.slug ?? ""}`} />
</svelte:head>

<PrintView {data} />
