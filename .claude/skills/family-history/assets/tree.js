"use strict";
const DATA = /*DATA*/{"title":"Our family","me":"p1","people":{"p1":{"name":"You"}},"links":[],"docs":{},"questions":[],"events":[],"kin":{}}/*END*/;
const P = DATA.people, DOC = DATA.docs, ME = DATA.me, LINKS = DATA.links, KIN = DATA.kin, EVENTS = DATA.events || [], KINS = DATA.siblings || [], STORIES = DATA.stories || [], PHOTOS = DATA.photos || [], ASKED = DATA.questions || [], MAP = {places: [], ...DATA.map}, PERIOD = DATA.period || [];
const WORDS = {
 en:{tree:"Tree",numbers:"Numbers",check:"Proof",places:"Places",wherefrom:"Where the family comes from",oldmap:"Old map",todaymap:"Today's map",pickplace:"Select a place to see who lived there and how it looked.",
  here:(a, b) => [a ? `Born here: ${a}` : "", b ? `${a ? "named" : "Named"} in records from here: ${b}` : ""].filter(Boolean).join(", "),everyone:n=>`All ${n} people`,onmap:"On the map",theirtime:"How people lived then",notours:"These are not our relatives. They are real photographs from the same region and the same years.",photoby:"Photograph",fromsource:"Where the picture comes from",find:"Name or surname",dark:"Dark theme",light:"Light theme",close:"Close",
  document:"Proven",found:"In the records",nodoc:"Parents not documented",nodoc_:"Parents confirmed by family, no document names them yet",family:"Confirmed by family",likely:"Likely",question:"In question",apart:"Not linked yet",kin:"Kinship",parentsof:"parents",father:"father",mother:"mother",parent:"parent",couple:"a couple",and:"and",records:"independent records",depend:"People who depend on it",why:"Why likely, not certain",whyq:"Why in question",fits:"What fits",against:"What does not fit",missing:"What is missing",settle:"Which record would settle it",
  parents:"Parents",siblings:"Brothers and sisters",partners:"Partners",couple:"Couple",approx:d=>`roughly ${d}s`,approxwhy:t=>`Born ${t}. Worked out from the years of relatives, not from a record.`,children:"Children",docs:"Records",born:"Born",died:"Died",place:"Place in the records",living:"living",b:"born",d:"died",gaps:"What is still missing",gapsub:(n, d)=>`Out of ${n} people, ${d} have died. Select a row to see who.`,gap:{born:"No birth year",died:"Dead, no year of death",alive:"Not known whether alive",parents:"No parents",one:"Only one parent",docs:"Dead, no record yet",surname:"No surname"},view:"View",shown:"Marks",told_:"no mark: told by relatives",thin:"Little is known about this person yet. If you remember something, please tell the family.",alllife:"The whole life",original:"Original text",intro:(who, n, g)=>[`${n} people, ${g} generations.`, "Select a person to read their story."],because:(who, n, q)=>[`${who} was born because of these ${n} people.`, q ? `${q} of them ${q > 1 ? "are" : "is"} still in question.` : ""],baby:"less than a year",either:n=>n > 1 ? `${n - 1} or ${n} years` : "less than two years",record_:"Told from the records:",told:"Told by",
  direct:"Ancestors",all:"Whole family",side:"Left to right",down:"Top down",circle:"Circle",time:"Timeline",closest:"Closest family",zin:"Zoom in",zout:"Zoom out",fit:"Fit the page",home:n=>`Back to ${n}`,from:"Show the tree from this person",nobody:"Nobody found. Try only a surname or a first name.",
  filters:"Filters",line:"Family line",birth:"Born",has:"Photo, records, dates",proof:"Proof",any:"Any",photo:"Has a photo",doc:"Has a record",nodate:"No dates",reset:"Reset",done:"Done",century:c=>`${c - 1}00s`,
  alive:"Living",ended:"Died",fade:"Death unknown",guess:"Roughly",wedding:"Marriage",relatives:"relatives",life:"Life",link:"Open the source",
  unknown:"years unknown",aged:"aged",about:"about",y:"y.",years:n=>`${n} ${n === 1 ? "year" : "years"}`,atw:"at the wedding",
  marriage:"Married",christening:"Christened",burial:"Buried",married:x=>`Married ${x}`,mar:"Married",lived:x=>`Lived ${x}`,now:x=>`Now ${x}`,wedat:"Married at",marlast:x=>`Married for ${x}`,kids:n=>`${n} ${n === 1 ? "child" : "children"}`,
  son:x=>`Son ${x} born`,daughter:x=>`Daughter ${x} born`,child:x=>`${x} born`,dies:(r, x)=>`${r[0].toUpperCase() + r.slice(1)} ${x} died`,husband:"husband",wife:"wife",partner:"partner",present:"Present",weather:"Weather",source:"Source",today:"by today's calendar",guest:x=>`At the event: ${x}`,by:"by the record",
  share:"Add a memory",sharehow:"How to add a memory",memoryof:n=>`Memory of ${n}`,steps:w=>["Write what you remember. A few sentences are enough.",`Then paste it into a message to ${w}, in the chat where you got the link to this page. Send photos there too.`],sharenote:w=>`This page does not save what you write. ${w} will read your message and add it to the tree. Seen a mistake? Write the same way.`,
  form:n=>`Memory of: ${n}\n\nWhat I remember: \n\nWhen it was: \nWho told me: \nMy name: `,yourtext:"Your memory",copy:"Copy the text",copied:"Copied. Now paste it into a message.",nocopy:"The text is selected. Copy it yourself.",
  transcript:"Full transcript",translation:"Translation",lang:{uk:"Ukrainian",en:"English",ru:"Russian",pl:"Polish",de:"German",la:"Latin"},bigger:"Enlarge",
  start:"start",relative:"relative",
  births:"When they were born",birthsub:(n, by)=>`${by === 10 ? "By decade" : `Every ${by} years`}, ${n} people with a known year. Select a bar to see who is in it.`,women:"Women's names that return",men:"Men's names that return",ages:"How long they lived",agesub:n=>`Age at death, ${n} people with both years known`,gens:"Ancestors found",genssub:"Known people out of those who must have existed",gen:n=>["","Parents","Grandparents","Great-grandparents"][n] || `${n - 2}× great-grandparents`,notable:"Worth telling",history:"History",hist:{time:"Through time",told:"Memories",kept:"From the records",facts:"Good to know"},told_n:n=>`${n} ${n === 1 ? "story" : "stories"} told in the family. Pick a thing, or open a story.`,kept_n:n=>`${n} ${n === 1 ? "story" : "stories"} put together from records only.`,facts_n:"What sources say about our villages and our time.",all_:"All",stops:["Years","Ancestors","Facts","Before and after","Still missing","Names"],added:"Added",earlier:n=>`${n} years earlier`,outof:(n, of)=>`${n} of ${of}`,astable:"Show as a table",total:"Total",agerange:(a, b)=>`Aged ${a} to ${b}`,write_:"Write to me",mail:"Email",historysub:"Events of their time, and what records and relatives say about our people.",alive_:n=>`At least ${n} of our people ${n === 1 ? "was" : "were"} alive then.`,record_:"record",longest:"Longest life",young:"Youngest at marriage",longwed:"Longest marriage",bigfam:"Most children",youngmum:"Youngest mother",oldparent:"Oldest at a child's birth",childis:c=>`child: ${c}`,genlen:"Parent to child, on average",genlensub:n=>`between their births, ${n} known pairs`,kingap:"Widest gap between siblings",pairgap:"Widest gap in a couple",mostbelow:"Most known descendants",people_:n=>`${n} ${n === 1 ? "person" : "people"}`,sameday:"Most shared birthday",namesake:"Same first name as a grandparent",namesakesub:"Select to see who",wedday:"Most common wedding day",weddaysub:(n, of)=>`${n} of ${of} weddings with an exact date`,firstpaper:"Oldest record",mostpapers:"Named in most records",nrec:n=>`${n} records`,
  tabs:["Proven","Unproven","To look for"],proven:"A record states each of these relations.",unproven:"What fits, what is missing, and what single record would settle it. The link that most people depend on comes first.",todo:"The records that would settle something.",who:"Relation",what:"What to look for",whatfor:"About",kinfolk:"Family",alsoknown:"Also known",top:["people","generations","named in a record","earliest known birth"],stories:"Family stories",photos:"Photos",open:"Open questions",same:"The same reason applies to",start_:"Before and after the search",then:"Before",since:"After",startsub:d=>`Before: the family tree on ${d}. After: the same tree with what archives, online records and relatives added.`,st:{people:"People",dated:"Birth or death year known",parents:"Both parents known",weddings:"Weddings with a date",ancestors:"Direct ancestors",back:"Generations of ancestors",earliest:"Earliest birth of an ancestor",records:"Records attached"},inlaw:(r, h)=>`${h}'s ${r}`,noq:"Nothing is open here.",none:"No birth year"},
 uk:{tree:"Дерево",numbers:"Цифри",check:"Докази",places:"Місця",wherefrom:"Звідки родина",oldmap:"Стара карта",todaymap:"Сучасна карта",pickplace:"Виберіть місце, щоб побачити, хто там жив і який воно мало вигляд.",
  here:(a, b) => [a ? `Народилися тут: ${a}` : "", b ? `${a ? "у" : "У"} записах звідси: ${b}` : ""].filter(Boolean).join(", "),everyone:n=>`Усі люди: ${n}`,onmap:"На карті",theirtime:"Як тоді жили",notours:"Це не наші родичі. Це справжні світлини з тих самих країв і тих самих років.",photoby:"Світлина",fromsource:"Звідки зображення",find:"Ім'я або прізвище",dark:"Темна тема",light:"Світла тема",close:"Закрити",
  document:"Доведено",found:"Є в записах",nodoc:"Батьки без документа",nodoc_:"Батьків підтвердила родина, документа ще немає",family:"Підтвердила родина",likely:"Ймовірно",question:"Під питанням",apart:"Ще не пов'язані",kin:"Спорідненість",parentsof:"батьки",father:"батько",mother:"мати",parent:"один із батьків",couple:"подружжя",and:"і",records:"незалежних записів",depend:"Від цього залежать",why:"Чому ймовірно, а не точно",whyq:"Чому під питанням",fits:"Що збігається",against:"Що не збігається",missing:"Чого бракує",settle:"Який запис це вирішить",
  parents:"Батьки",siblings:"Брати й сестри",partners:"Подружжя",couple:"Пара",approx:d=>`приблизно ${d}-ті`,approxwhy:t=>`Народження: ${t}. Пораховано за роками рідних, документа немає.`,children:"Діти",docs:"Записи",born:"Народження",died:"Смерть",place:"Місце в записах",living:"живе",b:"нар.",d:"пом.",gaps:"Чого ще бракує",gapsub:(n, d)=>`Усього людей: ${n}. Померли: ${d}. Оберіть рядок, щоб побачити, хто це.`,gap:{born:"Немає року народження",died:"Померли, рік невідомий",alive:"Невідомо, чи живі",parents:"Немає батьків",one:"Відомий один із батьків",docs:"Померли, запису ще немає",surname:"Немає прізвища"},view:"Вигляд",shown:"Позначки",told_:"без позначки: зі слів родини",thin:"Про цю людину ще мало відомо. Якщо ви щось пам'ятаєте, розкажіть рідним.",alllife:"Усе життя",original:"Текст оригіналу",intro:(who, n, g)=>[`${n} ${plural(n, "людина", "людини", "людей")}, ${g} ${plural(g, "покоління", "покоління", "поколінь")}.`, "Натисніть на людину, щоб прочитати її історію."],because:(who, n, q, f)=>[`${who} ${f ? "народилася" : "народився"} завдяки цим людям: ${n}.`, q ? `Ще під питанням: ${q}.` : ""],baby:"менше року",either:n=>n > 1 ? `${n - 1} або ${n} ${plural(n, "рік", "роки", "років")}` : "менше двох років",record_:"За документами:",told:"Розповідь",
  direct:"Предки",all:"Уся родина",side:"Вшир",down:"Згори вниз",circle:"Коло",time:"Часова шкала",closest:"Найближчі",zin:"Збільшити",zout:"Зменшити",fit:"Показати все",home:n=>`Повернутися до початку: ${n}`,from:"Показати дерево від цієї людини",nobody:"Нікого не знайдено. Спробуйте лише прізвище або ім'я.",
  filters:"Фільтри",line:"Рід",birth:"Народження",has:"Фото, записи, дати",proof:"Доказ",any:"Усі",photo:"Є фото",doc:"Є запис",nodate:"Без дат",reset:"Скинути",done:"Готово",century:c=>`${c} століття`,
  alive:"Живі",ended:"Померли",fade:"Смерть невідома",guess:"Приблизно",wedding:"Шлюб",relatives:"родичів",life:"Життя",link:"Відкрити джерело",
  unknown:"роки невідомі",aged:"вік",about:"близько",y:"р.",years:(n, about)=>`${n} ${about ? plural(n, "року", "років", "років") : plural(n, "рік", "роки", "років")}`,atw:"на весіллі",
  marriage:"Шлюб",christening:"Хрещення",burial:"Поховання",married:x=>`Шлюб: ${x}`,mar:"Шлюб",lived:x=>`Прожито: ${x}`,now:x=>`Зараз: ${x}`,wedat:"Вік при шлюбі:",marlast:x=>`У шлюбі: ${x}`,kids:n=>`${n} ${plural(n, "дитина", "дитини", "дітей")}`,
  son:x=>`Народився син ${x}`,daughter:x=>`Народилася донька ${x}`,child:x=>`Народження: ${x}`,dies:(r, x)=>`Смерть: ${x} (${r})`,husband:"чоловік",wife:"дружина",partner:"подружжя",present:"Були присутні",weather:"Погода",source:"Джерело",today:"за новим стилем",guest:x=>`Серед присутніх: ${x}`,by:"за записом",
  share:"Додати спогад",sharehow:"Як додати спогад",memoryof:n=>`Спогад: ${n}`,steps:w=>["Напишіть, що пам’ятаєте. Вистачить кількох речень.",`Потім вставте текст у повідомлення ${w} там, де отримали посилання на цю сторінку. Фото надішліть туди ж.`],sharenote:()=>"Сама сторінка текст не зберігає. Спогад з’явиться в дереві, коли його прочитають і додадуть. Помітили помилку? Напишіть так само.",
  form:n=>`Про кого: ${n}\n\nЩо я пам’ятаю: \n\nКоли це було: \nХто розповів: \nМоє ім’я: `,yourtext:"Ваш спогад",copy:"Скопіювати текст",copied:"Скопійовано. Тепер вставте в повідомлення.",nocopy:"Текст виділено. Скопіюйте його вручну.",
  transcript:"Повний текст",translation:"Переклад",lang:{uk:"українська",en:"англійська",ru:"російська",pl:"польська",de:"німецька",la:"латина"},bigger:"Збільшити",
  start:"початок",relative:"родич",
  births:"Коли народжувалися",birthsub:(n, by)=>`${by === 10 ? "За десятиліттями" : `По ${by} років`}, людей із відомим роком: ${n}. Натисніть смужку, щоб побачити, хто це.`,women:"Жіночі імена, що повторюються",men:"Чоловічі імена, що повторюються",ages:"Скільки прожили",agesub:n=>`Вік на час смерті, людей з обома роками: ${n}`,gens:"Знайдені предки",genssub:"Скільки відомо з тих, хто мусив бути",gen:n=>["","Батьки","Діди й баби","Прадіди й прабаби"][n] || (n === 4 ? "Прапрадіди й прапрабаби" : `${n - 2}× прадіди й прабаби`),notable:"Варто розповісти",history:"Історія",hist:{time:"У часі",told:"Спогади",kept:"Із записів",facts:"Цікаво знати"},told_n:n=>`${n} ${plural(n, "історія", "історії", "історій")}, які розповіли рідні. Оберіть річ або відкрийте історію.`,kept_n:n=>`${n} ${plural(n, "історія", "історії", "історій")}, складені лише із записів.`,facts_n:"Що джерела кажуть про наші села й наш час.",all_:"Усі",stops:["Роки","Предки","Факти","До і після","Чого бракує","Імена"],added:"Додалося",earlier:n=>`на ${n} ${plural(n, "рік", "роки", "років")} раніше`,outof:(n, of)=>`${n} з ${of}`,astable:"Показати таблицею",total:"Разом",agerange:(a, b)=>`Вік: ${a}–${b}`,write_:"Написати мені",mail:"Пошта",historysub:"Події їхнього часу і що про наших людей кажуть записи та рідні.",alive_:n=>`Тоді жили щонайменше ${n} наших людей.`,record_:"запис",longest:"Найдовше життя",young:"Наймолодший вік при шлюбі",longwed:"Найдовший шлюб",bigfam:"Найбільше дітей",youngmum:"Наймолодша мати",oldparent:"Найстарший вік при народженні дитини",childis:c=>`дитина: ${c}`,genlen:"Між батьками й дітьми в середньому",genlensub:n=>`різниця в роках народження, ${n} відомих пар`,kingap:"Найбільша різниця між братами й сестрами",pairgap:"Найбільша різниця в подружжі",mostbelow:"Найбільше відомих нащадків",people_:n=>`${n} ${n % 10 === 1 && n % 100 !== 11 ? "людина" : n % 10 > 1 && n % 10 < 5 && (n % 100 < 11 || n % 100 > 14) ? "людини" : "людей"}`,sameday:"Найчастіший день народження",namesake:"Ім’я як у діда чи баби",namesakesub:"Натисніть, щоб побачити хто",wedday:"Найчастіший день весілля",weddaysub:(n, of)=>`${n} з ${of} весіль із точною датою`,firstpaper:"Найстаріший запис",mostpapers:"Найбільше записів про людину",nrec:n=>`${n} ${n % 10 === 1 && n % 100 !== 11 ? "запис" : n % 10 > 1 && n % 10 < 5 && (n % 100 < 11 || n % 100 > 14) ? "записи" : "записів"}`,
  tabs:["Доведено","Не доведено","Що шукати"],proven:"Кожен із цих зв'язків називає документ.",unproven:"Що збігається, чого бракує і який запис це вирішить. Першим стоїть зв'язок, від якого залежить найбільше людей.",todo:"Записи, які щось вирішать.",who:"Зв'язок",what:"Що шукати",whatfor:"Про кого",kinfolk:"Родина",alsoknown:"Також відомо",top:["людей","поколінь","є в записах","найдавніше відоме народження"],stories:"Родинні історії",photos:"Світлини",open:"Відкриті питання",same:"Та сама причина стосується",start_:"До і після пошуку",then:"До",since:"Після",startsub:d=>`До: родинне дерево станом на ${d}. Після: те саме дерево з тим, що додали архіви, онлайн-бази й рідні.`,st:{people:"Людей",dated:"Відомий рік народження чи смерті",parents:"Відомі обоє батьків",weddings:"Шлюбів із датою",ancestors:"Прямих предків",back:"Поколінь предків",earliest:"Найдавніше народження предка",records:"Записів додано"},noq:"Тут нічого не відкрито.",none:"Без року народження"}};
