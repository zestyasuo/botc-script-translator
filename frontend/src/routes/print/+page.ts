import type { PageLoad } from './$types';

export const load: PageLoad = async ({ url, fetch }) => {
  const ids = (url.searchParams.get('ids') ?? '').trim();
  const metaRaw = url.searchParams.get('meta');
  const name = url.searchParams.get('name') ?? '';
  let meta: Record<string, unknown> = name ? { id: '_meta', name } : { id: '_meta' };

  if (metaRaw) {
    try {
      const parsed = JSON.parse(metaRaw);
      if (parsed && typeof parsed === 'object' && (parsed as any).id === '_meta') {
        meta = parsed as Record<string, unknown>;
      }
    } catch {
      // ignore malformed meta and fall back to name-only payload
    }
  }

  if (!ids) {
    return { translated: null, error: null, pending: false, metaName: String(meta.name ?? name ?? '') };
  }

  // Собираем скрипт формата твоего переводчика
  const script = [
    meta,
    ...ids.split(',').map((s) => ({ id: s.trim() })).filter((x) => x.id.length > 0)
  ];

  // Дергаем локальный прокси
  const resp = await fetch('/api/translate', {
    method: 'POST',
    headers: { 'content-type': 'application/json' },
    body: JSON.stringify(script)
  });

  if (!resp.ok) {
    const text = await resp.text().catch(() => '');
    return { translated: null, error: `Ошибка перевода: ${resp.status} ${text}`, pending: false, metaName: String(meta.name ?? name ?? '') };
  }

  const translated = await resp.json(); // массив объектов (включая _meta и переведённых персонажей)
  return { translated, error: null, pending: false, metaName: String(meta.name ?? name ?? '') };
};
