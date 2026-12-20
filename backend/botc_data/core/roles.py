# botc_data/core/roles.py
from __future__ import annotations
from typing import Sequence, Iterator, List, Optional
from pathlib import Path

# ленивый OFFICIAL_ROLES, берёт ids из data/raw/meta/charInfo.json
class LazyOfficialRoles(Sequence[str]):
    def __init__(self, rel_path: str = "data/raw/meta/charInfo.json", fallback: Optional[List[str]] = None):
        self._rel_path = rel_path
        self._fallback = list(fallback) if fallback else []
        self._cache: Optional[List[str]] = None
        self._last_mtime: Optional[float] = None

    def _load(self) -> List[str]:
        # ленивые импорты, чтобы не плодить круговые зависимости
        from botc_data.io import fs

        root = fs.project_root()
        p = root / self._rel_path
        data = fs.read_json_if_exists(p)
        if isinstance(data, list):
            ids: List[str] = []
            for it in data:
                if isinstance(it, dict) and isinstance(it.get("id"), str):
                    rid = it["id"]
                    if (rid == "bootlegger"):
                        continue
                    ids.append(rid)
            self._cache = ids
            try:
                self._last_mtime = p.stat().st_mtime
            except OSError:
                self._last_mtime = None
            return ids
        # если файла нет или формат не тот — вернуть fallback
        self._cache = list(self._fallback)
        self._last_mtime = None
        return self._cache

    def _ensure(self) -> List[str]:
        if self._cache is None:
            return self._load()
        return self._cache

    def reload_if_stale(self) -> None:
        from botc_data.io import fs
        root = fs.project_root()
        p = root / self._rel_path
        try:
            mtime = p.stat().st_mtime
        except OSError:
            mtime = None
        if self._last_mtime != mtime:
            self._load()

    # --- интерфейс Sequence ---
    def __iter__(self) -> Iterator[str]:
        return iter(self._ensure())

    def __len__(self) -> int:
        return len(self._ensure())

    def __getitem__(self, idx):
        return self._ensure()[idx]

