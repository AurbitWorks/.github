# AurbitWorks Colour Palette

**Status:** Approved 2026-11-30 · **Source of truth:** [`source/aurbit/tokens.py`](source/aurbit/tokens.py) · **Generated tokens:** [`assets/tokens/`](assets/tokens/)

The identity is **black and vermilion on warm paper**. Vermilion is the recognizable brand accent, and its strength comes from scarcity.

## Core palette

| Swatch | Token | Name | HEX | RGB | Role |
|---|---|---|---|---|---|
| ![Ink](assets/tokens/swatches/ink.svg) | `ink` | **Ink** | `#17181A` | 23 24 26 | Primary text, symbol, wordmark |
| ![Paper](assets/tokens/swatches/paper.svg) | `paper` | **Paper** | `#F4F1EA` | 244 241 234 | Primary light ground |
| ![Vermilion](assets/tokens/swatches/vermilion.svg) | `vermilion` | **Vermilion** | `#D4502A` | 212 80 42 | Brand accent (graphics only) |
| ![Charcoal](assets/tokens/swatches/charcoal.svg) | `charcoal` | **Charcoal** | `#121314` | 18 19 20 | Primary dark ground (websites, presentations) |

## Supporting palette

| Swatch | Token | Name | HEX | RGB | Role |
|---|---|---|---|---|---|
| ![](assets/tokens/swatches/vermilion-deep.svg) | `vermilion-deep` | **Vermilion Deep** | `#B5431F` | 181 67 31 | Accent **text and links** on light grounds |
| ![](assets/tokens/swatches/vermilion-bright.svg) | `vermilion-bright` | **Vermilion Bright** | `#E5693F` | 229 105 63 | Accent **text and links** on dark grounds |
| ![](assets/tokens/swatches/graphite.svg) | `graphite` | **Graphite** | `#2A2C30` | 42 44 48 | Raised dark surfaces, cards and code blocks on dark |
| ![](assets/tokens/swatches/muted.svg) | `muted` | **Muted** | `#5E6166` | 94 97 102 | Secondary text on light grounds |
| ![](assets/tokens/swatches/stone.svg) | `stone` | **Stone** | `#A3A6AB` | 163 166 171 | Secondary text on dark grounds |
| ![](assets/tokens/swatches/line.svg) | `line` | **Line** | `#DDD8CC` | 221 216 204 | Rules, borders, pattern on light (decorative) |
| ![](assets/tokens/swatches/line-dark.svg) | `line-dark` | **Line Dark** | `#33363A` | 51 54 58 | Rules, borders, pattern on dark (decorative) |

> Swatches are display aids. The HEX values are authoritative.

## The vermilion rules

1. **Vermilion `#D4502A` is for graphics only.** That means the symbol's accent piece, a single highlight bar or icon, or a chart's highlighted series. It must **never be used for text** on white, Paper or Charcoal (4.22 : 1, 3.74 : 1 and 4.41 : 1 are all below the 4.5 : 1 AA minimum).
2. **For orange text or links**, use **Vermilion Deep `#B5431F`** on light grounds and **Vermilion Bright `#E5693F`** on dark grounds.
3. **One vermilion element per composition** wherever possible. In logo lockups, that element is the symbol.
4. **Never fill large areas with vermilion** (backgrounds, full-bleed panels). It would stop being an accent.
5. **Never use vermilion for error states** in product interfaces. Use a separate, functional red so that brand and error signals don't collide.

## Proportion guide

| Ground | Approximate share of a typical layout |
|---|---|
| Paper or Charcoal (ground) | 70–80 % |
| Ink or Paper (type and symbol) | 15–25 % |
| Muted or Stone, Line (secondary) | 5–10 % |
| **Vermilion (accent)** | **≤ 2 %** |

## Light and dark themes

| Semantic role | Light | Dark |
|---|---|---|
| Background | Paper `#F4F1EA` (or white in product UI) | Charcoal `#121314` |
| Surface | White `#FFFFFF` | Graphite `#2A2C30` |
| Text | Ink `#17181A` | Paper `#F4F1EA` |
| Secondary text | Muted `#5E6166` | Stone `#A3A6AB` |
| Accent text and links | Vermilion Deep `#B5431F` | Vermilion Bright `#E5693F` |
| Accent graphics | Vermilion `#D4502A` | Vermilion `#D4502A` |
| Rules and borders | Line `#DDD8CC` | Line Dark `#33363A` |

**On GitHub,** brand artwork has a **transparent** ground and sits directly on GitHub's own `#FFFFFF` or `#0D1117`. Charcoal is for brand-owned surfaces: websites, presentations and the social preview.

## Contrast (WCAG 2.x)

The full generated matrix is in [`assets/tokens/contrast-matrix.md`](assets/tokens/contrast-matrix.md). The key pairs:

| Pair | Ratio | Rating |
|---|---|---|
| Ink on Paper | 15.75 : 1 | AA / AAA text |
| Ink on white | 17.77 : 1 | AA / AAA text |
| Paper on Charcoal | 16.49 : 1 | AA / AAA text |
| Muted on Paper | 5.51 : 1 | AA text |
| Stone on Charcoal | 7.62 : 1 | AA / AAA text |
| Vermilion Deep on white / Paper | 5.54 / 4.92 : 1 | AA text |
| Vermilion Bright on Charcoal / GitHub dark | 5.69 / 5.79 : 1 | AA text |
| Vermilion on white / Paper / Charcoal | 4.22 / 3.74 / 4.41 : 1 | Graphics only (≥ 3 : 1) |
| Paper / Stone on Graphite | 12.40 / 5.73 : 1 | AA text |

Combinations to avoid: Muted on dark (2.99 : 1), Stone on light (2.16–2.44 : 1), Vermilion Deep on dark (3.35 : 1), Vermilion Bright on Paper (2.90 : 1).

## Using the tokens

**CSS:** import [`assets/tokens/aurbitworks-tokens.css`](assets/tokens/aurbitworks-tokens.css). It defines raw tokens (`--aw-ink`, `--aw-vermilion` …) and semantic roles (`--aw-bg`, `--aw-fg`, `--aw-accent-text` …) that switch with `prefers-color-scheme` or `data-theme="dark"`.

```css
@import "brand/assets/tokens/aurbitworks-tokens.css";
body { background: var(--aw-bg); color: var(--aw-fg); font-family: var(--aw-font-sans); }
a    { color: var(--aw-accent-text); }
```

**JSON:** [`assets/tokens/aurbitworks-tokens.json`](assets/tokens/aurbitworks-tokens.json) follows the Design Tokens Community Group format, for design tools and code generators.

## Print

The palette is defined for screens (sRGB). For print, have your printer match these HEX values. Vermilion is closest to a warm Pantone orange-red. **Approve a physical proof** before production, because CMYK conversions vary by stock and press. No official CMYK or Pantone values have been approved yet.

## Changing a colour

Edit `source/aurbit/tokens.py`, run `source/build_assets.py`, check the regenerated contrast matrix, then update this document. Any colour change requires founder approval.
