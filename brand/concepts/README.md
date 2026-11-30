# Phase 3: Visual identity concepts (for review)

> **Status: archive.** Concept 1 · Joint was selected on 2026-11-30 and refined in [`../refinement/`](../refinement/README.md).
> Strategy basis: *The Long Build* (corporate identity), *Hard Problems in Ordinary Work* (product positioning), *Engineering on the Record* (engineering and trust).

There are three different concepts, each built from a different idea. They are not three versions of one logo.

| | 1 · Joint | 2 · Benchmark | 3 · Keystone |
|---|---|---|---|
| Source idea | Joinery: a lap joint between two equal blocks | Surveying: a datum line with a broad arrow pointing up to it | Masonry: a three-stone arch |
| Leads with | Symbol | Symbol and annotation language | Wordmark (the arch acts as a seal) |
| Wordmark | Archivo 640, `AurbitWorks` | IBM Plex Mono Medium, `aurbitworks` | Source Serif 4 600, `AURBITWORKS`, tracked |
| Accent | Vermilion `#D4502A` | Datum green `#2E8A58` | Lapis `#4A5BC8` |
| Tagline tested | Software built to be kept. | Fewer products. Built deeper. | Built to be kept. Kept improving. |

## Files per concept

- `board-1-monochrome.png`: construction grid, lockups, true-pixel 16/20/24/32 px test, avatar crops, banner sketch.
- `board-2-colour.png`: the same layouts in colour, plus the palette with computed WCAG contrast.
- `symbol-{black,white,color}.svg`, `lockup-{black,white,color-light,color-dark}.svg`, `banner-{mono,color}-{light,dark}.svg`.

All geometry is built on a 24-unit grid, with content inside units 3–21. All text is converted to outlines. Fonts are under the SIL Open Font License.

## Explored and rejected

These were dropped during iteration. The reason is recorded so they aren't reconsidered by accident.

| Variant | Why it was rejected |
|---|---|
| Dovetail in a square | The left block became a thin frame, so the mark read as a play/bowtie icon |
| Finger joint | Read as a bracket next to a block, not as two interlocked parts |
| Hooked scarf joint | Read as the numeral "2" at small sizes |
| Pegged lap joint | Read as the letters "b" or "q" |
| Raised keystone | The arch read as a human figure (head and shoulders) |
| Half-arch on a ground line | Read as a sunrise or a hard hat (cliché) |
| "A" built from arch stones | Read as a rocket or figure, and fell apart at 24 px |
| Any orbit or ellipse motif | Restates the name, and recalls the old "apps orbiting infrastructure" story |

## Independent review (UI Designer agent), summarised

| | Joint | Benchmark | Keystone |
|---|---|---|---|
| 16–20 px | Best of the three. The seam smears at 16 px | Channels fill in, leaving a solid triangle under a bar | **Fails**: gaps close up, keystone disappears |
| Misreading risk | "L7" / Tetris L+J (fixable) | **Upload / scroll-to-top UI icon**; GitHub-green accent looks like UI chrome | **Horseshoe magnet**; reads as bank or university |
| System depth | Richest: a family of joints for product sub-brands, plus seam patterns | Best for docs and diagrams; single idea | Limited: tends toward classical ornament |
| Ranking | **1** | 2 | 3 |

**Issues found in all three palettes (to fix in whichever concept is chosen):**
- Every *Muted* token is 3.0–3.3:1 on `#0d1117`, so each needs a lighter dark-theme value.
- Banner grounds must be exactly GitHub's `#ffffff` / `#0d1117`, or transparent.
- Each accent needs separate light and dark tokens so it can pass AA (4.5:1) wherever it is used for text.
