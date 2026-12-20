<script lang="ts">
  // Колонки (заголовки)
  const columns: string[] = [
    "Игроки",
    "5",
    "6",
    "7",
    "8",
    "9",
    "10",
    "11",
    "12",
    "13",
    "14",
    "15+",
  ];

  // Строки таблицы. Цвет текста задаем прямо здесь.
  type Row = {
    label: string;
    color: "blue" | "red" | "default";
    values: (string | number)[]; // длина = columns.length - 1
  };

  const rows: Row[] = [
    {
      label: "Горожане",
      color: "blue",
      values: [3, 3, 5, 5, 5, 7, 7, 7, 9, 9, 9],
    },
    {
      label: "Изгои",
      color: "blue",
      values: [0, 1, 0, 1, 2, 0, 1, 2, 0, 1, 2],
    },
    {
      label: "Приспешники",
      color: "red",
      values: [1, 1, 1, 1, 1, 2, 2, 2, 3, 3, 3],
    },
    {
      label: "Демоны",
      color: "red",
      values: [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
    },
  ];

  // Безопасная проверка: длины строк должны совпадать с количеством числовых колонок
  const expectedLen = columns.length - 1;
  rows.forEach((r) => {
    if (r.values.length !== expectedLen) {
      console.warn(
        `[RolesTable] Неверное число значений в строке "${r.label}": ` +
          `ожидалось ${expectedLen}, получено ${r.values.length}`
      );
    }
  });

  const colorClass = (c: Row["color"]) =>
    c === "blue" ? "text-blue" : c === "red" ? "text-red" : "";
</script>

<div
  class="table-wrap"
  role="region"
  aria-label="Таблица ролей по количеству игроков"
>
  <table class="roles-table no-print">
    <caption>Распределение ролей по количеству игроков</caption>
    <thead>
      <tr>
        {#each columns as col, i}
          <th
            scope={i === 0 ? "col" : "col"}
            class={i === 0 ? "left sticky" : "center"}
          >
            {col}
          </th>
        {/each}
      </tr>
    </thead>
    <tbody>
      {#each rows as row}
        <tr>
          <th scope="row" class="left sticky {colorClass(row.color)}"
            >{row.label}</th
          >
          {#each row.values as v}
            <td class="center {colorClass(row.color)}">{v}</td>
          {/each}
        </tr>
      {/each}
    </tbody>
  </table>
</div>

<style>
  .table-wrap {
    overflow-x: auto;
    width: fit-content;
    margin-inline: auto;
    max-width: 100%;
    border-radius: 12px;
    background: #f7f4e8; /* мягкий бежевый фон как на изображении */
    padding: 8px;
    box-shadow: 0 1px 4px rgba(0, 0, 0, 0.06) inset;
  }

  table.roles-table {
    border-collapse: separate;
    border-spacing: 0;
    width: max-content; /* чтобы не сжималась */
    min-width: 640px;
    background: #fffef8;
    border: 1px solid #d8d2b8;
    border-radius: 10px;
    overflow: hidden;
    font-family:
      ui-sans-serif,
      system-ui,
      -apple-system,
      Segoe UI,
      Roboto,
      "Noto Sans",
      "Helvetica Neue",
      Arial,
      "Apple Color Emoji",
      "Segoe UI Emoji";
  }

  caption {
    caption-side: top;
    padding: 10px 12px;
    font-weight: 600;
    text-align: left;
    color: #5a4d2c;
  }

  thead th {
    background: #efe8cf;
    border-bottom: 1px solid #d8d2b8;
    padding: 8px 12px;
    font-weight: 700;
    white-space: nowrap;
  }

  tbody th,
  tbody td {
    padding: 8px 12px;
    border-right: 1px solid #e2dcc5;
  }

  tbody tr:not(:last-child) td,
  tbody tr:not(:last-child) th {
    border-bottom: 1px solid #eee7cc;
  }

  /* Левый столбец и выравнивание */
  .left {
    text-align: left;
  }
  .center {
    text-align: center;
  }

  /* Прилипание первого столбца для удобства на скролле */
  .sticky {
    position: sticky;
    left: 0;
    background: #fff9e6; /* чуть теплее, чтобы визуально отделить */
    z-index: 1;
  }

  /* Цвета значений по рядам */
  .text-blue {
    color: #1f6feb;
  } /* читаемый «индиго» вместо чистого синего */
  .text-red {
    color: #c9332b;
  } /* спокойный красный */

  /* Скругляем углы у внешнего контейнера таблицы */
  .roles-table {
    border-radius: 10px;
  }

  @media print {
    .no-print { display: none !important; }
  }

  /* Узкие экраны — уменьшаем отступы и шрифт */
  @media (max-width: 640px) {
    table.roles-table {
      min-width: 520px;
    }
    thead th,
    tbody td,
    tbody th {
      padding: 6px 8px;
      font-size: 14px;
    }
    caption {
      font-size: 14px;
    }
  }
</style>
