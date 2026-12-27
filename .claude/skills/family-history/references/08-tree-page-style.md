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
| `--gold` | `#fabe2c` | `#fabe2c` | The path from you to the selected person, and nothing else |
| `--ask` | `#7a5200` | `#f0c04f` | Anything in question |
| `--l0` to `--l4` | `#2a70c8` `#c05a20` `#2f9e78` `#a03070` `#7d7ae0` | `#338ced` `#d9702c` `#2fae8c` `#b04580` `#9887ef` | Family lines, always in this order |

One accent keeps its meaning. If gold also marks buttons, badges and headings, the path disappears.

Green appears in one place: the timeline bar of a living person.

## Type

- **Alumni Sans**, light, for the title and names in the panel. It is narrow, so long double surnames fit.
- **Onest** for everything else. It has Latin and Cyrillic.
- 16 pixels for text. Nothing below 13.
- Figures of equal width, so that dates line up.

For another alphabet, check that both fonts contain it, or replace them.

## Cards and lines

- Sideways, you are on the left and your parents to the right. Top down, you are at the bottom. Names stay horizontal and readable.
- Lines leave the middle of a card, turn once with a small curve, and enter the middle of the next.
- A dashed outline with a question mark means uncertain. Colour is never the only sign.
- "+4" under a card means four relatives are folded there. One press opens them in place.
- The page opens close enough to read. Fitting the whole tree on the screen makes it unreadable.

## Person panel

Always in this order:

1. Name, and the spelling used in old records
2. How sure the kinship is
3. Whether the person is in the records, dates and place
4. The record itself, with its archive code
5. Each unproven link on the way to this person: why, what fits, what is missing, what would settle it
6. Relatives, as links, with the level of proof for the parents

## Three layouts

| Layout | Good for |
|---|---|
| Sideways | Working. Long names fit, and it reads like a list |
| Top down | Showing the family to someone new. Everybody knows this form |
| Circle | Seeing everyone at once, and which side of the family is thin |

![Circle](images/demo-circle.png)

In the circle the starting person, brothers, sisters, partner and children are in the middle. Each grandparent has a sector, each generation has a ring, and each person has an angle of their own, so names do not collide. When there are many people the circle grows: text is never made smaller to fit.

## Family lines

Everyone belongs to the line of one grandparent, or to the partner's side. A line has one colour in every view, and its name comes from the surnames in it. Colour never stands alone: there is a legend with names and numbers. The colours were checked for common kinds of colour blindness on both backgrounds. If you change them, check them again.

The colours are only for lines. Doubt is shown by a dashed line and a question mark, the selected path by gold.

## Timeline

![Timeline](images/demo-timeline.png)

Black is a finished life. Green runs to today. A bar fades out when the year of death is unknown. A dashed bar is a person in question. People without any year are listed underneath, so nobody is lost.

## Questions

![Open questions](images/demo-questions.png)

Open questions get their own page, built from the unproven links. The one that most people depend on comes first. Relatives often answer one within a day of seeing it. When a question is settled, remove it from here and record the decision.

## What we removed

Fan charts with names squeezed into wedges, silhouettes instead of missing portraits, and cards named "unknown". Each looked good in a screenshot and made it harder to find a person.

## Changing the look

Edit the variables at the top of `assets/tree.html`. To go further, ask:

> Use the family-tree-page skill. Keep the data and the rules, and change the look to [describe it]. Show me light and dark, at 1440 and 390 pixels.

A link can open one person or one view: `tree.html#ivan`, `tree.html#time`, `tree.html#check`.
