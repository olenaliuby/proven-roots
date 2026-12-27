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

One accent keeps its meaning. If gold also marks buttons, badges and headings, the path disappears.

Green appears in one place: the timeline bar of a living person.

## Type

- **Alumni Sans**, light, for the title and names in the panel. It is narrow, so long double surnames fit.
- **Onest** for everything else. It has Latin and Cyrillic.
- 16 pixels for text. Nothing below 13.
- Figures of equal width, so that dates line up.

For another alphabet, check that both fonts contain it, or replace them.

## Tree

- You are on the left, your parents to the right, and so on. Names stay horizontal and readable.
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

## Timeline

![Timeline](images/demo-timeline.png)

Black is a finished life. Green runs to today. A bar fades out when the year of death is unknown. A dashed bar is a person in question. People without any year are listed underneath, so nobody is lost.

## Questions

![Open questions](images/demo-questions.png)

Open questions get their own page, built from the unproven links. The one that most people depend on comes first. Relatives often answer one within a day of seeing it. When a question is settled, remove it from here and record the decision.

## What we removed

Fan charts, circular layouts, maps of everyone at once, coloured branches, silhouettes instead of missing portraits, and cards named "unknown". Each looked good in a screenshot and made it harder to find a person.

## Changing the look

Edit the variables at the top of `assets/tree.html`. To go further, ask:

> Use the family-tree-page skill. Keep the data and the rules, and change the look to [describe it]. Show me light and dark, at 1440 and 390 pixels.

A link can open one person or one view: `tree.html#ivan`, `tree.html#time`, `tree.html#check`.
