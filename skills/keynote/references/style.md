# Style

## Look

- Near-black (`#050506`) on every slide. Contrast comes from scale and gradient, never from a white slide.
- The core slide is two lines: a light line, then a bold gradient line that lands the point. "The work / **nobody sees.**"
- One idea per slide, usually under eight words. Detail goes in the notes.
- One gradient per slide. `g5` (warm) launches and pride, `g2` (cyan to pink) numbers and wonder, `g1` product, `g4` growth, `g3` (bronze) the serious part.
- Screens are full screen on their own slide, uncropped, with nothing on top. Words come on the slide before.
- Customer logos are one-colour white on dark tiles, sized to look equally heavy rather than equally wide. Technology logos keep their colours.
- Links read as plain text, with no underline.

## Arc

1. **Hook**: one number or picture, before any agenda. No agenda slide.
2. **What it became**: customers, work, the year. Close with a bento recap.
3. **The problem**: the serious part, said by the speaker as theirs to fix. End on a question and a pause.
4. **The answer**: three words at most, then what already exists.
5. **Launches**: count them aloud ("the first…", "the last…"). Each is words, then the real screen, then a demo at most. The biggest goes near the end.
6. **Who keeps it running**: the people, agents or systems behind it.
7. **One last thing.** Then call back the opening image, thank the room, and leave a quiet closing slide up for questions.

Build-up is what gets the room to react: hold the point back, pause, then let the slide land it. Give each section one such reveal, and write the pause into the notes.

Section recaps double as the photo moment: tell the speaker to wait three seconds.

Use the headline number once, then refer to it as the picture it became. Repeating it makes it smaller.

Plan about 25 seconds a slide on average: 5–10 for a beat, 15–30 for a line, 60 or more for a demo. The printed length is only an estimate. The first talk built this way (27 minutes planned) finished sooner than expected, so time one rehearsal aloud, and keep two or three skipped slides or a question for the room ready to fill the gap.

## Layouts (`template/keynote.py`)

| Function | For |
| --- | --- |
| `two`, `one` | A line, a beat, a launch title, a question |
| `number` | One huge number; `click` holds a punchline |
| `dots` | A count made visible: one real dot each |
| `bars` | A change over time; the last bar is the point |
| `photo` | The serious part, or a change of mood |
| `full`, `clip` | A real screen or site, full screen |
| `logos` | A wall of names, with captions for a status |
| `crew` | Up to 8 people or agents with pictures |
| `planes` | The tech stack, 5 layers of up to 6 chips |
| `bento` with `tile` | The recap that closes a section |

A bento is a 4×3 grid filled exactly: one `w2 h2` or `w2 h3` hero, the rest small. Text and art must not touch: a 1×1 tile with corner art holds about four characters in `bn`; use `bm` for more. Each tile gets a drawing from `art.py` that means what it says (a clock for time, blocks for systems).

## Motion

Things arrive once, within about a second, in reading order. Playful motion belongs to numbers and recaps; serious slides stay still. A click (`fragment`) is only for a line the speaker must time.

## Notes

The notes are the script, in the speaker's spoken voice:

```
นาที 3:10            ← written by retime
(what to do: wait for the logos, look at the room)

What to say, short sentences, with (หยุด) where the pause goes.

ส่งต่อ: the line that sets up the next slide

ที่มา: source, date and method of any number on the slide, and what it does not prove
```

Every slide except the last hands off to the next. Notes are readable by anyone who can open the deck, so what the audience must not see stays out of them too.

## Honest numbers

- Compare like with like: closed issues, merged PRs and commits are three different counts.
- Label a deal by its real state ("Quote approved", "Bid in"), never as won.
- "Signed with AI" is not "written by AI", and no signature is not "written by hand".
- A number the owner remembers differently from the data goes back to them with both figures.
- Ask before showing photos of real people outside the room, avatars included.
