# Tree page style

![Light theme](images/demo-light.png)

![Dark theme](images/demo-dark.png)

The page should feel like an archive reading room: paper, ink, one lamp. The records are the only decoration.

## The short version

1. **Names first.** The eye meets a person, then their years, then everything else.
2. **Nobody disappears.** Show less about each person, never fewer people without saying so.
3. **Every doubt is visible,** with a mark and a reason, never by colour alone.
4. **Gold means one thing:** the path from you to the person you chose, and where you are now.
5. **Nothing jumps** when something is pressed.
6. **Short first, the rest on a press.**

Everything below explains these six. To change only colours or sizes, go to "Changing the look".

## Colour

| Token | Light | Dark | Use |
|---|---|---|---|
| `--paper` | `#f7f7f6` | `#151514` | Page |
| `--card` | `#fff` | `#1f1f1e` | People and panels |
| `--ink` | `#1a1a1a` | `#f0efec` | Text and the selected card |
| `--soft` | `#5f5e5b` | `#aeaca6` | Secondary text |
| `--rule` | `#e4e3e0` | `#343432` | Borders |
| `--gold` | `#fabe2c` | `#fabe2c` | The path from you to the selected person, the page you are on, a chosen bar |
| `--ask` | `#7a5200` | `#f0c04f` | Anything in question |
| `--l0` to `--l4` | `#2f6fd0` `#bd5620` `#178396` `#a03070` `#7468d6` | `#5b9bf0` `#e07f45` `#3fb0c4` `#d268a2` `#a294f2` | Family lines, always in this order |

One accent keeps its meaning. If gold also marks buttons and headings, the path disappears.

Green appears in one place: living people on the timeline.

Each family line is a small dot on the card, never a coloured edge.

## Type

- **Alumni Sans**, light, for the title and headings only, never below 24 pixels. It is narrow, so long double surnames fit.
- **Onest** for everything else. It has Latin and Cyrillic.
- Eight sizes, each with one job. They are variables at the top of `assets/tree.css`. Do not add a ninth.

| Variable | Size | On a phone | Job |
|---|---|---|---|
| `--title` | 52 | 42 | The name of the page or the person |
| `--sheet` | 38 | 32 | The title of an opened record or story |
| `--sect` | 30 | 27 | A section |
| `--item` | 24 | 24 | A heading inside a section, a year in the timeline |
| `--lead` | 18 | 18 | The one paragraph to read first |
| `--text` | 16 | 16 | Everything that is read: names, stories, transcripts |
| `--meta` | 14 | 14 | Buttons, notes, dates, places, sources |
| `--small` | 13 | 13 | The key, marks and labels on charts |

Use the name, never a number. Headings get smaller on a phone, text does not. If a name does not fit, make the card wider, not the text smaller. Only the tree seen from afar has its own sizes, because it is drawn scaled.

Ink is for what people came to read, soft grey for what supports it. When two things compete, make one quieter instead of making the other louder.

For another alphabet, check that both fonts contain it, or replace them.

## Cards and lines

- Sideways, you are on the left and your parents to the right. Top down, you are at the bottom. Names stay horizontal and readable.
- A couple is one double card with rings where the two meet. Someone with two partners stands between them.
- One line runs from the rings to each child. Two lines appear only when one of the two parents is not proven.
- Lines of different families never share the same upright.
- Lines between cards cross as little as the layout allows. Where two families still cross, the line that goes sideways is broken for a moment, so a crossing never looks like a join. The gold path is never broken.
- Lines leave the middle of a card, turn once with a small curve, and enter the middle of the next.
- Two separate facts, each with its own mark. A written sheet means that a record names the person. A wave or a question mark tells how sure the kinship is. Someone can have both. A person known only from relatives has none. The same sheet crossed out stands beside them when relatives confirmed the parents of someone found in the records, or `told_by` names who confirmed it, and no record names either parent yet. Colour is never the only sign. All marks share one 16px box, one line weight and one grey, and only the question mark is amber. The legend is also a filter: pressing a mark leaves its people lit, dims the rest and shows how many there are.
- Under the name are the years and the age at death. "~" means that a date is not exact.
- "+4" on a card means four relatives are folded there. One press opens them in place.
- Flat paper and white cards. Shadows only on things that lie above the page: search results, filters, a record.
- The first screen says whose family it is and shows that person with their parents and grandparents.
- The page opens close enough to read. A small map in the corner shows where you are.

