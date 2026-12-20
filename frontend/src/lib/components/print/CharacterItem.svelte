<script lang="ts">
    import type { Character } from '../../types'

    export let ch : Character;
</script>

<li
  class="grid grid-cols-[34px_1fr] gap-3 items-center py-[9px] border-b border-dotted border-stone-300/70 break-inside-avoid print:border-none"
>
  <div class="role-icon">
    {#if ch.image}
      <img src={ch.image} alt={ch.name} loading="lazy" />
    {:else}
      <div class="ph">?</div>
    {/if}
  </div>
  <span class="role-name">{ch.name}</span>
</li>