function plural(n, one, few, many) { const a = n % 100, b = n % 10; return a > 10 && a < 15 ? many : b === 1 ? one : b > 1 && b < 5 ? few : many; }
const L = WORDS[DATA.language] ? DATA.language : "en", T = WORDS[L];
document.documentElement.lang = DATA.language || "en";

const el = (tag, cls, ...kids) => { const n = document.createElement(tag); if (cls) n.className = cls; n.append(...kids.flat().filter(k => k != null && k !== "" && k !== false)); return n; };
const btn = (cls, fn, ...kids) => { const b = el("button", cls, ...kids); b.type = "button"; b.onclick = fn; return b; };
const press = (b, on) => { b.setAttribute("aria-pressed", !!on); return b; };
const name_ = (b, text) => { b.setAttribute("aria-label", text); b.title = text; return b; };
const NS = "http://www.w3.org/2000/svg";
const sv = (tag, at, ...kids) => { const n = document.createElementNS(NS, tag); for (const k in at) n.setAttribute(k, at[k]); n.append(...kids); return n; };
const ICON = {rings:"M6 4.6a4.400 4.400 0 1 0 0 8.800a4.400 4.400 0 1 0 0-8.800M12 4.600a4.400 4.400 0 1 0 0 8.800a4.400 4.400 0 1 0 0-8.800",document:"M4.500 2.500h6l3 3v10h-9zM7 8.500h4M7 11.500h4",nodoc:"M4.500 11.500v-9h6l3 3v1M13.500 10v5.500h-5.500M3 15.500L15 4.500",question:"M6 6.500a3 3 0 1 1 4.600 2.500c-1.100.700-1.600 1.300-1.600 2.500M9 14.700v.1",likely:"M3.500 10.500c1.800-3.200 3.700-3.200 5.500-1.500s3.700 1.700 5.500-1.500",x:"M4 4l10 10M14 4L4 14",moon:"M14.5 11A6.5 6.5 0 0 1 7 3.5 6.5 6.5 0 1 0 14.5 11z",plus:"M9 3.5v11M3.5 9h11",minus:"M3.5 9h11",whole:"M7 3H3v4M11 3h4v4M7 15H3v-4M11 15h4v-4",sun:"M9 5.8a3.2 3.2 0 1 0 0 6.4 3.2 3.2 0 0 0 0-6.4M9 1.5v1.6M9 14.9v1.6M1.5 9h1.6M14.9 9h1.6M3.7 3.7l1.1 1.1M13.2 13.2l1.1 1.1M3.700 14.300l1.100-1.100M13.200 4.800l1.100-1.100",filter:"M3 5h12M5.500 9h7M7.500 13h3",next:"M7 4l5 5-5 5",back:"M11 4L6 9l5 5",
 side:"M2.500 7h4v4h-4zM11.500 2.500h4v4h-4zM11.500 11.500h4v4h-4zM6.500 9H9M11.500 4.500H9v9h2.500",down:"M7 2.500h4v4H7zM2.500 11.500h4v4h-4zM11.500 11.500h4v4h-4zM9 6.500V9M4.500 11.500V9h9v2.500",circle:"M9 2.500a6.500 6.500 0 1 0 0 13 6.500 6.500 0 0 0 0-13M9 6.500a2.500 2.500 0 1 0 0 5 2.500 2.500 0 0 0 0-5M9 2.500v4M9 11.500v4",time:"M2.500 5h7M6 9h7M9 13h6.500"};
const icon = k => sv("svg", {viewBox: "0 0 18 18", class: "i", "aria-hidden": "true"}, sv("path", {d: ICON[k]}));
/* only three marks: proven, likely, in question. A person confirmed by relatives has none */
const mark = k => { if (!["document", "nodoc", "likely", "question"].includes(k)) return null; const m = el("span", "mk " + k, icon(k)); m.title = k === "document" ? T.found : k === "nodoc" ? T.nodoc_ : T[k]; return m; };
/* somebody the records or a relative's word stand behind, whose parents no record names */
const noDoc = i => !(up[i] || []).some(l => l.level === "document") && (up[i] || []).some(l => l.level === "family" && (l.told_by || (P[i].docs || []).length));
const marks = i => { const a = [(P[i].docs || []).length ? mark("document") : null, noDoc(i) ? mark("nodoc") : null, ["likely", "question"].includes(sure(i)) ? mark(sure(i)) : null].filter(Boolean); return a.length ? el("span", "mks", ...a) : null; };
const face = i => { if (!P[i].photo) return null; const m = el("img", "av"); m.src = P[i].photo; m.alt = ""; return m; };

/* ---------- dates and ages ---------- */
const year = s => { const m = /\b(1[5-9]\d\d|20\d\d)\b/.exec(s || ""); return m ? +m[1] : null; };
const loose = s => /about|around|circa|before|after|[?~]|бл\.|близько|біля|\bдо |після/i.test(s || "") || /\d{4}\s*[-–]\s*\d{4}/.test(s || "");
const MONTHS = ["jan|січ", "feb|лют", "mar|бер", "apr|кві", "may|тра", "jun|чер", "jul|лип", "aug|сер", "sep|вер", "oct|жов", "nov|лис", "dec|гру"].map(m => new RegExp("(^|\\s)(" + m + ")", "i"));
function day(s) {
  if (!s || loose(s)) return null; let m;
  if ((m = /(\d{4})-(\d\d)-(\d\d)/.exec(s))) return [+m[1], +m[2], +m[3]];
  if ((m = /(\d{1,2})\.(\d{1,2})\.(\d{4})/.exec(s))) return [+m[3], +m[2], +m[1]];
  if ((m = /(^|\s)(\d{1,2})\s+[^\d\s]+\s+(\d{4})/.exec(s))) { const n = MONTHS.findIndex(r => r.test(s)); if (n >= 0) return [+m[3], n + 1, +m[2]]; }
  return null;
}
const shift = y => Math.floor(y / 100) - Math.floor(y / 400) - 2; /* days between the two calendars */
const calendar = (d, julian) => { const t = new Date(Date.UTC(d[0], d[1] - 1, d[2])); if (julian) t.setUTCDate(t.getUTCDate() + shift(d[1] < 3 ? d[0] - 1 : d[0])); return t; };
const say = (t, o) => new Intl.DateTimeFormat(L === "uk" ? "uk" : "en-GB", {timeZone: "UTC", ...o}).format(t);
const whenText = e => { const d = day(e.when); if (!d) return e.when || ""; const old = e.calendar === "julian", t = calendar(d, old); if (!old && d[0] < 1918) return e.when; return `${say(t, {weekday: "long"})}, ${e.when}` + (old ? ` (${say(t, {day: "numeric", month: "long"})} ${T.today})` : ""); };
/* a number is exact only when both dates are exact; otherwise it says "about" */
function gap(a, b) { const x = year(a), y = year(b); if (!x || !y || y < x) return null; const bare = s => day(String(s).replace(/^(about|близько)\s+(?=\d{1,2}[. ])/i, "")), p = bare(a), q = bare(b); if (p && q) return {n: y - x - (q[1] < p[1] || q[1] === p[1] && q[2] < p[2] ? 1 : 0), about: !day(a) || !day(b)}; return {n: y - x, about: true}; }
const span = g => g && !g.n ? T.baby : g && (g.about ? T.about + " " : "") + T.years(g.n, g.about), num = g => g && (g.about ? T.about + " " : "") + g.n;
const today = (t => `${t.getFullYear()}-${String(t.getMonth() + 1).padStart(2, "0")}-${String(t.getDate()).padStart(2, "0")}`)(new Date()), NOW = new Date().getFullYear();
const lived = i => P[i].living ? null : gap(P[i].born, P[i].died);
const ageAt = (i, when, e) => e && e.ages && e.ages[i] != null ? {n: e.ages[i], about: false, said: true} : gap(P[i].born, when);
const rough = s => { const m = /^(about|before|after|бл\.|близько|до|після)(?=\s)/i.exec(s || ""); return m ? m[0] + " " : ""; };
const dates = i => { const p = P[i], b = year(p.born), d = year(p.died); if (p.living) return b ? `${T.b} ${b}` : T.living; if (b && p.died) return `${rough(p.born)}${b}–${d ? rough(p.died) + d : "?"}`; return b ? `${T.b} ${rough(p.born)}${b}` : d ? `${T.d} ${rough(p.died)}${d}` : ""; };
/* the full dates, where they are known, for the page of one person */
const fullDates = i => { const p = P[i], b = day(p.born), d = day(p.died); return !b && !d ? dates(i) : p.living ? `${T.b} ${p.born}` : p.born && year(p.died) && p.born !== p.died ? `${p.born}–${p.died}` : b ? `${T.b} ${p.born}` : `${T.d} ${p.died}`; };
/* with only a year of birth, the birthday may still be ahead: two possible ages, not a guess */
const ageNow = i => { const g = gap(P[i].born, today); return g && (g.about && !loose(P[i].born) && g.n ? T.either(g.n) : span(g)); };
const datesAge = i => { const g = lived(i); return dates(i) + (g ? `, ${g.about ? "~" : ""}${g.n} ${T.y}` : ""); };

/* ---------- who is related to whom ---------- */
const sure = i => KIN[i] ? KIN[i].level : i === ME ? "me" : "apart";
/* the mark on a card: doubt comes first, then whether the person is in a record */
const unsure = i => sure(i) === "question";
const uniq = a => [...new Set(a)];
const up = {}, pair = {};
[...LINKS].sort((a, b) => (a.level === "question") - (b.level === "question")).forEach(l => { if (l.child) (up[l.child] ||= []).push(l); else l.couple.forEach((i, n) => (pair[i] ||= []).push(l.couple[1 - n])); });
const parents = i => (up[i] || []).flatMap(l => l.parents);
const accepted = i => (up[i] || []).filter(l => l.level !== "question").flatMap(l => l.parents);
const between = (a, b) => { const l = LINKS.find(l => l.child ? l.child === a && l.parents.includes(b) || l.child === b && l.parents.includes(a) : l.couple.includes(a) && l.couple.includes(b)) || LINKS.find(l => l.child && l.parents.includes(a) && l.parents.includes(b)); return l && l.level; };
const full = i => P[i].name;
const linkName = l => l.child ? `${full(l.child)}: ${l.parents.length > 1 ? T.parentsof : {M: T.father, F: T.mother}[P[l.parents[0]].sex] || T.parent} ${l.parents.map(full).join(` ${T.and} `)}` : `${l.couple.map(full).join(` ${T.and} `)}: ${T.couple}`;
const byBirth = a => [...a].sort((x, y) => (year(P[x].born) || 9999) - (year(P[y].born) || 9999));
const kidsOf = {}; for (const c in up) uniq(parents(c)).forEach(p => (kidsOf[p] ||= []).push(c));
const children = i => byBirth(kidsOf[i] || []);
const siblings = i => byBirth(uniq([...accepted(i).flatMap(children).filter(j => j !== i && accepted(j).some(p => accepted(i).includes(p))), ...told(i)]));
const partners = i => uniq([...(pair[i] || []), ...children(i).flatMap(c => up[c].filter(l => l.parents.includes(i)).flatMap(l => l.parents)), ...children(i).filter(c => accepted(c).includes(i)).flatMap(accepted)]).filter(j => j !== i && P[j]);
const told = i => uniq(KINS.filter(g => g.people.includes(i)).flatMap(g => g.people)).filter(j => j !== i && P[j]);
const near = i => uniq([...parents(i), ...children(i), ...partners(i), ...told(i)]);
const wedding = (a, b) => EVENTS.find(e => e.type === "marriage" && e.people.includes(a) && e.people.includes(b));

/* who shares blood with the owner of the tree, or may: ancestors, their brothers and sisters, and everyone born to them. The map and the history leave out the rest who are joined to the tree only by marriage. People not joined to it yet stay */
const BLOOD = new Set([ME]); for (const i of BLOOD) [...parents(i), ...told(i)].forEach(j => BLOOD.add(j)); for (const i of BLOOD) children(i).forEach(j => BLOOD.add(j));
const ours = i => BLOOD.has(i) || !KIN[i];

/* what this person is to the one the tree starts from */
function relation(i, root_ = root) {
  const root = root_; if (i === root) return T.start;
  const go = (from, next) => { const m = new Map([[from, 0]]), q = [from]; for (const a of q) for (const b of next(a)) if (!m.has(b)) { m.set(b, m.get(a) + 1); q.push(b); } return m; };
  const above = a => a[0] === "~" ? [] : [...parents(a), ...KINS.flatMap((g, n) => g.people.includes(a) ? ["~" + n] : [])]; /* brothers and sisters whose parents are unknown share a nameless one */
  const mine = go(root, above); let best = null;
  for (const [a, d] of go(i, above)) if (mine.has(a) && (!best || mine.get(a) + d < best[0] + best[1])) best = [mine.get(a), d];
  const F = P[i].sex === "F", M = P[i].sex === "M";
  if (!best) {
    if (partners(root).includes(i)) return F ? T.wife : M ? T.husband : T.partner;
    if (arguments.length > 1) return T.relative;
    const mate = partners(root).find(j => accepted(j).includes(i)), by = F ? T.wife : M ? T.husband : T.partner, kin = j => relation(j, root) !== T.relative;
    if (mate && L === "en" && (F || M)) return `${F ? "mother" : "father"}-in-law`;
    for (const j of partners(root)) { const r = relation(i, j); if (r !== T.relative) return L === "uk" ? `${r} ${P[j].sex === "F" ? "дружини" : "чоловіка"}` : `${P[j].sex === "F" ? "wife" : "husband"}'s ${r}`; }
    const blood = partners(i).find(kin);
    return blood ? L === "uk" ? `${by}, ${full(blood)}` : `${relation(blood, root)}'s ${by}` : T.relative;
  }
  const [u, d] = best, g = (f, m) => F ? f : m;
  if (L === "uk") {
    const deg = ["", "", "двоюрідн", "троюрідн", "чотириюрідн", "п'ятиюрідн"], adj = n => deg[n] ? deg[n] + g("а ", "ий ") : "", great = n => n > 2 ? `${n}× пра` : "пра".repeat(Math.max(0, n));
    if (!d) return u === 1 ? g("мама", "батько") : great(u - 2) + g("бабуся", "дідусь");
    if (!u) return d === 1 ? g("донька", "син") : great(d - 2) + g("онука", "онук");
    if (u === d) return adj(u) + g("сестра", "брат");
    if (u > d) return u - d === 1 ? adj(d) + g("тітка", "дядько") : adj(d + 1) + great(u - d - 2) + g("бабуся", "дідусь");
    return d - u === 1 ? adj(u) + g("племінниця", "племінник") : d - u === 2 && u === 1 ? g("внучата племінниця", "внучатий племінник") : T.relative;
  }
  const great = n => n > 2 ? `${n}× great-` : "great-".repeat(Math.max(0, n)), nth = ["", "first", "second", "third", "fourth", "fifth"], times = ["", " once removed", " twice removed"];
  const w = (f, m, x) => F ? f : M ? m : x;
  if (!d) return u === 1 ? w("mother", "father", "parent") : great(u - 2) + w("grandmother", "grandfather", "grandparent");
  if (!u) return d === 1 ? w("daughter", "son", "child") : great(d - 2) + w("granddaughter", "grandson", "grandchild");
  if (u === 1 && d === 1) return (accepted(i).length > 1 && accepted(root).length > 1 && accepted(i).filter(p => accepted(root).includes(p)).length < 2 ? "half-" : "") + w("sister", "brother", "sibling");
  if (d === 1) return great(u - 2) + w("aunt", "uncle", "aunt or uncle");
  if (u === 1) return great(d - 2) + w("niece", "nephew", "niece or nephew");
  const k = Math.min(u, d) - 1, r = Math.abs(u - d); return nth[k] ? `${nth[k]} cousin${times[r] ?? ` ${r} times removed`}` : T.relative;
}

/* ---------- state ---------- */
let view = "tree", layout = "side", scope = "direct", zoom = null, root = ME, open = new Set(), current = null, opener = null, tab = 0, picked = null;
const none = () => ({line: "", birth: "", has: "", proof: ""}); let F = none();
const main = document.querySelector("main"), panel = document.getElementById("panel"), find = document.getElementById("q"), hits = document.getElementById("hits"), fil = document.getElementById("fil"), big = document.getElementById("big");
const filtering = () => Object.values(F).filter(Boolean).length;
const pass = i => (F.line === "" || String(LINE.get(i)) === F.line) && (!F.birth || Math.ceil(year(P[i].born) / 100) === +F.birth) && (!F.proof || sure(i) === F.proof)
  && (!F.has || F.has === "photo" && P[i].photo || F.has === "doc" && (P[i].docs || []).length || F.has === "nodate" && !year(P[i].born) || F.has === "nodoc" && noDoc(i) || F.has === "couple" && (pair[i] || []).length);
const dim = i => filtering() && !pass(i) ? " dim" : "";

/* path from the starting person, through any relationship */
const pathTo = to => { const from = new Map([[root, null]]), line = [root]; for (const i of line) { if (i === to) break; for (const j of near(i)) if (!from.has(j)) { from.set(j, i); line.push(j); } } const out = []; for (let i = to; i != null && from.has(i); i = from.get(i)) out.push(i); return out.reverse(); };

