# Tree page style

![Light theme](images/demo-light.png)

![Dark theme](images/demo-dark.png)

The page should feel like an archive reading room: paper, ink, one lamp. The records are the only decoration.

## Colour

| Token | Light | Dark | Use |
|---|---|---|---|
| `--paper` | `#f8f8f8` | `#141414` | Page |
| `--card` | `#ffffff` | `#1f1f1f` | People and panels |
| `--ink` | `#1a1a1a` | `#f0f0f0` | Text and the selected card |
| `--soft` | `#5c5c5c` | `#ababab` | Secondary text |
| `--rule` | `#dddddd` | `#3a3a3a` | Borders |
| `--gold` | `#fabe2c` | `#fabe2c` | The path from you to the selected person, and what needs attention: a question, a chosen bar |
| `--ask` | `#7a5200` | `#f0c04f` | Anything in question |
| `--l0` to `--l4` | `#2a70c8` `#c05a20` `#2f9e78` `#a03070` `#7d7ae0` | `#338ced` `#d9702c` `#2fae8c` `#b04580` `#9887ef` | Family lines, always in this order |

One accent keeps its meaning. If gold also marks buttons and headings, the path disappears.

Green appears in one place: living people on the timeline.

## Type

- **Alumni Sans**, light, for the title and names in the panel. It is narrow, so long double surnames fit.
- **Onest** for everything else. It has Latin and Cyrillic.
- **JetBrains Mono** for years and counts, so that dates line up.
- 16 pixels for text, 12 for years.

For another alphabet, check that both fonts contain it, or replace them.

## Cards and lines

- Sideways, you are on the left and your parents to the right. Top down, you are at the bottom. Names stay horizontal and readable.
- Lines leave the middle of a card, turn once with a small curve, and enter the middle of the next.
- Three marks: a tick for someone named in a record, a wave for likely, a question mark on gold for in question. A person confirmed only by relatives has none. Colour is never the only sign.
- Under the name are the years and the age at death. "~" means that a date is not exact.
- "+4" on a card means four relatives are folded there. One press opens them in place.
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

## Families

![A map of households](images/demo-families.png)

A list of surnames does not show how families are connected. Here every couple is one box with their wedding and children, the oldest on the left. A line runs from a child to the household they started, so every marriage is where two lines meet. A second marriage is a second box.

## Family lines

Everyone belongs to the line of one grandparent, or to the partner's side. A line has one colour in every view, and its name comes from the surnames in it. Colour never stands alone: there is a legend with names and numbers. The colours were checked for common kinds of colour blindness on both backgrounds. If you change them, check them again.

## A person

Always in this order:

1. Name, the spelling used in old records, a portrait if there is one
2. What they are to you, their years, and one line: how long they lived, their age at the wedding, how many children
3. How sure the kinship is
4. Their life in order. Gold marks their own days, white the days of their family
5. The records: picture, code, full transcript, translation
6. Each unproven link on the way to this person: why, what fits, what is missing, what would settle it
7. Relatives

A life is told, not listed: "Married Maria Dub, aged 22, Sunday, in the parish church, hard frost, present were...". Every part of that sentence has a source, and a part without one is left out.

## Numbers

![Numbers](images/demo-numbers.png)

Counted from the family file, without people in question. A few things people like to retell come first. A name is counted only when it returns.

## Proof

![Proof](images/demo-questions.png)

Three lists: proven, unproven, and what to look for. The unproven link that most people depend on comes first. Relatives often answer one within a day of seeing it. When a question is settled, remove it from here and record the decision.

## What we removed

Fan charts with names squeezed into wedges, silhouettes instead of missing portraits, lists of surnames, and cards named "unknown". Each looked good in a screenshot and made it harder to find a person.

## Changing the look

Edit the variables at the top of `assets/tree.html`. To go further, ask:

> Use the family-history skill. Keep the data and the rules, and change the look to [describe it]. Show me light and dark, at 1440 and 390 pixels.

A link can open one person or one view: `tree.html#ivan`, `tree.html#families`, `tree.html#numbers`, `tree.html#check`, `tree.html#circle`, `tree.html#time-all` for a timeline of everyone.
