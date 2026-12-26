---
name: read-old-records
description: Find and read entries in scanned handwritten registers - parish books, metrical books, confession and household lists, revisions, civil records - in Cyrillic, Latin or German hands. Use when the user has a scan, a PDF of an archive file, or a link to one and wants a surname found, a page transcribed or a proof cropped.
---

# Reading old records

Full method: `docs/05-reading-old-books.md`.

## Do it in this order

1. **Identify the file.** Archive code, title, years, parishes. Look at the first pages for a table of contents; clerks and archivists often left one.
2. **Split it into pages.** `python3 tools/pdf_pages.py FILE.pdf my-family/scans/CODE/`
3. **Find the section.** `python3 tools/contact_sheet.py my-family/scans/CODE sheet.jpg 1-60`. Title pages and blank halves stand out even when very small.
4. **Try the margins.** `python3 tools/margin_strips.py my-family/scans/CODE strips.jpg 147-158`. One image can hold a year of surnames. Adjust `--left`, `--right` and `--rotate` to the layout.
5. **Open only the hits at full size,** and read the whole entry.
6. **Crop the proof.** `python3 tools/crop_proof.py PAGE.jpg my-family/proofs/NAME.jpg X Y W H --label "code, page, entry"`
7. **Log it,** with the pages read and the pages you could not read.

Never judge a surname from a thumbnail. Never report a book as read if you only looked at contact sheets.

## Transcribing

Give four things for each hit:

- place: file code, frame, sheet and side, entry number
- original spelling, line by line, with `[?]` for doubtful words
- translation
- what it proves, and what it does not

Compare a doubtful letter with the same letter in a word you are sure of, written by the same clerk.

## Traps

- Old and new calendar: note which one the record uses. Do not convert silently.
- Birth and baptism are different dates.
- Ages in household lists may be counted at the previous census.
- The year on the title page can be a reused printed form.
- A frame number is not a sheet number. Record both.
- Boys and girls may be numbered separately.
- Both pages of a death register may have their own surname column. Read both.
