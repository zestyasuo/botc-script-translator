<script lang="ts">
  import type { Character } from "$lib/types";
  export let fabled: Character[] = [];
</script>

<div class="inline-flex items-center gap-[var(--gap-sm)]">
  {#each fabled as f (f.id)}
    {#if f.image}
      <img
        src={f.image}
        alt={f.name}
        title={f.name}
        class="object-contain grayscale-[20%]"
        loading="lazy"
        style="width: calc(36px * var(--scale)); height: calc(36px * var(--scale));"
      />
    {/if}
  {/each}
</div>