/* ---------- family lines: one for each grandparent ---------- */
let LINE = new Map(), LINES = [], GEN = new Map(), CORE = [];
function sortLines() {
  LINE = new Map(); LINES = []; GEN = new Map([[root, 0]]);
  const all = [root]; for (const i of all) for (const [a, d] of [[parents(i), 1], [children(i), -1], [partners(i), 0], [told(i), 0]]) for (const j of a) if (!GEN.has(j)) { GEN.set(j, GEN.get(i) + d); all.push(j); }
  const core = new Set([root, ...siblings(root)]);
  for (const i of core) children(i).forEach(c => core.add(c));
  for (const i of [...core]) partners(i).forEach(j => { if (!parents(root).includes(j)) core.add(j); });
  parents(root).forEach(j => core.delete(j));
  const heads = parents(root).flatMap(p => parents(p).length ? parents(p) : [p]), from = [];
  /* a grandparent nobody else belongs to shares the line of the other one */
  const lone = h => !near(h).some(j => !partners(h).includes(j) && !children(h).includes(j));
  heads.forEach(h => { const n = LINES.findIndex(l => partners(l.heads[0]).includes(h)); if (n >= 0 && (lone(h) || lone(LINES[n].heads[0]))) { LINES[n].heads.push(h); from.push([h, n]); } else { LINES.push({heads: [h]}); from.push([h, LINES.length - 1]); } });
  const mates = partners(root).filter(j => core.has(j) && near(j).some(k => !core.has(k)));
  if (mates.length) { LINES.push({heads: mates}); mates.flatMap(near).filter(k => !core.has(k)).forEach(k => from.push([k, LINES.length - 1])); }
  /* direct ancestors first, so that a couple of ancestors is split between two lines; everyone else joins the nearest */
  const line = []; for (const [i, n] of from) if (!LINE.has(i)) { LINE.set(i, n); line.push(i); }
  for (const i of line) for (const j of parents(i)) if (!LINE.has(j)) { LINE.set(j, LINE.get(i)); line.push(j); }
  parents(root).forEach(p => { if (!LINE.has(p)) { LINE.set(p, LINE.get(parents(p)[0])); line.push(p); } });
  for (const i of line) for (const j of near(i)) if (!LINE.has(j) && !core.has(j)) { LINE.set(j, LINE.get(i)); line.push(j); }
  const last = i => P[i].surname || P[i].name.trim().split(/\s+/).pop(), stem = n => n.toLowerCase().replace(/(ськ|цьк|зьк|sk|ck)(а|ий|a|yi|yy|y|i)$/, "$1");
  LINES.forEach((l, n) => {
    const names = new Map(); let up_ = l.heads;
    for (let g = 0; g < 4 && up_.length; g++) { up_.filter(i => !unsure(i) && !P[i].living || g === 0).forEach(i => { if ((P[i].surname || /\s/.test(P[i].name.trim()) && !/(івна|ївна|овна|евна|ович|евич|йович)$/.test(P[i].name)) && !names.has(stem(last(i)))) names.set(stem(last(i)), last(i)); }); up_ = up_.flatMap(parents); }
    l.name = l.heads.map(h => (DATA.lines || {})[h]).find(Boolean) || [...names.values()].slice(0, 3).join(", ") || full(l.heads[0]); l.people = Object.keys(P).filter(i => LINE.get(i) === n);
  });
  CORE = [root, ...all.filter(i => i !== root && !LINE.has(i))];
  if (F.line !== "" && +F.line >= LINES.length) F.line = "";
}
const tint = i => LINE.has(i) ? " l" + LINE.get(i) % 5 : "";
/* one order for every view: each line in turn, couples side by side, children next to their parents */
function order() {
  const out = [], done = new Set();
  LINES.forEach((l, n) => {
    const mine = i => LINE.get(i) === n && !done.has(i);
    const visit = i => {
      if (!mine(i)) return; done.add(i);
      const all = parents(i), rest = all.filter((j, n) => n && between(i, j) !== "question"); all.filter(j => !rest.includes(j)).forEach(visit);
      out.push(i); partners(i).filter(j => !parents(j).some(mine)).forEach(visit); children(i).forEach(visit); rest.forEach(visit);
    };
    parents(root).forEach(visit); l.heads.forEach(visit); l.people.forEach(visit); out.push(null);
  });
  return out;
}
/* who is on the page now: the direct line with whatever was unfolded, or everyone */
function beside(i) {
  const out = [], line = new Set(parents(i)), add = j => { if (!out.includes(j) && j !== i && !line.has(j)) out.push(j); };
  siblings(i).forEach(s => { add(s); partners(s).forEach(add); }); siblings(i).flatMap(parents).forEach(add);
  if (i === root) { partners(i).forEach(add); children(i).forEach(c => { add(c); partners(c).forEach(add); }); }
  return out;
}
/* the next people a card unfolds. From the direct line: brothers, sisters and other partners. From anyone else: whoever is closest. So everybody can be reached one step at a time */
const direct = () => { const s = new Set([root]); for (const i of s) parents(i).forEach(p => s.add(p)); return s; };
const next = (i, line) => (line.has(i) ? uniq([...beside(i), ...partners(i), ...told(i)]) : near(i)).filter(j => !line.has(j));
function shown() { if (scope === "all") return new Set(GEN.keys()); const line = direct(), s = new Set(line); for (const i of s) if (open.has(i)) next(i, line).forEach(j => s.add(j)); return s; }
/* unfolds only the cards that lead to this person. False when no unfolding gets there */
function unfold(to) { const line = direct(), from = new Map([...line].map(i => [i, null])); for (const [i] of from) { if (i === to) break; next(i, line).forEach(j => { if (!from.has(j)) from.set(j, i); }); } if (!from.has(to)) return false; for (let i = from.get(to); i != null; i = from.get(i)) open.add(i); return true; }

/* ---------- places things in columns: nothing overlaps, everything sits as near its relatives as it can ---------- */
function arrange(items, gapV) { /* items: {id, col, size, ties: [[other, my offset, its offset]]}, in reading order */
  const at = new Map(items.map(k => [k.id, k])), cols = new Map(); items.forEach(k => { if (!cols.has(k.col)) cols.set(k.col, []); cols.get(k.col).push(k); });
  for (const c of cols.values()) { let v = 0; c.forEach(k => { k.v = v; v += k.size + gapV; }); }
  for (let n = 0; n < 60; n++) for (const key of [...cols.keys()].sort((a, b) => n % 2 ? a - b : b - a)) {
    const c = cols.get(key), blocks = []; let before = 0;
    for (const k of c) {
      const want = k.ties.filter(t => at.has(t[0])).map(([o, m, h]) => at.get(o).v + h - m), d = (want.length ? want.reduce((a, b) => a + b) / want.length : k.v) - before;
      k.before = before; before += k.size + gapV; let b = {sum: d, n: 1, of: [k]};
      while (blocks.length && blocks[blocks.length - 1].sum / blocks[blocks.length - 1].n >= b.sum / b.n) { const a = blocks.pop(); b = {sum: a.sum + b.sum, n: a.n + b.n, of: [...a.of, ...b.of]}; }
      blocks.push(b);
    }
    blocks.forEach(b => b.of.forEach(k => { k.v = b.sum / b.n + k.before; }));
  }
  const low = Math.min(...items.map(k => k.v)); items.forEach(k => { k.v -= low; });
  return Math.max(...items.map(k => k.v + k.size));
}

/* neighbours in a column change places when that takes crossings off the lines to the next columns. The starting person stays first */
function uncross(units) {
  const cols = new Map(), of = new Map(units.map(u => [u.id, u])), rank = new Map(); units.forEach(u => { if (!cols.has(u.col)) cols.set(u.col, []); rank.set(u.id, cols.get(u.col).push(u) - 1); });
  const ends = u => u.ties.filter(t => of.has(t[0]) && of.get(t[0]).col !== u.col).map(([o, , h]) => [of.get(o).col, rank.get(o) + h / 1e4]);
  const cost = (a, b) => { let n = 0; for (const [c, x] of a) for (const [d, y] of b) if (c === d && x > y) n++; return n; };
  for (let n = 0, moved = true; moved && n < 40; n++) { moved = false; for (const c of cols.values()) for (let k = 0; k + 1 < c.length; k++) { const a = ends(c[k]), b = ends(c[k + 1]); if (!(c[k].of || []).includes(root) && cost(a, b) > cost(b, a)) { [c[k], c[k + 1]] = [c[k + 1], c[k]]; rank.set(c[k].id, k); rank.set(c[k + 1].id, k + 1); moved = true; } } }
  units.sort((a, b) => a.col - b.col || rank.get(a.id) - rank.get(b.id));
}

/* partners in one column become one block, so a couple is a single double card. Someone with two partners stands between them. NEXT tells who touches whom */
let NEXT = new Map();
function couples(items, size, gapV) {
  const at = new Map(items.map(k => [k.id, k])), unit = new Map(), units = [];
  for (const k of items) {
    if (unit.has(k.id)) continue;
    const with_ = i => partners(i).filter(j => at.has(j) && at.get(j).col === k.col && !unit.has(j)), group = [k.id]; for (const i of group) with_(i).forEach(j => { if (!group.includes(j)) group.push(j); });
    const ends = group.filter(i => with_(i).length < 2), of = [], go = i => { of.push(i); const j = with_(i).filter(j => !of.includes(j)).sort((a, b) => with_(b).length - with_(a).length)[0]; if (j) go(j); }; go(ends.includes(k.id) ? k.id : ends[0] || k.id); group.forEach(i => { if (!of.includes(i)) of.push(i); });
    const u = {id: "u" + k.id, col: k.col, of, size: of.length * size}; of.forEach((i, n) => { unit.set(i, [u, n * size]); const j = of[n + 1]; if (j && partners(i).includes(j)) NEXT.set(i, j); }); units.push(u);
  }
  units.forEach(u => { u.ties = u.of.flatMap((i, n) => at.get(i).ties.filter(t => unit.has(t[0]) && unit.get(t[0])[0] !== u).map(([j]) => [unit.get(j)[0].id, n * size, unit.get(j)[1]])); });
  uncross(units); arrange(units, gapV);
  /* a stretch where no column has anybody is closed up */
  let low = 0, cut = 0; for (const u of [...units].sort((a, b) => a.v - b.v)) { if (u.v - low > gapV * 2) cut += u.v - low - gapV * 2; low = Math.max(low, u.v + u.size); u.v -= cut; }
  const tall = low - cut; items.forEach(k => { const [u, d] = unit.get(k.id); k.v = u.v + d; }); return tall;
}

/* ---------- the drawing area ---------- */
/* one card is one column of the page grid, and the gap is the same too, so the tree and the other pages share their lines */
const TW = 264, TH = 60, edge = () => innerWidth < 701 ? 14 : innerWidth < 1100 ? 20 : 40;
let boxes = [];
function canvas(draw, label) {
  const stage = el("div"), box = el("div"), plane = el("div"); stage.id = "stage"; box.id = "tree"; plane.id = "plane"; box.tabIndex = 0; box.setAttribute("role", "region"); box.setAttribute("aria-label", label); box.append(plane); stage.append(box); main.append(stage);
  boxes = []; const time_ = view === "tree" && layout === "time"; if (time_ && zoom == null) zoom = 1;
  draw(plane, box);
  const whole = () => Math.min(1, box.clientWidth / parseFloat(plane.style.width), box.clientHeight / parseFloat(plane.style.height));
  if (!time_) { if (zoom == null) zoom = layout === "circle" && view === "tree" ? whole() : scope === "all" ? Math.max(whole(), 1) : 1; plane.style.zoom = zoom; }
  let from = null;
  box.onpointerdown = e => { if (e.pointerType === "mouse" && e.button === 0 && !e.target.closest("button,.n")) { from = [e.clientX, e.clientY, box.scrollLeft, box.scrollTop]; box.setPointerCapture(e.pointerId); box.classList.add("drag"); } };
  box.onpointermove = e => { if (from) { box.scrollLeft = from[2] - e.clientX + from[0]; box.scrollTop = from[3] - e.clientY + from[1]; } };
  box.onpointerup = box.onpointercancel = () => { from = null; box.classList.remove("drag"); };
  const step = f => {
    const r = box.getBoundingClientRect(), old = zoom, x = box.scrollLeft + r.width / 2, y = box.scrollTop + r.height / 2; zoom = f ? Math.min(time_ ? 6 : 2, Math.max(time_ ? 1 : .12, zoom * f)) : time_ ? 1 : layout === "circle" ? whole() : Math.max(whole(), Math.min(1, layout === "side" ? box.clientWidth / parseFloat(plane.style.width) : box.clientHeight / parseFloat(plane.style.height)));
    if (time_) { draw_(); const n = document.getElementById("tree"); n.scrollLeft = x * zoom / old - r.width / 2; n.scrollTop = box.scrollTop || y - r.height / 2; return; }
    plane.style.zoom = zoom; box.scrollLeft = x * zoom / old - r.width / 2; box.scrollTop = y * zoom / old - r.height / 2; look();
  };
  box.addEventListener("wheel", e => { if (e.ctrlKey || e.metaKey) { e.preventDefault(); step(e.deltaY < 0 ? 1.1 : 1 / 1.1); } }, {passive: false});
  stage.prepend(el("div", "zoom", ...[["plus", 1.25, T.zin], ["minus", 1 / 1.25, T.zout], ["whole", 0, T.fit]].map(([k, f, n]) => name_(btn("", () => step(f), icon(k)), n)), btn("home", () => { hide(); centre(root); }, P[root].name.split(" ")[0])));
  if (current && pathTo(current).length > 1) { const row = el("nav", "path"); pathTo(current).forEach((i, n) => { if (n) row.append(icon("next")); row.append(btn("", () => show(i), full(i), el("small", "", relation(i)))); }); stage.append(row); row.scrollLeft = row.scrollWidth; }
  /* a small map of the whole drawing */
  const map = sv("svg", {id: "mini", preserveAspectRatio: "xMidYMid meet", "aria-hidden": "true"}), frame = sv("rect", {class: "view"});
  const look = () => { plane.classList.toggle("far", zoom < .35); plane.classList.toggle("mid", zoom < .62 && zoom >= .35); const w = parseFloat(plane.style.width), h = parseFloat(plane.style.height); if (!w || !h) { map.toggleAttribute("hidden", true); return; } map.toggleAttribute("hidden", !boxes.length || w * zoom <= box.clientWidth + 4 && h * zoom <= box.clientHeight + 4); map.setAttribute("viewBox", `-20 -20 ${w + 40} ${h + 40}`); const at = {x: box.scrollLeft / zoom, y: box.scrollTop / zoom, width: Math.min(w, box.clientWidth / zoom), height: Math.min(h, box.clientHeight / zoom)}; for (const k in at) frame.setAttribute(k, at[k]); };
  map.append(...boxes.map(([x, y, w, h, c]) => sv("rect", {x, y, width: w, height: h, class: c})), frame);
  const jump = e => { const m = map.getScreenCTM().inverse(), p = new DOMPoint(e.clientX, e.clientY).matrixTransform(m); box.scrollLeft = p.x * zoom - box.clientWidth / 2; box.scrollTop = p.y * zoom - box.clientHeight / 2; };
  map.onpointerdown = e => { map.setPointerCapture(e.pointerId); jump(e); }; map.onpointermove = e => { if (e.buttons) jump(e); };
  if (!time_) stage.append(map); box.onscroll = look; look();
  const all = [...plane.querySelectorAll("[data-id]")]; if (all.length) {
    const first = all.find(n => n.dataset.id === current) || all.find(n => n.dataset.id === root) || all[0]; all.forEach(n => n.tabIndex = n === first ? 0 : -1); box.tabIndex = -1;
    plane.onfocusin = e => { const n = e.target.closest("[data-id]"); if (n) all.forEach(m => m.tabIndex = m === n ? 0 : -1); }; plane.addEventListener("focusin", plane.onfocusin);
    plane.onkeydown = e => {
      const n = e.target.closest("[data-id]"), way = {ArrowLeft: [-1, 0], ArrowRight: [1, 0], ArrowUp: [0, -1], ArrowDown: [0, 1]}[e.key]; if (!n || !way) return; e.preventDefault();
      const mid = m => { const q = m.getBoundingClientRect(); return [q.x + q.width / 2, q.y + q.height / 2]; }, [x, y] = mid(n); let best = null, least = Infinity;
      for (const m of all) { const [u, v] = mid(m), on = (u - x) * way[0] + (v - y) * way[1], off = Math.abs((u - x) * way[1]) + Math.abs((v - y) * way[0]); if (m !== n && on > 4 && on + off * 2.5 < least) { least = on + off * 2.5; best = m; } }
      if (best) { best.focus({preventScroll: true}); best.scrollIntoView({block: "nearest", inline: "nearest"}); }
    };
  }
  if (!keeping) centre(root);
}
function centre(i, soft) {
  const box = document.getElementById("tree"), n = box && box.querySelector(`[data-id="${CSS.escape(i)}"]`); if (!n) return;
  const a = n.getBoundingClientRect(), b = box.getBoundingClientRect(), side = view === "tree" && layout === "side", down = view === "tree" && layout === "down";
  if (soft && a.left > b.left + 30 && a.right < b.right - 30 && a.top > b.top + 70 && a.bottom < b.bottom - 70) return;
  if (soft || !side) box.scrollLeft += a.x + a.width / 2 - b.x - b.width / 2; else box.scrollLeft = innerWidth < 760 ? Math.max(0, box.scrollLeft + a.x + a.width / 2 - b.x - b.width / 2) : 0;
  if (view === "tree" && layout === "time" && !soft) box.scrollTop = 0; else box.scrollTop += a.y + a.height / 2 - b.y - (down && !soft ? b.height - 100 : b.height / 2);
}
let keeping = false;
const keep = () => { const b = document.getElementById("tree"), at = b && [b.scrollLeft, b.scrollTop]; keeping = !!at; draw_(); keeping = false; const n = document.getElementById("tree"); if (at && n) [n.scrollLeft, n.scrollTop] = at; };
/* after unfolding, the card that was pressed stays where it was on the screen */
const still = i => { const q = () => document.querySelector(`#plane [data-id="${CSS.escape(i)}"]`), a = q().getBoundingClientRect(); keep(); const b = q().getBoundingClientRect(), box = document.getElementById("tree"); box.scrollLeft += b.x - a.x; box.scrollTop += b.y - a.y; [...document.querySelectorAll(".more")].find(m => m.dataset.of === i)?.focus({preventScroll: true}); };
const curve = (pt, u1, v1, m, u2, v2) => { const r = 7, s = Math.sign(v2 - v1) || 1, a = Math.sign(m - u1) || 1, b = Math.sign(u2 - m) || 1; return Math.abs(v2 - v1) < 2 * r ? `M${pt(u1, v1)}L${pt(m, v1)}L${pt(m, v2)}L${pt(u2, v2)}` : `M${pt(u1, v1)}L${pt(m - r * a, v1)}Q${pt(m, v1)} ${pt(m, v1 + r * s)}L${pt(m, v2 - r * s)}Q${pt(m, v2)} ${pt(m + r * b, v2)}L${pt(u2, v2)}`; };

