<script>
  let isOpen = false;
  const panelId = 'thanks-panel';
</script>

<div class="my-3 font-serif">
  <button
    class="w-full flex items-center justify-between gap-3 rounded-xl border border-stone-300/70 bg-stone-100/70 px-4 py-2
           text-stone-900 font-semibold shadow-sm hover:bg-stone-200/70 active:scale-[0.995]
           focus:outline-none focus-visible:ring-2 focus-visible:ring-stone-500/60"
    aria-expanded={isOpen}
    aria-controls={panelId}
    on:click={() => (isOpen = !isOpen)}
  >
    <span>Благодарности</span>
    <span class="text-stone-500">{isOpen ? '▲' : '▼'}</span>
  </button>

  {#if isOpen}
    <div
      id={panelId}
      class="mt-2 rounded-xl border border-stone-200 bg-white/80 px-4 py-3 text-[14px] leading-snug text-stone-800
             shadow-sm ring-1 ring-stone-100/80 transition-all"
    >
      <p class="mb-2">
        Этот инструмент предназначен для генерации игровых скриптов на основе открытых данных.
        Все материалы, используемые в работе инструмента, находятся в свободном доступе и взяты из следующих источников:
      </p>

      <ul class="mb-2 list-disc pl-5 marker:text-stone-500">
        <li>
          Официальная вики:
          <a class="text-stone-700 underline underline-offset-2 hover:text-stone-900"
             href="https://wiki.bloodontheclocktower.com/Main_Page" rel="noreferrer" target="_blank">[ссылка]</a>
        </li>
        <li>
          Репозиторий с файлами Pocket Grimoire:
          <a class="text-stone-700 underline underline-offset-2 hover:text-stone-900"
             href="https://github.com/Skateside/pocket-grimoire/" rel="noreferrer" target="_blank">[ссылка]</a>
        </li>
        <li>
          Неофициальная русская вики:
          <a class="text-stone-700 underline underline-offset-2 hover:text-stone-900"
             href="https://botc.1nv.is/wiki/%D0%97%D0%B0%D0%B3%D0%BB%D0%B0%D0%B2%D0%BD%D0%B0%D1%8F_%D1%81%D1%82%D1%80%D0%B0%D0%BD%D0%B8%D1%86%D0%B0" rel="noreferrer" target="_blank">[ссылка]</a>
        </li>
        <li>
          Сайт со скриптами:
          <a class="text-stone-700 underline underline-offset-2 hover:text-stone-900"
             href="https://www.botcscripts.com/" rel="noreferrer" target="_blank">[ссылка]</a>
        </li>
      </ul>

      <p class="mb-0">
        Разработчик инструмента не является владельцем данных и не претендует на авторские права на содержащуюся в них информацию.
        Если вы являетесь правообладателем и считаете, что использование каких-либо материалов нарушает ваши права, пожалуйста, свяжитесь с нами.
        Почта для связи: <a href="mailto:lordjordon123@gmail.com" class="text-stone-700 underline hover:text-stone-900">lordjordon123@gmail.com</a>
      </p>

      <div class="mt-4 space-y-2 border-t border-stone-200 pt-4">
        <p class="mb-0">
          BOTC translate tool is not affiliated with Steven Medway &amp; The Pandemonium Institute (the creators of Blood on the Clocktower). All trademarks are property of their respective owners.
        </p>
        <p class="mb-0">
          Official role icons used with permission from The Pandemonium Institute.
        </p>
      </div>
    </div>
  {/if}
</div>
