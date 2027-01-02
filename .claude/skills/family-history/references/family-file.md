# The family file

Started from a GEDCOM file? Keep three files, and never edit the middle one by hand:

| File | What it is |
|---|---|
| `tree.ged` | The export from your genealogy program. The source for everything it contains. |
| `research.json` | Only what the search added or corrected. Same fields as below. |
| `family.json` | Made from the two by `merge_research.py`. Made again each time. |

In `research.json`, a value that replaces something from the GEDCOM file names the old one: `{"name": "Petro Barvinok", "was": {"name": "Peter Barvinok"}}`. A fact is named as `"facts:Work"`. `left_out` lists people not taken over, each with the reason. `places` gives one spelling to places written in several ways. `notes_read` lists people whose GEDCOM notes have been used; the merge names the others.

[family.schema.json](family.schema.json) lists every field and its type. The merge refuses a file that does not match it.

`my-family/family.json` holds everything the tree page shows. A person says who someone was. A link says how two people are related and carries its own proof.

```json
{
  "title": "The Barvinok family",
  "me": "anna",
  "language": "en",
  "translate": ["uk", "en"],
  "people": {
    "petro": {"name": "Petro Barvinok", "also": "Петръ", "sex": "M", "born": "about 1905", "died": "1943", "place": "Vymyslivka", "docs": ["birth1930"], "note": "Named as the father, aged 25."},
    "anna": {"name": "Anna Barvinok", "born": "1988", "living": true}
  },
  "links": [
    {"child": "vasyl", "parents": ["petro", "motria"], "level": "document", "docs": ["birth1930"]},
    {"child": "petro", "parents": ["ivan", "maria"], "level": "likely",
     "why": "Petro's birth record has not been found.",
     "fits": ["Same village and surname", "Two older children in the family"],
     "missing": "The birth book for 1903-1906.",
     "settle": "Petro's birth or marriage record."},
    {"couple": ["ivan", "maria"], "level": "document", "docs": ["marriage1896"]}
  ],
  "events": [
    {"type": "marriage", "people": ["ivan", "maria"], "when": "28 January 1896", "calendar": "julian", "place": "Vymyslivka, parish church",
     "ages": {"ivan": 22, "maria": 18},
     "present": [{"name": "Luka Klen", "role": "witness"}, {"id": "hanna", "role": "sister"}],
     "weather": {"text": "Hard frost, clear", "source": "Journal of the station in the district town, 1896, page 12"},
     "docs": ["marriage1896"]}
  ],
  "docs": {
    "birth1930": {"title": "Birth of Vasyl, 1930", "code": "Archive, f. 000, op. 2, spr. 7, entry 31", "url": "https://...",
                  "image": "proofs/birth1930.jpg", "page": "scans/book7/0031.jpg", "text": "Father: Petro, 25.",
                  "language": "uk", "transcript": "№ 31\nНародження: 14 березня 1930\n...", "translation": {"en": "No. 31\nBorn: 14 March 1930\n..."}},
    "copy1930": {"title": "The same entry, second copy", "code": "Archive, f. 001, op. 4, spr. 12", "copy_of": "birth1930"}
  },
  "questions": [
    {"title": "What was Motria's maiden name?", "people": ["motria"], "missing": "No record names her father.", "settle": "Her marriage record."}
  ]
}
```

## People

- `surname` is optional. Add it when the surname is not the last word of `name`, so that family lines and GEDCOM use the right word.
- `place` is where the records find someone. It is not a claim about the birthplace.
- `died` is a date or `"unknown"`. A person with neither a death nor a birth over 100 years ago may be alive, so `--hide-living` hides anyone born within 100 years who has no death, and anyone without dates unless an old event or an old child shows that they lived long ago. Mark living people with `"living": true`.
- `docs` lists the records that name this person. It says nothing about whose relative they are.

- The page is about one family. Husbands, wives and all their children are on it. The parents and wider family of people who married in, your own partner included, stay in the files and the GEDCOM export. For your partner's family make a second file, with `me` set to your partner.
- Someone from a record who is not linked to you yet can stay in the file. They are listed under "Not linked yet" and are not drawn in the tree.

- `photo` is an optional portrait, such as `photos/petro.jpg`.

- `facts` is a list of pairs, such as `[["Trade", "Stonemason"]]`, for what has no field of its own. `born_at` and `died_at` are the places, when a source names them. On a marriage, `"over": true` keeps an ended marriage out of the longest ones.
- `not_same` lists people with the same name whom you have compared and found to be someone else. Without it, the check asks about two people who share a name and a birth year.

## Events

A day in the life of one or more people. Events make the life story and the marks on the timeline.

- `type` is `marriage`, `christening`, `burial` or `other`. `other` needs a `title`, such as "Left for the front".
- `people` are those it happened to. `present` are the others: `id` if they are in the file, `name` if not, and their `role`.
- `when` and `place` as the source gives them. With `"calendar": "julian"` the page adds today's date and the right day of the week. The Russian Empire used that calendar until 1918.
- `ages` only when the record states them. Otherwise the page works the age out, and writes "about" when a date is not exact.
- `docs`, or `told_by` for what a relative remembers. One of them is required.
- `weather` needs a `text` and a `source`.

## Links