/* a first name alone says little, so the card adds whose child or partner it is */
let road = [];
const around = i => /\s/.test(P[i].name) ? "" : parents(i).length ? `${T.parents}: ${parents(i).map(j => P[j].name.split(" ")[0]).join(", ")}` : partners(i).length && !NEXT.has(i) && ![...NEXT.values()].includes(i) ? `${T.partners}: ${P[partners(i)[0]].name.split(" ")[0]}` : "";
function card(i, x, y, more) {
  const on = road, b = btn("p" + tint(i) + (unsure(i) ? " q" : "") + (i === root ? " me" : "") + (i === current ? " on" : current && !on.includes(i) ? " off" : "") + (more ? " kids" : "") + dim(i), () => show(i, b), face(i), el("span", "", el("b", "", full(i)), el("small", "", datesAge(i) || rough_(i) || around(i))), marks(i));
  b.querySelector("b").dataset.first = P[i].name.trim().split(/[\s,]+/)[0]; b.style.left = x + "px"; b.style.top = y + "px"; if (i === current) b.setAttribute("aria-current", "true"); b.dataset.id = i; b.title = `${full(i)}. ${relation(i)}. ${T[sure(i)] || ""}${noDoc(i) ? `. ${T.nodoc_}` : ""}`; return b;
}
/* cards: u runs from the starting person to the ancestors, v runs across. Sideways and top down only swap the two */
function cards(plane) {
  const flat = layout === "side", SU = flat ? TW : TH, SV = flat ? TH : TW, GAPU = flat ? 48 : 56, GAPV = flat ? 18 : 28, IN = edge(), place = new Map(), wires = [], more = [], bands = []; NEXT = new Map();
  let across, deep;
  if (scope === "all") {
    const mums = parents(root), other = partners, close = uniq([...mums.slice(0, 1).flatMap(p => [...parents(p), ...other(p).filter(j => !mums.includes(j)), p]), ...CORE, ...mums.slice(1).flatMap(p => [p, ...other(p), ...parents(p)])]), seq = order(), ring = Math.min(...GEN.values()), parts = LINES.map((l, n) => ({n, name: l.name, of: seq.filter(i => i && LINE.get(i) === n && !close.includes(i))})), cut = parents(root).slice(0, 1).map(p => new Set(parents(p).map(j => LINE.get(j))).size || 1)[0] || 0;
    /* parents and grandparents stand beside the starting person, so the first screen shows a family. The lines above the closest family are turned over, so that both parents end up beside it */
    parts.slice(0, cut).forEach(g => g.of.reverse());
    parts.splice(cut, 0, {n: null, name: T.closest, of: close});
    let top = 0; const HEAD = 62;
    /* a chosen family stands alone with the closest people; the others leave the page until it is released */
    for (const g of parts.filter(g => g.of.length && (F.line === "" || g.n == null || String(g.n) === F.line))) {
      const its = new Set(g.of), items = g.of.map(i => ({id: i, col: GEN.get(i) - ring, size: SV, ties: near(i).filter(j => its.has(j) && GEN.get(j) !== GEN.get(i)).map(j => [j, 0, 0])}));
      const tall = couples(items, SV, GAPV); items.forEach(k => place.set(k.id, {u: (flat ? IN : 24) + k.col * (SU + GAPU), v: top + HEAD + 8 + k.v})); bands.push([g, top, HEAD + 8 + tall + 22, Math.min(...items.map(k => k.col))]); top += HEAD + tall + 30;
    }
    const first = Math.min(...[...place.values()].map(p => p.u)) - (flat ? IN : 24); if (first > 0) { place.forEach(p => { p.u -= first; }); bands.forEach(b => { b[3] -= first / (SU + GAPU); }); }
    across = top; deep = Math.max(...[...place.values()].map(p => p.u)) + SU + 30;
  } else {
    const line = direct(), seen = new Set(line), items = [];
    const spread = (i, depth) => {
      const others = next(i, line).filter(j => !seen.has(j)); if (others.length) more.push([i, others.length]); if (!open.has(i)) return;
      others.forEach(j => seen.add(j));
      others.forEach(j => { const d = depth + GEN.get(j) - GEN.get(i); items.push({id: j, col: d, size: SV, side: true, ties: near(j).filter(k => !line.has(k) || d !== depth).map(k => [k, 0, 0])}); spread(j, d); });
    };
    const been = new Set([root]), walk = (i, depth) => {
      const mine = parents(i).filter(p => !been.has(p)); mine.forEach(p => been.add(p)); const n = Math.ceil(mine.length / 2); mine.slice(0, n).forEach(p => walk(p, depth + 1));
      items.push({id: i, col: depth, size: SV, ties: near(i).filter(j => line.has(j)).map(j => [j, 0, 0])}); spread(i, depth); mine.slice(n).forEach(p => walk(p, depth + 1));
    };
    walk(root, 0); const low = Math.min(...items.map(k => k.col)); items.forEach(k => { k.col -= low; }); const col = new Map(items.map(k => [k.id, k.col])); items.forEach(k => { k.ties = k.ties.filter(t => col.has(t[0]) && col.get(t[0]) !== k.col); });
    across = couples(items, SV, GAPV) + 70; items.forEach(k => place.set(k.id, {u: (flat ? IN : 24) + k.col * (SU + GAPU), v: 20 + k.v, side: k.side})); deep = Math.max(...[...place.values()].map(p => p.u)) + SU + 40;
  }
  const spot = i => { const p = place.get(i); return flat ? [p.u, p.v] : [p.v + 16, deep - p.u - TH]; };
  plane.style.width = (flat ? deep : across + 32) + "px"; plane.style.height = (flat ? across + 60 : deep + 40) + "px";
  /* a group's name stands over its first column. Only the families have a colour */
  for (const [g, a, size, col] of bands) { const b = el("div", "band" + (bands.findIndex(x => x[0] === g) % 2 ? " alt" : "")), h = el("h2", "bname" + (g.n == null ? "" : " l" + g.n % 5), g.n == null ? null : el("span", "dot"), g.name); Object.assign(b.style, flat ? {left: 0, right: 0, top: a + "px", height: size + "px", borderTopWidth: "1px"} : {top: 0, bottom: 0, left: a + 8 + "px", width: size + "px", borderLeftWidth: "1px"}); Object.assign(h.style, flat ? {left: IN + col * (SU + GAPU) + "px", top: a + 9 + "px"} : {left: a + 24 + "px", top: "10px"}); plane.append(b, h); }
  /* one line from a couple to each child. Two lines only when one of the two parents is not proven */
  const pair = (i, j) => NEXT.get(i) === j || NEXT.get(j) === i;
  for (const [c] of place) { const up = parents(c).filter(p => place.has(p)), [p, q] = up; if (up.length === 2 && pair(p, q) && (between(c, p) === "question") === (between(c, q) === "question")) wires.push([c, p, "up", q]); else up.forEach(p => wires.push([c, p, "up"])); }
  for (const [i] of place) for (const j of partners(i)) if (i < j && place.has(j) && place.get(i).u === place.get(j).u && !pair(i, j)) wires.push([i, j, "pair"]);
  for (const [i] of place) for (const j of told(i)) if (i < j && place.has(j) && place.get(i).u === place.get(j).u && !parents(i).some(p => place.has(p) && parents(j).includes(p))) wires.push([i, j, "pair"]);
  const svg = sv("svg", {class: "w", width: "100%", height: "100%", "aria-hidden": "true"}), on = new Set(current ? pathTo(current) : []), lit = w => on.has(w[0]) && (on.has(w[1]) || on.has(w[3]));
  /* lines of different families never share the same upright */
  const end = w => (place.get(w[1]).v + place.get(w[3] || w[1]).v + SV) / 2, lane = new Map(), runs = new Map();
  for (const w of wires) if (w[2] === "up" && place.get(w[0]).u !== place.get(w[1]).u) { const A = place.get(w[0]), B = place.get(w[1]), gapAt = Math.max(A.u, B.u), key = [w[1], w[3] || ""].sort().join("+") + "@" + gapAt, v = [A.v + SV / 2, end(w)]; if (!runs.has(key)) runs.set(key, {key, gapAt, a: Infinity, b: -Infinity, left: new Set(), right: new Set()}); const r = runs.get(key); r.a = Math.min(r.a, ...v); r.b = Math.max(r.b, ...v); w.run = key; }
  for (const w of wires) if (w.run) { const r = runs.get(w.run), far = place.get(w[1]).u > place.get(w[0]).u, v1 = place.get(w[0]).v + SV / 2; (far ? r.left : r.right).add(v1); (far ? r.right : r.left).add(end(w)); }
  /* in every gap the uprights stand in the order that crosses least, and two that overlap never share a lane */
  const within = (v, r) => v > r.a + 1 && v < r.b - 1, costs = (x, y) => [...x.right].filter(v => within(v, y)).length + [...y.left].filter(v => within(v, x)).length;
  for (const g of new Set([...runs.values()].map(r => r.gapAt))) {
    const its = [...runs.values()].filter(r => r.gapAt === g && r.b - r.a > 2).sort((x, y) => x.a - y.a);
    for (let n = 0, moved = true; moved && n < 30; n++) { moved = false; for (let k = 0; k < its.length; k++) { let best = 0, to = k, sum = 0; for (let j = k - 1; j >= 0; j--) { sum += costs(its[k], its[j]) - costs(its[j], its[k]); if (sum < best) { best = sum; to = j; } } sum = 0; for (let j = k + 1; j < its.length; j++) { sum += costs(its[j], its[k]) - costs(its[k], its[j]); if (sum < best) { best = sum; to = j; } } if (to !== k) { its.splice(to, 0, its.splice(k, 1)[0]); moved = true; } } }
    its.forEach((r, k) => { r.n = Math.max(0, ...its.slice(0, k).filter(o => o.a < r.b + 4 && r.a < o.b + 4).map(o => o.n + 1)); });
    const wide = Math.max(0, ...its.map(r => r.n)), step = Math.min(14, 30 / Math.max(1, wide)); its.forEach(r => lane.set(r.key, (r.n - wide / 2) * step));
  }
  const pt = (u, v) => flat ? `${u} ${v}` : `${v + 16} ${deep - u}`;
  for (const w of wires.sort((x, y) => lit(x) - lit(y))) {
    const [a, b, kind] = w, A = place.get(a), B = place.get(b), v1 = A.v + SV / 2, v2 = kind === "up" ? end(w) : B.v + SV / 2, off = lane.get(w.run) || 0; let d;
    if (kind === "pair" || A.u === B.u) d = curve(pt, A.u, v1, A.u - (kind === "pair" ? 18 : 9), B.u, v2);
    else { const far = B.u > A.u, u1 = far ? A.u + SU : A.u, u2 = far ? B.u : B.u + SU; d = curve(pt, u1, v1, (far ? u2 : u1) - GAPU / 2 + off, u2, v2); }
    svg.append(sv("path", {d, class: (between(a, b) === "question" ? "q " : "") + (lit(w) ? "on" : "")}));
    if (w.run) { const far = B.u > A.u, u1 = far ? A.u + SU : A.u, u2 = far ? B.u : B.u + SU; Object.assign(w, {m: (far ? u2 : u1) - GAPU / 2 + off, across: [[u1, v1], [u2, v2]], from: Math.min(v1, v2), to: Math.max(v1, v2)}); }
  }
  /* where two families still cross, one line is broken for a moment, so a crossing never looks like a join. The gold path stays whole */
  const drawn = wires.filter(w => w.run), seen_ = new Set();
  for (const h of drawn) for (const [u, v] of h.across) for (const w of drawn) {
    if (w.run === h.run || v < w.from + 2 || v > w.to - 2 || w.m < Math.min(u, h.m) + 2 || w.m > Math.max(u, h.m) - 2) continue;
    const key = `${w.run} ${h.run} ${v}`; if (seen_.has(key)) continue; seen_.add(key);
    const flatTop = lit(h) && !lit(w), top = flatTop ? h : w, bar = on_ => on_ ? `M${pt(w.m - 6, v)}L${pt(w.m + 6, v)}` : `M${pt(w.m, v - 6)}L${pt(w.m, v + 6)}`;
    svg.append(sv("path", {d: bar(!flatTop), class: "under"}), sv("path", {d: bar(flatTop), class: (between(top[0], top[1]) === "question" ? "q " : "") + (lit(top) ? "on" : "")}));
  }
  plane.append(svg);
  const has = new Set(more.map(m => m[0]));
  for (const [i, at] of place) { const [x, y] = spot(i), b = card(i, x, y, has.has(i)); if (at.side) b.classList.add("side"); if (NEXT.has(i)) b.classList.add("two-a"); if ([...NEXT.values()].includes(i)) b.classList.add("two-b"); plane.append(b); boxes.push([x, y, TW, TH, tint(i).trim()]); }
  plane.classList.toggle("down", !flat);
  plane.classList.toggle("picked", !!(F.birth || F.has || F.proof));
  for (const [i, j] of NEXT) { const A = place.get(i), v = A.v + SV, t = el("span", "tie" + (between(i, j) === "question" ? " q" : "") + dim(i), icon("rings")), x = flat ? A.u : v + 16, y = flat ? v : deep - A.u; t.style.left = x + "px"; t.style.top = y + "px"; t.title = `${T.couple}: ${full(i)}, ${full(j)}`; plane.append(t); }
  for (const [i, n] of more) { const b = btn("more", () => { open.has(i) ? open.delete(i) : open.add(i); still(i); }, open.has(i) ? "–" : `+${n}`), [x, y] = spot(i); name_(b, `${full(i)}: ${n} ${T.relatives}`); b.dataset.of = i; b.setAttribute("aria-expanded", open.has(i)); b.style.left = x + TW - 48 + "px"; b.style.top = y + TH - 32 + "px"; plane.append(b); }
}
/* circle: each family line has its own sector, each generation its own ring, each person their own angle */
function circle(plane) {
  const some = shown(), out = order().filter(i => i == null || some.has(i)).filter((i, n, a) => i != null || a[n - 1] != null);
  const core = CORE.filter(i => some.has(i)), low = Math.min(...out.filter(Boolean).map(i => GEN.get(i)), 9), ring = i => GEN.get(i) - low;
  const slots = Math.max(out.length, 20), inner = Math.max(130, core.length * 11 + 50, (out.length < 90 ? 46 : 27) * slots / 2 / Math.PI), STEP = 66, rim = inner + STEP * Math.max(0, ...out.filter(Boolean).map(ring)), edge = rim + 165, LAB = Math.max(26, edge * .055), size = 2 * (edge + LAB * 1.6), mid = size / 2;
  /* the closest family fills the middle, so it can be read without zooming in */
  const broad = Math.max(...core.map(i => full(i).length)) * 7.8 + 22, reach = Math.hypot(broad / 2, core.length * 11 - 4), hub = Math.min(inner - 22, Math.max(inner * .72, reach + 6)), k = Math.max(1, hub * .9 / reach);
  plane.style.width = plane.style.height = size + "px";
  const svg = sv("svg", {class: "w" + (out.length < 90 ? " few" : ""), width: size, height: size, viewBox: `${-mid} ${-mid} ${size} ${size}`, style: "pointer-events:auto;right:auto;bottom:auto"}), at = new Map();
  const angle = n => ((n + .5) / out.length * 2 - .5) * Math.PI, xy = (a, r) => `${r * Math.cos(a)} ${r * Math.sin(a)}`;
  LINES.forEach((l, n) => {
    const its = out.flatMap((i, k) => i && LINE.get(i) === n ? [k] : []); if (!its.length) return;
    const a = angle(its[0] - .7), b = angle(its[its.length - 1] + .7), wide = b - a > Math.PI ? 1 : 0, r1 = inner - 26, r2 = edge, half = (a + b) / 2, low_ = Math.sin(half) > .15, lr = r2 + LAB * (low_ ? 1.05 : .35);
    const arc = sv("path", {id: "arc" + n, d: low_ ? `M${xy(b, lr)}A${lr} ${lr} 0 ${wide} 0 ${xy(a, lr)}` : `M${xy(a, lr)}A${lr} ${lr} 0 ${wide} 1 ${xy(b, lr)}`, style: "fill:none;stroke:none"}), tp = sv("textPath", {href: "#arc" + n, startOffset: "50%"}, `${l.name}, ${its.length}`);
    svg.append(sv("path", {d: `M${xy(a, r1)}L${xy(a, r2)}A${r2} ${r2} 0 ${wide} 1 ${xy(b, r2)}L${xy(b, r1)}A${r1} ${r1} 0 ${wide} 0 ${xy(a, r1)}Z`, class: "sector l" + n % 5 + (F.line !== "" && +F.line !== n ? " dim" : "")}));
    svg.append(arc, sv("text", {class: "arcname l" + n % 5, "text-anchor": "middle", style: `font-size:${LAB}px`}, tp));
  });
  for (let r = inner; r <= rim; r += STEP) svg.append(sv("circle", {r, class: "ringline"}));
  out.forEach((i, n) => { if (i) { const a = angle(n), r = inner + STEP * ring(i); at.set(i, [r * Math.cos(a), r * Math.sin(a), a, r]); } });
  const top = -(core.length - 1) * 11; core.forEach((i, n) => at.set(i, [(6 - broad / 2) * k, (top + n * 22) * k, null, 0])); svg.append(sv("circle", {r: hub, class: "hub"}));
  const on = new Set(current ? pathTo(current) : []), wires = [];
  /* straight out, along the ring, straight out again. A couple is one bar on its ring, and the children hang from the middle of it */
  const turn = (a, b) => { const d = (b - a) % (2 * Math.PI); return d > Math.PI ? d - 2 * Math.PI : d < -Math.PI ? d + 2 * Math.PI : d; }, slot = 2 * Math.PI / out.length;
  const link = (a, r1, b, r2, m) => `M${xy(a, r1)}L${xy(a, m)}A${m} ${m} 0 0 ${turn(a, b) > 0 ? 1 : 0} ${xy(b, m)}L${xy(b, r2)}`, side = (p, q) => at.get(p)[3] && at.get(p)[3] === at.get(q)[3] && Math.abs(turn(at.get(p)[2], at.get(q)[2])) < slot * 4.5;
  for (const [i] of at) {
    const up = parents(i).filter(p => at.has(p)), [p, q] = up; if (up.length === 2 && side(p, q) && (between(i, p) === "question") === (between(i, q) === "question")) wires.push([i, p, q]); else up.forEach(p => wires.push([i, p]));
    for (const j of partners(i)) if (i < j && at.has(j)) wires.push([i, j, null, "mate"]); for (const j of told(i)) if (i < j && at.has(j) && !parents(i).some(p => at.has(p) && parents(j).includes(p))) wires.push([i, j, null, "told"]);
  }
  const fams = new Map(), lit_ = w => on.has(w[0]) && (on.has(w[1]) || on.has(w[2]));
  for (const w of wires.sort((x, y) => lit_(x) - lit_(y))) {
    const [a, b, c, kind] = w, A = at.get(a), B = at.get(b); if (!A[3] && !B[3]) continue;
    const key = [b, c || ""].sort().join("+"); if (!fams.has(key)) fams.set(key, fams.size); const off = (fams.get(key) % 5 - 2) * 6; let d;
    if (!A[3] || !B[3]) { const o = A[3] ? A : B; d = `M${xy(o[2], hub)}L${xy(o[2], o[3])}`; }
    else if (kind === "mate" && side(a, b)) d = `M${xy(A[2], A[3])}A${A[3]} ${A[3]} 0 0 ${turn(A[2], B[2]) > 0 ? 1 : 0} ${xy(B[2], B[3])}`;
    else if (A[3] === B[3]) d = link(A[2], A[3], B[2], B[3], A[3] - 18 + off / 3);
    else { const to = c ? B[2] + turn(B[2], at.get(c)[2]) / 2 : B[2], high = B[3] > A[3]; d = link(A[2], A[3], to, B[3], high ? B[3] - STEP / 2 + off : B[3] + STEP / 2 + off); }
    svg.append(sv("path", {d, class: (between(a, b) === "question" ? "q" : "") + (kind === "mate" && side(a, b) ? " mate" + tint(a) : "") + (lit_(w) ? " on" : "") + (dim(a) && dim(b))}));
  }
  for (const [i, [x, y, a]] of at) {
    const left = a != null && Math.cos(a) < 0, t = sv("text", a == null ? {x: 14, y: 5} : {transform: `rotate(${(a * 180 / Math.PI) + (left ? 180 : 0)})`, "text-anchor": left ? "end" : "start"});
    const name = sv("tspan", {class: "t"}, full(i) + (unsure(i) ? " ?" : "")); if (a != null && out.length < 90) t.append(sv("tspan", {class: "nick", x: left ? -24 : 24, y: 14}, P[i].name.trim().split(/[\s,]+/)[0])); const when = datesAge(i) || rough_(i);
    if (a != null) { name.setAttribute("x", left ? -12 : 12); name.setAttribute("y", when ? -1 : 5); if (when) t.append(sv("tspan", {class: "s", x: left ? -12 : 12, y: 13}, when)); }
    t.prepend(name);
    const g = sv("g", {class: "n" + (a == null ? " core" : "") + tint(i) + (unsure(i) ? " q" : "") + (i === current ? " on" : "") + (i === root ? " me" : "") + dim(i), transform: `translate(${x} ${y})${a == null ? ` scale(${k})` : ""}`, tabindex: 0, role: "button", "data-id": i, "aria-label": `${full(i)}, ${relation(i)}, ${when}. ${T[sure(i)] || ""}`}, sv("circle", {r: i === root ? 7 : 5.5}), t);
    g.onclick = () => show(i, g); g.onkeydown = e => { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); show(i, g); } };
    svg.append(g);
  }
  plane.append(svg);
}
/* timeline: the same people, one row each, grouped by line. Someone without years is placed by their relatives */
const GUESS = new Map(); function guess(i) {
  if (year(P[i].born)) return year(P[i].born);
  if (!GUESS.size) { const line = Object.keys(P).filter(j => year(P[j].born)); line.forEach(j => GUESS.set(j, year(P[j].born))); for (const j of line) for (const [a, d] of [[partners(j), 0], [siblings(j), 0], [accepted(j), -27], [children(j).filter(k => between(k, j) !== "question"), 27]]) for (const k of a) if (!GUESS.has(k)) { GUESS.set(k, GUESS.get(j) + d); line.push(k); } }
  return GUESS.get(i) || (year(P[i].died) || NOW) - 60;
}
/* nobody is left without a time: with no year of their own, a person gets the decade their relatives' years point to. It is shown as an estimate and never counted in Numbers */
const rough_ = i => { if (year(P[i].born) || year(P[i].died)) return ""; const y = guess(i); return GUESS.has(i) ? T.approx(Math.floor(y / 10) * 10) : ""; }, years_ = i => datesAge(i) || rough_(i) || T.unknown;
function time(plane, box) {
  const some = scope === "all" ? new Set(Object.keys(P)) : shown(), all = [...some], lo = Math.floor((Math.min(...all.map(guess)) - 2) / 25) * 25, hi = NOW + 4;
  const wide = Math.max(box.clientWidth - 12, 340) * zoom, padL = innerWidth < 700 ? 14 : 40, padR = 24, x = y => padL + (y - lo) / (hi - lo) * (wide - padL - padR), per = (wide - padL) / (hi - lo), step = per * 25 < 62 ? 50 : per * 10 > 90 ? 10 : 25;
  plane.style.width = wide + "px"; const axis = el("div", "axis"); plane.append(axis);
  for (let y = lo; y <= NOW; y += step) { const t = el("span", "", String(y)), g = el("div", "grid"); t.style.left = Math.max(x(y), 18) + "px"; g.style.left = x(y) + "px"; axis.append(t); plane.append(g); }
  const now = el("div", "grid now"); now.style.left = x(NOW) + "px"; plane.append(now);
  const groups = [...LINES.map((l, n) => ({n, name: l.name, of: l.people})), {n: null, name: T.closest, of: CORE}, {n: null, name: T.apart, of: Object.keys(P).filter(i => !GEN.has(i))}];
  for (const g of groups.filter(g => F.line === "" || String(g.n) === F.line)) {
    const its = g.of.filter(i => some.has(i)).sort((a, b) => guess(a) - guess(b)); if (!its.length) continue;
    const part = el("section", "grp", el("h2", "bname" + (g.n == null ? "" : " l" + g.n % 5), g.n == null ? null : el("span", "dot"), g.name)); plane.append(part);
    for (const i of its) {
      const b = year(P[i].born), d = year(P[i].died), start = guess(i), end = P[i].living ? NOW : d || Math.min(start + (b ? 45 : 30), NOW);
      const line = el("i", (unsure(i) ? "q " : "") + (P[i].living ? "alive" : !b ? "guess" : d ? "end" : "fade")), tx = el("span", "tx", face(i), el("span", "", el("b", "", full(i)), el("small", "", years_(i))), marks(i));
      const r = btn("life" + (i === current ? " on" : "") + dim(i), () => show(i, r), tx, line); r.dataset.id = i;
      line.style.left = x(start) + "px"; line.style.width = Math.max(6, x(end) - x(start)) + "px";
      /* the words start with the bar, and move left only as far as they need to stay on the page */
      const words = (P[i].photo ? 40 : 12) + (full(i).length + years_(i).length + 1) * 7.9 + (marks(i) ? 46 : 0); tx.style.left = Math.max(4, Math.min(x(start), wide - words)) + "px"; tx.style.maxWidth = wide - 8 + "px";
      for (const e of EVENTS) if (e.type === "marriage" && e.people.includes(i) && year(e.when)) { const m = el("em"); m.style.left = x(year(e.when)) + "px"; m.title = `${T.married(e.people.filter(j => j !== i).map(full).join(", "))}, ${e.when}`; r.append(m); }
      part.append(r);
    }
  }
  plane.style.paddingBottom = "70px";
}

