import type { RawEntry, Normalized, Character, Meta, JinxPair } from './types';
import { TECH_DAWN, TECH_DEMON, TECH_DUSK, TECH_MINION, addUniqueById } from '$lib/utils/tech_chars'
const TEAM_ORDER: Character['team'][] = [
  'townsfolk', 'outsider', 'minion', 'demon', 'traveller', 'fabled', 'loric'
];

const TEAM_LABEL_RU: Record<Character['team'], string> = {
  townsfolk: 'Горожане',
  outsider: 'Изгои',
  minion: 'Приспешники',
  demon: 'Демоны',
  traveller: 'Путешественники',
  fabled: 'Мифы',
  loric: 'Летописцы'
};

export { TEAM_ORDER, TEAM_LABEL_RU };

function pickPrintableImage(image: RawEntry['image']): string | undefined {
  if (typeof image === 'string') {
    return image;
  }

  if (Array.isArray(image)) {
    return image.find((item) => typeof item === 'string' && item.length > 0);
  }

  return undefined;
}

function normJinxes(x: RawEntry['jinxes']): Array<{ with: string; text?: string }> {
  if (!x || !Array.isArray(x)) return [];
  return x
    .map((j) => {
      if (typeof j === 'string') return { with: j };
      if (j && typeof j === 'object' && 'id' in j) {
        const text = (j as any).text ?? (j as any).reason ?? (j as any).note;
        return { with: (j as any).id, text };
      }
      return null;
    })
    .filter(Boolean) as Array<{ with: string; text?: string }>;
}

export function normalize(raw: RawEntry[]): Normalized {
  if (!Array.isArray(raw)) {
    return { title: 'Список персонажей', characters: [] };
  }

  const meta = raw.find((x) => x.id === '_meta') as Meta | undefined;
  const title = meta?.name || 'Список персонажей';

  const characters: Character[] = raw
    .map((x, idx) => ({ x, idx }))
    .filter((p) => p.x.id !== '_meta')
    .map((p) => {
      const x = p.x as RawEntry;
      return {
        id: x.id,
        name: x.name ?? x.id,
        team: (x.team ?? 'townsfolk') as Character['team'],
        image: pickPrintableImage(x.image),
        ability: x.ability,
        flavor: (x as any).flavor,
        firstNight: x.firstNight,
        otherNight: x.otherNight,
        edition: x.edition,
        order: p.idx,
        jinxes: normJinxes(x.jinxes)
      };
    });

  return { title, characters };
}

export function groupByTeam(chars: Character[]): Array<{ team: Character['team']; items: Character[] }> {
  const groups: Record<Character['team'], Character[]> = {
    townsfolk: [], outsider: [], minion: [], demon: [], traveller: [], fabled: [], loric: []
  };
  for (const c of chars) {
    const team = groups[c.team] ? c.team : 'townsfolk';
    groups[team].push(c);
  }
  return TEAM_ORDER
    .map((t) => ({ team: t, items: groups[t] }))
    .filter((g) => g.items.length > 0);
}

function stableByNumber<T extends { order: number }>(
  getNum: (x: T) => number | undefined | null
) {
  return (a: T, b: T) => {
    const na = getNum(a);
    const nb = getNum(b);

    // 1) Нормализуем: числа оставляем как есть (включая 0),
    //    всё прочее (null/undefined/NaN) — в +Infinity (в конец).
    const va =
      typeof na === 'number' && Number.isFinite(na)
        ? na
        : Number.POSITIVE_INFINITY;
    const vb =
      typeof nb === 'number' && Number.isFinite(nb)
        ? nb
        : Number.POSITIVE_INFINITY;

    // 2) Сначала по числовому ключу…
    if (va !== vb) return va - vb;

    // 3) При равенстве — по стабильному order
    return a.order - b.order;
  };
}

/** Первая ночь: обычные + техники (DUSK, MINION, DEMON, DAWN) */
export function pickFirstNight(chars: Character[]): Character[] {
  const base = chars
    .filter(c => (c.firstNight ?? 0) > 0)
    .sort(stableByNumber(c => c.firstNight));

  const withTech = addUniqueById(base, [TECH_DUSK, TECH_MINION, TECH_DEMON, TECH_DAWN]);

  return withTech.sort(stableByNumber(c => c.firstNight));
}

export function pickOtherNights(chars: Character[]): Character[] {
  const base = chars
    .filter(c => (c.otherNight ?? 0) > 0)
    .sort(stableByNumber(c => c.otherNight));

  const withTech = addUniqueById(base, [TECH_DUSK, TECH_DAWN]);

  return withTech.sort(stableByNumber(c => c.otherNight));
}
/**
 * Правила:
 * - учитываем только пары, где оба персонажа есть в characters
 * - дубликаты (A-B и B-A) убираем — храним как key = min(id),max(id)
 * - текст берём из первого найденного источника (если есть в обоих — оставляем первый)
 */
export function buildJinxPairs(chars: Character[]): JinxPair[] {
  const byId = new Map<string, Character>(chars.map(c => [c.id, c]));
  const seen = new Set<string>();
  const out: JinxPair[] = [];

  for (const c of chars) {
    for (const j of c.jinxes) {
      const other = byId.get(j.with);
      if (!other) continue; // второй не в скрипте — пропускаем
      const aId = c.id < other.id ? c.id : other.id;
      const bId = c.id < other.id ? other.id : c.id;
      const key = `${aId}::${bId}`;
      if (seen.has(key)) continue;
      seen.add(key);

      const a = byId.get(aId)!;
      const b = byId.get(bId)!;

      // Попробуем взять текст из текущей записи, иначе поищем в зеркале
      let text = j.text;
      if (!text) {
        const mirror = other.jinxes.find(z => z.with === c.id);
        text = mirror?.text;
      }

      out.push({ a, b, text });
    }
  }
  return out;
}

/** Карта: id персонажа -> массив персонажей из скрипта, с которыми у него есть jinx */
export function buildJinxPartners(chars: Character[]): Map<string, Character[]> {
  const byId = new Map<string, Character>(chars.map(c => [c.id, c]));
  const result = new Map<string, Character[]>();

  for (const c of chars) {
    const arr: Character[] = [];
    const seen = new Set<string>();
    for (const j of c.jinxes ?? []) {
      const partner = byId.get(j.with);
      if (!partner) continue; 
      if (seen.has(partner.id)) continue;
      seen.add(partner.id);
      arr.push(partner);
    }
    if (arr.length) result.set(c.id, arr);
  }
  return result;
}
