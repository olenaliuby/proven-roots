# Tree page style

![Light theme](images/demo-light.png)

![Dark theme](images/demo-dark.png)

The page should feel like an archive reading room: paper, ink, one lamp. The records are the only decoration.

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

- **Alumni Sans**, light, for the title, names and headings, at 26 pixels or more. It is narrow, so long double surnames fit.
- **Onest** for everything else. It has Latin and Cyrillic.
- **JetBrains Mono** for years and counts, so that dates line up.
- 16 pixels for text, 12.5 for years. Cards open at full size: smaller text cannot be read on a phone.

For another alphabet, check that both fonts contain it, or replace them.

## Cards and lines

- Sideways, you are on the left and your parents to the right. Top down, you are at the bottom. Names stay horizontal and readable.
- Lines leave the middle of a card, turn once with a small curve, and enter the middle of the next.
- Two separate facts, each with its own mark. A tick means that a record names the person. A wave or a question mark tells how sure the kinship is. Someone can have both. A person known only from relatives has none. Colour is never the only sign.
- Under the name are the years and the age at death. "~" means that a date is not exact.
- "+4" on a card means four relatives are folded there. One press opens them in place.
- Flat paper and white cards. Shadows only on things that lie above the page: search results, filters, a record.
- The first screen says whose family it is and shows that person with their parents and grandparents.
- The page opens close enough to read. Fitting the whole tree on the screen makes it unreadable. A small map in the corner shows where you are.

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

In the circle the starting person, brothers, sisters, partner and children are in the middle. Each grandparent has a sector, each generation a ring, and each person an angle of their own, so names do not collide. When there are many people the circle grows: text is never made smaller to fit.

![Timeline](images/demo-timeline.png)

Black is a finished life and green runs to today. A bar fades out when the year of death is unknown. A ring marks a wedding. Someone without years is placed by their relatives and drawn dotted, so nobody is lost.

## Family lines

Everyone belongs to the line of one grandparent, or to the partner's side. A line has one colour in every view, and its name comes from the surnames in it. Colour never stands alone: there is a legend with names and numbers. The colours were checked for common kinds of colour blindness on both backgrounds. If you change them, check them again.

## A person

Always in this order:

1. Name, the spelling used in old records, a portrait if there is one
2. What they are to you, their years, and one line: how long they lived, their age at the wedding, how many children
3. How sure the kinship is, and how many records name them
4. Family stories, the first one open
5. Parents, partner, children
6. The records: picture, code, translation, original text
7. Their life in order, the first five events, the rest one press away
8. Each unproven link on the way to this person: why, what fits, what is missing, what would settle it
9. Brothers and sisters

If almost nothing is known, the page says so and asks relatives to help.

The Back button closes a record, then the person, then returns to the page before. A click on empty space closes the person too; dragging the tree does not.

A life is told, not listed: "Married Maria Dub, aged 22, Sunday, in the parish church, hard frost, present were...". Every part of that sentence has a source, and a part without one is left out.

## Numbers

![Numbers](images/demo-numbers.png)

Counted from the family file, without people in question. A few things people like to retell come first. A name is counted only when it returns.

## Proof

![Proof](images/demo-questions.png)

Three lists: proven, unproven, and what to look for. Each item is one line until it is opened. The unproven link that most people depend on comes first. Relatives often answer one within a day of seeing it. When a question is settled, remove it from here and record the decision.

## What we removed

Fan charts with names squeezed into wedges, silhouettes instead of missing portraits, lists of surnames, a second map of the same households, and cards named "unknown". Each looked good in a screenshot and made it harder to find a person.

## Changing the look

Edit the variables at the top of `assets/tree.html`. To go further, ask:

> Use the family-history skill. Keep the data and the rules, and change the look to [describe it]. Show me light and dark, at 1440 and 390 pixels.

A link can open one person or one view: `tree.html#ivan`, `tree.html#numbers`, `tree.html#check`, `tree.html#circle`, `tree.html#time-all` for a timeline of everyone.