## Tree

One switch chooses the people, another the drawing. Every drawing shows the same people.

| Drawing | Good for |
|---|---|
| Sideways | Working. Long names fit, and it reads like a list |
| Top down | Showing the family to someone new. Everybody knows this form |
| Circle | Seeing which side of the family is thin |
| Timeline | Who lived at the same time |

![The whole family, one band for each line](images/demo-whole.png)

With the whole family on the page, each line has its own band, so branches do not mix.

![Circle](images/demo-circle.png)

In the circle the closest family fills the middle and is readable at once. Each grandparent has a sector with its name around the edge, each generation a ring, and each person an angle of their own. Lines go straight out, along a ring, and out again, so they never cross the middle. A thick bar joins a couple. When there are many people the circle grows: text is never made smaller to fit.

![Timeline](images/demo-timeline.png)

Black is a finished life and green runs to today. A bar fades out when the year of death is unknown. A ring marks a wedding. Someone without any year stands where their relatives' years point, with a dotted bar and the decade, "roughly 1950s". The person's page says that it is an estimate and not from a record. Estimates are never counted in Numbers.

## Nothing jumps

Pressing something must not move anything else. The panel opens under the header and over the page, the path to a person lies on top of the drawing, the filter count sits on the corner of its button, and a chosen button changes colour but not weight. Pictures keep their place while they load. To check, note where every control is, press each one, and compare.

## Layout

One grid holds every page: four columns with a `--gap` of 48px, and two on a tablet. Halves take two columns each, a wide chart takes three, and a phone has one. New blocks start on one of these lines. The tree keeps to it too: a card is one column wide and starts on the same lines, and the name of a group stands over its first card. Everything pressed in a row is 44px tall.

Every page starts on the line of the header. What belongs together stands side by side on a wide screen: before and after the search with the ancestors found, births with lifespans, women's names with men's. On a phone they follow each other. A new page or list opens at its top. With a person open, the controls under the panel are hidden instead of cut in half.

## Blood relatives

The tree shows husbands and wives, because they complete a family. The map and the history are about descent, so they count and name only blood relatives: ancestors, their brothers and sisters, and everyone born to them. A place known only through someone who married in is not on the map. People who are not joined to the tree yet stay, since they may turn out to be relatives.

The button for ancestors carries their number, and the line above the tree says it in words: how many people had to live for this person to be born, and how many of them are still in question.

## Many people at once

Hundreds of people cannot all be shown in full. Show less about each one as the view gets wider, never fewer people.

| How close | A card shows |
|---|---|
| Close | Name, years, portrait, marks |
| Further | The first name in large letters, on the colour of its line |
| Far | Only the colour |

- "Whole" fits the width, not the height. A tall family then scrolls instead of shrinking to a strip.
- Empty stretches between branches are closed up.
- Choosing a family in the legend shows that family and the closest people, at a readable size. The others return when it is pressed again, or when someone from another family is opened.
- In the circle, up to 90 people keep their first names from afar. With more, people are dots and the families carry the names.
- What cannot be read at the size it is drawn is hidden until you come closer.

While a mark, century or proof filter is on, people who match get a dark frame, and everyone else loses theirs: cards, couple frames, rings and lines all fade together. A slightly lighter card is not enough to find twelve people among hundreds.

## Much to read

Short lines first, the rest on a press, and nothing is dropped. A person with more than two records shows the first in full and the others as rows with a small picture. "Why likely" gives the reason in one sentence and opens into what speaks for and against. "What to look for" is a list of titles with the record to order. The Numbers page has a row of section names that stays at the top. The timeline is split into periods.

## Family lines

Everyone belongs to the line of one grandparent. A line has one colour in every view, and its name comes from the surnames in it. Colour never stands alone: there is a legend with names and numbers. The colours were checked for common kinds of colour blindness on both backgrounds. If you change them, check them again.

