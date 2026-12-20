import os
from botc_data.core.roles import OFFICIAL_ROLES

JINXES_RU_PAIRS_REL = "data/raw/meta/jinxes_ru_pairs.json"
JINXES_RU_PERCHAR_REL = "data/raw/meta/jinxes_ru_perchar.json"

WIKI_LINKS = {
    "devilsadvocate": "Devil's_Advocate",
    "snakecharmer": "Snake_Charmer",
    "towncrier": "Town_Crier",
    "eviltwin": "Evil_Twin",
    "hellslibrarian": "Hell's_Librarian",
    "spiritofivory": "Spirit_of_Ivory",
    # "bootlegger": "Boot_Legger",
    "bountyhunter": "Bounty_Hunter",
    "cultleader": "Cult_Leader",
    "highpriestess": "High_Priestess",
    "villageidiot": "Village_Idiot",
    "plaguedoctor": "Plague_Doctor",
    "lordoftyphon": "Владыка_Тифона",
    "alhadikhia": "Al-Hadikhia",
    "poppygrower":"Poppy_Grower",
    "nodashii": "No_Dashii",
    "wizard": "Волшебник",
    "fortuneteller": "Fortune_Teller",
    "pithag" : "Pit-Hag",
    "scarletwoman": "Scarlet_Woman",
    "zealot": "Фанатик",
    "tealady": "Tea_Lady",
    "lilmonsta": "Lil'_Monsta",
    "fanggu": "Fang_Gu",
    "gnome": "Гном",
    "xaan": "Ксаан",
    "alsaahir": "Аль-Сахер",
    "boffin": "Умник",
    "stormcatcher": "Storm_Catcher",
    "bonecollector": "Bone_Collector",
    "organgrinder": "Organ_Grinder",
    "princess": "Принцесса",
    "wraith": "Призрак",
    "hermit": "Отшельник",
    "deusexfiasco": "Бог_из_огрехов",
}
DATA_DIR = "data"

# URL внешних данных
ICONS_BASE_URL = 'https://github.com/Skateside/pocket-grimoire/tree/8538516d7d282ccbe5d93da8cd42c2dfa7556e5f/assets/img/icons'
RELEASE_BASE_URL = "https://release.botc.app"
RELEASE_RESOURCES_BASE_URL = f"{RELEASE_BASE_URL}/resources"
RELEASE_DATA_BASE_URL = f"{RELEASE_RESOURCES_BASE_URL}/data"
RELEASE_ROLES_URL = f"{RELEASE_DATA_BASE_URL}/roles.json"
RELEASE_JINXES_URL = f"{RELEASE_DATA_BASE_URL}/jinxes.json"
RELEASE_NIGHTSHEET_URL = f"{RELEASE_DATA_BASE_URL}/nightsheet.json"

KV_RU_URL = "https://raw.githubusercontent.com/Skateside/pocket-grimoire/ef1284323cea6bf3836213b03b840f912757647e/assets/data/characters/ru_RU.json"

RU_WIKI_BASE_URL= "https://botc.1nv.is/wiki/"
WIKI_INFO_ROLES_URL = f"{RU_WIKI_BASE_URL}resources/assets/roles.json"
ENG_WIKI_CHAR_INFO_URL = 'https://wiki.bloodontheclocktower.com/roles.json'
CHAR_INFO_URL = ENG_WIKI_CHAR_INFO_URL

CHAR_INFO_FILE_PATH = os.path.join(DATA_DIR, "charInfo.json")
WIKI_INFO_FILE_PATH = os.path.join(DATA_DIR, "wikiInfo.json")
ENG_WIKI_INFO_FILE_PATH = os.path.join(DATA_DIR, "engWikiCharInfo.json")
COMMON_INFO_FILE_PATH = os.path.join(DATA_DIR, "commonInfo.json")

TRANSLATED_DATA_PATH  = os.path.join(DATA_DIR, "translated_roles.json")

ROLE_PREFIX = "translated_"
# Разрешённые ключи для объекта персонажа согласно схеме
ALLOWED_KEYS = {
    "id", "name", "team", "image", "edition", "ability",
    "firstNight", "firstNightReminder", "otherNight", "otherNightReminder", "flavor"
    "reminders", "remindersGlobal", "setup", "jinxes", "special"
}
