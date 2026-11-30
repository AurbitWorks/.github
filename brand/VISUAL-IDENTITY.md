# AurbitWorks Visual Identity

**Status:** Approved 2026-11-30 · **Concept:** Joint
**Related:** [Logo usage](LOGO-USAGE.md) · [Colour](COLOR-PALETTE.md) · [Typography](TYPOGRAPHY.md) · [Assets](ASSET-INDEX.md)

## The idea

Two identical blocks, fitted along a stepped seam: a **lap joint**. Joinery holds because each part is shaped to carry the other's load. It is the construction metaphor for *The Long Build*: things made to fit precisely, so that they last and can keep being built upon.

- **Precision over decoration.** The joint works because of its geometry, not its ornament.
- **Two parts, one object.** In colour, the two pieces read as a deliberate pair (ink and vermilion). In monochrome, they read as a single fitted square.

What it deliberately avoids:
- orbit imagery, which would only repeat the name and recall the old "apps orbiting infrastructure" story
- circuit boards, glowing brains and technology gradients
- database cylinders and network graphs, so the brand never reads as only a data company
- toy-brick cues

## Symbol construction

![Symbol construction board](refinement/03-refined-symbol-wordmark.png)

| Property | Primary master |
|---|---|
| Grid | 24 × 24 units |
| Visible mark | 18 × 18 units, 3-unit margin |
| Seam | 2 units wide (11.1 % of the mark) |
| Seam path | Down at x = 9, across the exact centre (y = 12), down at x = 15. The thirds of the mark. |
| Pieces | Identical. Each is the other rotated 180° about the centre. |
| Corners | Sharp, square. No rounding, bevels or studs. |

**Pixel masters** (optical sizing). No single geometry lands on whole pixels at every size, so three masters exist. Each is verified by script for whole-pixel edges and identical pieces.

| Master | Grid | Mark | Seam | Seam share | Used at |
|---|---|---|---|---|---|
| Primary | 24 | 18 u | 2 u | 11.1 % | All other sizes (21–27 px, 41 px and above); all vector use. Sharpest at multiples of 24 px. |
| 32 px | 32 | 25 px | 3 px | 12.0 % | 28–40 px |
| 16 px | 16 | 14 px | 2 px | 14.3 % | 16–20 px |

Smaller masters have a slightly heavier seam so the joint stays visible. The geometry is defined in code, in [`source/aurbit/geometry.py`](source/aurbit/geometry.py), and is the single source of truth.

## Wordmark

`AurbitWorks`: Archivo, weight 600, width 108, tracking −0.5 %, converted to outlines. The capital **W** keeps *Aurbit* and *Works* readable as one word. `AURBITWORKS` (tracking +8 %) is available as a **display treatment** for signage and labels, never as the logo. See [TYPOGRAPHY.md](TYPOGRAPHY.md).

## Colour, in one sentence

**Black and vermilion on warm paper.** Ink carries the identity, Paper and Charcoal are the grounds, and vermilion appears once per composition, usually as the symbol's second piece. See [COLOR-PALETTE.md](COLOR-PALETTE.md).

## The seam field pattern

![Seam field pattern](assets/pattern/seam-field-light.png)

The symbol's seam, repeated as continuous stepped lines. Each 24-unit cell carries the seam, and alternate rows are rotated 180° so each column becomes one unbroken line.

- **Strokes, never filled blocks.** Filled tiles would read as bricks or Tetris pieces.
- **Low contrast only.** Use Line `#DDD8CC` on light and Line Dark `#33363A` on dark. Never vermilion.
- **Use it as texture:** behind banners, slide backgrounds and section dividers. Fade it in from one side, or keep it to one region, so it never competes with text.
- **Files:** a tileable SVG unit (`seam-field-tile-*.svg`, 24 × 48 units) and full samples (`seam-field-*.svg/png`).

```css
.aw-seam-field { background: var(--aw-paper) url("seam-field-tile-light.svg") repeat; background-size: 48px 96px; }
```

## Iconography

Product and documentation icons should feel like they come from the same workshop as the symbol:

| Property | Rule |
|---|---|
| Grid | 24 × 24, with a 2-unit live-area margin |
| Stroke | 2 units, square caps, mitred joins |
| Geometry | Orthogonal first. Use 45° only where necessary. Avoid curves unless the subject requires them. |
| Fill | Outline icons by default. Use filled versions only for selected or active states. |
| Colour | Ink or Paper (current text colour). Vermilion only for a single active or highlighted icon. |
| Avoid | Gradients, perspective, skeuomorphic detail, mixed stroke weights |

Where a mature open-source icon set is needed, choose one with square caps and a 2 px stroke on a 24 px grid. Do not mix icon sets.

## Diagrams and technical illustration

Engineering on the Record means diagrams matter. They should be clear and legible on GitHub in both themes.

- **Boxes and arrows:** 1.5–2 px strokes in Ink or Paper, square corners (a radius of at most 2 px), orthogonal connectors.
- **Labels:** Archivo for names, IBM Plex Mono for identifiers, values and code.
- **One vermilion highlight** marks the thing the diagram is about (the changed component, the critical path).
- **Status in diagrams** uses the brand's status words (*Released, In development, Exploring*) as text labels, not colour alone.
- **Export:** SVG with a transparent ground, or a `<picture>` light and dark pair for GitHub.

## Imagery

- **Prefer real artefacts:** interface screenshots, terminal output, diagrams, code.
- **If photography is used:** real work environments, natural light, materials and craft. Never staged "people pointing at screens".
- **Never:** AI-generated corporate imagery, stock "technology" visuals, glowing networks, circuit boards, robots or brains.
- **Product screenshots** must show real, working software. Never mock up capabilities that do not exist yet.

## Layout

- **8 px spacing base:** 8 / 16 / 24 / 32 / 48 / 64 / 96.
- **Generous whitespace.** One idea per section or slide.
- **Left-aligned text.** Centring is reserved for covers and closing slides.
- **Rules and borders** use Line or Line Dark at 1 px, never heavy boxes.

## Product identities

AurbitWorks is the **endorsing brand**. Future products are named and introduced individually, with "by AurbitWorks" or the symbol as the endorsement.

- **Product names** are set in Archivo and use the AurbitWorks colour system, unless a product has an approved identity of its own.
- **Product marks** may extend the joinery family: other joints (dovetail, mortise and tenon, scarf, bridle) drawn with the same 24-unit grid, square corners and two-part ink-and-vermilion logic. Each product mark needs founder approval and its own small-size test.
- **Products never reuse the AurbitWorks symbol** as their own mark, and never alter it.
- **Product names and marks are created only when a product is ready** to be named publicly. The data platform's name is still to be announced.

## Concept history

| Stage | Where |
|---|---|
| Three concepts (Joint, Benchmark, Keystone) and why Joint won | [`concepts/README.md`](concepts/README.md) |
| Refinement study, pixel masters, typeface study | [`refinement/README.md`](refinement/README.md) |