/* ---------- households: couples with their children, for the numbers ---------- */
function households() {
  const all = new Map();
  for (const l of LINKS) { const who = l.child ? l.parents : l.couple, key = [...who].sort().join("+"); if (!who.every(i => GEN.has(i))) continue; if (!all.has(key)) all.set(key, {id: key, who: [...who].sort((a, b) => (P[a].sex === "F") - (P[b].sex === "F")), kids: [], q: true}); const h = all.get(key); if (l.child) h.kids.push([l.child, l.level]); if (l.level !== "question") h.q = false; }
  return [...all.values()].map(h => ({...h, kids: byBirth(h.kids.map(k => k[0])).map(i => h.kids.find(k => k[0] === i))}));
}

/* ---------- controls ---------- */
const legend = () => el("div", "fams", ...LINES.map((l, n) => press(btn("fam l" + n % 5, () => { F.line = F.line === String(n) ? "" : String(n); if (F.line && (layout === "side" || layout === "down") && zoom < .62) zoom = innerWidth < 700 ? .8 : 1; keep(); if (F.line) { const h = (l.heads || l.people)[0]; centre(parents(h)[0] || h); } }, el("span", "dot"), l.name, el("span", "sub", String(l.people.length))), F.line === String(n))));
const seg = (items, now, set) => el("div", "seg", ...items.map(([k, label, ic]) => press(btn("", () => set(k), ic ? icon(ic) : null, label), k === now)));
function filterButton() { const n = filtering(), b = btn("act", () => { fil.togglePopover(); place_(b); }, icon("filter"), T.filters, n ? el("span", "n", String(n)) : null); b.id = "fb"; return b; }
const place_ = b => { const r = b.getBoundingClientRect(); fil.style.left = Math.max(8, Math.min(r.left, innerWidth - 322)) + "px"; fil.style.top = r.bottom + 8 + "px"; };
function fillFilters() {
  const ages = uniq(Object.keys(P).map(i => Math.ceil(year(P[i].born) / 100)).filter(Boolean)).sort();
  const pick = (k, label, opts) => { const s = el("select", "", ...[["", T.any], ...opts].map(([v, t]) => { const o = el("option", "", t); o.value = v; return o; })); s.value = F[k]; s.onchange = () => { F[k] = s.value; keep(); }; return el("label", "", label, s); };
  fil.replaceChildren(pick("line", T.line, LINES.map((l, n) => [String(n), l.name])), pick("birth", T.birth, ages.map(c => [String(c), T.century(c)])), pick("has", T.has, [["photo", T.photo], ["doc", T.doc], ["nodate", T.nodate], ["couple", T.couple], ...(Object.keys(P).some(noDoc) ? [["nodoc", T.nodoc]] : [])]), pick("proof", T.proof, ["family", "likely", "question"].map(k => [k, T[k]])),
    marks_(true), el("div", "", btn("act", () => { F = none(); fillFilters(); keep(); }, T.reset), btn("act go", () => fil.hidePopover(), T.done)));
}
fil.addEventListener("toggle", e => { if (e.newState === "open") fillFilters(); });
function starts() { /* only when someone else was chosen as the start: the way back */
  return root === ME ? null : btn("act", () => { root = ME; open.clear(); F.line = ""; zoom = null; hide(true); draw_(); }, icon("back"), T.home(P[ME].name.split(" ")[0]));
}
const VIEW = {
  history() { chronicle(); },
  tree() {
    const everyone = Object.keys(P), gens = everyone.map(i => GEN.get(i)).filter(n => n != null), before = [...direct()].filter(i => i !== root), [count, how] = scope === "direct" && before.length ? T.because(full(root), before.length, before.filter(unsure).length, P[root].sex === "F") : T.intro(full(root), everyone.length, Math.max(...gens) - Math.min(...gens) + 1);
    main.append(el("p", "intro", el("b", "", count), " " + how, ...(DATA.memories_to ? [" ", btn("lk in", () => share(), T.sharehow)] : []), contact()));
    const look = el("select", "look", ...["side", "down", "circle", "time"].map(k => { const o = el("option", "", T[k]); o.value = k; return o; })); look.value = layout; look.setAttribute("aria-label", T.view); look.onchange = () => { layout = look.value; zoom = null; draw_(); };
    main.append(el("div", "bar", starts(), seg([["direct", [T.direct, el("small", "", String(before.length))]], ["all", T.all]], scope, k => { scope = k; zoom = null; draw_(); }), filterButton(), (() => { const s = seg(["side", "down", "circle", "time"].map(k => [k, T[k], k]), layout, k => { layout = k; zoom = null; draw_(); }); s.classList.add("push", "quiet"); return s; })(), look),
      el("div", "strip", legend(), layout === "time" ? el("div", "key", ...[["alive", T.alive], ["", T.ended], ["fade", T.fade], ["guess", T.guess], ["ring", T.wedding]].map(([c, t]) => el("span", "", el("i", c), t))) : marks_()));
    canvas({side: cards, down: cards, circle, time}[layout], T.tree);
  },
  numbers, check, places: places_};
/* the legend is also a filter: each mark leaves its own people lit */
const MARKS = {couple: ["has", "couple"], document: ["has", "doc"], nodoc: ["has", "nodoc"], likely: ["proof", "likely"], question: ["proof", "question"]};
const marked = k => Object.keys(P).filter(i => k === "couple" ? (pair[i] || []).length : k === "document" ? (P[i].docs || []).length : k === "nodoc" ? noDoc(i) : sure(i) === k).length;
function light(k, full_) {
  const [f, v] = MARKS[k]; F[f] = F[f] === v ? "" : v; keep(); if (full_) fillFilters();
  (full_ ? fil : main).querySelector(`.key [data-mark=${k}]`)?.focus({preventScroll: true});
  const box = document.getElementById("tree"), lit = [...document.querySelectorAll("#plane .p:not(.dim)")]; if (!F[f] || !box || !lit.length) return;
  /* nobody lit in sight: go to the nearest one */
  const b = box.getBoundingClientRect(), far = c => { const r = c.getBoundingClientRect(); return Math.hypot((r.left + r.right - b.left - b.right) / b.width, (r.top + r.bottom - b.top - b.bottom) / b.height); }, near = lit.reduce((a, c) => far(c) < far(a) ? c : a);
  centre(near.dataset.id, true);
}
const marks_ = full_ => el("div", "key", ...Object.keys(MARKS).filter(k => marked(k) && (k !== "couple" || layout === "side" || layout === "down")).map(k => {
  const b = press(btn("fam", () => light(k, full_), k === "couple" ? el("span", "tie", icon("rings")) : mark(k), k === "document" ? T.found : T[k], el("span", "sub", String(marked(k)))), F[MARKS[k][0]] === MARKS[k][1]); b.dataset.mark = k; return b; }), full_ ? el("span", "", T.told_) : null);

