export function saveAs(data: unknown, filename: string, mime = "application/json") {
  const payload = typeof data === "string" ? data : JSON.stringify(data, null, 2);
  const blob = new Blob([payload], { type: mime });
  const url = URL.createObjectURL(blob);
  const a = document.createElement("a");
  a.href = url;
  a.download = filename;
  document.body.appendChild(a);
  a.click();
  a.remove();
  URL.revokeObjectURL(url);
}

/**
 * Собирает безопасное имя файла.
 * Итог: "<base>_YYYYMMDDThhmmssZ.json"
 */
export function buildFilename(base?: string) {
  const stamp = new Date()
    .toISOString()
    .replace(/[-:]/g, "")
    .replace(/\.\d+Z$/, "Z"); // 2025-09-01T20:30:00Z -> 20250901T203000Z

  const raw = (base ?? "script").trim().normalize("NFKC");

  // Разрешаем: любые буквы/цифры из Unicode, а также . _ -
  let safe = raw
    .replace(/[^\p{L}\p{N}._-]+/gu, "_")
    .replace(/_+/g, "_")
    .replace(/^[_\.]+/, "")
    .replace(/[.\s]+$/u, "");

  safe = safe.slice(0, 60);
  if (!safe) safe = "script";

  return `${safe}_${stamp}.json`;
}