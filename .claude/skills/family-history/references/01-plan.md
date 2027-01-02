# The plan

## First, three small steps

Do these before you read the rest. Each takes minutes, and each leaves you with something.

1. **Today:** name your parents and grandparents, and look at the tree. Names are enough.
2. **This week:** call one older relative with five questions.
3. **When you find it:** photograph one old paper and let Claude read it.

> What is the next small step for my tree? Give me one, not a list.

When these feel easy, go on.

## The eight stages

Go from small to large: a short answer after each step, and a yes from you before a long one.

The first two need no archive at all, and they decide how well the rest goes.

Each stage ends with something you can check. Do not start the next one until it exists.

## 1. Collect what the family already knows

**Do this first. Relatives are the only source that can disappear.**

- Call the oldest relatives. Ask open questions and record the call if they agree. [Questions to ask](06-asking-people-and-archives.md).
- Photograph both sides of every document and photo.
- Export your online tree as GEDCOM, if you have one. If you have none, tell Claude the names you know: that is enough to start.
- Write down nicknames, maiden names, trades, neighbours, who moved where, who died young.

> Read everything in my-family/. Make a table of people: name, spellings, dates, places, parents, partner, and where each fact comes from. Mark facts that come only from memory. Then list contradictions and the ten questions that would help most, and who could answer them.

> I have no GEDCOM file. Ask me about my family one generation at a time, starting with me. Write down what I know and what I do not, and show me the tree when we reach my great-grandparents.

**You have finished when** every known person is in `family.json` and every fact has a source, even if the source is "grandmother, by phone".

## 2. Find where the records should be

A record is kept by place, faith and year. A surname alone is not enough.

- Fix each village on a map. Many share a name, and many were renamed.
- Work out which parish served it. It is often the next village.
- Work out the state, province and district for those years. They decide the archive.
- Write all spellings of the surname in every alphabet the clerks used.

> For each village in family.json, find its historical names, province, district and parish for 1800–1940, by faith. Give a source for each. Then list which archive holds the books for each parish and which years survive. Say clearly what you could not establish.

**You have finished when** you have a list of books: archive, collection, inventory, file, years.

## 3. Search the easy places

Indexes and published lists come before handwriting.

- Search FamilySearch, archive catalogues, Wikimedia Commons, and regional indexes. See [Sources](03-sources.md).
- Search lists of soldiers, casualties, deportees and the repressed. They often name a birthplace and relatives.
- Use every spelling. Search by village as well as by surname.

> Search these sources for the people in family.json, using every spelling. Log each search in search-log.csv, including the empty ones. Do not attach anyone to the tree yet: give me candidates with what fits and what does not.

**You have finished when** the search log shows what was checked and what each empty result really proves.

## 4. Read the books

Start from the most recent person with a known date and village, and go back one generation at a time.

- Read marriages first. One marriage can give two ages, two villages and up to four parents.
- Then births of all siblings. Their records repeat the parents and expose copying errors.
- Then deaths. They sometimes name the surviving family.
- Household lists connect generations when births are missing.

> Open file [code], [parish], [years]. Find the section and read it completely for [surnames]. For every hit save the frame, a cropped image, the full original text and a Ukrainian translation. Tell me which pages you could not read.

**You have finished when** the section has been read from the first page to the last, not only until the first match.

## 5. Weigh the matches

This is where family trees go wrong.

> For each candidate, make three lists: what fits, what does not fit or is missing, and what single record would settle it. Look for other people with the same name in the same parish. Do not recommend a match if another candidate fits equally well.

You decide. If your family accepts a link without a document, record it as `family`, with the date of the decision. [How to judge evidence](04-evidence.md).

**You have finished when** every link says why it is there.

## 6. Build the tree page

A page you can click finds mistakes that a table hides.

> Build the tree page from family.json and check it for mistakes. Open it, click through every view on a wide screen and at 390 pixels, and show me anything that is missing or unclear.

Show it to relatives early. Seeing a gap makes people remember.

**You have finished when** everyone is visible and every proof opens.

## 7. Ask the archives

By now you know exactly which file you need, and that makes the request short and cheap to answer.

- Check that the file is not already online.
- Ask for one file, one parish, one range of years.
- Ask for the price before any work starts.

> List what is still missing and the exact file where each record should be. Check that none of it is online. Then draft one letter per archive. Do not send anything.

You read, sign, send and pay. [Letter templates](../assets/).

**You have finished when** the letters are sent and the log says what was asked, where and when.

## 8. Keep it alive

- Save records as image files with the archive code in the name. Links die.
- Keep one folder of plain files. It outlives any app.
- When an answer arrives, return to stage 4 with it.

> We have a reply from the archive in my-family/letters/. Read it, compare it with our open questions, update family.json and the log, and tell me what changed.

