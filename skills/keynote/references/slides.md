# Working in Claude Slides

The type's own `SKILL.md` and `artifact-type/reference/format.md`, served from the deck itself, are authoritative and change. Read them first in each session; this page holds only what cost time in practice.

## What breaks

| Symptom | Cause | Do |
| --- | --- | --- |
| Site embed is blank | Slides has no `<iframe>`, and `<x-embed>` has no network | Record the site: `record-site.cjs` + `clip()` |
| A tall page picture is cut off or blank | Very tall boxes are capped (a 7,472px one vanished) | Keep every element within 1920×1080; scroll with a clip |
| Chart labels in the wrong font or clipped | Fonts never load in an `<svg>` | `<p>` pinned over the drawing |
| Drawing does not animate | `deck.css` does not reach inside an `<svg>` | Put `<style>` or SMIL inside that `<svg>` |
| Uploaded SVG logo is empty | Embedded bitmaps are stripped | Upload a PNG |
| A third animation is ignored | Two per box at most | Wrap it in another `<div>` |
| Gradient text loses its last edge | Tight letter-spacing clips the box | The right padding on `.bd` and `.num` |
| A site recording hangs | `load` never fires | Wait for `domcontentloaded`, as the script does |

A clip is H.264 mp4 of 32 MB or less with its own still. `data-video-loop="off"` stops it on the last frame.

## Publishing over someone's live edits

1. Take the live version id and file hashes right before you publish, and send that id as the base version.
2. Send only the files you changed, in patch mode. To delete a slide, remove its file and its id from `order` in one publish.
3. A **conflict** means the owner saved meanwhile. Read the changed files again, redo your change on theirs, republish. Retrying with your old copy would erase their edit.
4. `deck.json` keeps the page's own layout (`v` first, other keys sorted, two-space indent, final newline). `keynote.dump()` writes it. Any other layout can be refused as undoing edits.
5. A skipped slide is `<section … hidden>`. Keep it, and keep it out of the timing.
6. The owner may add inline styles or `data-` marks. Leave them.

Reading many files: ask for them by `paths` (32 a call) so they are saved to disk, then `diff -r` against your `project/`.

A new deck is private to its owner. Sharing it is theirs to do; before they do, run `check` with `banned.txt` again.

## What a still cannot show

`shoot.cjs` uses a plain browser: icons (`<x-icon>`) appear as dashed boxes, clips as their cover, and click steps as already shown. Motion, clip playback, count-ups and exact line breaks are proven only in Present.