/* ---------- numbers ---------- */
const links = a => el("p", "", ...a.map(i => btn("lk", () => show(i), full(i))));
function numbers() {
  const everyone = Object.keys(P), s = el("section", "page", el("h2", "", T.numbers)), all = [...GEN.keys()].filter(i => !unsure(i)), born = byBirth(all.filter(i => year(P[i].born))), again = k => { picked = picked === k ? null : k; keep(); }; main.append(s);
  const levels = everyone.map(i => GEN.get(i)).filter(n => n != null), gens = Math.max(...levels) - Math.min(...levels) + 1;
  const fact = (n, t) => el("div", "", el("b", "", ...[n].flat().map(x => x.nodeType ? x : String(x))), t), old_ = born.length ? born[0] : null;
  s.append(el("div", "top", fact(everyone.length, T.top[0]), fact(gens, T.top[1]), fact(everyone.filter(i => (P[i].docs || []).length).length, T.top[2]), old_ ? fact(rough(P[old_].born) ? [el("span", "", rough(P[old_].born).trim()), String(year(P[old_].born))] : String(year(P[old_].born)), `${T.top[3]}, ${full(old_)}`) : ""));
  const search = () => {
  if (DATA.start && root === ME) { /* what the tree held before the search, and what it holds now */
    const up_ = new Set(), q = [ME]; for (const i of q) parents(i).forEach(j => { if (!up_.has(j)) { up_.add(j); q.push(j); } });
    const old1 = [...up_].filter(i => year(P[i].born)).sort((x, y) => year(P[x].born) - year(P[y].born))[0], first = old1 ? rough(P[old1].born) + year(P[old1].born) : "", a = DATA.start, back = new Map([[ME, 0]]); for (const [i, n] of back) parents(i).forEach(j => { if (!back.has(j)) back.set(j, n + 1); });
    const now = {people: everyone.length, dated: everyone.filter(i => year(P[i].born) || year(P[i].died)).length, parents: everyone.filter(i => parents(i).length > 1).length, weddings: EVENTS.filter(e => e.type === "marriage" && year(e.when) && e.people.every(i => everyone.includes(i))).length, ancestors: up_.size, back: Math.max(...back.values()), earliest: first, records: Object.keys(DOC).length};
    const row = (...c) => el("tr", "", ...c.map((x, n) => el(n ? "td" : "th", "", ...[x].flat())));
    s.append(el("div", "since", el("h3", "big", T.start_), el("p", "note", T.startsub(a.date)), el("table", "ba", el("thead", "", row("", T.then, T.since, T.added)), el("tbody", "", ...Object.keys(now).filter(k => a[k] != null).map(k => row([T.st[k], a.notes && a.notes[k] ? el("small", "", a.notes[k]) : ""], ...[a[k], now[k]].map(v => { const m = /^(about|близько) (.+)$/.exec(v); return m ? [el("span", "about", m[1] + " "), m[2]] : String(v); }), typeof now[k] === "number" ? (now[k] > a[k] ? "+" + (now[k] - a[k]) : "0") : year(a[k]) > year(now[k]) ? T.earlier(year(a[k]) - year(now[k])) : ""))))));
  }
  };
  const gone = everyone.filter(i => P[i].died), lacks = (k, of, test) => [T.gap[k], of.filter(test), of.length];
  const part = (key, title, sub, make) => { const d = el("div", "", el("h3", "big", title), sub ? el("p", "note", sub) : null); d.dataset.part = key; make(d, (k, who) => { const b = btn("", () => again(key + k)); press(b, picked === key + k); if (picked === key + k) d.after_ = who; return b; }); if (d.after_) d.append(el("div", "pick", links(d.after_))); return d; };
  /* what is still missing, over everyone in the file; the charts further down take it up */
  /* the things people retell */
  const lives = all.filter(lived).sort((a, b) => lived(b).n - lived(a).n), weds = EVENTS.filter(e => e.type === "marriage" && e.people.length === 2 && e.people.every(i => all.includes(i))), brides = weds.flatMap(e => e.people.map(i => [i, ageAt(i, e.when, e), e])).filter(x => x[1]).sort((a, b) => a[1].n - b[1].n);
  const lasted = weds.filter(e => !e.over).map(e => { const ends = e.people.map(i => P[i].living ? today : year(P[i].died) ? P[i].died : null); return [e, ends.includes(null) ? null : gap(e.when, ends.sort((a, b) => year(a) - year(b))[0])]; }).filter(x => x[1]).sort((a, b) => b[1].n - a[1].n), houses = households().filter(h => !h.q).sort((a, b) => b.kids.length - a.kids.length);
  const tell = (label, value, who, go) => btn("", go, el("small", "sub", label), el("b", "", value), who);
  let chosen_ = null; const pickers = (k, who) => { const b = btn("", () => again("f" + k)); press(b, picked === "f" + k); if (picked === "f" + k) chosen_ = who; return b; };
  /* only what the file can support: an age worked out from rough years says "about", and a doubtful relation is never counted */
  const top = (list, by) => list.reduce((a, x) => x && (!a || by(x) > by(a)) ? x : a, null), ages = all.flatMap(c => accepted(c).filter(p => all.includes(p)).map(p => ({p, c, g: gap(P[p].born, P[c].born)}))).filter(x => x.g);
  const below = i => { const seen = new Set([i]); for (const x of seen) children(x).filter(c => all.includes(c) && accepted(c).includes(x)).forEach(c => seen.add(c)); return seen.size - 1; };
  const late = top(ages, x => x.g.n), soon = top(ages.filter(x => P[x.p].sex === "F"), x => -x.g.n), many = top(all.map(i => ({i, n: below(i)})), x => x.n), apart = (a, b) => gap(...[P[a].born, P[b].born].sort((x, y) => year(x) - year(y)));
  const pairs = list => top(all.flatMap(i => list(i).filter(j => i < j && all.includes(j)).map(j => ({who: [i, j].sort((a, b) => (year(P[a].born) || 0) - (year(P[b].born) || 0)), g: apart(i, j)}))).filter(x => x.g), x => x.g.n), kin = pairs(siblings), two = pairs(partners), papers = top(all.map(i => ({i, n: (P[i].docs || []).length})), x => x.n);
  const days_ = new Map(), week = new Map(); all.forEach(i => { const d = day(P[i].born); if (d) { const k = d[1] * 100 + d[2]; days_.set(k, [...(days_.get(k) || []), i]); } }); const birthday = top([...days_], x => x[1].length);
  const dated_ = weds.map(e => [e, day(e.when)]).filter(([e, d]) => d && (e.calendar === "julian" || d[0] >= 1918)); dated_.forEach(([e, d]) => { const k = say(calendar(d, e.calendar === "julian"), {weekday: "long"}); week.set(k, [...(week.get(k) || []), e]); }); const wday = top([...week], x => x[1].length);
  const first_ = i => P[i].name.split(" ")[0], after = all.filter(i => P[i].name !== "Living person" && accepted(i).flatMap(accepted).some(g => all.includes(g) && first_(g) === first_(i)));
  const oldest = top(Object.keys(DOC).map(k => ({k, y: year((DOC[k].title.match(/\b1[5-9]\d\d\b|\b20\d\d\b/) || [])[0])})).filter(x => x.y), x => -x.y);
  const facts = [lives[0] && tell(T.longest, span(lived(lives[0])), full(lives[0]), () => show(lives[0])), brides[0] && tell(T.young, span(brides[0][1]), `${full(brides[0][0])}, ${year(brides[0][2].when)}`, () => story(brides[0][2])), lasted[0] && tell(T.longwed, span(lasted[0][1]), lasted[0][0].people.map(full).join(` ${T.and} `), () => story(lasted[0][0])), houses[0] && houses[0].kids.length > 1 && tell(T.bigfam, T.kids(houses[0].kids.length), houses[0].who.map(full).join(` ${T.and} `), () => show(houses[0].who[houses[0].who.length - 1])),
    soon && tell(T.youngmum, span(soon.g), `${full(soon.p)}, ${T.childis(full(soon.c))}`, () => show(soon.p)), late && late !== soon && tell(T.oldparent, span(late.g), `${full(late.p)}, ${T.childis(full(late.c))}`, () => show(late.p)),
    ages.length > 9 && el("div", "", el("small", "sub", T.genlen), el("b", "", span({n: Math.round(ages.reduce((n, x) => n + x.g.n, 0) / ages.length), about: true})), T.genlensub(ages.length)),
    kin && kin.g.n > 9 && tell(T.kingap, span(kin.g), kin.who.map(full).join(` ${T.and} `), () => show(kin.who[1])), two && two.g.n > 9 && tell(T.pairgap, span(two.g), two.who.map(full).join(` ${T.and} `), () => show(two.who[0])),
    many && many.n > 9 && tell(T.mostbelow, T.people_(many.n), full(many.i), () => show(many.i)),
    birthday && birthday[1].length > 2 && (b => { b.append(el("small", "sub", T.sameday), el("b", "", say(new Date(Date.UTC(2000, Math.floor(birthday[0] / 100) - 1, birthday[0] % 100)), {day: "numeric", month: "long"})), T.people_(birthday[1].length)); return b; })(pickers("same", birthday[1])),
    after.length > 2 && (b => { b.append(el("small", "sub", T.namesake), el("b", "", T.people_(after.length)), T.namesakesub); return b; })(pickers("after", after)),
    wday && dated_.length > 9 && wday[1].length > 2 && el("div", "", el("small", "sub", T.wedday), el("b", "", wday[0]), T.weddaysub(wday[1].length, dated_.length)),
    oldest && tell(T.firstpaper, String(oldest.y), DOC[oldest.k].title, () => record(oldest.k)), papers && papers.n > 2 && tell(T.mostpapers, T.nrec(papers.n), full(papers.i), () => show(papers.i))].filter(Boolean);
  /* a small card beside the pointer or the focused bar. It repeats what the table and the labels already say */
  const tip = el("div", "tip"); tip.hidden = true; tip.setAttribute("aria-hidden", "true");
  const tipped = (n, head, rows) => {
    const on = () => { tip.replaceChildren(el("b", "", head), ...rows.map(([cls, name, v]) => el("div", cls || "", cls ? el("span", "dot") : null, el("strong", "", String(v)), name))); tip.hidden = false; const r = n.getBoundingClientRect(), w = tip.offsetWidth, h = tip.offsetHeight; tip.style.left = Math.max(8, Math.min(r.left + r.width / 2 - w / 2, innerWidth - w - 8)) + "px"; const m = n.querySelector(".stack"), y = (m ? m.getBoundingClientRect().top : r.top) - h - 26; tip.style.top = Math.max(64, y) + "px"; };
    n.onpointerenter = n.onfocus = on; n.onpointerleave = n.onblur = () => { tip.hidden = true; }; return n;
  };
  main.onscroll = () => { tip.hidden = true; };
  /* columns on one scale: quiet lines carry the values, only the highest column is labelled. series splits a column by family */
  const columns = (key, title, sub, groups, label, span_, series) => part(key, title, sub, (d, b) => {
    const most = Math.max(...groups.map(g => g[1].length)), step = [1, 2, 5, 10, 20, 50, 100, 200, 500].find(n => most / n <= 4) || 1000, top_ = Math.ceil(most / step) * step, split = who => series.map(([cls, name, has]) => [cls, name, who.filter(has).length]).filter(x => x[2]), peak = groups.findIndex(g => g[1].length === most);
    if (series.length > 1) d.append(el("div", "who_", ...series.map(([cls, name]) => el("span", cls, el("span", "dot"), name))));
    const lines = []; for (let v = 0; v <= top_; v += step) { const t = el("div", "tick", el("span", "", String(v))); t.style.bottom = v / top_ * 100 + "%"; lines.push(t); }
    d.append(el("div", "plot", ...lines, el("div", "cols", ...groups.map(([k, who], n) => {
      const c = b(k, who), m = el("span", "stack", ...split(who).map(([cls, , v]) => { const i = el("i", cls); i.style.flexGrow = v; return i; })); m.style.height = who.length / top_ * 100 + "%"; if (!who.length) c.disabled = true;
      c.append(m, n === peak ? el("em", "", String(most)) : "", el("span", "x", String(label(k, n)))); if (n === peak) c.querySelector("em").style.bottom = most / top_ * 100 + "%";
      c.setAttribute("aria-label", [`${span_(k)}: ${T.people_(who.length)}`, ...(series.length > 1 ? split(who).map(x => `${x[1]}: ${x[2]}`) : [])].join(". ")); if (who.length) tipped(c, span_(k), series.length > 1 ? [["", T.people_(who.length).replace(/^\d+ /, ""), who.length], ...split(who)] : [["", T.people_(who.length).replace(/^\d+ /, ""), who.length]]); return c;
    }))));
    d.append(el("details", "fold", el("summary", "", T.astable), el("div", "wide_", el("table", "data", el("thead", "", el("tr", "", el("td", ""), ...(series.length > 1 ? series.map(x => el("th", "", x[1])) : []), el("th", "", T.total))), el("tbody", "", ...groups.filter(g => g[1].length).map(([k, who]) => el("tr", "", el("th", "", span_(k)), ...(series.length > 1 ? series.map(x => el("td", "", String(who.filter(x[2]).length || ""))) : []), el("td", "", String(who.length)))))))));
  });
  /* rows: a length to compare, its number at the tip. With a whole (of) the track shows how much is still missing */
  const rows = (key, title, sub, list) => part(key, title, sub, (d, b) => { const most = Math.max(...list.map(g => g[2] || g[1].length)); d.append(...list.map(([k, who, of]) => { const c = b(k, who), i = el("i"); i.style.width = of ? who.length / of * 100 + "%" : `calc((100% - 34px)*${who.length / most})`; c.className = "hb" + (of ? " of" : ""); c.append(el("span", "", k), el("span", "bar_", i, of ? null : el("em", "", String(who.length)))); if (of) c.append(el("em", "", T.outof(who.length, of))); return c; })); });
  if (born.length) {
    const by = innerWidth < 700 && year(P[born[born.length - 1]].born) - year(P[born[0]].born) > 120 ? 20 : 10, dec = i => Math.floor(year(P[i].born) / by) * by, a = dec(born[0]), z = dec(born[born.length - 1]), g = []; for (let y = a; y <= z; y += by) g.push([y, born.filter(i => dec(i) === y)]); const each = g.length > (innerWidth < 700 ? 8 : 16) ? 50 : 10;
    const fams_ = LINES.map((l, n) => ["l" + n % 5, l.name, i => LINE.get(i) === n]).filter(x => born.some(x[2])), rest = i => LINE.get(i) == null, series = fams_.length > 1 ? [...fams_, ...(born.some(rest) ? [["lrest", T.closest, rest]] : [])] : [["", "", () => true]];
    s.append(columns("b", T.births, T.birthsub(born.length, by), g, k => k % (g.length > 8 && innerWidth < 700 ? 50 : each) ? "" : k, k => `${k}–${k + by - 1}`, series));
  }
  const names = sex => { const m = new Map(); all.filter(i => P[i].sex === sex && P[i].name !== "Living person").forEach(i => { const n = P[i].name.split(" ")[0]; m.set(n, [...(m.get(n) || []), i]); }); return [...m].sort((a, b) => b[1].length - a[1].length || a[0].localeCompare(b[0], L)).filter(n => n[1].length > 1).slice(0, 8); };
  const gaps = [lacks("born", everyone, i => !year(P[i].born)), lacks("died", gone, i => !year(P[i].died)), lacks("alive", everyone, i => !P[i].died && !P[i].living), lacks("parents", everyone, i => !parents(i).length), lacks("one", everyone, i => parents(i).length === 1), lacks("docs", gone, i => !(P[i].docs || []).length), lacks("surname", everyone, i => !/\s/.test(P[i].name))].filter(g => g[1].length);
  const called = el("div", "two names_", ...[["F", T.women], ["M", T.men]].filter(([x]) => names(x).length).map(([x, t]) => rows(x, t, "", names(x))));
  const lineage = []; let gen_ = [root], n = 1; while ((gen_ = uniq(gen_.flatMap(i => accepted(i)))).length && n < 12) lineage.push([T.gen(n), gen_, 2 ** n++]);
  if (lineage.length) s.append(rows("g", T.gens, T.genssub, lineage));
  if (lives.length) { const g = []; for (let y = 0; y <= Math.floor(lived(lives[0]).n / 10) * 10; y += 10) g.push([y, lives.filter(i => Math.floor(lived(i).n / 10) * 10 === y)]); s.append(columns("l", T.ages, T.agesub(lives.length), g, k => k, k => T.agerange(k, k + 9), [["", "", () => true]])); }
  if (facts.length) { const d = el("div", "", el("h3", "big", T.notable), el("div", "facts", ...facts)); if (chosen_) d.append(el("div", "pick", links(chosen_))); s.append(d); }
  search();
  if (gaps.length) s.append(rows("m", T.gaps, T.gapsub(everyone.length, gone.length), gaps.sort((a, b) => b[1].length / b[2] - a[1].length / a[2])));
  if (called.childElementCount) s.append(called);
  s.append(tip);
  const by_ = key => s.querySelector(`[data-part="${key}"]`);
  const stops = [by_("b"), by_("g"), s.querySelector(".facts"), s.querySelector(".since"), by_("m"), s.querySelector(".names_")].map((n, k) => n && [T.stops[k], n]).filter(Boolean);
  if (stops.length > 3) s.querySelector("h2").after(el("div", "stops", ...stops.map(([t, n]) => btn("", () => { let h = n; while (h && !(h.matches("h3") || h.querySelector("h3"))) h = h.previousElementSibling || h.parentElement; h = h.matches("h3") ? h : h.querySelector("h3"); main.scrollTop += h.getBoundingClientRect().top - main.getBoundingClientRect().top - 62; }, t))));
  /* what belongs together stands side by side where there is room */
  const beside_ = (cls, a, b) => { if (!a || !b) return; const w = el("div", "two " + cls); a.before(w); w.append(a, b); };
  beside_("halves", by_("g"), by_("l")); beside_("halves", s.querySelector(".since"), by_("m"));
}

/* What happened around them. The event has its own source, and a person stands beside it only because a record or a relative says so */
const lastSeen = i => P[i].living ? NOW : Math.max(year(P[i].died) || 0, year(P[i].born) || 0, ...children(i).filter(c => accepted(c).includes(i)).map(c => (year(P[c].born) || 0) - 1), ...EVENTS.filter(e => e.people.includes(i) && e.type !== "burial").map(e => year(e.when) || 0));
/* history has its own page. Every view is made from the file, so a new story, event or fact is there after the next build */
let hist = "time", thing = null;
const openTale = z => dialog("story", el("h2", "", z.title), z.when ? el("p", "sub", z.when) : null, ...tale(z));
const span_ = t => { const y = String(t).match(/\d{4}/g).map(Number); return [y[0], y[1] || y[0]]; };
function chronicle() {
  const known = STORIES.filter(z => !z.people.length || z.people.some(ours)), told = known.filter(z => z.told_by), kept = known.filter(z => !z.told_by), facts = DATA.facts || [], dated = known.filter(z => z.when), s = el("section", "page", el("h2", "", T.history)); main.append(s);
  const views = [["time", (DATA.history || []).length + dated.length], ["told", told.length], ["kept", kept.length], ["facts", facts.length]].filter(x => x[1]).map(x => x[0]); if (!views.includes(hist)) hist = views[0];
  s.append(seg(views.map(k => [k, k === "told" && DATA.memories_title || T.hist[k]]), hist, v => { hist = v; thing = null; keep(); }));
  /* a story is a card: when, its name, the words people repeat, and who it is about */
  const card = z => { const t = [z.text].flat(), said = t.find(x => x.startsWith("> ")), first = said ? said.slice(2) : (t[0].match(/^.+?[.!?](?=\s|$)/) || [t[0]])[0]; return btn("", () => openTale(z), el("small", "sub", [z.when, ...z.people.filter(ours).slice(0, 2).map(full)].filter(Boolean).join(", ")), el("b", "", z.title), el("span", said ? "said" : "", first)); };
  if (hist === "time") s.append(el("p", "note", T.historysub), lines_(), past_(dated));
  if (hist === "told") {
    const things = new Map(); told.forEach(z => (z.things || []).forEach(x => things.set(x, [...(things.get(x) || []), z]))); if (!things.has(thing)) thing = null;
    s.append(el("p", "note", T.told_n(told.length)));
    if (things.size) s.append(el("div", "things", ...[[null, told], ...things].map(([x, a]) => press(btn("", () => { thing = x; keep(); }, x || T.all_, a.length > 1 ? el("small", "", String(a.length)) : null), thing === x))));
    s.append(el("div", "cards", ...(thing ? things.get(thing) : told).map(card)));
  }
  if (hist === "kept") s.append(el("p", "note", T.kept_n(kept.length)), el("div", "cards", ...kept.map(card)));
  if (hist === "facts") s.append(el("p", "note", T.facts_n), el("div", "known", ...facts.map(f => { const x = el("a", "", f.source.title); x.href = f.source.url; x.target = "_blank"; x.rel = "noopener"; return el("div", "", el("small", "sub", [f.when, f.place].filter(Boolean).join(", ")), el("h3", "", f.title), el("p", "", f.text), el("p", "src", x)); })));
}
const lines_ = () => el("div", "who_", ...[...new Set((DATA.history || []).flatMap(h => (h.lives || []).map(x => LINE.get(x.people[0]))))].filter(k => k != null && LINES[k]).sort().map(k => el("span", "l" + k % 5, el("span", "dot"), LINES[k].name)));
/* the events of the time in order. A story with a year stands inside its event, or on its own line between two events */
function past_(dated) {
  const all = [...GEN.keys()].filter(i => ours(i) && !unsure(i)), seen = new Map(all.filter(i => year(P[i].born)).map(i => [i, [year(P[i].born), lastSeen(i)]])), left = new Set(dated);
  const rows = (DATA.history || []).map(h => { const [a, b] = span_(h.when), own = dated.filter(z => left.has(z) && span_(z.when)[0] >= a && span_(z.when)[0] <= b); own.forEach(z => left.delete(z)); return {h, a, b, own}; });
  left.forEach(z => rows.push({z, a: span_(z.when)[0]})); rows.sort((x, y) => x.a - y.a || !!x.z - !!y.z);
  const open_ = z => btn("lk tale_", () => openTale(z), z.title);
  return el("ol", "past", ...rows.flatMap(({h, z, a, b, own}) => {
    if (z) return [el("li", "ours", el("time", "", z.when), el("div", "", open_(z), el("p", "sub", z.people.filter(ours).slice(0, 2).map(full).join(", "))))];
    const n = [...seen.values()].filter(([x, y]) => x <= b && y >= a).length;
    return [h.part ? el("li", "era", h.part) : null, el("li", "", el("time", "", h.when), el("div", "", el("h4", "", h.title), el("p", "sub", h.text ? h.text + " " : "", n ? T.alive_(n) + " " : "", (() => { const x = el("a", "", T.source); x.href = h.source.url; x.target = "_blank"; x.rel = "noopener"; x.title = h.source.title; return x; })()),
      ...(h.lives || []).filter(x => x.people.some(ours)).map(x => { const k = LINE.get(x.people[0]), line = el("div", "fate" + (k == null ? "" : " l" + k % 5), el("span", "dot"), el("div", "", el("p", "", x.level ? mark(x.level) : null, ...bold(x.text, spelled(x.people, new Set(x.people)))), el("p", "sub", ...x.people.filter(ours).slice(0, 1).map(i => btn("lk in", () => show(i), full(i))), ...(x.docs || []).slice(0, 1).flatMap(k => [", ", btn("lk in", () => record(k), T.record_)]), x.told_by ? ". " + x.told_by : ""))); return line; }),
      own.length ? el("p", "own", ...own.flatMap((z, n) => [n ? ", " : "", open_(z)])) : null))].filter(Boolean);
  }));
}

