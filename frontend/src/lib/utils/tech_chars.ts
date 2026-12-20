import type { Character } from '../types'; 
function makeTechCharacter(
  id: string,
  name: string,
  opts: Partial<Pick<Character, 'firstNight' | 'otherNight'>> & {
    order?: number;
  }
): Character {
  const { firstNight, otherNight, order = Number.MIN_SAFE_INTEGER } = opts;

  return {
    id,
    name,
    team: 'fabled' as Character['team'], // безопасная команда, чтобы не мешать логике
    image: undefined,
    ability: undefined,
    flavor: undefined,
    firstNight,
    otherNight,
    reminders: [],
    edition: 'system',
    order,
    jinxes: [],
  };
}

// Технические роли (фиксированный набор)
export const TECH_DUSK = makeTechCharacter('DUSK', 'Закат', {
  firstNight: 0,
  otherNight: 0,
  order: Number.MIN_SAFE_INTEGER + 1, // чтобы быть раньше всех при равных значениях
});

export const TECH_MINION = makeTechCharacter('MINION', 'Информация Приспешников', {
  firstNight: 14,
  order: Number.MIN_SAFE_INTEGER + 2,
});

export const TECH_DEMON = makeTechCharacter('DEMON', 'Информация Демона', {
  firstNight: 18,
  order: Number.MIN_SAFE_INTEGER + 3,
});

export const TECH_DAWN = makeTechCharacter('DAWN', 'Рассвет', {
  firstNight: 72,
  otherNight: 93,
  order: Number.MIN_SAFE_INTEGER + 4,
});

export function addUniqueById(list: Character[], items: Character[]): Character[] {
  const ids = new Set(list.map(c => c.id));
  const extra = items.filter(x => !ids.has(x.id));
  return [...list, ...extra];
}