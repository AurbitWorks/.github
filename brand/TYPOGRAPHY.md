# AurbitWorks Typography

**Status:** Approved 2026-11-30 · **Fonts:** [`source/fonts/`](source/fonts/) (SIL Open Font License 1.1)

Two families, each with one clear job:

| Family | Job | Licence |
|---|---|---|
| **Archivo** (variable: weight 100–900, width 62–125) | Wordmark, headings, body text, interfaces, presentations | [OFL 1.1](source/fonts/OFL-Archivo.txt) |
| **IBM Plex Mono** | Code, command-line output, data, technical annotations | [OFL 1.1](source/fonts/OFL-IBMPlexMono.txt) |

Both are free for commercial use, embedding and self-hosting.

## Why Archivo

Archivo at weight 600 and **width 108** (slightly expanded) has square, sturdy proportions that match the square Joint symbol. It reads as engineered and confident without looking trendy. It was chosen from seven candidates in [`refinement/02-typeface-study.png`](refinement/02-typeface-study.png):

| Candidate | Why it was not chosen |
|---|---|
| Inter Tight | The default look of developer-tool startups |
| IBM Plex Sans | Too closely associated with IBM |
| Hanken Grotesk | Too soft and friendly |
| Schibsted Grotesk | Editorial, newspaper-like |
| Archivo 700 at width 112 | Leaned sporty or gaming |

The width axis also makes the brand's Archivo distinctive: most uses of Archivo sit at the default width of 100.

## The wordmark is artwork, not live text

The logo **`AurbitWorks`** is set in Archivo 600, width 108, tracking −0.5 %, and **converted to outlines**. Always use the files in [`assets/logo/`](assets/logo/) or [`assets/wordmark/`](assets/wordmark/). Never retype the name in a font to stand in for the logo.

## Type scale (screen)

| Style | Size / line height | Weight | Width | Tracking | Use |
|---|---|---|---|---|---|
| **Display** | 48 / 56 px | 600 | 108 | −0.5 % | Hero lines, slide titles |
| **Heading 1** | 36 / 44 px | 600 | 108 | −0.5 % | Page titles |
| **Heading 2** | 28 / 36 px | 560 | 104 | 0 | Section titles |
| **Heading 3** | 22 / 30 px | 560 | 100 | 0 | Subsections |
| **Body** | 16 / 25 px (1.55) | 400 | 100 | 0 | Paragraphs, documentation |
| **Small** | 14 / 21 px | 400 | 100 | 0 | Secondary text, captions |
| **Label** | 12 / 16 px | 600 | 100 | +6 %, uppercase | Overlines, table headers, tags |
| **Code** (Plex Mono) | 14 / 22 px | 400 | – | 0 | Code blocks, inline code, CLI |

**Presentations:** Display 60–72 pt, headings 36–44 pt, body at least 20 pt.

**Rules:**
- Sentence case for headings. Title Case is for proper names only.
- No more than three sizes on one screen or slide.
- Body text line length: 60–80 characters.
- Never use Plex Mono for headings or the wordmark.
- Never set body text in vermilion. Accent text uses Vermilion Deep (light grounds) or Vermilion Bright (dark grounds); see [COLOR-PALETTE.md](COLOR-PALETTE.md).

## Web implementation

**Self-hosting is recommended**: it adds no third-party requests and gives the same rendering everywhere. Convert the bundled TTFs to WOFF2 (for example with `fonttools ttLib.woff2 compress`) and declare the width range so `font-stretch` can reach 108 %:

```css
@font-face {
  font-family: "Archivo";
  src: url("/fonts/Archivo-Variable.woff2") format("woff2-variations");
  font-weight: 100 900;
  font-stretch: 62% 125%;
  font-display: swap;
}
@font-face {
  font-family: "IBM Plex Mono";
  src: url("/fonts/IBMPlexMono-Regular.woff2") format("woff2");
  font-weight: 400;
  font-display: swap;
}

:root {
  --aw-font-sans: "Archivo", "Helvetica Neue", Arial, system-ui, sans-serif;
  --aw-font-mono: "IBM Plex Mono", ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
}
h1, h2, .display { font-family: var(--aw-font-sans); font-weight: 600; font-stretch: 108%; letter-spacing: -0.005em; }
body             { font-family: var(--aw-font-sans); font-weight: 400; font-stretch: 100%; line-height: 1.55; }
code, pre, kbd   { font-family: var(--aw-font-mono); }
```

**Alternative: Google Fonts** (`Archivo` with the width axis, plus `IBM Plex Mono`):

```html
<link rel="stylesheet"
  href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,100..900&family=IBM+Plex+Mono:wght@400;500&display=swap">
```

**Fallbacks.** If Archivo fails to load, headings fall back to Helvetica Neue or Arial, which have no width axis. That is acceptable for live text, and the reason the logo is always artwork.

## Documents and presentations

- Install Archivo (variable) and IBM Plex Mono from [`source/fonts/`](source/fonts/) before editing brand templates.
- Applications that cannot use variable width (some office software) should use Archivo **SemiBold** for headings and **Regular** for body. The slightly narrower width is acceptable for documents.
- When sharing editable files, embed the fonts or export to PDF. The OFL permits embedding.

## GitHub

GitHub renders Markdown in its own system font stack, so brand typography appears on GitHub only through artwork: banners, the logo and the social preview. Do not try to load web fonts in READMEs.