/* ---------- places: a map, who is from where, and pictures of their time ---------- */
const called = (z, t) => t && (z.called || [z.name]).some(w => t.toLowerCase().includes(w.toLowerCase()));
/* born: the tree says so. named: a record written there, or about people from there, or an event that happened there */
const from_ = new Map(MAP.places.map(z => {
  const all = Object.keys(P).filter(ours), born = all.filter(i => called(z, P[i].born_at)), its = new Set([...(z.docs || []), ...Object.keys(DOC).filter(k => called(z, DOC[k].code))]);
  const named = all.filter(i => !born.includes(i) && ((P[i].docs || []).some(k => its.has(k)) || (z.people || []).includes(i) || called(z, P[i].died_at) || called(z, P[i].place) || EVENTS.some(e => e.people.includes(i) && called(z, e.place))));
  const old = (a, b) => (year(P[a].born) || 9999) - (year(P[b].born) || 9999); return [z.name, {born: born.sort(old), named: named.sort(old)}];
}));
const crowd = z => from_.get(z.name).born.length + from_.get(z.name).named.length;
let spot = null, oldmap = true;
/* names that would cover each other are left out; the list under the map has them all */
function roomy(box) { const pins = [...box.querySelectorAll(".pin")], dots = pins.map(b => b.firstChild.getBoundingClientRect()), kept = []; for (const [n, b] of pins.entries()) { const t = b.lastChild; t.hidden = false; const r = t.getBoundingClientRect(); t.hidden = b.ariaPressed !== "true" && [...kept, ...dots.filter((_, m) => m !== n)].some(k => r.left < k.right && r.right > k.left && r.top < k.bottom && r.bottom > k.top); if (!t.hidden) kept.push(r); } }
function places_() {
  const s = el("section", "page"); main.append(s);
  if (MAP.places.length) {
    const all = MAP.places.filter(crowd).sort((a, b) => crowd(b) - crowd(a)), sheet = MAP.sheet, old = sheet && oldmap, now = spot && all.find(z => z.name === spot) || all[0], top_ = crowd(all[0]) || 1;
    const box = el("div", "map"), go_ = z => { const y = main.scrollTop; spot = z.name; if (sheet && !sheet.pins[spot]) oldmap = false; draw_(); main.scrollTop = y; }; let at;
    if (old) { const m = picture(sheet); m.loading = "eager"; box.append(m); at = z => sheet.pins[z.name]; }
    else {
      const o = MAP.outline || {land: [], water: []}, pts = [...o.land.flat(), ...all.map(z => [z.at[1], z.at[0]])], k = Math.cos(pts.reduce((a, q) => a + q[1], 0) / pts.length * Math.PI / 180), xs = pts.map(q => q[0] * k), ys = pts.map(q => -q[1]), pad = o.land.length ? 0.15 : 0.5;
      const x0 = Math.min(...xs) - pad, y0 = Math.min(...ys) - pad, w = Math.max(...xs) + pad - x0, h = Math.max(...ys) + pad - y0, path = (a, z) => a.map(r => "M" + r.map(([x, y]) => `${((x * k - x0) / w * 1000).toFixed(1)} ${((-y - y0) / w * 1000).toFixed(1)}`).join("L") + z).join("");
      box.append(sv("svg", {viewBox: `0 0 1000 ${(h / w * 1000).toFixed(0)}`, "aria-hidden": "true"}, sv("path", {class: "land", d: path(o.land, "Z")}), sv("path", {class: "water", d: path(o.water || [], "")})));
      at = z => [(z.at[1] * k - x0) / w * 100, (-z.at[0] - y0) / h * 100];
    }
    for (const z of [now, ...all.filter(z => z !== now)]) { const q = at(z); if (!q) continue; const n = crowd(z), b = press(btn("pin" + (q[0] > 72 ? " left" : ""), () => go_(z), el("i"), el("span", "", z.name)), z === now); b.style.cssText = `left:${q[0].toFixed(2)}%;top:${q[1].toFixed(2)}%;--d:${(9 + 13 * Math.sqrt(n / top_)).toFixed(0)}px`; name_(b, `${z.name}: ${n}`); box.append(b); }
    new ResizeObserver(() => { roomy(box); const b = s.querySelector(".where .stops [aria-pressed=true]"); b.parentNode.scrollLeft = b.offsetLeft - b.parentNode.offsetLeft - 14; }).observe(box);
    const {born, named} = from_.get(now.name), who = [...born, ...named], row = i => btn("", () => show(i), face(i), el("span", "", el("b", "", full(i)), el("small", "", dates(i) || rough_(i) || ""))), shots = PERIOD.filter(x => x.place === now.name);
    s.append(el("h2", "", T.wherefrom), el("p", "note", T.pickplace), el("div", "where",
      el("div", "", sheet ? seg([[true, T.oldmap], [false, T.todaymap]], old, v => { oldmap = v; draw_(); }) : null, box, old ? el("p", "src", sheet.title + ". ", origin(sheet)) : null, el("div", "stops", ...all.map(z => press(btn("", () => go_(z), z.name, el("small", "", String(crowd(z)))), z === now)))),
      el("div", "", el("h3", "", now.name), now.text ? el("p", "", now.text) : null, who.length ? el("p", "sub", T.here(born.length, named.length)) : null, shots.length ? gallery(shots) : null, el("div", "rel", ...who.slice(0, 6).map(row)), who.length > 6 ? el("details", "fold", el("summary", "", T.everyone(who.length)), el("div", "rel", ...who.slice(6).map(row))) : null)));
  }
  const rest = PERIOD.filter(x => !x.place || !from_.has(x.place));
  if (rest.length) s.append(el(MAP.places.length ? "h3" : "h2", "big", T.theirtime), el("p", "note", T.notours), ...uniq(rest.map(x => x.topic || "")).flatMap(t => [t ? el("h4", "topic", t) : null, gallery(rest.filter(x => (x.topic || "") === t))]));
}
const origin = z => { const a = el("a", "", z.source.title || T.source); a.href = z.source.url; a.target = "_blank"; a.rel = "noopener"; return a; };
const gallery = a => el("div", "times", ...a.map(z => { const b = btn("shot", () => period(z), picture(z), el("span", "", el("b", "", z.title), el("small", "", [z.where, z.when].filter(Boolean).join(", ")))); b.style.setProperty("--r", (z.size[0] / z.size[1]).toFixed(3)); return b; }));
const period = z => dialog("", el("h2", "", z.title), el("p", "sub", [z.where, z.when].filter(Boolean).join(", ")), el("div", "shot", picture(z)), z.text ? el("p", "", z.text) : null, el("p", "src", `${T.photoby}: ${z.credit}. ${T.fromsource}: `, origin(z), z.license ? `. ${z.license}` : ""));

/* ---------- proof ---------- */
const list = a => el("ul", "", ...[a].flat().map(x => el("li", "", x)));
function check() {
  const s = el("section", "page", el("h2", "", T.check)); main.append(s);
  const dep = n => Object.keys(KIN).filter(i => KIN[i].via.includes(n)), q = DATA.questions || [], sorted = LINKS.map((l, n) => ({title: linkName(l), ...l, people: dep(n)})), proven = sorted.filter(l => l.level === "document"), openL = sorted.filter(l => ["question", "likely"].includes(l.level)).sort((x, y) => y.people.length - x.people.length), todo = [...openL, ...q].filter(z => z.settle);
  const sets = new Map(); for (const l of openL) { const k = JSON.stringify([l.level, l.why, l.settle]), h = sets.get(k); if (h) { h.titles.push(l.title); h.people = uniq([...h.people, ...l.people]); for (const w of WHYS) if (l[w]) h[w] = uniq([h[w] || [], l[w]].flat()); h.docs = uniq([...(h.docs || []), ...(l.docs || [])]); } else sets.set(k, {...l, titles: [l.title]}); }
  openL.splice(0, openL.length, ...[...sets.values()].sort((x, y) => y.people.length - x.people.length)); todo.splice(0, todo.length, ...[...openL, ...q].filter(z => z.settle));
  const pick = seg([0, 1, 2].map(n => [n, el("span", "", T.tabs[n] + " ", el("b", "", String([proven, [...openL, ...q], todo][n].length)))]), tab, n => { tab = n; draw_(); main.scrollTop = 0; }); s.append(pick, el("p", "note", [T.proven, T.unproven, T.todo][tab])); s.querySelector(".note").style.marginTop = "14px";
  const table = (heads, rows) => rows.length ? el("table", "", el("thead", "", el("tr", "", ...heads.map(h => el("th", "", h)))), el("tbody", "", ...rows.map(r => el("tr", "", ...r.map(c => el("td", "", c)))))) : el("p", "note", T.noq);
  if (tab === 0) {
    const of = l => { const i = l.child || l.couple[0]; return LINE.has(i) ? LINE.get(i) : LINE.get((l.parents || [])[0]) ?? -1; };
    [...LINES.map((l, n) => [n, l.name]), [-1, T.closest]].forEach(([n, title]) => { const its = proven.filter(l => of(l) === n); if (its.length) s.append(el("details", "grpd", el("summary", "", el("h3", "", title), el("span", "n_", String(its.length))), table([T.who, T.docs], its.map(l => [btn("rl", () => show(l.child || l.couple[0]), l.title), (l.docs || []).map(k => el("div", "", btn("lk", () => record(k), DOC[k].title), el("small", "sub", DOC[k].code)))])))); });
    const g1 = s.querySelector(".grpd"); if (g1) g1.open = true;
    if (!proven.length) s.append(el("p", "note", T.noq));
  } else if (tab === 1) {
    for (const z of [...openL, ...q]) { const c = el("div", "tri"), who = (z.people || []).filter(i => P[i]); for (const k of WHYS) if (z[k]) c.append(el("div", "", el("h4", "", T[k]), list(z[k]))); s.append(el("details", "qs", el("summary", "", z.level ? mark(z.level) : null, el("h3", "", z.title, z.level && who.length ? el("small", "", `${T.depend}: ${who.length}`) : "")), (z.titles || []).length > 1 ? el("details", "", el("summary", "", `${T.same}: ${z.titles.length - 1}`), list(z.titles.slice(1))) : null, z.why ? el("p", "", [z.why].flat().join(" ")) : null, c, who.length ? links(who) : null, proofs(z))); }
    if (!openL.length && !q.length) s.append(el("p", "note", T.noq));
  } else for (const z of todo) { const head = el("h3", "", z.title, el("small", "", [z.settle].flat().join(" "))), who = (z.people || []).filter(i => P[i]), more = [z.missing ? el("div", "tri", el("div", "", el("h4", "", T.missing), list(z.missing))) : null, who.length ? links(who) : null].filter(Boolean); s.append(more.length ? el("details", "qs", el("summary", "", head), ...more) : el("div", "qs flat", head)); }
}
function draw_() {
  road = current ? pathTo(current) : []; const was = document.activeElement, held = main.contains(was) && was.tagName === "BUTTON" && !was.dataset.id ? was.textContent : "";
  sortLines(); main.textContent = ""; main.classList.toggle("full", view === "tree"); const y = main.scrollTop_; VIEW[view](); if (keeping && y) main.scrollTop = y;
  document.querySelectorAll("header nav button").forEach(b => b.dataset.v === view ? b.setAttribute("aria-current", "page") : b.removeAttribute("aria-current"));
  if (held) [...main.querySelectorAll("button")].find(b => b.textContent === held)?.focus({preventScroll: true});
}
main.onscroll = () => { main.scrollTop_ = main.scrollTop; };

/* ---------- one record: picture, full transcript, translations ---------- */
const spoken = k => (T.lang[k] || k);
/* ---------- old records, set out so that they can be read: labels beside their values, lists with ages, relatives and dates in bold ---------- */
const ALIAS = [[/^(никол|микол)/, "микол"], [/^(елен|олен)/, "олен"], [/^(алекс[еи]|олекс[іи])/, "олекси"], [/^(алекса|олекса)/, "олекса"], [/^и?[юу]стин/, "устин"], [/^(агрип|агрепи|горпин)/, "горпин"], [/^а?к[иі]лин/, "килин"], [/^е?катер/, "катерин"], [/^(ганн|анн)/, "анн"],
  [/^(с[еи]мен|симеон)/, "семен"], [/^(ф[её]?о?д[оеи]р)/, "федор"], [/^(парас|паран)/, "парас"], [/^(аксент|авксент)/, "аксент"], [/^(оксан|ксен)/, "ксен"], [/^(фросин|ефросин|евфросин|фрасин)/, "фросин"], [/^(игнат|гнат)/, "гнат"], [/^(еремеи|яр[еи]м)/, "ярем"], [/^(осип|иосиф|иосип|йосип)/, "осип"], [/^(дар[ьи]|одар)/, "дар"], [/^(меланк|мелан)/, "мелан"], [/^(стеф|степ)/, "степ"], [/^(анастас|настас|наст)/, "настас"], [/^(иоанн|иван)/, "иван"], [/^(софрон|сафрон)/, "сафрон"], [/^(ларион|иларион)/, "ларион"], [/^(яков|якив|якоб)/, "яков"], [/^(люд[вв]и)/, "людви"], [/^(франц)/, "франц"]];