- One link for a child and both parents, when the same proof covers both. Two links with different levels, when it does not. A wife named beside her husband is not yet the mother of every child of his.
- Parents who share a child are shown as a couple without a separate link. Add a `couple` link for a marriage record, or for a couple without children.
- Rival candidates are separate `question` links to the same child. Someone who has two accepted parents can still have rivals in question.
- `question` and `likely` need `missing` and `settle`. Add `why` and `fits` as well. The questions page is built from them, so write each once.
- When a record settles a link, change its level to `document`, add the record to its `docs`, and remove `why`, `fits`, `missing` and `settle`. Everyone further along the branch is updated by the next build.

## Records

- `image` is the cropped entry shown on the page. `page` is the whole page and stays on this computer.
- `transcript` is the full entry in the original language and spelling, one column to a line. `language` says which language it is: `ru`, `uk`, `pl`, `la`, `de`.
- `translation` has one text for each language in `translate`. It is made from the transcript, never directly from the picture, so anyone can compare the two. A record already in that language needs none.
- `text` is one line on what matters here.
- `code` is required. `copy_of` names the original when this is a second copy, an index entry or a retelling of the same record.

## Questions

Only for things that are not a link: a maiden name, a date, a place.
`docs` lists the records that raised it.

## Stories

What a relative told, or what several records say when read side by side.

```json
{"title": "The witness who became a godfather", "people": ["ivan", "maria"],
 "text": ["First paragraph.", "> Words as they were said"], "docs": ["marriage1896", "birth1899"]}
```

- `told_by` names the relative, `docs` lists the records. One of them is required.
- A story from records states only what the records state. Ages, days between two events and a repeated name are facts. Feelings and reasons are not. When the reason is unknown, say so.

## Optional parts

| Field | What it does |
|---|---|
| `show` | `"all"` opens the page on the whole family. Without it the page opens on direct ancestors. The switch stays in both cases. |
| `memories_to` | Who collects memories. Adds a button to every person that helps a visitor write one down and copy it into a message. A shared page cannot save it itself. |
| `contact` | How to reach whoever keeps the tree: `{"email": "...", "instagram": "name"}`, either or both. Shown next to the memory link. Everyone who opens the page sees it, so add it only when the owner asks. |
| `facts` | Short facts about the villages and the time, for the History page: `{"title": "...", "text": "...", "when": "1537", "place": "...", "source": {"title": "...", "url": "https://..."}}`. Take the ones that explain something in the family's own records, and read the source before you write one down |
| `memories_title` | The name of the page with the told stories, such as "Grandmother Olha's memories" |
| `history` | Events of their time for the timeline on the History page: `{"when": "1941–1945", "title": "...", "text": "...", "source": {"title": "...", "url": "https://..."}, "lives": [{"people": ["petro"], "text": "Petro left for the front.", "docs": ["..."], "told_by": "...", "level": "question"}]}`. The event needs a link to its source. Each line about a person needs a record or a teller. `level` marks what is not proven. How many people were alive is counted, never typed. `part` on the first event of a period puts a heading above it, such as "Modern history". Bring the timeline up to the present year, and check in a dated source whether something still goes on |
| `map` | Where people come from, for the Places page. See below. |
| `period` | Real pictures of the region and the time. See below. |
| `siblings` | Groups of brothers and sisters whose parents are not known: `{"people": [...], "level": "family", "told_by": "..."}` |
| `photos` | `{"title": "...", "image": "photos/wedding.jpg", "people": [...]}` |
| `lines` | Your own name for a family line, by its eldest person: `{"ivan": "Barvinok, Dub"}` |
| `start` | What you had before the search: `{"date": "1 March 2026", "people": 12, "dated": 9, "parents": 7, "weddings": 1, "ancestors": 6, "back": 3, "earliest": 1930, "records": 0, "notes": {"people": "..."}}`. Numbers shows it beside the tree now. With a GEDCOM file, write only `date` and `records`: the merge counts the rest from the file. |
| `against` | On a link: what speaks against it |

## Places and pictures of the time

```json
"map": {
  "outline": "ukraine",
  "places": [{"name": "Vymyslivka", "at": [49.31, 26.12], "called": ["Vymysl"], "text": "One or two facts about it."}],
  "sheet": {"title": "Military map, 1880s", "image": "photos/map.jpg", "source": {"title": "Wikimedia Commons", "url": "https://..."}, "pins": {"Vymyslivka": [25.4, 87.5]}}
},
"period": [{"title": "Farmer at the plough", "image": "photos/plough.jpg", "when": "1924", "where": "another village", "topic": "Work",
  "credit": "Author, museum and number", "license": "Public domain", "source": {"title": "Where it was published", "url": "https://..."}}]
```

- **People find their place by themselves.** Someone stands at a place when `born_at`, `died_at`, `place`, an event or the code of a record contains its name. `called` lists other spellings, or the part of the word that never changes. Add `docs` when records from a parish are about people of another village, and `people` for anyone left over.
- `at` is latitude and longitude. Many villages share a name: check the district. If you are not sure which one it is, leave it off the map and say so.
- `outline` is a country from `assets/outlines/`. Make another with `python3 SKILL/scripts/outline.py Poland`. The borders are today's.
- `sheet` is an old map, cut to the part with your villages. A pin is the distance from the left and from the top, in percent.
- `period` pictures are grouped by `topic`. With `place` instead, a picture is shown beside that place. `credit`, `source` and `when` are required. These people are not your relatives, and the page says so.