_OFFICIAL_ROLES_FALLBACK: List[str] = [
    "washerwoman",
    "librarian",
    "investigator",
    "chef",
    "empath",
    "fortuneteller",
    "undertaker",
    "monk",
    "ravenkeeper",
    "virgin",
    "slayer",
    "soldier",
    "mayor",
    "drunk",
    "butler",
    "recluse",
    "saint",
    "poisoner",
    "spy",
    "scarletwoman",
    "baron",
    "imp",
    "grandmother",
    "sailor",
    "chambermaid",
    "exorcist",
    "innkeeper",
    "gambler",
    "gossip",
    "courtier",
    "professor",
    "minstrel",
    "tealady",
    "pacifist",
    "fool",
    "tinker",
    "moonchild",
    "goon",
    "lunatic",
    "godfather",
    "devilsadvocate",
    "assassin",
    "mastermind",
    "zombuul",
    "pukka",
    "shabaloth",
    "po",
    "clockmaker",
    "dreamer",
    "snakecharmer",
    "mathematician",
    "flowergirl",
    "towncrier",
    "oracle",
    "savant",
    "seamstress",
    "philosopher",
    "artist",
    "juggler",
    "sage",
    "mutant",
    "klutz",
    "sweetheart",
    "barber",
    "eviltwin",
    "witch",
    "cerenovus",
    "pithag",
    "vigormortis",
    "fanggu",
    "nodashii",
    "vortox",
    "bureaucrat",
    "thief",
    "gunslinger",
    "scapegoat",
    "beggar",
    "apprentice",
    "matron",
    "judge",
    "bishop",
    "voudon",
    "barista",
    "harlot",
    "butcher",
    "bonecollector",
    "deviant",
    "gangster",
    "gnome",
    "doomsayer",
    "angel",
    "buddhist",
    "hellslibrarian",
    "revolutionary",
    "fiddler",
    "toymaker",
    "stormcatcher",
    "ferryman",
    "fibbin",
    "duchess",
    "sentinel",
    "spiritofivory",
    "djinn",
    # "bootlegger",
    "gardener",
    "noble",
    "bountyhunter",
    "pixie",
    "general",
    "preacher",
    "king",
    "knight",
    "steward",
    "balloonist",
    "cultleader",
    "lycanthrope",
    "amnesiac",
    "nightwatchman",
    "engineer",
    "fisherman",
    "huntsman",
    "alchemist",
    "farmer",
    "magician",
    "choirboy",
    "poppygrower",
    "atheist",
    "cannibal",
    "highpriestess",
    "shugenja",
    "villageidiot",
    "banshee",
    "alsaahir",
    "acrobat",
    "snitch",
    "puzzlemaster",
    "heretic",
    "damsel",
    "golem",
    "politician",
    "plaguedoctor",
    "hatter",
    "ogre",
    "zealot",
    "widow",
    "fearmonger",
    "psychopath",
    "goblin",
    "mezepheles",
    "marionette",
    "boomdandy",
    "vizier",
    "organgrinder",
    "harpy",
    "summoner",
    "boffin",
    "xaan",
    "wizard",
    "lilmonsta",
    "lleech",
    "alhadikhia",
    "legion",
    "leviathan",
    "riot",
    "ojo",
    "kazali",
    "yaggababble",
    "lordoftyphon",
    "princess",
    "wraith"
    # "halfanimmortal_huadengchushang": "Если ночью вы были выбраны способностью роли, другой злой игрок будет выбран вместо вас.",
    # "facechanger_huadengchushang": "Каждый день: если вы внушали, что вы добрая роль (отличная от предыдущей), этой ночью и до заката вы получаете ее способность.",
    # "rattlewatchman_huadengchushang": "Каждую ночь✳: угадайте сколько шагов от вас до 1-го игрока, который умрет этой ночью. Если верно, вы и только вы можете умереть ночью.",
    # "innwaiter_huadengchushang": "Вступление: вы знаете двух добрых игроков. Один из них пьян, даже после вашей смерти.",
    # "operasinger_huadengchushang": "Один раз за игру: вы можете пригласить игроков на шоу и выбрать зрителей из желающих. Ночью: если Демон - один из ваших зрителей, вы умираете.",
    # "buddhistmonk_huadengchushang": "Каждую ночь: первая способность злого игрока, которая затрагивает ваших живых соседей, дает сбой. Вы узнаете, сработала ли ваша способность.",
    # "royalguard_huadengchushang": "Каждую ночь✳: выберите игрока. До заката следующего дня: если он должен умереть, вы умираете вместо него.",
    # "herbdoctor_huadengchushang": "Каждую ночь: выберите игрока. Вы узнаете слово, относящееся к его способности.",
    # "bureauofastronomy_huadengchushang": "Вступление: вы узнаете, с какой стороны от вас ближайший злой игрок (или с обеих). Если ваш сосед злой: вы узнаете ложь.",
    # "theenlightenedone_huadengchushang": "Вы считаете себя определенным Изгоем. Если на вас повлияла способность злого игрока, вы немедленно получаете роль отсутствующего в игре Горожанина.",
    # "operaactor_huadengchushang": "Все Оперные актеры знают друг друга. Победившие проигрывают, а проигравшие побеждают, даже когда все Оперные актеры мертвы. [Все добрые игроки - Оперные актеры].",
    # "naughtyboy_huadengchushang": "Каждую ночь: выберите роль Горожанина. До заката следующего дня: его способность дает ложную информацию.",
    # "yinyangdivision_huadengchushang": "Вступление: вы знаете 2 добрых и 2 злых роли. 2 из них находятся в игре.",
    # "traitorousminister_huadengchushang": "Вступление: выберите другого игрока. Один из вас становится злым после смерти другого от казни.",
    # "mrmisfortune_huadengchushang": "Если вы умираете: этой ночью может умереть 1 живой сосед.",
    # "ambassador_huadengchushang": "Один раз за ночь: если злой игрок выбран способностью роли, вместо него будете выбраны вы, даже если вы мертвы.",
    # "pedant_huadengchushang": "Демон знает, что вы есть в игре. Если он приватно угадает вас (один раз), то этой ночью он может выбрать игрока, который умрет (даже если вы умерли).",
    # "corpsemanipulator_huadengchushang": "Когда ваш соседний Горожанин умирает: первый раз он определяется как живой. [-1 Изгой]",
    # "charmingfox_huadengchushang": "Вступление: выберите игрока. Он знает, что вы есть в игре. Если вы умираете в результате казни: ночью он становится злым.",
    # "imperialguard_huadengchushang": "Игроки, которые внушают, что они могут умереть, могут быть немедленно казнены.",
    # "insectkeeper_huadengchushang": "Игрок, номинировавший вас, когда вы живы, умрет ночью, даже после вашей смерти.",
    # "hundun_huadengchushang": "Каждую ночь✳: выберите игрока, он умирает. Если вы убиваете соседнего Горожанина, все добрые игроки отравлены до заката.",
    # "qiongqi_huadengchushang": "Каждую ночь✳: выберите игрока, он умирает. Если сегодня умер Изгой, выбранный вами игрок определяется живым, и умирает другой игрок. [+1 Изгой]",
    # "taotie_huadengchushang": "Каждую ночь✳: выберите любое количество игроков (не Странников) или выберите игрока Странника. Если они имеют разный тип ролей, они умирают. [+1 Изгой]",
    # "taowu_huadengchushang": "Каждую ночь✳: выберите игрока: он умирает. Когда вы умираете: вместо этого живой Приспешник теряет способность. [Нет информации для Демона]",
    # "tatteredone_huadengchushang": "Один раз за день: вы можете публично выбрать игрока (кроме себя). Этот игрок выбирает роль (кроме Демонов). Вы можете получить способность указанной роли до рассвета.",
    # "qilin_huadengchushang": "В последний день что-то хорошее может случиться с самым удачливым игроком.",
    # "сalligrapher_huadengchushang": "Если вы умерли днем, то этой ночью вы узнаете доброго игрока.\nЕсли вы умерли ночью, то этой ночью вы узнаете злого игрока.",
    # "swordsman_huadengchushang": "Вступление: вы узнаете роль Приспешника в игре. Один раз за игру, днем: вы можете публично выбрать игрока. Если у него роль, которую вы узнали, он умирает.",
    # "beloved_consort_huadengchushang": "Один раз за игру: Рассказчик может нарушить правила игры по отношению к вам. Вы тайно узнаете об этом.",
    # "taoist_priest_huadengchushang": "Каждую ночь✳: выбирите игрока. Если выбран Демон, вы умираете, а выбранный Демон пьян до рассвета.",
    # "astrologer_huadengchushang": "Вступление: выберите номер ночи. Вы узнаете соответствующее число ролей в игре в эту ночь.",
    # "geomancer_huadengchushang": "Вступление: вы узнаете тип роли игрока. Каждую ночь: вы узнаете тип роли следующего игрока (не Странника) по часовой стрелке .",
    # "kittie_leo_huadengchushang": "Каждую ночь✳: выбирите игрока. Если у него добрая роль и он умирает от способности злой роли этой ночью, вы меняетесь с ним ролями.",
    # "broker_huadengchushang": "Каждую ночь: выберите двух живых игроков. Если они на одной стороне, то когда один из них становится целью способности, вместо него выбирается другой игрок.",
    # "dyehouseman_huadengchushang": "Если вы умираете ночью, способность Демона меняется на «Каждую ночь✳: игрок может умереть».",
    # "historiographer_huadengchushang": "Каждую ночь✳: вы узнаете количество живых Горожан, если кто-то умер сегодня от казни.",
    # "sc_judiciary_huadengchushang": "Вы узнаете роль игрока ночью, если впервые номинировали его сегодня. Изгои определяются вами как Приспешник или Демон.",
    # "supervisor_huadengchushang": "Каждую ночь✳: выберите 2 добрых роли (не себя). Если оба игрока с этими ролями живы, они не могут умереть этой ночью.",
    # "puppeteer_huadengchushang": "Если вы умерли ночью, живой Приспешник меняется с вами ролями.",
    # "messenger_huadengchushang": "Каждый день: вы можете публично выбрать роль. Ночью вы узнаете, есть ли она в игре. Если вы узнали «нет», вы теряете способность.",
    # "pathfinder_huadengchushang": "Каждую ночь: выберите не более 3 игроков. Этой ночью вы узнаете, были ли они выбраны или затронуты способностями злых игроков.",
    # "clay_sculptor_huadengchushang": "Если среди мертвых игроков нет злых, вы можете умрете только от казни. ",
    # "zhenniao_huadengchushang": "Один раз за игру, ночью✳: вы можете выбрать роль Горожанина. Если она в игре, игрок с ней становится отравлен и умирает.",
    # "city_secretary_huadengchushang": "Каждую ночь✳: вы узнаете, умер ли сегодня не Горожанин (не Странник).",
    # "barkeeper_huadengchushang": "Один из ваших добрых соседей пьян, даже если вы мертвы.",
    # "mortician_huadengchushang": "Если живы хотя бы 5 игроков (Странники не считаются), и вы номинировали и казнили Демона, вы становитесь злым Демоном.",
    # "pageboy_huadengchushang": "Вступление: выберите другого игрока (кроме себя). Каждую ночь✳: вы умрете, если он был выбран или затронут способностью злого игрока.",
    # "lion_eagle_huadengchushang": "Каждую ночь: выберите лево/право. Вы узнаете, кто следующий живой добрый игрок в этом направлении, он отравлен и определяется добрыми как злой Львиный орел до заката.",
    # "painted_skinmask_huadengchushang": "Вступление: выберите живого игрока. Он умирает, но определяется как живой. Во второй раз, когда он умирает, он оживает, и вы вновь получаете способность.",
    # "imperialguard2_huadengchushang": "Вступление: выберите «жив/мертв». Если игрок внушает этот статус, его могут казнить.",
    # "nana_meng_huadengchushang": "Каждую ночь✳: выберите игрока. Если он жив, он должен выбрать: потерять свою способность или умереть и сохранить свою способность до рассвета.",
    # "brewer_huadengchushang": "Каждую ночь: выберите роль Горожанина и сообщите следующую информацию, которую он узнает благодаря своей способности.",
    # "bao_jun_huadengchushang": "Каждую ночь✳: выбирайте не более 2 игроков: они умирают. Количество выбранных вами игроков не может совпадать с количеством игроков, умерших прошлой ночью (более двух игроков считается двумя).",
    # "warden_huadengchushang": "Каждую ночь: выберите не более 3 игроков. 1 из ранее выбранных игроков умирает, или все они умирают, если 1 из них был казнен сегодня.",
    # "gu_huo_niao_huadengchushang": "Каждую ночь✳: выберите игрока: он умирает. Вы можете получить способность Приспешника, умершего от казни в прошлый день.",
    # "sycophant_huadengchushang": "Каждую ночь✳:  выберите игрока: он умирает. Если вы не голосовали сегодня, вы можете действовать дважды.",
    # "yan_luo_huadengchushang": "В свою 1-ю ночь посмотрите Гримуар и выберите игрока: он умрёт на 3-ю ночь, даже если по какой-то причине не может умереть. Каждую ночь: выберите игрока: предыдущий выбранный игрок умирает.",
    # "folks_huadengchushang": "Каждую ночь: 1 из игроков, который сегодня грубо прервал вас, становится пьяным, даже если вы умерли.",
    # "royal_messenger_huadengchushang": "Снимает все ограничения на способности ролей при выборе целей."
]

OFFICIAL_ROLES = LazyOfficialRoles(fallback=_OFFICIAL_ROLES_FALLBACK)