const flat_ = w => w.toLowerCase().replace(/ѣ|є|ё|э/g, "е").replace(/[іїйы]/g, "и").replace(/ѳ/g, "ф").replace(/ґ/g, "г").replace(/[ъь’'`\u0301]/g, "");
const stem_ = w => { const f = flat_(w), a = ALIAS.find(x => x[0].test(f)); return a ? a[1] : f.slice(0, Math.max(3, Math.min(5, f.length - 2))); };
const DADS = /(ивн|овн|евн|ович|евич|ичн|ич)[а-я]{0,3}$/i, alikeWords = (a, b) => { const x = flat_(a), y = flat_(b), n = Math.max(3, Math.min(x.length, y.length) - 3); return x.slice(0, n) === y.slice(0, n); };
function namedIn(z) {
  const k = Object.keys(DOC).find(k => DOC[k] === z || DOC[k].copy_of && DOC[DOC[k].copy_of] === z), direct = new Set(Object.keys(P).filter(i => (P[i].docs || []).includes(k)));
  for (const l of LINKS) if ((l.docs || []).includes(k)) [l.child, ...(l.parents || l.couple || [])].filter(Boolean).forEach(i => direct.add(i));
  return spelled(uniq([...direct, ...[...direct].flatMap(near)]), direct);
}
/* how these people can be written in a text */
function spelled(ids, direct) {
  const split = n => n.split(/[\s(),;/]+/).filter(x => x.length > 2), firsts = n => n.split(/[,;/]/).flatMap(x => [x.trim().split(/\s+/)[0], (x.match(/\(([^)\s]+)/) || [])[1] || ""]).filter(x => x.length > 2);
  return ids.filter(i => P[i]).map(i => { const own = [P[i].name, P[i].also || ""]; return {sure: direct.has(i), first: uniq(own.flatMap(firsts).map(stem_)), own: own.flatMap(split), kin: [...partners(i), ...parents(i)].flatMap(j => split(P[j].name)).filter(x => !DADS.test(flat_(x)))}; });
}
const RUN = /\p{Lu}[\p{L}’'ъь]+(?:-\p{Lu}[\p{L}’'ъь]+)?(?:\s+\p{Lu}[\p{L}’'ъь]+(?:-\p{Lu}[\p{L}’'ъь]+)?){0,3}/gu;
const MON = "(?:січ|лют|берез|квіт|трав|черв|лип|серп|верес|жовт|листоп|груд|январ|феврал|март|апрѣл|апрел|ма[йяѧ]|і?и?юн|і?и?юл|август|сентяб|октяб|ноябр|декаб|stycz|lut|mar|kwie|maj|czerw|lip|sierp|wrze|paź|listop|grud|januar|februar|march|april|may|june|july|august|septem|octob|novem|decem)[\\p{L}]*";
const DATE = new RegExp(`(?:Тисяча|Тысяча)(?:\\s+[\\p{L}’']+){2,11}?\\s+(?:дня|числа)|\\d{1,2}\\.\\d{1,2}\\.\\d{4}|(?<![\\p{L}\\d])\\d{1,2}(?:-?го)?\\s+\\[?${MON}\\]?(?:\\s+\\d{4})?(?:\\s+(?:року|года))?|(?<![\\p{L}\\d])${MON}\\s+\\d{1,2}(?![\\d])|(?<!\\d)1[6-9]\\d\\d(?!\\d)(?:\\s+(?:року|года|г\\.))?`, "giu");
function bold(t, who) {
  const spots = [...t.matchAll(DATE)].map(m => [m.index, m.index + m[0].length]);
  for (const m of t.matchAll(RUN)) {
    const w = m[0].split(/\s+/);
    for (let n = 0; n < w.length; n++) {
      if (DADS.test(flat_(w[n]))) continue; /* a father's name is not the name of the person */
      const rest = w.slice(n + 1), his = who.find(p => {
        if (!p.first.includes(stem_(w[n]))) return false;
        if (!p.sure && !rest.length && /(дружин|жен|wife of)[а-яіїєѣъ]*\s*$/i.test(t.slice(0, m.index))) return false; /* "wife of Ivan": a stranger named through her husband */
        const known = rest.map(x => p.own.concat(p.kin).some(y => alikeWords(x, y))), father = p.own.some(y => DADS.test(flat_(y)));
        return rest.every((x, k) => known[k] || p.sure && DADS.test(flat_(x)) && !father) && (p.sure || !rest.length || known.some(Boolean));
      });
      if (his) { const from = m.index + w.slice(0, n).join(" ").length + (n ? 1 : 0); spots.push([from, m.index + m[0].length]); break; }
    }
  }
  const out = []; let at = 0; for (const [a, b] of spots.sort((x, y) => x[0] - y[0])) { if (a < at) continue; out.push(t.slice(at, a), el("b", "", t.slice(a, b))); at = b; }
  return [...out, t.slice(at)];
}
function readable(t, z) {
  const who = namedIn(z), out = el("div", "old"); let list = null;
  for (const line of String(t).split("\n").map(x => x.trim()).filter(Boolean)) {
    const aged = line.length < 90 && !line.startsWith("№") && line.match(/^(.*[\p{L}\])])[,\s]+(\d{1,3})(?:\s*(\[.*\]))?$/u), said = !aged && line.match(/^([^:.\d][^:]{1,44}|№\s?[^:]{1,50}|\[[^:]{1,60}):\s+(.+)$/u);
    if (aged) { if (!list || list.className !== "ages") out.append(list = el("ul", "ages")); list.append(el("li", "", el("span", "", ...bold(aged[1], who), aged[3] ? " " + aged[3] : ""), el("span", "yrs", aged[2]))); }
    else if (said) { if (!list || list.className !== "said") out.append(list = el("dl", "said")); list.append(el("dt", "", said[1]), el("dd", "", ...bold(said[2], who))); }
    else { list = null; out.append(el("p", "", ...bold(line, who))); }
  }
  return out;
}
const texts = z => [...Object.entries(z.translation || {}).map(([k, t]) => [`${T.translation}: ${spoken(k)}`, t]), z.transcript && [T.original + (z.language ? ` (${spoken(z.language)})` : ""), z.transcript]].filter(Boolean);
const source = z => { if (!/^https?:\/\//.test(z.url || "")) return null; const a = el("a", "", T.link); a.href = z.url; a.target = "_blank"; a.rel = "noopener"; return el("div", "", a); };
const picture = z => { const m = el("img"); m.loading = "lazy"; m.src = z.image; m.alt = z.title; if (z.size) [m.width, m.height] = z.size; return m; };
function dialog(cls, ...kids) { big.className = cls; const x = name_(btn("x", () => big.close(), icon("x")), T.close); big.replaceChildren(x, ...kids.filter(Boolean)); big.setAttribute("aria-label", kids.find(n => n && n.tagName === "H2")?.textContent || ""); if (!big.open) { big.showModal(); try { history.pushState({...history.state, record: 1}, "", location.hash || "#" + view); } catch (e) {} } big.scrollTop = 0; }
big.onclick = e => { if (e.target === big) big.close(); };
function record(k) { const z = DOC[k]; dialog("", el("h2", "", z.title), z.image ? (b => name_(b, T.bigger))(btn("shot", e => e.currentTarget.classList.toggle("wide"), picture(z))) : null, z.text ? el("p", "", z.text) : null, ...Object.entries(z.translation || {}).map(([k, t]) => el("div", "", el("h3", "", Object.keys(z.translation).length > 1 || k !== L.slice(0, 2) ? `${T.translation}: ${spoken(k)}` : T.translation), readable(t, z))), z.transcript ? (d => { d.open = !Object.keys(z.translation || {}).length; return d; })(el("details", "", el("summary", "", T.original + (z.language ? ` (${spoken(z.language)})` : "")), readable(z.transcript, z))) : null, el("p", "sub code", z.code), source(z)); }
/* a shared page cannot save what visitors write, so a memory is written here, copied, and sent to whoever keeps the tree */
const drafts = new Map();
/* how to reach whoever keeps the tree */
const contact = () => { const c = DATA.contact || {}, out = [["mailto:" + c.email, T.mail, c.email], ["https://www.instagram.com/" + c.instagram + "/", "Instagram", c.instagram]].filter(x => x[2]).map(([href, name, said]) => { const a = el("a", "", name); a.href = href; a.target = "_blank"; a.rel = "noopener"; a.title = said; return a; }); return out.length ? el("span", "reach", T.write_ + ": ", ...out.flatMap((a, n) => n ? [", ", a] : [a])) : null; };
function share(i) {
  const who = DATA.memories_to, text = el("textarea", "memo"), said = el("p", "src"), key = i || ""; said.setAttribute("role", "status"); text.rows = 10; text.setAttribute("aria-label", T.yourtext);
  text.value = drafts.get(key) || T.form(i ? [full(i), dates(i)].filter(Boolean).join(", ") : ""); text.oninput = () => { drafts.set(key, text.value); said.textContent = ""; };
  const copy = btn("act go", async () => {
    let ok = false; try { await navigator.clipboard.writeText(text.value); ok = true; } catch (e) { text.focus(); text.select(); try { ok = document.execCommand("copy"); } catch (e) {} }
    said.textContent = ok ? T.copied : T.nocopy;
  }, T.copy);
  dialog("story", el("h2", "", i ? T.memoryof(full(i)) : T.sharehow), el("p", "", T.steps(who)[0]), text, el("div", "send", copy, said), el("p", "", T.steps(who)[1]), contact() && el("p", "", contact()), el("p", "src", T.sharenote(who)));
}
/* ---------- one day in the family: when, where, who was there, what the weather was ---------- */
const guests = e => (e.present || []).map(g => [g.id ? btn("lk in", () => { big.close(); show(g.id); }, full(g.id)) : g.name, g.role ? ` (${g.role})` : ""]);
function details(e, skip, age) {
  const p = (h, ...x) => el("p", "", el("span", "src", h + ": "), ...x), g = guests(e);
  return [el("p", "when", [whenText(e), e.place, age].filter(Boolean).join(", ")), !skip && e.people.length ? el("p", "", ...e.people.map((i, n) => { const a = ageAt(i, e.when, e); return `${n ? ", " : ""}${full(i)}${a && e.type !== "christening" ? `, ${num(a)}` : ""}`; })) : null, g.length ? p(T.present, ...g.flatMap((x, n) => [n ? ", " : "", ...x])) : null, e.weather ? ((x) => { x.className = "when"; return x; })(p(T.weather, e.weather.text, el("br"), el("small", "", `${T.source}: ${e.weather.source}`))) : null, e.text ? el("p", "", e.text) : null, e.told_by ? el("p", "src", `${T.told}: ${e.told_by}`) : null, (e.docs || []).length ? el("p", "", ...e.docs.map(k => btn("lk", () => record(k), DOC[k].title))) : null].filter(Boolean);
}
const eventName = e => e.title || T[e.type];
function story(e) { dialog("story", el("h2", "", e.type === "marriage" ? e.people.map(full).join(` ${T.and} `) : eventName(e)), el("p", "sub", eventName(e)), ...details(e)); }

/* ---------- a story someone told, and a photo ---------- */
const tale = (z, i) => [...[z.text].flat().map(t => t.startsWith("> ") ? el("blockquote", "", t.slice(2)) : el("p", "", t)), z.told_by ? el("p", "src", `${T.told}: ${z.told_by}`) : null, z.docs ? el("p", "src", T.record_) : null, proofs(z), (a => a.length ? el("p", "", ...a.map(j => btn("lk", () => show(j), full(j)))) : null)(z.people.filter(j => j !== i))].filter(Boolean);
function photo(z) { dialog("", el("h2", "", z.title), el("div", "shot", picture(z)), (z.people || []).length ? el("p", "", ...z.people.map(j => btn("lk", () => { big.close(); show(j); }, full(j)))) : null); }
const WHYS = ["fits", "against", "missing", "settle"], proofs = z => (z.docs || []).length ? el("p", "", ...z.docs.map(k => btn("lk", () => record(k), DOC[k].title))) : null;

/* ---------- a person ---------- */
function lifeOf(i) {
  const p = P[i], b = year(p.born), d = year(p.died), end = d || (p.living ? NOW : b ? b + 95 : 0), out = [], add = (when, title, own, more) => { if (when) out.push([year(when), when, title, own, more]); }, aged = when => { const a = ageAt(i, when); return a ? `${T.aged} ${num(a)}` : ""; };
  if (b) add(p.born, T.born, true, [p.born !== String(b) || p.born_at ? el("p", "when", [p.born !== String(b) ? p.born : "", p.born_at].filter(Boolean).join(". ")) : null]);
  for (const e of EVENTS) if (e.people.includes(i)) { const o = e.people.filter(j => j !== i), a = ageAt(i, e.when, e); if (year(e.when)) add(e.when, e.type === "marriage" && !e.title ? T.married(o.map(full).join(", ")) : eventName(e), true, details(e, true, a && e.type !== "christening" && e.type !== "burial" ? `${T.aged} ${num(a)}${a.said ? `, ${T.by}` : ""}` : "")); } else if ((e.present || []).some(g => g.id === i)) add(e.when, T.guest(e.people.map(full).join(` ${T.and} `)), false, [el("p", "when", `${eventName(e)}. ${aged(e.when)}`)]);
  for (const c of children(i)) if (between(c, i) !== "question") add(P[c].born, (P[c].sex === "M" ? T.son : P[c].sex === "F" ? T.daughter : T.child)(full(c)), false, [aged(P[c].born) ? el("p", "when", aged(P[c].born)) : null]);
  for (const [who, f, m, x] of [[accepted(i), T.mother, T.father, T.parent], [partners(i), T.wife, T.husband, T.partner]]) for (const j of who) if (b && year(P[j].died) && year(P[j].died) >= b && year(P[j].died) <= end) add(P[j].died, T.dies(P[j].sex === "F" ? f : P[j].sex === "M" ? m : x, full(j)), false, [aged(P[j].died) ? el("p", "when", aged(P[j].died)) : null]);
  if (d) add(p.died, T.died, true, [p.died !== String(d) || p.died_at ? el("p", "when", [p.died !== String(d) ? p.died : "", p.died_at].filter(Boolean).join(". ")) : null, lived(i) ? el("p", "when", T.lived(span(lived(i)))) : null]);
  const place = x => x[2] === T.born ? 0 : x[2] === T.died ? 9 : 1;
  return out.sort((x, y) => x[0] - y[0] || place(x) - place(y) || String(day(x[1]) || "").localeCompare(String(day(y[1]) || ""), "en", {numeric: true}));
}
function summary(i) {
  const g = lived(i), n = children(i).filter(c => between(c, i) !== "question").length, w = EVENTS.filter(e => e.type === "marriage" && e.people.includes(i)).map(e => ageAt(i, e.when, e)).filter(Boolean), age = P[i].living && year(P[i].born) ? ageNow(i) : null;
  return [g ? T.lived(span(g)) : age ? T.now(age) : "", w.length ? `${T.wedat} ${w.map(num).join(", ")}` : "", n ? T.kids(n) : ""].filter(Boolean).join(". ");
}
/* a person, a page and a record are steps that the Back button takes back */
let came = null, walking = false, closing = false;
const go = (h, state, replace) => { if (walking) return; try { history[replace ? "replaceState" : "pushState"](state, "", "#" + encodeURIComponent(h)); } catch (e) {} };
/* closing never waits for the browser history: inside a frame, as on claude.ai, going back may do nothing */
const framed = window !== window.parent;
const leave = () => { const back = !framed && history.state && history.state.person; if (back) walking = true; hide(); walking = false; if (back) { closing = true; setTimeout(() => { closing = false; }, 600); history.back(); } };
addEventListener("popstate", () => {
  if (big.open) { big.close(); return; }
  const h = decodeURIComponent(location.hash.slice(1));
  if (closing) { closing = false; return; }
  walking = true;
  if (Object.hasOwn(P, h)) { if (h !== current) show(h); } else { hide(); if (Object.hasOwn(VIEW, h) && h !== view) { view = h; zoom = null; draw_(); } }
  walking = false;
});
big.addEventListener("close", () => { if (!history.state || !history.state.record) return; if (framed) { try { history.replaceState({...history.state, record: 0}, ""); } catch (e) {} } else history.back(); });
/* a click on empty space closes the person; dragging the tree or selecting text does not */
let down_ = null; addEventListener("pointerdown", e => { down_ = [e.clientX, e.clientY]; }, true);
/* on a narrow screen everything behind the panel is switched off, so the click lands on the document, not on main */
document.addEventListener("click", e => {
  if (panel.hidden || big.open || e.target.closest("#panel,#big,#fil,.find") || String(getSelection()) || e.target.closest("button,a,input,select,summary,label,.n,#mini") || down_ && Math.hypot(e.clientX - down_[0], e.clientY - down_[1]) > 5) return;
  leave();
});
const phone = matchMedia("(max-width:999px)"), cover = on => [document.querySelector("header"), main].forEach(n => n.inert = on && phone.matches);
function show(i, from, quiet) {
  if (from) opener = i; const same = !panel.hidden; if (!same) came = document.activeElement; under();
  current = i; const p = P[i]; panel.textContent = "";
  const x = name_(btn("x", leave, icon("x")), T.close), d = (p.docs || []).filter(k => DOC[k]), sum = summary(i);
  panel.append(x, el("h2", "", p.name)); if (p.also) panel.append(el("p", "sub", p.also));
  if (p.photo) { const m = face(i); m.alt = p.name; panel.append(m); }
  panel.append(el("p", "sub", [i === root ? "" : relation(i), fullDates(i)].filter(Boolean).join(", ")));
  if (rough_(i)) panel.append(el("p", "sub", T.approxwhy(rough_(i))));
  if (sum) panel.append(el("p", "sum", sum.replace(/(\d) (?=\p{L})/gu, "$1\u00a0") + "."));
  if (p.note) panel.append(el("p", "bio", p.note));
  panel.append(el("div", "trust", i === ME ? "" : el("div", "lvl", mark(sure(i)), `${T.kin}: ${T[sure(i)].toLowerCase()}`), noDoc(i) ? el("div", "lvl", mark("nodoc"), T.nodoc_) : "", d.length ? el("div", "lvl", mark("document"), `${T.docs}: ${d.length}`) : "", p.place ? el("div", "lvl", `${T.place}: ${p.place}`) : "", ...(a => a.length ? [el("div", "lvl", T.onmap + ": ", ...a.flatMap((z, n) => [n ? ", " : "", btn("lk in", () => { spot = z.name; oldmap = !!(MAP.sheet && MAP.sheet.pins[z.name]); view = "places"; hide(true); draw_(); main.scrollTop = 0; go(view, null); }, z.name)]))] : [])(MAP.places.filter(z => [from_.get(z.name).born, from_.get(z.name).named].flat().includes(i)).slice(0, 3))));
  const tales = STORIES.filter(z => z.people.includes(i)); if (tales.length) panel.append(el("h3", "", T.stories), ...tales.map((z, n) => { const d = el("details", "tale", el("summary", "", z.title), ...tale(z, i)); d.open = !n; return d; }));
  if (!d.length && !tales.length && !p.note && !p.facts && !sum) panel.append(el("p", "src", T.thin));
  if (DATA.memories_to) panel.append(el("p", ""), btn("act", () => share(i), icon("plus"), T.share));
  let kinned = 0; const people = (title, a, level) => { if (a.length) panel.append(kinned++ ? "" : el("h3", "", T.kinfolk), el("h4", "kin", title), el("div", "rel", ...a.map(j => btn("", () => show(j), face(j), el("span", "", el("b", "", full(j)), el("small", "", dates(j) || rough_(j))), mark(level(j)))))); };
  people(T.parents, parents(i), j => between(i, j)); people(T.partners, partners(i), j => between(i, j)); people(T.children, children(i), j => between(j, i)); people(T.siblings, siblings(i), () => null);
  const life = lifeOf(i); if (life.length > 1 || life.some(l => l[3] && l[2] !== T.born && l[2] !== T.died)) panel.append(el("h3", "", T.life), ...((rows) => rows.length < 7 ? [el("ol", "life-list", ...rows)] : [el("ol", "life-list", ...rows.slice(0, 5)), el("details", "fold", el("summary", "", T.alllife), el("ol", "life-list", ...rows.slice(5)))])(life.map(([y, , title, own, more]) => el("li", own ? "own" : "", el("time", "", String(y)), el("div", "", el("b", "", title), ...more.filter(Boolean))))));
  if (d.length) panel.append(el("h3", "", T.docs));
  for (const k of d.length > 2 ? d.slice(0, 1) : d) { const z = DOC[k]; panel.append(el("figure", "", z.image ? name_(btn("shot", () => record(k), picture(z)), `${T.bigger}: ${z.title}`) : null, el("figcaption", "", z.image || texts(z).length ? btn("lk", () => record(k), z.title) : el("b", "", z.title), el("div", "sub", z.code), z.text ? el("div", "", z.text) : null, ...texts(z).map(([h, t]) => el("details", "", el("summary", "", h), readable(t, z))), source(z)))); }
  if (d.length > 2) panel.append(el("div", "papers", ...d.slice(1).map(k => { const z = DOC[k]; return btn("", () => record(k), z.image ? picture(z) : el("span", "blank"), el("span", "", el("b", "", z.title), el("small", "", z.code))); })));
  if (p.facts) panel.append(el("h3", "", T.alsoknown), el("dl", "facts-list", ...p.facts.flatMap(([k, t]) => [el("dt", "", k), el("dd", "", t)])));
  const shots = PHOTOS.filter(z => (z.people || []).includes(i)); if (shots.length) panel.append(el("h3", "", T.photos), el("div", "shots", ...shots.map(z => name_(btn("shot", () => photo(z), picture(z)), `${T.bigger}: ${z.title}`))));
  /* one heading for each degree of doubt. The reason is in sight, what speaks for and against it opens on a press */
  for (const sure_ of ["question", "likely"]) { const its = (KIN[i] ? KIN[i].via : []).map(n => LINKS[n]).filter(l => (l.level === "question") === (sure_ === "question")); if (its.length) panel.append(el("section", "doubt", el("h3", "", sure_ === "question" ? T.whyq : T.why), ...its.map(l => { const more = WHYS.filter(k => l[k]), head = [el("span", "", linkName(l), l.why ? el("small", "", [l.why].flat().join(" ")) : "")]; if (!more.length) return el("div", "tale flat", ...head); const x = el("details", "tale", el("summary", "", ...head), ...more.flatMap(k => [el("h4", "", T[k]), list(l[k])])); x.open = its.length === 1; return x; }))); }
  const mine = ASKED.filter(q => (q.people || []).includes(i)); if (mine.length) panel.append(el("h3", "", T.open), ...mine.map(q => el("details", "tale", el("summary", "", q.title), ...(q.why ? [q.why].flat().map(t => el("p", "", t)) : []), ...WHYS.flatMap(k => q[k] ? [el("h4", "", T[k]), list(q[k])] : []), proofs(q))));
  if (i !== root) panel.append(el("p", ""), btn("act", () => { root = i; open.clear(); F.line = ""; zoom = null; view = "tree"; hide(true); draw_(); }, T.from));
  panel.hidden = false; panel.scrollTop = 0; panel.setAttribute("aria-label", p.name); document.body.classList.add("o");
  if (view === "tree" && F.line !== "" && !document.querySelector(`#plane [data-id="${CSS.escape(i)}"]`)) F.line = "";
  if (view === "tree" && !shown().has(i) && GEN.has(i) && !unfold(i)) scope = "all";
  if (view === "tree") { keep(); centre(i, true); }
  if (!quiet) x.focus({preventScroll: true});
  cover(true); { const in_ = same || history.state && history.state.record; /* a page opened by a link to a person has no step of ours behind it */ go(i, quiet || in_ && !(history.state || {}).person && !(history.state || {}).record ? null : {person: 1}, in_ || quiet); }
}
function hide(quiet) {
  if (panel.hidden) return;
  const keep_ = current; panel.hidden = true; cover(false); current = null; document.body.classList.remove("o"); go(view, null, true);
  if (!quiet && (view === "tree")) keep();
  const was = opener || keep_, b = came && came !== document.body && came.isConnected && came !== find ? came : was && document.querySelector(`[data-id="${CSS.escape(was)}"]`); (b || (came === document.body ? null : find))?.focus({preventScroll: true}); opener = came = null;
}
addEventListener("keydown", e => { if (e.key === "Escape" && !big.open) { if (!hits.hidden) hits.hidden = true; else if (!fil.matches(":popover-open")) leave(); } });
const under = () => panel.style.top = phone.matches ? "" : document.querySelector("header").offsetHeight + "px"; /* the panel starts under the header */
let wait; addEventListener("resize", () => { under(); clearTimeout(wait); wait = setTimeout(() => { fil.hidePopover(); keep(); }, 150); });

/* ---------- header ---------- */
document.querySelector("h1").textContent = DATA.title;
document.querySelector("header nav").append(...["tree", "numbers", ...(STORIES.length || (DATA.history || []).length || (DATA.facts || []).length ? ["history"] : []), "check", ...(MAP.places.length || PERIOD.length ? ["places"] : [])].map(v => { const b = btn("", () => { view = v; zoom = null; picked = null; main.scrollTop_ = 0; hide(true); draw_(); main.scrollTop = 0; go(v, null); }, T[v]); b.dataset.v = v; return b; }));
find.placeholder = T.find; find.setAttribute("aria-label", T.find);
find.oninput = find.onfocus = () => {
  const w = find.value.trim().toLowerCase(); hits.hidden = !w; if (!w) return;
  const words = w.split(/\s+/), a = Object.keys(P).filter(i => { const t = [P[i].name, P[i].also, P[i].place, P[i].born, P[i].died].join(" ").toLowerCase(); return words.every(x => t.includes(x)); }).sort((a, b) => full(a).localeCompare(full(b), L)).slice(0, 30);
  hits.replaceChildren(...(a.length ? a.map(i => btn("", () => { hits.hidden = true; find.value = ""; show(i); }, full(i), el("small", "", [relation(i), dates(i)].filter(Boolean).join(", ")))) : [el("p", "sub", T.nobody)]));
};
hits.setAttribute("aria-live", "polite"); document.querySelector("header nav").setAttribute("aria-label", T.view);
find.onkeydown = e => { if (e.key === "ArrowDown" && !hits.hidden) { e.preventDefault(); hits.querySelector("button")?.focus(); } if (e.key === "Enter" && !hits.hidden) e.preventDefault(), hits.querySelector("button")?.click(); };
addEventListener("pointerdown", e => { if (!e.target.closest(".find")) hits.hidden = true; });
const theme = document.getElementById("theme"), dress = d => { document.documentElement.dataset.theme = d ? "dark" : "light"; theme.replaceChildren(icon(d ? "sun" : "moon")); name_(theme, d ? T.light : T.dark); };
let dark = false; try { dark = localStorage.getItem("theme") === "dark"; } catch (e) {}
theme.onclick = () => { dark = !dark; dress(dark); try { localStorage.setItem("theme", dark ? "dark" : "light"); } catch (e) {} };
dress(dark);
/* a link can end in #numbers, #check, a layout (#down, #circle, #time), the same with -all, or #person-id */
const at = decodeURIComponent(location.hash.slice(1)).replace(/^p-/, ""), [lay, wide] = at.split("-");
if (DATA.show === "all") scope = "all";
if (Object.hasOwn(VIEW, at)) view = at; 
if (["side", "down", "circle", "time"].includes(lay) && (!wide || wide === "all")) { layout = lay; if (wide) scope = "all"; }
draw_();
if (Object.hasOwn(P, at)) show(at, null, true);
