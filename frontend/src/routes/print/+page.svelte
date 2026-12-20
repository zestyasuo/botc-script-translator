<script lang="ts">
  import PrintView from "$lib/components/PrintView.svelte";

  export let data: {
    translated: any[] | null;
    error: string | null;
    pending: boolean;
    metaName?: string;
  };
</script>

<PrintView {data} />
