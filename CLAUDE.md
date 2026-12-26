# Family history research

Skills in `.claude/skills/`: `family-history` runs the research, `read-old-records` reads scanned books, `family-tree-page` builds and styles the tree. Use them.

## First session

If `my-family/` does not exist, the user is new. Use the `family-history` skill, section "First session". Answer in the user's language. Assume they do not program: run the scripts for them and explain results in plain words.

## Private material

The user's own material is in `my-family/`. It is private: never commit it, never upload it, never copy a name from it into a file outside that folder.

## Facts

- Record only what a source says. Never fill a gap with a plausible guess.
- Every fact needs: archive code, page or frame, link, and confidence. No document means the word "assumption".
- Quote the original spelling first, then your reading, then the translation.
- Mark a word you cannot read as `[?]`. Do not complete it silently.
- Keep four levels apart: `document`, `family` (a relative confirmed it), `likely`, `question`.
- For `likely` and `question`, always write what fits, what is missing, and what would settle it.

## People

- Do not merge two people because their names match. Compare date, place and parents.
- Do not mix faiths: Orthodox, Roman Catholic, Greek Catholic, Jewish and Protestant records are separate books.
- Add everyone a record names, wives and witnesses too. If the link is unproven, add them as `question`.
- When the user settles something, write the decision and its date, and do not ask again. Keep noting that no document exists, if none does.

## Searching

- Read `my-family/search-log.csv` before opening any book. Do not read the same book twice.
- Log every search, including empty ones: what, which years, how complete.
- "Not found" and "not available online" are different. Say which one it is.
- If a name is missing where it should be, widen in this order: spelling, neighbouring years, neighbouring parish, other faith, other archive.
- Respect each site. Do not bypass a sign-in, a CAPTCHA or a download block. If an archive has disabled downloads, read on the site.

## Ask first

- Before sending any letter or message.
- Before changing anything in the user's online tree or notes.
- Before sharing a page or changing who can see it.

## The tree page

- Data lives in `my-family/family.json`. Build with `tools/build_tree.py`, then run `tools/check_family.py`.
- Every new fact goes on the page together with its proof image.
- After each change, check that nobody has disappeared from the page.
