# The family file

`my-family/family.json` holds everything the tree page shows. A person says who someone was. A link says how two people are related and carries its own proof.

```json
{
  "title": "The Barvinok family",
  "me": "anna",
  "language": "en",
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
  "docs": {
    "birth1930": {"title": "Birth of Vasyl, 1930", "code": "Archive, f. 000, op. 2, spr. 7, entry 31", "image": "proofs/birth1930.jpg", "url": "https://...", "text": "Father: Petro, 25."},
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

## Links

- One link for a child and both parents, when the same proof covers both. Two links with different levels, when it does not. A wife named beside her husband is not yet the mother of every child of his.
- Parents who share a child are shown as a couple without a separate link. Add a `couple` link for a marriage record, or for a couple without children.
- Rival candidates are separate `question` links to the same child. Someone who has two accepted parents can still have rivals in question.
- `question` and `likely` need `missing` and `settle`. Add `why` and `fits` as well. The questions page is built from them, so write each once.
- When a record settles a link, change its level to `document`, add the record to its `docs`, and remove `why`, `fits`, `missing` and `settle`. Everyone further along the branch is updated by the next build.

## Records

- `code` is required. `copy_of` names the original when this is a second copy, an index entry or a retelling of the same record.

## Questions

Only for things that are not a link: a maiden name, a date, a place.
