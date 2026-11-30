# AurbitWorks Logo Usage

**Status:** Approved 2026-11-30 · **Files:** [`assets/`](assets/) · **Overview:** [`assets/OVERVIEW.png`](assets/OVERVIEW.png)

![AurbitWorks asset overview](assets/OVERVIEW.png)

## The parts

| Element | What it is | Files |
|---|---|---|
| **Symbol** | The Joint: two identical blocks fitted along a stepped seam | [`assets/symbol/`](assets/symbol/) |
| **Wordmark** | `AurbitWorks` in Archivo 600, width 108, as outlines | [`assets/wordmark/`](assets/wordmark/) |
| **Logo** (primary lockup) | Symbol + wordmark, horizontal | [`assets/logo/`](assets/logo/) |
| **Logo with tagline** | Logo + "Software built to be kept." | [`assets/logo/`](assets/logo/) |

**The horizontal logo is the default.** Use the symbol on its own only where the name already appears nearby or space is square: avatars, favicons, app icons, social profile images.

## Choosing a variant

| Variant | Colours | Use on |
|---|---|---|
| `color` | Ink + Vermilion, Ink wordmark | White, Paper and other light grounds. **The default.** |
| `reverse` | Paper + Vermilion, Paper wordmark | Charcoal, `#0D1117` and other dark grounds |
| `ink` | Ink only | One-colour printing, fax, embossing, light grounds where colour isn't possible |
| `white` | White only | Photographs, coloured or busy grounds, one-colour printing on dark |

**Accessibility:** in an `<img>`, use `alt="AurbitWorks"`. If the logo is a link to the home page, use `alt="AurbitWorks home"`.

## Construction and proportions

All rules are measured against the **visible mark**, not the 24-unit grid around it.

| Rule | Value |
|---|---|
| Mark height | 1.32 × the wordmark's cap height |
| Gap between mark and wordmark | ½ × mark height |
| Mark vertical position | Centred on the wordmark's cap height |
| **Clear space (X)** | **⅓ × mark height on every side.** Built into every logo file's artboard. |
| Tagline size | 0.36 × wordmark font size, aligned to the wordmark's left edge |

```
        X
    ┌───────────────────────────────────────┐
  X │ ▇▇ ▇▇▇▇   AurbitWorks                  │ X
    │ ▇▇▇▇ ▇▇   Software built to be kept.   │
    └───────────────────────────────────────┘
        X            X = ⅓ mark height
```

## Minimum sizes

| Element | Screen | Print |
|---|---|---|
| Logo (horizontal) | **140 px** wide (mark ≈ 17 px) | 35 mm wide |
| Logo with tagline | 240 px wide | 60 mm wide |
| Symbol | **16 px** | 5 mm |

## Symbol pixel masters

At small sizes, use the master drawn for that size. Each has every edge on a whole pixel.

| Rendering size | Use | Files |
|---|---|---|
| 16–20 px | **16 px master** (2 px seam) | `aurbitworks-symbol-*-16px.svg`, `png/*-16.png`, `favicon-16.png` |
| 28–40 px | **32 px master** (3 px seam) | `aurbitworks-symbol-*-32px.svg`, `png/*-32.png`, `favicon-32.png` |
| All other sizes (21–27 px, 41 px and above) | **Primary** | `aurbitworks-symbol-*.svg`, `png/*-48/96/192/384/768.png` |

The primary SVG scales to any size. For the crispest PNGs, use multiples of 24 px.

## Placement

- **Top-left** is the preferred position on websites, documents and slides.
- Align the logo's left edge (including clear space) to the layout grid.
- Do not centre the logo in running layouts. Centring is for covers, title slides and the end of a document.

## Don'ts

| Don't | Why |
|---|---|
| Swap the colours of the two pieces, or colour both vermilion | The ink-plus-vermilion pair is the recognizable signature |
| Use vermilion for the wordmark | The accent belongs to the symbol only |
| Separate, rotate, mirror or re-space the two pieces | The joint *is* the meaning: two parts fitted to carry each other |
| Change the seam width, or round the corners | Rounding or a different seam makes it read as a toy brick or as two loose blocks |
| Add bevels, gradients, glows, shadows or 3D | The identity is flat and engineered |
| Outline the mark (strokes instead of fills) | Breaks legibility at small sizes |
| Stretch, condense or skew | Proportions are fixed |
| Retype `AurbitWorks` in a font as a stand-in for the logo | Only the outlined artwork is the logo |
| Use `aurbitworks`, `Aurbit Works` or `AURBITWORKS` as the logo | Exact spelling is `AurbitWorks`. Uppercase is a display treatment only. |
| Place the colour logo on vermilion, mid-tones or busy photographs | Use `white` or `ink` on difficult grounds, or add a solid panel |
| Lock the symbol up with other words or product names | Product lockups need their own approved artwork (see [VISUAL-IDENTITY.md](VISUAL-IDENTITY.md#product-identities)) |

## GitHub

| Use | File | Notes |
|---|---|---|
| Organization avatar | [`assets/avatar/github-avatar-dark.png`](assets/avatar/github-avatar-dark.png) (512 × 512) | Recommended. 21 % padding keeps the mark inside GitHub's circle and rounded-square crops. A light version is also provided. |
| README banner | `assets/banner/aurbitworks-banner-{light,dark}.svg` | Transparent grounds. Serve both with `<picture>` (below). |
| Repository social preview | [`assets/social/aurbitworks-social-preview.png`](assets/social/aurbitworks-social-preview.png) (1280 × 640) | Set in each repository's **Settings → Social preview** |

The README in `profile/` uses copies kept in `profile/assets/` (generated by the build), so its paths are relative to `profile/`:

```html
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/aurbitworks-banner-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/aurbitworks-banner-light.svg">
  <img alt="AurbitWorks. Software built to be kept." src="assets/aurbitworks-banner-light.svg" width="100%">
</picture>
```

## Favicons and app icons

Copy the files from `assets/favicon/` to your site's root, then:

```html
<link rel="icon" href="/favicon.ico" sizes="16x16 32x32 48x48">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
```

- `favicon.svg` uses the 16 px master, and its ink piece switches to Paper in dark mode (`prefers-color-scheme`).
- `favicon.ico` contains the 16, 32 and 48 px masters.
- `icon-192.png` and `icon-512.png` are for web app manifests.
