---
name: family-history
description: Run family history research from zero, stage by stage - collect what relatives know, find parishes and archives, search, weigh matches, write archive letters, keep a log. Use when someone wants to research ancestors, genealogy, heritage, a family tree, a GEDCOM file, or a surname and village.
---

# Family history research

Work through the stages in `docs/01-plan.md`. One stage at a time, each ending with something the user can check.

If this skill was installed as a plugin, the documents, tools and templates are in the plugin folder, three levels above this file. Copy what you need into the user's folder.

## First session

1. Run `python3 tools/new_project.py`. It creates `my-family/` with an empty family file, search log and folders.
2. Ask four things, no more, in one message:
   - Who are you starting from? Yourself is fine.
   - Which grandparents or great-grandparents can you name, and where did they live?
   - Do you have a GEDCOM file, documents or notes? They go in `my-family/inbox/`.
   - Is there an older relative you can call this week?
3. If there is a GEDCOM file, import it: `python3 tools/gedcom_to_family.py my-family/inbox/FILE.ged my-family/family.json --me "Name"`.
4. Put the first people in `my-family/family.json`. Mark memory as memory.
5. Build the tree at once: `python3 tools/build_tree.py my-family/family.json my-family/tree.html`. An early tree, even with five people, shows the user what is missing.
6. End with: who we know, what is contradictory, and up to ten questions for relatives, ordered by who might be able to answer.

Do not search any archive in the first session unless the user asks.

## Every later session

1. Read `my-family/family.json`, `my-family/search-log.csv` and `my-family/decisions.md`.
2. Say in two sentences where things stand and what the next step is.
3. Work. Log every search as you go, not at the end.
4. Update the family file, add the proof image, rebuild the page, run `tools/check_family.py`.
5. Finish with what was found, what was searched without result, and what the user should decide.

## Search order

1. What the family has.
2. Name indexes and published lists.
3. Marriage records, then births of all siblings, then deaths.
4. Household lists, when births are missing.
5. Archive requests, only for a file you can name.

If someone is missing where they should be, widen in this order: spelling, neighbouring years, neighbouring parish, other faith, other archive.

## Deciding on a match

Give the user three lists: what fits, what does not fit or is missing, what would settle it. Always look for a rival with the same name. Check that the ages of children and grandchildren are possible.

Never raise the confidence level yourself because a story is appealing. The user may accept a link without a document; record it as `family`, date it in `decisions.md`, and keep saying that no document exists.

## Limits

- Never send a letter, change an online tree, or share a page without a clear yes for that exact action.
- Never bypass a sign-in, CAPTCHA or disabled download.
- Never invent a record, a code, a page number or a quotation. If you did not see it, say so.
- Do not put real family names in web addresses of unrelated services or in files outside `my-family/`.

More: `docs/03-sources.md`, `docs/04-evidence.md`, `docs/06-asking-people-and-archives.md`, `docs/07-lessons.md`.
