---
name: keynote
description: Build or revise an Apple-style keynote (black slides, one short line each, big numbers, animated bento recaps, "one last thing") as a Claude Slides artifact with speaker notes. Use for a town hall, product launch or year-in-review talk, or another deck "like the REFACTOR one".
---

# Keynote

A **keynote** is a story one person tells in a room. The slides carry one idea each and the notes carry the talk. The deck is a Claude **Slides** artifact, so its owner edits it live in the browser while you work: **the live deck is the source of truth**, and your files are a copy.

Speak and write notes in the owner's language. On-slide lines are short English unless they ask otherwise.

- [references/style.md](references/style.md): the look, the arc, every layout, how notes read. Read it before writing or restyling slides.
- [references/slides.md](references/slides.md): what breaks in Slides and how to publish safely. Read it before the first publish.

## New deck

### 1. Facts and limits

Settle with the owner: who is in the room, minutes, the feeling to leave them with, and **what this audience must not see** (money, pay, unsigned deals, incidents, people). Write the last one as regexes in `banned.txt`, one per line, beside the deck.

Gather numbers from their sources, not memory. Keep a `HANDOFF.md` in the work folder with every number, its source, the date counted and how. Done when each number you plan to show has a line there.

### 2. Story

Write the outline as one line per slide: the words on it and seconds to speak. Follow the arc in style.md. Show it and get a yes; reordering an outline is free, reordering finished slides means rewriting hand-offs.

### 3. Build

Copy `template/` to a durable work folder (not a temp folder). `deck.py` there is a sample with one of each layout; replace its slides, then:

```bash
python3 deck.py                              # writes project/ and plan.json (seconds per slide)
python3 keynote.py check project banned.txt
node <skill>/scripts/shoot.cjs project shots # stills, contact sheets, overflow report
```

Create the artifact from the Slides type first and put its `project/deck.json`, if it has one, in `project/` before building: `write()` keeps its other keys. Upload pictures and clips, and use the `/_blob/<id>` each upload returns. `assets.json` (`{"/_blob/<id>": "local file"}`) lets `shoot.cjs` show them.

Done when `check` prints ok, `shoot` prints `layout: ok`, and you have looked at every contact sheet.

### 4. Publish and hand over

Publish as slides.md says. Give the link, slide count, talk length, anything still a placeholder, and say plainly that stills do not prove motion: the owner must run Present once and watch the clips, count-ups and click steps.

## Revising

1. **Pull.** List the live files, compare hashes with your copy, and read every file that differs over yours. Their edits win: wording, order, skipped slides.
2. **Change files, not the generator.** After the first publish, edit `project/slides/<id>.html` directly. To redraw one built slide, or add one, update `deck.py` and run `python3 deck.py <id>`, which writes that file alone; for a new slide also add its id to `order` in `project/deck.json`.
3. **Mend the seams.** After any reorder, add, skip or delete, read the notes of each neighbour: "next", "third", "as you just saw" and callbacks go stale silently. Then `python3 keynote.py retime project` resets the time line in every note and prints the talk length.
4. `check`, `shoot` the changed ids, look, publish only the changed files, and bring `HANDOFF.md` up to date.

Done when the live hashes equal your copy's.

## Assets

- `scripts/record-site.cjs <url> <out/name> [seconds]`: a site scrolling, as mp4 and cover. A real site shown full screen is always a recording; put its link on the slide before.
- `scripts/white-logos.cjs <out> <file>[:mode] …`: one-colour white logos for the dark tiles. Look at its sheet.
- `scripts/ai-commits.py <since> <until> <repo> …`: share of commits that credit an AI, by month.

## Before and after the talk

Before: a full run in Present on the machine that will be used, a recorded backup for each live demo, and a last pull so the local copy is what was presented.

After: ask what landed, what dragged, and how long it really took, then put lessons that apply to any talk into this skill. The talk's own content stays in its work folder.
