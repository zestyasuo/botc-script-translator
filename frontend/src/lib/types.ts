export type RawEntry = {
  id: string;
  name?: string;
  ability?: string;
  edition?: string;
  firstNight?: number;
  firstNightReminder?: string;
  otherNight?: number;
  otherNightReminder?: string;
  reminders?: string[];
  remindersGlobal?: string[];
  setup?: boolean;
  team?: 'townsfolk' | 'outsider' | 'minion' | 'demon' | 'traveller' | 'fabled' | 'loric';
  image?: string | string[];
  flavor?: string;
  jinxes?: Array<
    | string
    | { id: string; reason: string}
  >;
};

export type Meta = {
  id: '_meta';
  name?: string;
  background?: string;
  logo?: string;
  author?: string;
  hideTitle?: boolean;
  isOfficial?: boolean;
};

export type Character = {
  id: string;
  name: string;
  team: NonNullable<RawEntry['team']>;
  image?: string;
  ability?: string;
  flavor?: string;
  firstNight?: number;
  otherNight?: number;
  reminders?: string[];
  edition?: string;
  /** Индекс в исходном массиве для стабильной сортировки */
  order: number;
  jinxes: Array<{ with: string; text?: string }>;
};

export type Normalized = {
  title: string;
  characters: Character[]; // без _meta
};

export type JinxPair = {
  a: Character;    // первый персонаж (по каноническому порядку id)
  b: Character;    // второй персонаж
  text?: string;   // текст сглаза, если есть
};

export type LinkItem = { label: string; icon?: string; query: string };
