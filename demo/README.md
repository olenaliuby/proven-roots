# Demo

An invented family in an invented village. The pages in `scans/` and the records in `proofs/` were drawn with code. They imitate the layout of a real register, not a real document.

Try the tools here before using them on your own material:

```bash
python3 .claude/skills/family-history/scripts/margin_strips.py demo/scans strips.jpg --left 0.03 --right 0.076 --top 0.11
python3 .claude/skills/family-history/scripts/contact_sheet.py demo/scans sheet.jpg
python3 .claude/skills/family-history/scripts/check_family.py demo/family.json
python3 .claude/skills/family-history/scripts/build_tree.py demo/family.json demo/tree.html
```
