---
name: family-tree-page
description: Build and style a family tree page or artifact with proofs, timeline, people list and open questions, in a quiet paper, ink and gold look with light and dark themes. Use when the user wants to see, share, redesign or fix a family tree page.
---

# Family tree page

Start from `tools/tree.html`, not from an empty file. It already follows these rules. Data and design stay separate: people live in `family.json`, the look lives in the template.

```
python3 tools/build_tree.py my-family/family.json my-family/tree.html
python3 tools/check_family.py my-family/family.json
```

The output is one self-contained file. It works from disk, as an email attachment, and as a Claude artifact. Before making an artifact, read `docs/09-privacy.md` with the user: use `--hide-living` for any page that people outside the family can open.

## Look

| Token | Light | Dark | Use |
|---|---|---|---|
| paper | `#f8f8f8` | `#141414` | page |
| card | `#ffffff` | `#1f1f1f` | people, panels |
| ink | `#1a1a1a` | `#f0f0f0` | text, main lines, selected card |
| soft | `#5c5c5c` | `#ababab` | secondary text |
| rule | `#dddddd` | `#3a3a3a` | borders |
| gold | `#fabe2c` | `#fabe2c` | the selected path, and nothing else |
| ask | `#7a5200` | `#f0c04f` | anything in question |

Headings: Alumni Sans, light, large. Everything else: Onest. Square corners, thin borders, no card shadows. Meaning comes from the line and the mark, not from more colours.

## Rules that came from real use

1. **Hide nobody.** Any collapsed relative is counted on a "+N" button in place.
2. **Both parents of every visible child are visible,** including the other parent of half-siblings.
3. **Every card answers "how do we know?"** The panel shows confidence, the reason, what would settle it, and the record image.
4. **"Likely" and "question" always carry a reason.**
5. **Uncertain is dashed plus "?"** Never colour alone.
6. **Start with the user's own line,** close enough to read. The partner's side is one click away.
7. **One tree, one timeline, one list, one page of questions.** Do not add views to seem richer.
8. **Selecting a person highlights the path** back to the starting person.
9. **On the timeline,** a living person's bar runs to today and an unknown end fades out.
10. **No filler.** No "unknown name" cards unless they hold two known relatives together.

## Check before showing it

- At 1440 and at 390 pixels wide, in both themes: look, do not assume.
- Click through every view. Open and close a person with the button and with Escape.
- No sideways page scroll. The tree itself may scroll.
- `check_family.py` reports no missing reasons, broken links or unreachable people.
- Text is readable: at least 4.5:1 contrast, nothing smaller than 13 pixels.

More: `docs/08-tree-page-style.md`.
