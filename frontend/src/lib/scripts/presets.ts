export type ScriptPreset = {
  slug: string;
  label: string;
  name: string;
  ids: string[];
  author?: string;
  description?: string;
  sourceUrl?: string;
  logo?: string;
  background?: string;
  icon?: string;
};

const ids = (value: string): string[] =>
  value
    .split(",")
    .map((item) => item.trim())
    .filter(Boolean);

export const scriptPresets: ScriptPreset[] = [
  {
    slug: "trouble_brewing",
    label: "Trouble Brewing",
    name: "Trouble Brewing - Тучи Сгущаются",
    sourceUrl: "https://botc.lordjordon.ru/trouble_brewing",
    ids: ids(
      "washerwoman,librarian,investigator,chef,empath,fortuneteller,undertaker,monk,ravenkeeper,virgin,slayer,soldier,mayor,butler,drunk,recluse,saint,poisoner,spy,scarletwoman,baron,imp"
    ),
  },
  {
    slug: "bad_moon_rising",
    label: "Bad Moon Rising",
    name: "Bad Moon Rising - Восход Кровавой Луны",
    ids: ids(
      "grandmother,sailor,chambermaid,exorcist,innkeeper,gambler,gossip,courtier,professor,minstrel,tealady,pacifist,fool,tinker,moonchild,goon,lunatic,godfather,devilsadvocate,assassin,mastermind,zombuul,pukka,shabaloth,po"
    ),
  },
  {
    slug: "sects_and_violets",
    label: "Sects & Violets",
    name: "Sects & Violets - Секты и Вистерии",
    description: "Фан Гу / Но Даши / Вигормортис / Вортокс",
    sourceUrl: "https://botc.lordjordon.ru/sects_and_violets",
    ids: ids(
      "clockmaker,dreamer,snakecharmer,mathematician,flowergirl,towncrier,oracle,savant,seamstress,philosopher,artist,juggler,sage,mutant,sweetheart,barber,klutz,eviltwin,witch,cerenovus,pithag,fanggu,vigormortis,nodashii,vortox"
    ),
  },
  {
    slug: "zombuul_teensy",
    label: "Зомбуул — малая игра",
    name: "Зомбуул — малая игра",
    description: "С Зомбуулом на маленькое количество людей",
    sourceUrl:
      "https://botc.lordjordon.ru/print?ids=chef%2Cundertaker%2Coracle%2Csage%2Cravenkeeper%2Cmayor%2Crecluse%2Clunatic%2Cpoisoner%2Cspy%2Czombuul%2Csentinel&meta=%7B%22id%22%3A%22_meta%22%7D",
    ids: ids(
      "chef,undertaker,oracle,sage,ravenkeeper,mayor,recluse,lunatic,poisoner,spy,zombuul,sentinel"
    ),
  },
  {
    slug: "oops_all_minions",
    label: "Oops, All Minions",
    name: "Oops, All Minions",
    author: "seaplus",
    description: "Все горожане — Алхимики",
    sourceUrl:
      "https://botc.lordjordon.ru/print?ids=alchemist%2Cdrunk%2Crecluse%2Cdamsel%2Cpoisoner%2Cwitch%2Cpsychopath%2Cgoblin%2Cboomdandy%2Cboffin%2Cpukka%2Cojo%2Cpope&meta=%7B%22id%22%3A%22_meta%22%2C%22name%22%3A%22Oops%2C+All+Minions%22%2C%22author%22%3A%22seaplus%22%7D",
    ids: ids(
      "alchemist,drunk,recluse,damsel,poisoner,witch,psychopath,goblin,boomdandy,boffin,pukka,ojo,pope"
    ),
  },
  {
    slug: "vortox_teensy",
    label: "Вортокс — малая игра",
    name: "Вортокс — малая игра",
    description: "С Вортоксом на маленькое количество людей",
    sourceUrl:
      "https://botc.lordjordon.ru/print?ids=empath%2Cmonk%2Cflowergirl%2Cfisherman%2Csage%2Cmayor%2Cmutant%2Cdrunk%2Cgoblin%2Ccerenovus%2Cvortox&meta=%7B%22id%22%3A%22_meta%22%7D",
    ids: ids(
      "empath,monk,flowergirl,fisherman,sage,mayor,mutant,drunk,goblin,cerenovus,vortox"
    ),
  },
  {
    slug: "the_passage_of_time",
    label: "The Passage of Time",
    name: "The Passage of Time",
    author: "Delta",
    logo: "https://deltaclocktower.neocities.org/owl_skull.png",
    sourceUrl:
      "https://botc.lordjordon.ru/print?ids=shugenja%2Cpixie%2Cgeneral%2Csnakecharmer%2Cmonk%2Csavant%2Calsaahir%2Cengineer%2Chuntsman%2Cfisherman%2Cprincess%2Ccannibal%2Cbanshee%2Cplaguedoctor%2Cbarber%2Cmutant%2Cdamsel%2Cpuzzlemaster%2Cpsychopath%2Cwizard%2Cboomdandy%2Corgangrinder%2Cimp%2Cshabaloth%2Cfanggu%2Charlot%2Cbutcher%2Cgangster%2Cvoudon%2Csentinel&meta=%7B%22id%22%3A%22_meta%22%2C%22logo%22%3A%22https%3A%2F%2Fdeltaclocktower.neocities.org%2Fowl_skull.png%22%2C%22name%22%3A%22The+Passage+of+Time%22%2C%22author%22%3A%22Delta%22%7D",
    ids: ids(
      "shugenja,pixie,general,snakecharmer,monk,savant,alsaahir,engineer,huntsman,fisherman,princess,cannibal,banshee,plaguedoctor,barber,mutant,damsel,puzzlemaster,psychopath,wizard,boomdandy,organgrinder,imp,shabaloth,fanggu,harlot,butcher,gangster,voudon,sentinel"
    ),
  },
  {
    slug: "string_theory_v3",
    label: "String Theory v3",
    name: "String Theory v3",
    author: "Zyrain",
    description: "На маленькое количество людей",
    sourceUrl:
      "https://botc.lordjordon.ru/print?ids=investigator%2Cshugenja%2Ctowncrier%2Cundertaker%2Cgambler%2Cvirgin%2Cdrunk%2Clunatic%2Cmarionette%2Cojo&meta={%22id%22%3A%22_meta%22%2C%22name%22%3A%22String+Theory+v3%22%2C%22author%22%3A%22Zyrain%22}",
    ids: ids(
      "investigator,shugenja,towncrier,undertaker,gambler,virgin,drunk,lunatic,marionette,ojo"
    ),
  },
  {
    slug: "which_one_of_us_is_hikaru",
    label: "Which One Of Us Is Hikaru!?",
    name: "Which One Of Us Is Hikaru!?",
    author: "Touya",
    sourceUrl:
      "https://botc.lordjordon.ru/print?ids=washerwoman%2Cshugenja%2Cbountyhunter%2Chighpriestess%2Cballoonist%2Cvillageidiot%2Cinnkeeper%2Clycanthrope%2Ccourtier%2Cartist%2Cfisherman%2Cbanshee%2Cvirgin%2Cdrunk%2Ctinker%2Crecluse%2Cplaguedoctor%2Cgodfather%2Cassassin%2Ceviltwin%2Cmastermind%2Cboffin%2Cshabaloth%2Ckazali%2Cpo%2Cfibbin&meta=%7B%22id%22%3A%22_meta%22%2C%22name%22%3A%22Which+One+Of+Us+Is+Hikaru%21%3F%22%2C%22author%22%3A%22Touya%22%7D",
    ids: ids(
      "washerwoman,shugenja,bountyhunter,highpriestess,balloonist,villageidiot,innkeeper,lycanthrope,courtier,artist,fisherman,banshee,virgin,drunk,tinker,recluse,plaguedoctor,godfather,assassin,eviltwin,mastermind,boffin,shabaloth,kazali,po,fibbin"
    ),
  },
  {
    slug: "the_academy",
    label: "The Academy",
    name: "The Academy",
    author: "patters",
    description: "Монстрёнок и Волшебник",
    sourceUrl:
      "https://botc.lordjordon.ru/print?ids=chef%2Cnoble%2Cpixie%2Cempath%2Chighpriestess%2Ctowncrier%2Coracle%2Csavant%2Cartist%2Cfisherman%2Calchemist%2Ccannibal%2Camnesiac%2Cplaguedoctor%2Cmutant%2Cpolitician%2Csnitch%2Cwizard%2Clilmonsta%2Cbootlegger%2Csentinel&meta=%7B%22id%22%3A%22_meta%22%2C%22name%22%3A%22The+Academy%22%2C%22author%22%3A%22patters%22%7D",
    ids: ids(
      "chef,noble,pixie,empath,highpriestess,towncrier,oracle,savant,artist,fisherman,alchemist,cannibal,amnesiac,plaguedoctor,mutant,politician,snitch,wizard,lilmonsta,bootlegger,sentinel"
    ),
  },
  {
    slug: "race_to_the_bottom",
    label: "Race to the Bottom",
    name: "Race to the Bottom",
    author: "Evin Donohoe",
    description: "Вортокс, Фаталист; на маленькое количество людей",
    sourceUrl:
      "https://botc.lordjordon.ru/print?ids=clockmaker%2Cempath%2Cdreamer%2Ccourtier%2Cslayer%2Cmayor%2Clunatic%2Cklutz%2Cspy%2Cscarletwoman%2Cvortox%2Cdoomsayer%2Csentinel&meta=%7B%22id%22%3A%22_meta%22%2C%22name%22%3A%22Race+to+the+Bottom%22%2C%22author%22%3A%22Evin+Donohoe%22%7D",
    ids: ids(
      "clockmaker,empath,dreamer,courtier,slayer,mayor,lunatic,klutz,spy,scarletwoman,vortox,doomsayer,sentinel"
    ),
  },
  {
    slug: "china_shop",
    label: "China Shop",
    name: "China Shop",
    author: "Autumn",
    description: "Владыка Тифона / Вигормортис / Ягатрёп",
    sourceUrl:
      "https://botc.lordjordon.ru/print?ids=translated_knight%2Ctranslated_grandmother%2Ctranslated_general%2Ctranslated_towncrier%2Ctranslated_gambler%2Ctranslated_acrobat%2Ctranslated_savant%2Ctranslated_fisherman%2Ctranslated_amnesiac%2Ctranslated_tealady%2Ctranslated_mayor%2Ctranslated_fool%2Ctranslated_pacifist%2Ctranslated_drunk%2Ctranslated_tinker%2Ctranslated_plaguedoctor%2Ctranslated_moonchild%2Ctranslated_godfather%2Ctranslated_devilsadvocate%2Ctranslated_witch%2Ctranslated_assassin%2Ctranslated_widow%2Ctranslated_yaggababble%2Ctranslated_vigormortis%2Ctranslated_lordoftyphon&meta=%7B%22author%22%3A%22Autumn%22%2C%22id%22%3A%22_meta%22%2C%22name%22%3A%22China+Shop%22%7D",
    ids: ids(
      "translated_knight,translated_grandmother,translated_general,translated_towncrier,translated_gambler,translated_acrobat,translated_savant,translated_fisherman,translated_amnesiac,translated_tealady,translated_mayor,translated_fool,translated_pacifist,translated_drunk,translated_tinker,translated_plaguedoctor,translated_moonchild,translated_godfather,translated_devilsadvocate,translated_witch,translated_assassin,translated_widow,translated_yaggababble,translated_vigormortis,translated_lordoftyphon"
    ),
  },
  {
    slug: "nobody_fucking_move",
    label: "Nobody Fucking Move",
    name: "Nobody Fucking Move",
    author: "Brockwell",
    description: "Пукка / Вортокс / Еретик / Герцогиня; на маленькое количество людей",
    sourceUrl:
      "https://botc.lordjordon.ru/print?ids=snake_charmer%2Calsaahir%2Cslayer%2Cphilosopher%2Calchemist%2Cvirgin%2Cheretic%2Cdamsel%2Cklutz%2Cpsychopath%2Cgoblin%2Cboomdandy%2Cpukka%2Cvortox%2Csentinel%2Cduchess&meta=%7B%22author%22%3A%22Brockwell%22%2C%22name%22%3A%22Nobody+Fucking+Move%22%2C%22isOfficial%22%3Afalse%2C%22id%22%3A%22_meta%22%7D",
    ids: ids(
      "snakecharmer,alsaahir,slayer,philosopher,alchemist,virgin,heretic,damsel,klutz,psychopath,goblin,boomdandy,pukka,vortox,sentinel,duchess"
    ),
  },
  {
    slug: "the_ballad_of_seat_7",
    label: "The Ballad of Seat 7",
    name: "The Ballad of Seat 7",
    author: "TrashWarlock",
    description: "На маленькое количество людей: 6 + пустое седьмое место",
    sourceUrl: "https://www.botcscripts.com/script/6687/6.0.0",
    ids: ids(
      "noble,librarian,shugenja,balloonist,villageidiot,dreamer,oracle,innkeeper,seamstress,fisherman,farmer,virgin,magician,drunk,recluse,saint,damsel,harpy,boomdandy,scarletwoman,boffin,baron,pukka,imp,vigormortis,gnome,bureaucrat,scapegoat,harlot,djinn,bootlegger"
    ),
  },
  {
    slug: "comrade_demon",
    label: "Comrade Demon",
    name: "Comrade Demon (+Revolutionary) v 1.9",
    author: "Zets",
    description: "Teensyville с Революционером",
    sourceUrl: "https://botcscripts.com/script/541/1.9.0",
    ids: ids(
      "noble,investigator,empath,dreamer,nightwatchman,fisherman,moonchild,barber,lunatic,spy,marionette,pukka,lilmonsta,revolutionary,sentinel"
    ),
  },
  {
    slug: "a_lleech_of_distrust",
    label: "A Lleech of Distrust",
    name: "A Lleech of Distrust",
    author: "OJ",
    sourceUrl: "https://botcscripts.com/script/65/2.1.1",
    ids: ids(
      "pixie,undertaker,exorcist,fisherman,slayer,juggler,drunk,lunatic,devilsadvocate,marionette,lleech,sentinel"
    ),
  },
  {
    slug: "extension_cord",
    label: "Extension Cord",
    name: "Extension Cord",
    author: "Viva La Sam",
    logo: "https://i.imgur.com/OAs1fvK.png",
    sourceUrl: "https://botcscripts.com/script/42/5.1.0",
    ids: ids(
      "investigator,pixie,empath,dreamer,mathematician,oracle,monk,artist,fisherman,huntsman,soldier,ravenkeeper,cannibal,puzzlemaster,recluse,mutant,damsel,barber,poisoner,spy,scarletwoman,boomdandy,marionette,nodashii,bishop,bonecollector,bureaucrat,butcher,matron,sentinel"
    ),
  },
  {
    slug: "trust",
    label: "Trust",
    name: "Trust",
    author: "Milk",
    sourceUrl: "https://botcscripts.com/script/754/2.0.0",
    ids: ids(
      "noble,librarian,pixie,general,fortuneteller,oracle,monk,seamstress,philosopher,magician,ravenkeeper,mayor,cannibal,recluse,drunk,politician,lunatic,cerenovus,baron,mezepheles,marionette,imp,vigormortis"
    ),
  },
  {
    slug: "kaboom",
    label: "Kaboom",
    name: "Kaboom",
    sourceUrl:
      "https://botc.lordjordon.ru/print?ids=amnesiac%2Calchemist%2Cbountyhunter%2Ccannibal%2Ccultleader%2Cgambler%2Cgossip%2Clycanthrope%2Cnoble%2Cpoppygrower%2Cslayer%2Csnakecharmer%2Cvirgin%2Cgolem%2Cklutz%2Cmoonchild%2Ctinker%2Cassassin%2Cboomdandy%2Cfearmonger%2Cpsychopath%2Calhadikhia%2Cpo%2Criot%2Cshabaloth%2Cdoomsayer%2Csentinel%2Cstormcatcher&name=Kaboom",
    ids: ids(
      "amnesiac,alchemist,bountyhunter,cannibal,cultleader,gambler,gossip,lycanthrope,noble,poppygrower,slayer,snakecharmer,virgin,golem,klutz,moonchild,tinker,assassin,boomdandy,fearmonger,psychopath,alhadikhia,po,riot,shabaloth,doomsayer,sentinel,stormcatcher"
    ),
  },
  {
    slug: "clockwork_cyborg",
    label: "Clockwork Cyborg",
    name: "Clockwork Cyborg",
    author: "vaticidalprophet",
    sourceUrl:
      "https://botc.lordjordon.ru/print?ids=librarian%2Cpixie%2Cgeneral%2Cmathematician%2Cfortuneteller%2Cdreamer%2Ctowncrier%2Coracle%2Csavant%2Calsaahir%2Cseamstress%2Camnesiac%2Cbanshee%2Crecluse%2Cplaguedoctor%2Cmoonchild%2Cpolitician%2Cdamsel%2Cpuzzlemaster%2Cgodfather%2Cwitch%2Ccerenovus%2Cwidow%2Cscarletwoman%2Ckazali&meta=%7B%22id%22%3A%22_meta%22%2C%22name%22%3A%22Clockwork+Cyborg%22%2C%22author%22%3A%22vaticidalprophet%22%7D",
    ids: ids(
      "librarian,pixie,general,mathematician,fortuneteller,dreamer,towncrier,oracle,savant,alsaahir,seamstress,amnesiac,banshee,recluse,plaguedoctor,moonchild,politician,damsel,puzzlemaster,godfather,witch,cerenovus,widow,scarletwoman,kazali"
    ),
  },
  {
    slug: "stars_edge",
    label: "Star's Edge",
    name: "Star's Edge",
    author: "Delta",
    logo: "https://deltaclocktower.neocities.org/bear_skull.png",
    background: "https://deltaclocktower.neocities.org/stars%20edge%20background.png",
    sourceUrl:
      "https://botc.lordjordon.ru/print?ids=washerwoman%2Clibrarian%2Cnoble%2Cpreacher%2Cchambermaid%2Cvillageidiot%2Cmathematician%2Cdreamer%2Ctowncrier%2Cundertaker%2Csavant%2Cvirgin%2Catheist%2Chermit%2Cdrunk%2Cplaguedoctor%2Csnitch%2Cgodfather%2Cspy%2Cwitch%2Cboomdandy%2Cyaggababble%2Clilmonsta%2Cimp%2Cvigormortis%2Cthief%2Cbureaucrat%2Cbutcher%2Cbeggar%2Cscapegoat&meta=%7B%22id%22%3A%22_meta%22%2C%22logo%22%3A%22https%3A%2F%2Fdeltaclocktower.neocities.org%2Fbear_skull.png%22%2C%22name%22%3A%22Star%27s+Edge%22%2C%22author%22%3A%22Delta%22%2C%22background%22%3A%22https%3A%2F%2Fdeltaclocktower.neocities.org%2Fstars%2520edge%2520background.png%22%7D",
    ids: ids(
      "washerwoman,librarian,noble,preacher,chambermaid,villageidiot,mathematician,dreamer,towncrier,undertaker,savant,virgin,atheist,hermit,drunk,plaguedoctor,snitch,godfather,spy,witch,boomdandy,yaggababble,lilmonsta,imp,vigormortis,thief,bureaucrat,butcher,beggar,scapegoat"
    ),
  },
  {
    slug: "know_peeking",
    label: "Know Peeking",
    name: "Know Peeking",
    author: "Freydaelyn",
    sourceUrl:
      "https://botc.lordjordon.ru/print?ids=steward%2Cballoonist%2Cvillageidiot%2Cmathematician%2Cartist%2Cfisherman%2Cmoonchild%2Cpuzzlemaster%2Cpoisoner%2Cwraith%2Cimp%2Cojo&meta=%7B%22id%22%3A%22_meta%22%2C%22name%22%3A%22Know+Peeking%22%2C%22author%22%3A%22Freydaelyn%22%7D",
    ids: ids(
      "steward,balloonist,villageidiot,mathematician,artist,fisherman,moonchild,puzzlemaster,poisoner,wraith,imp,ojo"
    ),
  },
  {
    slug: "teensy_tor",
    label: "Teensy Tor",
    name: "Teensy Tor",
    author: "SummerM",
    sourceUrl:
      "https://botc.lordjordon.ru/print?ids=chef%2Cclockmaker%2Csailor%2Csnakecharmer%2Cflowergirl%2Ctowncrier%2Cklutz%2Cmoonchild%2Cpoisoner%2Cgoblin%2Cpukka%2Clleech%2Ctor&meta=%7B%22id%22%3A%22_meta%22%2C%22name%22%3A%22Teensy+Tor%22%2C%22author%22%3A%22SummerM%22%7D",
    ids: ids(
      "chef,clockmaker,sailor,snakecharmer,flowergirl,towncrier,klutz,moonchild,poisoner,goblin,pukka,lleech,tor"
    ),
  },
  {
    slug: "the_perfect_alibi",
    label: "The Perfect Alibi",
    name: "The Perfect Alibi",
    author: "Schnauzer",
    sourceUrl:
      "https://botc.lordjordon.ru/print?ids=chef%2Csnakecharmer%2Cdreamer%2Ccannibal%2Cravenkeeper%2Cvirgin%2Cplaguedoctor%2Chatter%2Cwidow%2Cboffin%2Cimp%2Cvigormortis%2Csentinel&meta=%7B%22id%22%3A%22_meta%22%2C%22name%22%3A%22The+Perfect+Alibi%22%2C%22author%22%3A%22Schnauzer%22%7D",
    ids: ids(
      "chef,snakecharmer,dreamer,cannibal,ravenkeeper,virgin,plaguedoctor,hatter,widow,boffin,imp,vigormortis,sentinel"
    ),
  },
  {
    slug: "the_saga_of_the_summoner",
    label: "The Saga of the Summoner",
    name: "The Saga of the Summoner",
    sourceUrl:
      "https://botc.lordjordon.ru/print?ids=investigator%2Cwasherwoman%2Cfortuneteller%2Cslayer%2Csoldier%2Cmayor%2Cbutler%2Crecluse%2Cspy%2Csummoner%2Clilmonsta%2Czombuul&meta=%7B%22id%22%3A%22_meta%22%2C%22name%22%3A%22The+Saga+of+the+Summoner%22%2C%22author%22%3A%22%22%7D",
    ids: ids(
      "investigator,washerwoman,fortuneteller,slayer,soldier,mayor,butler,recluse,spy,summoner,lilmonsta,zombuul"
    ),
  },
  {
    slug: "poppyganda",
    label: "Poppyganda",
    name: "Poppyganda",
    author: "Dan",
    logo: "https://i.imgur.com/zHqn8x0.png",
    sourceUrl:
      "https://botc.lordjordon.ru/print?ids=chef%2Clibrarian%2Cbountyhunter%2Cpixie%2Cfortuneteller%2Ctowncrier%2Coracle%2Cmonk%2Csavant%2Cjuggler%2Cfarmer%2Cmayor%2Cpoppygrower%2Clunatic%2Cdrunk%2Cmutant%2Csnitch%2Ccerenovus%2Cmarionette%2Ceviltwin%2Cbaron%2Cimp%2Cvortox%2Clegion&meta=%7B%22id%22%3A%22_meta%22%2C%22logo%22%3A%22https%3A%2F%2Fi.imgur.com%2FzHqn8x0.png%22%2C%22name%22%3A%22Poppyganda%22%2C%22author%22%3A%22Dan%22%7D",
    ids: ids(
      "chef,librarian,bountyhunter,pixie,fortuneteller,towncrier,oracle,monk,savant,juggler,farmer,mayor,poppygrower,lunatic,drunk,mutant,snitch,cerenovus,marionette,eviltwin,baron,imp,vortox,legion"
    ),
  },
  {
    slug: "uncertain_death",
    label: "Uncertain Death",
    name: "Uncertain Death - Неверная смерть",
    sourceUrl:
      "https://botc.lordjordon.ru/print?ids=clockmaker%2Cgrandmother%2Clibrarian%2Cempath%2Cfortuneteller%2Cexorcist%2Cflowergirl%2Coracle%2Cundertaker%2Cartist%2Cslayer%2Cseamstress%2Cmonk%2Clunatic%2Cmutant%2Csweetheart%2Crecluse%2Cgodfather%2Cassassin%2Cscarletwoman%2Cmarionette%2Cnodashii%2Cpukka&name=%D0%9D%D0%B5%D0%B2%D0%B5%D1%80%D0%BD%D0%B0%D1%8F+%D1%81%D0%BC%D0%B5%D1%80%D1%82%D1%8C",
    ids: ids(
      "clockmaker,grandmother,librarian,empath,fortuneteller,exorcist,flowergirl,oracle,undertaker,artist,slayer,seamstress,monk,lunatic,mutant,sweetheart,recluse,godfather,assassin,scarletwoman,marionette,nodashii,pukka"
    ),
  },
  {
    slug: "boozling",
    label: "Boozling",
    name: "Boozling",
    ids: ids(
      "noble,pixie,highpriestess,balloonist,fortuneteller,oracle,savant,philosopher,huntsman,fisherman,slayer,sage,cannibal,drunk,mutant,damsel,klutz,golem,baron,cerenovus,scarletwoman,marionette,nodashii,fanggu,imp"
    ),
  },
  {
    slug: "hide_and_seek",
    label: "Hide & Seek",
    name: "HideAndSeek",
    ids: ids(
      "noble,librarian,pixie,preacher,towncrier,oracle,undertaker,dreamer,seamstress,artist,huntsman,ravenkeeper,virgin,damsel,drunk,mutant,goon,godfather,mezepheles,poisoner,cerenovus,pukka,vigormortis,imp,ojo"
    ),
  },
  {
    slug: "catfishing",
    label: "Catfishing",
    name: "Catfishing",
    ids: ids(
      "investigator,chef,grandmother,balloonist,dreamer,fortuneteller,snakecharmer,gambler,savant,philosopher,ravenkeeper,amnesiac,cannibal,drunk,recluse,sweetheart,mutant,lunatic,godfather,cerenovus,pithag,widow,imp,vigormortis,fanggu,apprentice,barista,beggar,bonecollector,harlot"
    ),
  },
  {
    slug: "chefs_deluxe",
    label: "Chef`s Deluxe",
    name: "Chef`s Deluxe",
    ids: ids(
      "chef,pixie,mathematician,snakecharmer,towncrier,savant,amnesiac,juggler,fisherman,philosopher,poppygrower,atheist,cannibal,puzzlemaster,recluse,mutant,drunk,spy,cerenovus,eviltwin,marionette,imp,fanggu,legion"
    ),
  },
];

const presetBySlug = new Map(scriptPresets.map((preset) => [preset.slug, preset]));

export function getScriptPreset(slug: string): ScriptPreset | undefined {
  return presetBySlug.get(slug);
}

export function buildPresetPayload(preset: ScriptPreset): Array<{ id: string; name?: string }> {
  return [
    {
      id: "_meta",
      name: preset.name,
      ...(preset.author ? { author: preset.author } : {}),
      ...(preset.logo ? { logo: preset.logo } : {}),
      ...(preset.background ? { background: preset.background } : {}),
    },
    ...preset.ids.map((id) => ({ id })),
  ];
}

export function buildPresetPrintQuery(preset: ScriptPreset): string {
  const params = new URLSearchParams();
  params.set("ids", preset.ids.join(","));
  params.set("name", preset.name);
  return params.toString();
}
