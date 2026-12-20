<script>
  import '../app.css'; // глобальные стили, Tailwind
  import "$lib/styles/typography.css";
</script>

<main>
  <slot />  <!-- сюда попадёт контент страницы -->
</main>

<aside
  class="fixed bottom-3 left-3 z-40 hidden rounded-xl border border-stone-300/70 bg-white/92 px-3 py-3 shadow-lg backdrop-blur supports-[backdrop-filter]:bg-white/85 md:block print:hidden"
>
  <div class="flex items-start">
    <img
      src="https://release.botc.app/resources/community/ccc-parchment.png"
      alt="Community Created Content logo"
      class="h-auto w-[94px] shrink-0 object-contain"
      loading="lazy"
    />
  </div>
</aside>

<footer class="p-2 text-xs text-gray-500 text-center">
  © 2025 lordjordon botc tools
</footer>
