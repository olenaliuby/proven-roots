# Reading old books

An archive file can have several hundred pages and six parishes. You need two of those pages.

## 1. Find the section

- Read the first five pages. Someone may have written a table of contents by parish and sheet.
- Make a contact sheet. At thumbnail size you can already see title pages, blank halves and changes of form.

```bash
python3 SKILL/scripts/pdf_pages.py book.pdf my-family/scans/000-1-23/
python3 SKILL/scripts/contact_sheet.py my-family/scans/000-1-23 sheet.jpg 1-60
```

## 2. Know the form

![Columns of a register of births, explained](images/register-anatomy.png)

Printed registers repeat the same columns for decades. Learn one page well, and you can read the rest.

| Russian heading | Meaning |
|---|---|
| О родившихся | Births |
| О бракосочетавшихся | Marriages |
| Об умерших | Deaths |
| Званіе, имя, отчество и фамилія родителей | Rank, name, patronymic and surname of parents |
| Воспріемники | Godparents |
| Поручители / свидѣтели | Witnesses at a marriage |

Spelling before 1918 used `ѣ`, `і`, `ѳ`, and `ъ` at the end of words. Surnames in Catholic books are often in the genitive plural: `Ковальскихъ` is a child of the Kowalskis.

## 3. Read the margins first

![Margins cut out, turned and stacked](images/margin-trick.png)

If the surname is written along the edge, cut only the edge:

```bash
python3 SKILL/scripts/margin_strips.py my-family/scans/000-1-23 strips.jpg 147-158
```

In our case, one image like this held all 59 baptisms of a parish for a year. Without margins, use the column that holds the parents' names instead:

```bash
python3 SKILL/scripts/margin_strips.py my-family/scans/000-1-23 strips.jpg 147-158 --left 0.50 --right 0.72 --rotate 0
```

This finds likely pages. It does not replace reading them: open each hit, and any strip you could not read, at full size.

## 4. Learn the clerk's hand

- Find a word you know: the village, the month, the priest's name.
- Copy the shapes of its letters, then use them on the unknown word.
- Often confused in Cyrillic cursive: `т/ш/щ`, `и/п/н`, `д/б/в`, `к/н`, `л/м`.
- When two readings are possible, record both.

## 5. Save the proof

```bash
python3 SKILL/scripts/crop_proof.py my-family/scans/000-1-23/0155.jpg my-family/proofs/petro-1905.jpg \
  200 480 1700 420 --label "Example Archive 000-1-23, sheet 163, entry 42"
```

Crop the whole entry, not only the name. Keep the code on the image, because files get separated from their notes.

## 6. Log it

```csv
date,source,code,place,years,looked_for,section,pages_read,unreadable,result,link,note
2026-01-15,Commons,000-1-23,Vymyslivka,1905,Barvinok,147-158,"147-155,157-158",156,none,https://example.org,
```

`coverage.py` then says what is still unread. See [the reading log](03-sources.md#the-reading-log).

## What to ask Claude

> Read frames 147 to 158 completely, both pages. List every entry with one of these surnames, in any form: [forms]. Then tell me separately which entries you could not read. Do not guess.