## A person

Always in this order:

1. Name, a portrait if there is one, what they are to you, their years
2. One line: how long they lived, their age at the wedding, how many children
3. A short biography, in the largest text on the panel
4. One quiet line: how sure the kinship is, and how many records name them
5. Family stories, the first one open
6. Family, as plain rows: parents, partner, children, brothers and sisters
7. Their life in order, the first five events, the rest one press away
8. Other facts, then the records, then photos
9. Each unproven link on the way to this person: why, what fits, what is missing, what would settle it

In a record the picture and the translation come first. The archive code is under them.

If almost nothing is known, the page says so and asks relatives to help.

The Back button closes a record, then the person, then returns to the page before. A click on empty space closes the person too; dragging the tree does not.

A life is told, not listed: "Married Maria Dub, aged 22, Sunday, in the parish church, hard frost, present were...". Every part of that sentence has a source, and a part without one is left out.

## Numbers

![Numbers](images/demo-numbers.png)

Counted from the family file, without people in question. The order is: how many people, generations and records, then when people were born, which ancestors are found and how long people lived, then the things people like to retell, then before and after the search beside what is still missing, then the names. A name is counted only when it returns.

- **Charts.** One scale for a chart, with quiet lines that carry the values, and a number only on the highest column. Columns are 24 pixels wide at most. Births are split by family line in the line's own colour, with a legend; every other chart has one neutral colour. A row that counts out of a whole shows the whole as a pale track. A card beside the pointer or the focused bar repeats the numbers, and a table under each column chart holds all of them, so nothing depends on colour or on hovering.
- **Worth telling.** Each fact is worked out from the file: the longest life, the youngest mother, the widest gap between siblings, the most shared birthday, the usual day for a wedding. When one of the two dates is rough, it says "about". A fact that the family has too little data for is not shown. On a phone each fact is one row with its answer at the right.

## History

![History](images/demo-history.png)

A page of its own with up to four views. A view with nothing in it is not shown, and all of them are made from the family file, so a new story or fact appears after the next build.

- **Through time.** The events of the time with our people beside them. The event has its own source. A person stands next to it only because a record or a relative says so, and a match by name alone keeps its question mark. The colour shows the family line. "At least 12 of our people were alive then" counts only people with a known birth and a later sign of life. A story with `when` stands inside the event of those years, or on its own line.
- **Memories.** What relatives told, as cards with the words people repeat. The things in the stories, such as a violin or a pair of boots, are filters, from `things`.
- **From the records.** Stories put together from records only, kept apart from what people remember.
- **Good to know.** Short facts about the villages and the time, each with a link to its source.

## Proof

![Proof](images/demo-questions.png)

Three lists: proven, unproven, and what to look for. Each item is one line until it is opened. On a phone every list keeps its label, because the table heads are gone. The unproven link that most people depend on comes first. Relatives often answer one within a day of seeing it. When a question is settled, remove it from here and record the decision.

## What we removed

Fan charts with names squeezed into wedges, silhouettes instead of missing portraits, lists of surnames, a second map of the same households, and cards named "unknown". Each looked good in a screenshot and made it harder to find a person.

## Changing the look

The page is three files: the frame in `assets/tree.html`, the look in `assets/tree.css`, the behaviour in `assets/tree.js`. `build_tree.py` joins them with your family into one file. For other colours or sizes, edit the variables at the top of `tree.css`. To go further, ask:

> Use the family-history skill. Keep the data and the rules, and change the look to [describe it]. Show me light and dark, at 1440 and 390 pixels.

Before you show it, look at each page and ask what the eye meets first. If the answer is a label, a code or a button, the order is wrong. Then check:

- the whole family, all four drawings, from afar and close, not only the first screen
- who is a couple, without reading anything
- a person with many stories and a person with almost nothing
- the keyboard: arrows move between people, and closing a person returns to where you were

A link can open one person or one view: `tree.html#ivan`, `tree.html#numbers`, `tree.html#check`, `tree.html#circle`, `tree.html#time-all` for a timeline of everyone.
