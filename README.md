# Proven roots

A plan, from zero, for people who want to research their family history with Claude, Codex or another AI agent.

![A page of an old register turning into a family tree](assets/hero.png)

You bring names, stories and old papers. The agent, called Claude below, searches catalogues, reads handwritten books, writes down where each fact came from and draws the tree. You decide what is true.

We worked this method out on a real family, in church and civil records of the 18th to 20th centuries. That family is not here: every person, village and archive code in the examples is invented.

## Start small

Three small steps. Each one is worth having even if you stop there. You do not need to know how to program.

**1. Today, ten minutes: see your first tree.** Open [Claude Code](https://code.claude.com/docs/en/overview) or [Codex](https://developers.openai.com/codex), in the terminal or the desktop app, and paste:

> Help me start my family tree using https://github.com/olenaliuby/proven-roots. Copy it into a new folder on my computer and read its AGENTS.md. I have ten minutes: ask me only about my parents and grandparents, then show me the tree.

Names are enough. Skip what you do not know. An ordinary chat window will not do: the agent has to keep files on your computer.

**2. This week, one call.** Relatives are the only source that can disappear, so they come before any archive. Paste:

> I can call one older relative this week. Give me five questions to ask, based on what is missing in my tree.

**3. When you find one old paper.** A birth certificate, a letter, the back of a photo. Take a picture of it and paste:

> Here is a photo of an old family paper. Read it, translate it, and add what it proves to my tree.

That is a real beginning: a tree, a memory and a first proof.

### New to this?

- **What you need.** The desktop app of Claude or Codex, and an account. You can ignore the terminal. How much you can do in a day depends on your plan.
- **It asks before it acts.** You will see requests to create files or run a command in your family folder. That is normal. If you do not understand one, answer "explain this in simple words first".
- **It goes from small to large.** You get an answer after each step. Before a long search it says how many pages it wants to read, and you can say no.
- **Come back any day.** Open the same folder and write "where did we stop?". Everything is saved in files, so a new chat is fine, and nothing is lost when you reach the limit of your plan.
- **It can be wrong.** Ask "how do you know?" about any name. The answer should be a record you can look at, or a relative who said so.

Everything below is for when you want more.

## When you want more

Say "what is the next small step?" and Claude picks one. Or follow [the plan][] one stage at a time.

- **You have a tree on MyHeritage, Ancestry or another site?** Export it as a GEDCOM file, the format most family tree sites can save, put it in `my-family/inbox/`, and say "import my tree". If you have none, you do not need one. A photo of a tree drawn on paper works too.
- **Where your files are.** Everything you add stays in the `my-family/` folder on your computer. Git ignores it, so none of it reaches GitHub.

### Already have a project folder?

Install only the skill. In Claude Code:

```
/plugin marketplace add olenaliuby/proven-roots
/plugin install proven-roots@proven-roots
```

Or, for Codex, Gemini CLI, Cursor and other agents that read skills:

```bash
npx skills add olenaliuby/proven-roots
```

It needs Node 22 or later and asks which agent you use. Then say "help me start my family tree".

## The plan in one picture

![Eight stages, from talking to relatives to asking the archives](assets/plan.png)

| Stage | What you do | What Claude does |
|---|---|---|
| 1. Collect | Call relatives, photograph papers | Turns it all into one table with a source for every fact |
| 2. Map | Confirm villages, faith, spelling | Finds which parish and which archive held the books |
| 3. Search | Sign in where a site needs it | Searches catalogues and indexes, logs every empty result |
| 4. Read | Look at the doubtful words | Opens scans, reads the handwriting, crops the proof |
| 5. Weigh | Decide what the family accepts | Lists what fits, what does not, and what would settle it |
| 6. Show | Say what is unclear | Builds the tree page with a proof behind every card |
| 7. Ask | Approve and send the letters | Drafts requests with exact file numbers |
| 8. Keep | Choose who may see it | Saves notes, images and the search log in plain files |

## What makes this work

**Every fact carries its proof.** Archive code, page, link, an image of the record and a level of confidence. Without a document it is called an assumption.

![Four levels of confidence: document, family, likely, question](.claude/skills/family-history/references/images/evidence.png)

**"Likely" always says why.** Name the missing link, and you know what to look for next.

**An empty search is a result.** Write down which book was read, for which years, and how completely. Otherwise you will read it again in a month. The log shows which pages of each book nobody has read yet.

**The proof belongs to the link.** A man can be in ten records and still not be your ancestor. Each link between parent and child has its own level, and everyone behind a weak link is only as sure as that link. Find one record, and the whole branch is updated.

**The same name is not the same person.** Match date, place and parents before merging anyone.

**Clerks made mistakes.** One record that disagrees with four others may simply be wrong. Keep both versions, weigh the rest, and do not split one person into two over a single slip.

## Reading a whole book in a few minutes

In many registers the clerk wrote each surname sideways in the margin. Cut out only the margins, turn them, stack them, and a year of baptisms fits on one sheet. You then open only the pages that matter.

![Margins of a register cut out, rotated and stacked](.claude/skills/family-history/references/images/margin-trick.png)

`.claude/skills/family-history/scripts/margin_strips.py` does this. The full method is in [Reading old books][].

## The tree page

`demo/tree.html` is a complete family tree in one file. Open it in a browser, or ask Claude to turn it into an artifact.

![The tree page with a person's proof open beside it](.claude/skills/family-history/references/images/demo-light.png)

Show ancestors only or the whole family, and look at them four ways: sideways, top down, as a circle or on a timeline. Each family line has its own colour, and choosing one dims the rest.

![Everyone in a circle, one coloured sector for each grandparent](.claude/skills/family-history/references/images/demo-circle.png)

Selecting a person tells their life in order: how old they were when they married, where, who was there, what the weather was if a source says so, and how long they lived. Every record comes with its picture, a full transcript and a translation, into Ukrainian by default.

**Numbers** counts births, lives, names and ancestors found. It compares what you started with and what you have now, and shows who still lacks a birth year, parents or a record. **Proof** lists what is proven, what is not, and what to look for next. **Places** puts the family on a map, on an old one too if you have it, and shows how people of that region dressed, lived and worked, in real photographs with their sources. Light and dark themes are included. The look and the reasons behind it are in [Tree page style][].

![The Places page: a map with pins, the people of one village, and old photographs](.claude/skills/family-history/references/images/demo-places.png)

To make yours, tell Claude: "Build the tree page." It keeps your family in `my-family/family.json` and writes `my-family/tree.html`.

The facts and the page are separate. `family.json` holds everything that was found, and the page only draws it. For a page on the web, `--split` keeps them in separate files as well, so a new fact never touches the design, and a new design never touches a fact.

## Take it anywhere

| Say to Claude | You get |
|---|---|
| "Build the tree page" | One HTML file that opens without the internet |
| "Make it an artifact" | The same page at a private claude.ai link. Only in Claude: elsewhere, send the file |
| "Export a GEDCOM" | A file for MyHeritage, Ancestry, Gramps and other programs. Links in question go in as notes, never as parents |
| "Put the findings into my original GEDCOM" | Your own file with everything still in it, plus the findings, photos and scans. It lists every line that changed |
| "Put it in Obsidian" | A linked note for each person. What you write yourself is kept |
| "Make a report to print" | Generations, open questions, sources and pictures of the records |

Any of them can leave out living people.

## What is inside

| Path | What it is |
|---|---|
| [01-plan.md][] | The plan, stage by stage, with a prompt for each |
| [02-what-you-need.md][] | Accounts, tools, papers, and what is optional |
| [03-sources.md][] | How to get from a village, a year and a faith to an archive, with guides for Ukraine, Poland, Belarus and Lithuania, Latvia and Estonia, Hungary, Slovakia and Czechia, Moldova and Romania, Jewish families, German colonists and emigrants. Also old maps, and lists of people lost to war, arrest and famine |
| [family-file.md][] | How people, links and records are written down |
| [04-evidence.md][] | How to judge a match |
| [05-reading-old-books.md][] | Finding the page and reading the hand |
| [06-asking-people-and-archives.md][] | Questions for relatives, letters to archives |
| [07-lessons.md][] | Mistakes we made, so you can skip them |
| [08-tree-page-style.md][] | Colours, type, layout and interaction rules |
| [09-privacy.md][] | Living people, sharing, and what never to upload |
| [SKILL.md][] | The rules the agent follows |
| `AGENTS.md`, `CLAUDE.md`, `.agents/` | How each agent finds the skill |
| `.claude/skills/family-history/` | The whole skill in one folder: instructions, scripts, letter templates, tree template |
| `evals/`, `tests/` | [Trap cases](evals/README.md) that check whether Claude stays careful, and tests for every script |
| `demo/` | An invented family with scans, proofs and a finished tree page |
| `index.html` | The web page of this project |

## Licence

Text, code and images are under the [MIT licence](LICENSE). The illustrations were drawn with code; their sources are in `assets/src/`. The old photographs in `demo/period/` are in the public domain: the author and source stand under each one in the demo. The tools and archives we mention have their own licences and terms.

[the plan]: .claude/skills/family-history/references/01-plan.md
[Reading old books]: .claude/skills/family-history/references/05-reading-old-books.md
[Tree page style]: .claude/skills/family-history/references/08-tree-page-style.md
[01-plan.md]: .claude/skills/family-history/references/01-plan.md
[02-what-you-need.md]: .claude/skills/family-history/references/02-what-you-need.md
[03-sources.md]: .claude/skills/family-history/references/03-sources.md
[family-file.md]: .claude/skills/family-history/references/family-file.md
[04-evidence.md]: .claude/skills/family-history/references/04-evidence.md
[05-reading-old-books.md]: .claude/skills/family-history/references/05-reading-old-books.md
[06-asking-people-and-archives.md]: .claude/skills/family-history/references/06-asking-people-and-archives.md
[07-lessons.md]: .claude/skills/family-history/references/07-lessons.md
[08-tree-page-style.md]: .claude/skills/family-history/references/08-tree-page-style.md
[09-privacy.md]: .claude/skills/family-history/references/09-privacy.md
[SKILL.md]: .claude/skills/family-history/SKILL.md
