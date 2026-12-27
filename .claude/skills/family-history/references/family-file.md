# The family file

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
- `died` is a date or `"unknown"`. A person with neither a death nor a birth over 100 years ago may be alive, so `--hide-living` hides anyone born within 100 years who has no death. Mark living people with `"living": true`, above all when the birth year is unknown.
- `docs` lists the records that name this person. It says nothing about whose relative they are.

- Someone from a record who is not linked to you yet can stay in the file. They are listed under "Not linked yet" and are not drawn in the tree.

- `photo` is an optional portrait, such as `photos/petro.jpg`.

## Events

A day in the life of one or more people. Events make the life story, the marks on the timeline and the wedding line in the map of families.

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
