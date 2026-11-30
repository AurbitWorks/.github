# AurbitWorks brand source

Editable source for every AurbitWorks brand asset. The geometry, colours and type are defined here in code, and `build_assets.py` regenerates the artwork from them.

| File | What it defines |
|---|---|
| `aurbit/geometry.py` | The Joint symbol: primary 24-grid master, 32 px and 16 px pixel masters, and the seam-field pattern |
| `aurbit/tokens.py` | Colour tokens, wordmark and tagline settings, lockup proportions, contrast maths |
| `aurbit/typeset.py` | Converts text to SVG outlines (HarfBuzz shaping, fontTools outlines) |
| `build_assets.py` | Builds `brand/assets/**` and the README copies in `profile/assets/` |
| `preview_readme.py` | Renders a README in GitHub's light and dark styles and checks every link and image |
| `fonts/` | Archivo (variable) and IBM Plex Mono, with their OFL licences |
| `archive/` | Exploration scripts from Phases 3 and 3B. Kept for the record; they use `/tmp` paths and are not maintained. |

## Rebuild

```bash
python3 -m venv .venv
.venv/bin/pip install -r brand/source/requirements.txt
.venv/bin/python -I brand/source/build_assets.py
.venv/bin/python -I brand/source/preview_readme.py profile/README.md
```

## Editing the vector artwork by hand

The SVGs in `brand/assets/` are plain, flat paths with no fonts, effects or transforms beyond translation, so they open cleanly in Figma, Illustrator, Inkscape or Affinity. If you change artwork by hand, **port the change back into `geometry.py` or `tokens.py`**. Otherwise the next rebuild will overwrite it.

## Changing the brand

Changes to the symbol, colours, typography or lockup proportions need founder approval. Update the source, rebuild, check `assets/tokens/contrast-matrix.md` and the README previews, update the brand documents, and record the decision in `BRAND-STRATEGY.md`.
