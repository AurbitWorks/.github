# AurbitWorks Asset Index

**Status:** Approved 2026-11-30 · Every file in `assets/` is **generated** by [`source/build_assets.py`](source/build_assets.py). Do not hand-edit generated files; change the source and rebuild.

## Folder structure

```
.github/
├── profile/
│   ├── README.md                      ← organization profile README
│   └── assets/                        ← copies used by the README (generated)
│       ├── aurbitworks-banner-light.svg
│       ├── aurbitworks-banner-dark.svg
│       ├── aurbitworks-symbol-ink-32px.svg
│       └── aurbitworks-symbol-white-32px.svg
└── brand/
    ├── BRAND-GUIDELINES.md            ← start here
    ├── BRAND-STRATEGY.md
    ├── VISUAL-IDENTITY.md
    ├── LOGO-USAGE.md
    ├── COLOR-PALETTE.md
    ├── TYPOGRAPHY.md
    ├── ASSET-INDEX.md                 ← this file
    ├── assets/                        ← final, generated brand assets
    │   ├── OVERVIEW.png
    │   ├── logo/  symbol/  wordmark/  avatar/  favicon/
    │   ├── banner/  social/  pattern/  tokens/
    ├── source/                        ← editable source and generators
    │   ├── build_assets.py            ← rebuilds everything in assets/ and profile/assets/
    │   ├── preview_readme.py          ← light/dark README previews + link check
    │   ├── aurbit/geometry.py         ← the symbol's geometry and pixel masters
    │   ├── aurbit/tokens.py           ← colours, wordmark and lockup proportions
    │   ├── aurbit/typeset.py          ← text-to-outline (HarfBuzz + fontTools)
    │   ├── fonts/                     ← Archivo, IBM Plex Mono + OFL licences
    │   ├── requirements.txt
    │   └── archive/                   ← exploration scripts (Phases 3 and 3B), kept for the record
    ├── previews/                      ← README previews (light, dark)
    ├── concepts/                      ← Phase 3: three concepts (archive)
    └── refinement/                    ← Phase 3B: refinement study (archive)
```

## Logo: `assets/logo/`

The horizontal lockup. Clear space (⅓ of the mark's height) is built into each artboard. Each comes as SVG (editable, 517.56 wide) and PNG (transparent, 2070 px wide).

| File | Use on |
|---|---|
| `aurbitworks-logo-color.svg/png` | Light grounds. **Default.** |
| `aurbitworks-logo-reverse.svg/png` | Dark grounds |
| `aurbitworks-logo-ink.svg/png` | One-colour, light grounds |
| `aurbitworks-logo-white.svg/png` | One-colour, dark, coloured or photographic grounds |
| `aurbitworks-logo-tagline-{color,reverse,ink,white}.svg/png` | Same, with "Software built to be kept." (2070 × 557 px) |

## Symbol: `assets/symbol/`

| File | What |
|---|---|
| `aurbitworks-symbol-{color,reverse,ink,white}.svg` | Primary master, 24-unit grid with margin, scales to any size |
| `aurbitworks-symbol-{variant}-32px.svg` | 32 px pixel master: use at 28–40 px |
| `aurbitworks-symbol-{variant}-16px.svg` | 16 px pixel master: use at 16–20 px |
| `png/aurbitworks-symbol-{variant}-{16,32,48,96,192,384,768}.png` | Transparent PNGs. 16 and 32 use their masters; the rest are multiples of 24 for whole-pixel edges. |

## Wordmark: `assets/wordmark/`

| File | What |
|---|---|
| `aurbitworks-wordmark-{ink,reverse,white}.svg/png` | `AurbitWorks` alone, for use where the symbol already appears nearby |
| `aurbitworks-wordmark-uppercase-{ink,reverse,white}.svg` | `AURBITWORKS`: display treatment only, **never the logo** |

## GitHub and web

| File | Size | Use |
|---|---|---|
| `avatar/github-avatar-dark.png` | 512 × 512 | **Organization avatar (recommended)** |
| `avatar/github-avatar-light.png` | 512 × 512 | Alternative avatar, light |
| `avatar/github-avatar-{dark,light}.svg` | vector | Source for other platforms' avatars |
| `banner/aurbitworks-banner-{light,dark}.svg` | 1280 × 320 | README banner (transparent; one file per theme) |
| `banner/aurbitworks-banner-{light,dark}.png` | 2560 × 640 | Raster fallback for platforms that do not accept SVG |
| `social/aurbitworks-social-preview.png` | 1280 × 640 | Repository social preview, link cards |
| `favicon/favicon.ico` | 16, 32, 48 | Classic favicon; each size from its own pixel master |
| `favicon/favicon.svg` | 16 grid | Modern favicon; switches to Paper ink in dark mode |
| `favicon/favicon-{16,32,48}.png` | – | Individual favicon sizes |
| `favicon/apple-touch-icon.png` | 180 × 180 | iOS home screen |
| `favicon/icon-{192,512}.png` | – | Web app manifest icons |

## Pattern: `assets/pattern/`

| File | What |
|---|---|
| `seam-field-tile-{light,dark}.svg` | Tileable unit (48 × 96 px at 1×), transparent, for CSS backgrounds |
| `seam-field-{light,dark}.svg/png` | 1920 × 1080 samples on Paper or Charcoal (slides, wallpapers) |

## Tokens: `assets/tokens/`

| File | What |
|---|---|
| `aurbitworks-tokens.css` | CSS custom properties: raw colours, fonts, semantic light and dark roles |
| `aurbitworks-tokens.json` | Design Tokens Community Group format |
| `contrast-matrix.md` | Generated WCAG contrast ratios for every foreground and ground |
| `swatches/*.svg` | 24 px colour swatches used in the documentation |

## Rebuilding

```bash
python3 -m venv .venv
.venv/bin/pip install -r brand/source/requirements.txt
.venv/bin/python -I brand/source/build_assets.py           # regenerate brand/assets and profile/assets
.venv/bin/python -I brand/source/preview_readme.py profile/README.md   # previews + link check
```

`build_assets.py` deletes and regenerates `brand/assets/` completely, then refreshes the four README copies in `profile/assets/`. Never place hand-made files in `brand/assets/`. The previewer needs Google Chrome or Chromium, and downloads GitHub's MIT-licensed `github-markdown-css` once into `source/.cache/` (git-ignored).

**Reproducibility:** fonts are bundled, package versions are pinned in `requirements.txt`, and the geometry is defined in code. The same inputs produce the same artwork.

## Licences

- **Archivo** and **IBM Plex Mono**: SIL Open Font License 1.1 (see `source/fonts/`).
- **AurbitWorks name, logo, symbol and brand artwork** identify AurbitWorks. Use them only to refer to AurbitWorks, following these guidelines. (A formal copyright and trademark notice will be added once the legal entity details are confirmed.)
