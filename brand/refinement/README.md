# Phase 3B: Refined Joint identity (for approval)

> **Status: approved by the founder on 2026-11-30.** Kept as the record of the refinement. Final assets are in [`../assets/`](../assets/).
> The complete asset package is produced only after approval. Files in `preview/` are previews, not final assets.

| Board | Contents |
|---|---|
| `01-symbol-study.png` | Seam width and lap depth variants at true 16/24/32/48 px, plus the 16 px master |
| `02-typeface-study.png` | `AurbitWorks` set in seven open-licence sans-serifs |
| `03-refined-symbol-wordmark.png` | Construction, pixel masters, size test, lockups, tagline lockup, clear space |
| `04-refined-colour-type-applications.png` | Colour tokens with contrast, type specimen, avatar, favicon, pattern, README banner |

## Decisions and trade-offs

### Symbol
- **Kept the Phase 3 geometry, as you asked.** The mark is an 18 × 18-unit square on a 24-unit grid. A seam steps on the thirds (x = 9 and 15) and crosses at the exact centre. The two pieces are identical, each rotated 180° from the other.
- **Fixed a construction bug.** In Phase 3, the seam-cutting step also shrank the outer edges by 1 unit, so the drawn mark was 16 units instead of 18. Now only the seam is cut. The mark is slightly larger, and all ratios (thirds, clear space, lockup proportions, avatar padding) now match the artwork.
- **Seam width stays at 2 units (11% of the mark).**
  - At 3 units, large sizes read as two loose blocks, which is the opposite of "intentional construction".
  - At 1.5 units, the seam blurs at every size.
- **Lap depth is unchanged.** A deeper (8-unit) or shallower (4-unit) overlap made the relationship between the pieces no clearer.
- **No toy-brick or LEGO cues.** Corners are sharp, with no studs, bevels or rounding. The pattern uses stroked seam lines, never stacked blocks.
- **"L7" reading.** The independent review rated the residual risk as acceptable. In monochrome the mark reads as one fitted object. In colour, the wordmark beside it carries the reading.

### Pixel masters (optical sizing)
No single geometry can land on whole pixels at 16, 24, 32 and 48 px, so there are three masters. Each is verified by script to have every edge on a whole pixel and to keep the 180° identical-piece construction.

| Master | Used at | Mark | Seam | Seam share |
|---|---|---|---|---|
| Primary (24-grid) | 24, 48 px and above; all vector use | 18 u | 2 u | 11.1% |
| 32 px master | 28–40 px (small avatars, 32 px favicon) | 25 px | 3 px | 12.0% |
| 16 px master | 16–20 px (favicon, tabs) | 14 px | 2 px | 14.3% |

The smaller masters have a slightly heavier seam so it stays visible at small sizes.

### Wordmark
- **Typeface:** Archivo, weight 600, width 108, tracking −0.5%. It was chosen from seven candidates:
  - Inter Tight read as a generic developer-tool startup.
  - IBM Plex Sans borrows IBM's identity.
  - Hanken Grotesk was too soft.
  - Schibsted Grotesk felt like a newspaper.
  - Archivo at weight 700 and width 112 leaned sporty or gaming.
- **Spelling:** always `AurbitWorks`. `AURBITWORKS` is allowed only as a graphic or display treatment, never as the logo.
- **Lockup rules** are measured against the **visible mark**:
  - Mark height = 1.32 × cap height.
  - Gap between mark and wordmark = ½ mark height.
  - Clear space ≥ X on all sides, where X = ⅓ mark height.
  - Minimum lockup width: 120 px on screen, 30 mm in print. Minimum symbol size: 16 px.
  - *Superseded:* exact measurement later showed that 120 px puts the mark below 16 px. The final minimum is **140 px / 35 mm**; see [`LOGO-USAGE.md`](../LOGO-USAGE.md).
- **The logo is always outlined paths**, so it never depends on Archivo being installed. Archivo's fallback fonts can't reproduce width 108, which only matters for live headings, never the logo.

### Colour
- **Brand palette:** Ink `#17181A`, Paper `#F4F1EA`, Vermilion `#D4502A`, and Charcoal `#121314` for dark grounds.
- **Vermilion is for graphics only** (the symbol's accent piece, one highlight per composition). Its contrast is 4.2:1 on white and 3.7:1 on Paper, which is below the AA text minimum.
- **Text accents use separate tokens:**
  - Vermilion Deep `#B5431F` on light grounds: 5.5:1 on white, 4.9:1 on Paper.
  - Vermilion Bright `#E5693F` on dark grounds: 5.7:1 on Charcoal, 5.8:1 on `#0d1117`.
- **Secondary text:**
  - Muted `#5E6166` on light: 5.5:1 on Paper.
  - Stone `#A3A6AB` on dark: 7.6:1 on Charcoal.

### GitHub banner
- **Two SVG files** (`banner-light.svg`, `banner-dark.svg`) with transparent grounds. They are served through `<picture>` + `prefers-color-scheme`, so the banner sits on GitHub's own background in either theme with no mismatched box.
- **All text is outlined**, because SVGs loaded through `<img>` cannot load web fonts.

## Review trail
- **UI Designer, first review:** ranked Joint first and named the issues that this phase fixes (seam smearing at 16 px, accent tokens, muted contrast on dark, banner grounds).
- **UI Designer, second review:** found the 16-versus-18-unit construction bug, a 32 px inconsistency (the 16 px master was being used at 32 px) and the banner's theme handling. All three are fixed above.
