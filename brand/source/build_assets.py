#!/usr/bin/env python3
"""Build the complete AurbitWorks brand asset package from source.

    python -m venv .venv && .venv/bin/pip install -r brand/source/requirements.txt
    .venv/bin/python -I brand/source/build_assets.py

Writes brand/assets/** and the README copies in profile/assets/.
Everything is generated from aurbit/geometry.py, aurbit/tokens.py and the bundled
OFL fonts, so the output is reproducible. Do not hand-edit generated files.
"""
import io
import json
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import cairosvg                                   # noqa: E402
from PIL import Image                             # noqa: E402
from aurbit import tokens as T                    # noqa: E402
from aurbit.geometry import MASTERS, symbol_paths, seam_field   # noqa: E402
from aurbit.typeset import text_path              # noqa: E402

BRAND = os.path.dirname(HERE)
REPO = os.path.dirname(BRAND)
ASSETS = os.path.join(BRAND, "assets")
PROFILE_ASSETS = os.path.join(REPO, "profile", "assets")
C = T.HEX

WRITTEN = []


# ------------------------------------------------------------------ io helpers
def write_text(rel, data):
    path = os.path.join(ASSETS, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(data)
    WRITTEN.append(path)
    return path


def svg_png(svg, width=None, height=None, scale=None):
    kw = {}
    if width:
        kw["output_width"] = width
    if height:
        kw["output_height"] = height
    if scale:
        kw["scale"] = scale
    return Image.open(io.BytesIO(cairosvg.svg2png(bytestring=svg.encode(), **kw))).convert("RGBA")


def write_png(rel, img):
    path = os.path.join(ASSETS, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    img.save(path, optimize=True)
    WRITTEN.append(path)
    return path


def svg_doc(w, h, body, title="AurbitWorks", vb=None, width=None, height=None, extra_defs=""):
    vb = vb or f"0 0 {fmt(w)} {fmt(h)}"
    width = width if width is not None else w
    height = height if height is not None else h
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" width="{fmt(width)}" height="{fmt(height)}" '
            f'role="img" aria-label="{title}"><title>{title}</title>{extra_defs}{body}</svg>\n')


def fmt(v):
    return (f"{v:.2f}").rstrip("0").rstrip(".") if isinstance(v, float) else str(v)


# ------------------------------------------------------------------ building blocks
def mark(x, y, h, ink, acc, master="primary"):
    di, da = symbol_paths(master, x, y, h)
    return f'<path fill="{ink}" d="{di}"/><path fill="{acc}" d="{da}"/>'


def word(spec, size, x, base, fill):
    d, w, cap = text_path(spec["text"], spec["font"], size, spec["variations"], spec["tracking"])
    return f'<path fill="{fill}" transform="translate({x:.2f} {base:.2f})" d="{d}"/>', w, cap


def lockup_body(size, ink, acc, word_fill, tagline_fill=None):
    """Horizontal lockup with the wordmark baseline at y=0. Returns (svg, x0, y0, x1, y1, mark_h)."""
    _, ww, cap = text_path(T.WORDMARK["text"], T.WORDMARK["font"], size, T.WORDMARK["variations"], T.WORDMARK["tracking"])
    h = cap * T.MARK_TO_CAP
    top = -cap / 2 - h / 2
    gap = h * T.GAP_TO_MARK
    body = mark(0, top, h, ink, acc)
    wsvg, _, _ = word(T.WORDMARK, size, h + gap, 0, word_fill)
    body += wsvg
    x1, y1 = h + gap + ww, top + h
    if tagline_fill:
        ts = size * T.TAGLINE_TO_SIZE
        tb = ts * T.TAGLINE_BASELINE
        tsvg, tw, _ = word(T.TAGLINE, ts, h + gap, tb, tagline_fill)
        body += tsvg
        x1 = max(x1, h + gap + tw)
        y1 = max(y1, tb + ts * 0.25)
    return body, 0.0, top, x1, y1, h


def lockup_svg(ink, acc, word_fill, tagline_fill=None, size=64.0, title="AurbitWorks"):
    body, x0, y0, x1, y1, h = lockup_body(size, ink, acc, word_fill, tagline_fill)
    X = h * T.CLEAR_TO_MARK                       # clear space is built into the artboard
    W, H = (x1 - x0) + 2 * X, (y1 - y0) + 2 * X
    return svg_doc(W, H, f'<g transform="translate({X - x0:.2f} {X - y0:.2f})">{body}</g>', title=title)


def wordmark_svg(spec, fill, size=64.0):
    d, w, cap = text_path(spec["text"], spec["font"], size, spec["variations"], spec["tracking"])
    pad = cap * 0.5
    W, H = w + 2 * pad, cap + 2 * pad
    return svg_doc(W, H, f'<path fill="{fill}" transform="translate({pad:.2f} {pad + cap:.2f})" d="{d}"/>', title="AurbitWorks")


def symbol_svg(master, ink, acc, title="AurbitWorks symbol", display=None):
    """Symbol on its master's full grid (margin included), in grid units."""
    g = MASTERS[master]["grid"]
    di, da = symbol_paths(master)
    size = display or g * (10 if master == "primary" else 1)
    return svg_doc(g, g, f'<path fill="{ink}" d="{di}"/><path fill="{acc}" d="{da}"/>', title=title, width=size, height=size)


def tile_svg(px, bg, ink, acc, pad_ratio=None, radius=0.0, master=None):
    """Square icon: background tile + mark. pad_ratio=None uses the master's own margin."""
    master = master or ("primary" if pad_ratio is not None else "m16")
    bgr = (f'<rect width="{px}" height="{px}" rx="{radius}" fill="{bg}"/>' if bg else "")
    if pad_ratio is None:
        k = MASTERS[master]
        g = k["grid"]
        x0, y0, x1, _ = k["box"]
        s = px / g
        body = mark(x0 * s, y0 * s, (x1 - x0) * s, ink, acc, master)
    else:
        pad = px * pad_ratio
        body = mark(pad, pad, px - 2 * pad, ink, acc, master)
    return svg_doc(px, px, bgr + body)


# ------------------------------------------------------------------ pattern / banner / social
def seam_paths(x, y, w, h, unit, stroke, colour, ramp=False, opacity=1.0):
    out = []
    for d, frac in seam_field(x, y, w, h, unit, ramp):
        out.append(f'<path d="{d}" fill="none" stroke="{colour}" stroke-width="{stroke}" '
                   f'stroke-linejoin="miter" stroke-opacity="{opacity * frac:.2f}"/>')
    return "".join(out)


def banner_svg(mode):
    W, H = 1280, 320
    ink = C["ink"] if mode == "light" else C["paper"]
    sub = C["muted"] if mode == "light" else C["stone"]
    pat = C["line"] if mode == "light" else C["line_dark"]
    defs = f'<defs><clipPath id="aw-banner-clip"><rect x="760" y="0" width="{W - 760}" height="{H}"/></clipPath></defs>'
    body = f'<g clip-path="url(#aw-banner-clip)">{seam_paths(760, -8, W - 760, H + 16, 64, 1.5, pat, ramp=True)}</g>'
    lk, *_ = lockup_body(68, ink, C["vermilion"], ink)
    body += f'<g transform="translate(96 160)">{lk}</g>'
    tsvg, _, _ = word(T.TAGLINE, 28, 96, 228, sub)
    body += tsvg
    return svg_doc(W, H, body, title="AurbitWorks. Software built to be kept.", extra_defs=defs)


def social_svg():
    W, H = 1280, 640
    defs = f'<defs><clipPath id="aw-social-clip"><rect x="700" y="0" width="{W - 700}" height="{H}"/></clipPath></defs>'
    body = f'<rect width="{W}" height="{H}" fill="{C["charcoal"]}"/>'
    body += f'<g clip-path="url(#aw-social-clip)">{seam_paths(700, -16, W - 700, H + 32, 80, 2, C["line_dark"], ramp=True)}</g>'
    lk, *_ = lockup_body(76, C["paper"], C["vermilion"], C["paper"])
    body += f'<g transform="translate(110 300)">{lk}</g>'
    tsvg, _, _ = word(T.TAGLINE, 32, 110, 376, C["stone"])
    body += tsvg
    p, _, _ = text_path(T.PHILOSOPHY, "archivo", 22, {"wght": 420, "wdth": 100})
    body += f'<path fill="{C["stone"]}" fill-opacity="0.7" transform="translate(110 540)" d="{p}"/>'
    return svg_doc(W, H, body, title="AurbitWorks. Software built to be kept.", extra_defs=defs)


def pattern_tile_svg(colour, stroke_units=0.75):
    """Tileable unit: 24 x 48 grid units (one cell wide, two rows tall)."""
    d = "M9 0 L9 12 L15 12 L15 24 L15 36 L9 36 L9 48"
    body = f'<path d="{d}" fill="none" stroke="{colour}" stroke-width="{stroke_units}" stroke-linejoin="miter"/>'
    return svg_doc(24, 48, body, title="AurbitWorks seam field pattern tile", width=48, height=96)


def pattern_sample_svg(bg, colour, W=1920, H=1080, unit=64, stroke=1.5):
    body = f'<rect width="{W}" height="{H}" fill="{bg}"/>' + seam_paths(0, 0, W, H, unit, stroke, colour)
    return svg_doc(W, H, body, title="AurbitWorks seam field pattern")


# ------------------------------------------------------------------ tokens
def tokens_css():
    lines = ["/* AurbitWorks design tokens. Generated by brand/source/build_assets.py; do not edit by hand. */",
             ":root {"]
    for k, (hx, name, role) in T.COLORS.items():
        lines.append(f"  --aw-{k.replace('_', '-')}: {hx}; /* {name}: {role} */")
    lines += [
        "",
        "  --aw-font-sans: \"Archivo\", \"Helvetica Neue\", Arial, system-ui, sans-serif;",
        "  --aw-font-mono: \"IBM Plex Mono\", ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;",
        "",
        "  /* Semantic roles: light theme (default) */",
        "  --aw-bg: var(--aw-paper);",
        "  --aw-surface: #FFFFFF;",
        "  --aw-fg: var(--aw-ink);",
        "  --aw-fg-muted: var(--aw-muted);",
        "  --aw-accent: var(--aw-vermilion);            /* graphics only */",
        "  --aw-accent-text: var(--aw-vermilion-deep);  /* text and links */",
        "  --aw-rule: var(--aw-line);",
        "}",
        "",
        "@media (prefers-color-scheme: dark) {",
        "  :root:not([data-theme=\"light\"]) {",
        "    --aw-bg: var(--aw-charcoal);",
        "    --aw-surface: var(--aw-graphite);",
        "    --aw-fg: var(--aw-paper);",
        "    --aw-fg-muted: var(--aw-stone);",
        "    --aw-accent-text: var(--aw-vermilion-bright);",
        "    --aw-rule: var(--aw-line-dark);",
        "  }",
        "}",
        "",
        ":root[data-theme=\"dark\"] {",
        "  --aw-bg: var(--aw-charcoal);",
        "  --aw-surface: var(--aw-graphite);",
        "  --aw-fg: var(--aw-paper);",
        "  --aw-fg-muted: var(--aw-stone);",
        "  --aw-accent-text: var(--aw-vermilion-bright);",
        "  --aw-rule: var(--aw-line-dark);",
        "}",
        "",
    ]
    return "\n".join(lines)


def tokens_json():
    data = {
        "$description": "AurbitWorks design tokens. Generated by brand/source/build_assets.py.",
        "color": {k: {"$type": "color", "$value": hx, "$description": f"{name}: {role}"} for k, (hx, name, role) in T.COLORS.items()},
        "font": {
            "sans": {"$type": "fontFamily", "$value": ["Archivo", "Helvetica Neue", "Arial", "system-ui", "sans-serif"]},
            "mono": {"$type": "fontFamily", "$value": ["IBM Plex Mono", "ui-monospace", "SFMono-Regular", "Menlo", "Consolas", "monospace"]},
        },
        "wordmark": {"text": T.WORDMARK["text"], "font": "Archivo", "weight": 600, "width": 108, "tracking": "-0.5%"},
        "lockup": {"markToCapHeight": T.MARK_TO_CAP, "gapToMark": T.GAP_TO_MARK, "clearSpaceToMark": round(T.CLEAR_TO_MARK, 4)},
    }
    return json.dumps(data, indent=2) + "\n"


def contrast_md():
    keys = ["ink", "paper", "vermilion", "vermilion_deep", "vermilion_bright", "charcoal", "graphite", "muted", "stone"]
    grounds = [("White", "#FFFFFF"), ("Paper", C["paper"]), ("Charcoal", C["charcoal"]), ("Graphite", C["graphite"]), ("GitHub dark", T.GITHUB["dark"])]
    out = ["<!-- Generated by brand/source/build_assets.py. Do not edit by hand. -->",
           "# Contrast matrix", "",
           "WCAG 2.x contrast ratios. **AA text** needs ≥ 4.5:1 (≥ 3:1 for large text ≥ 24 px, or ≥ 18.66 px bold). "
           "**Graphics** (icons, the symbol, UI boundaries) need ≥ 3:1.", "",
           "| Foreground ↓ / Ground → | " + " | ".join(f"{n} `{h}`" for n, h in grounds) + " |",
           "|---|" + "---|" * len(grounds)]
    for k in keys:
        hx = C[k]
        cells = []
        for _, g in grounds:
            r = T.contrast(hx, g)
            if r < 1.2:
                cells.append("–")
                continue
            tag = "AA" if r >= 4.5 else ("large/graphics" if r >= 3 else "fail")
            cells.append(f"{r:.2f} {tag}")
        out.append(f"| {T.COLORS[k][1]} `{hx}` | " + " | ".join(cells) + " |")
    return "\n".join(out) + "\n"


# ------------------------------------------------------------------ main
def build():
    if os.path.isdir(ASSETS):
        shutil.rmtree(ASSETS)            # assets are fully generated; rebuild from scratch
    os.makedirs(ASSETS)

    ink, paper, verm = C["ink"], C["paper"], C["vermilion"]
    VARIANTS = {   # name: (mark ink, mark accent, word fill, tagline fill)
        "color": (ink, verm, ink, C["muted"]),
        "reverse": (paper, verm, paper, C["stone"]),
        "ink": (ink, ink, ink, ink),
        "white": ("#FFFFFF", "#FFFFFF", "#FFFFFF", "#FFFFFF"),
    }

    # logo (horizontal lockup), with and without tagline
    for v, (mi, ma, wf, tf) in VARIANTS.items():
        s = lockup_svg(mi, ma, wf)
        write_text(f"logo/aurbitworks-logo-{v}.svg", s)
        write_png(f"logo/aurbitworks-logo-{v}.png", svg_png(s, scale=4))
        st = lockup_svg(mi, ma, wf, tf, title="AurbitWorks. Software built to be kept.")
        write_text(f"logo/aurbitworks-logo-tagline-{v}.svg", st)
        write_png(f"logo/aurbitworks-logo-tagline-{v}.png", svg_png(st, scale=4))

    # symbol: primary (vector) + pixel masters
    for v, (mi, ma, _, _) in VARIANTS.items():
        s = symbol_svg("primary", mi, ma)
        write_text(f"symbol/aurbitworks-symbol-{v}.svg", s)
        for px in (48, 96, 192, 384, 768):          # multiples of 24: every edge on a whole pixel
            write_png(f"symbol/png/aurbitworks-symbol-{v}-{px}.png", svg_png(s, width=px, height=px))
        for m, px in (("m32", 32), ("m16", 16)):
            sm = symbol_svg(m, mi, ma, display=px)
            write_text(f"symbol/aurbitworks-symbol-{v}-{px}px.svg", sm)
            write_png(f"symbol/png/aurbitworks-symbol-{v}-{px}.png", svg_png(sm, width=px, height=px))

    # wordmark only
    for v, fill in (("ink", ink), ("reverse", paper), ("white", "#FFFFFF")):
        write_text(f"wordmark/aurbitworks-wordmark-{v}.svg", wordmark_svg(T.WORDMARK, fill))
        write_text(f"wordmark/aurbitworks-wordmark-uppercase-{v}.svg", wordmark_svg(T.WORDMARK_UPPER, fill))
        write_png(f"wordmark/aurbitworks-wordmark-{v}.png", svg_png(wordmark_svg(T.WORDMARK, fill), scale=4))

    # GitHub avatar: 21% padding keeps the square inside a circle crop
    for v, bg, mi in (("dark", C["charcoal"], paper), ("light", paper, ink)):
        s = tile_svg(512, bg, mi, verm, pad_ratio=0.21)
        write_text(f"avatar/github-avatar-{v}.svg", s)
        write_png(f"avatar/github-avatar-{v}.png", svg_png(s, width=512, height=512))

    # favicons
    fav_svg = (svg_doc(16, 16,
               f'<path class="aw-ink" fill="{ink}" d="{symbol_paths("m16")[0]}"/>'
               f'<path fill="{verm}" d="{symbol_paths("m16")[1]}"/>',
               extra_defs=f'<style>@media (prefers-color-scheme: dark) {{ .aw-ink {{ fill: {paper}; }} }}</style>'))
    write_text("favicon/favicon.svg", fav_svg)
    f16 = svg_png(tile_svg(16, paper, ink, verm, master="m16"), width=16, height=16)
    f32 = svg_png(tile_svg(32, paper, ink, verm, master="m32"), width=32, height=32)
    f48 = svg_png(tile_svg(48, paper, ink, verm, master="primary"), width=48, height=48)
    write_png("favicon/favicon-16.png", f16)
    write_png("favicon/favicon-32.png", f32)
    write_png("favicon/favicon-48.png", f48)
    ico = os.path.join(ASSETS, "favicon/favicon.ico")
    f48.save(ico, format="ICO", sizes=[(16, 16), (32, 32), (48, 48)], append_images=[f16, f32])
    WRITTEN.append(ico)
    for name, px in (("apple-touch-icon", 180), ("icon-192", 192), ("icon-512", 512)):
        write_png(f"favicon/{name}.png", svg_png(tile_svg(px, paper, ink, verm, pad_ratio=0.2), width=px, height=px))

    # README banners (transparent; one file per GitHub theme)
    for mode in ("light", "dark"):
        s = banner_svg(mode)
        write_text(f"banner/aurbitworks-banner-{mode}.svg", s)
        write_png(f"banner/aurbitworks-banner-{mode}.png", svg_png(s, width=2560, height=640))

    # social preview (repository / link cards)
    s = social_svg()
    write_text("social/aurbitworks-social-preview.svg", s)
    write_png("social/aurbitworks-social-preview.png", svg_png(s, width=1280, height=640))

    # pattern
    write_text("pattern/seam-field-tile-light.svg", pattern_tile_svg(C["line"]))
    write_text("pattern/seam-field-tile-dark.svg", pattern_tile_svg(C["line_dark"]))
    for mode, bg, col in (("light", paper, "#CFC8B8"), ("dark", C["charcoal"], C["line_dark"])):
        s = pattern_sample_svg(bg, col)
        write_text(f"pattern/seam-field-{mode}.svg", s)
        write_png(f"pattern/seam-field-{mode}.png", svg_png(s, width=1920, height=1080))

    # tokens
    write_text("tokens/aurbitworks-tokens.css", tokens_css())
    write_text("tokens/aurbitworks-tokens.json", tokens_json())
    write_text("tokens/contrast-matrix.md", contrast_md())
    for k, (hx, _, _) in T.COLORS.items():          # small swatches for documentation tables
        write_text(f"tokens/swatches/{k.replace('_', '-')}.svg",
                   svg_doc(24, 24, f'<rect x="0.5" y="0.5" width="23" height="23" rx="3" fill="{hx}" stroke="#8C8C8C" stroke-opacity="0.35"/>',
                           title=f"{T.COLORS[k][1]} {hx}"))

    # overview sheet
    write_png("OVERVIEW.png", overview())

    # README copies (profile/README paths stay inside profile/)
    os.makedirs(PROFILE_ASSETS, exist_ok=True)
    for old in os.listdir(PROFILE_ASSETS):           # remove stale generated copies (prefix-owned by this build)
        if old.startswith("aurbitworks-"):
            os.remove(os.path.join(PROFILE_ASSETS, old))
    for src, dst in (("banner/aurbitworks-banner-light.svg", "aurbitworks-banner-light.svg"),
                     ("banner/aurbitworks-banner-dark.svg", "aurbitworks-banner-dark.svg"),
                     ("symbol/aurbitworks-symbol-ink-32px.svg", "aurbitworks-symbol-ink-32px.svg"),
                     ("symbol/aurbitworks-symbol-white-32px.svg", "aurbitworks-symbol-white-32px.svg")):
        shutil.copyfile(os.path.join(ASSETS, src), os.path.join(PROFILE_ASSETS, dst))
        WRITTEN.append(os.path.join(PROFILE_ASSETS, dst))

    print(f"wrote {len(WRITTEN)} files")


def overview():
    W, H = 1600, 1180
    lab = lambda t, x, y, s=15, f="#777777": f'<path fill="{f}" transform="translate({x} {y})" d="{text_path(t, "plexmono", s)[0]}"/>'
    b = f'<rect width="{W}" height="{H}" fill="#FAFAFA"/>'
    b += lab("AURBITWORKS / BRAND ASSETS / OVERVIEW · generated by brand/source/build_assets.py", 60, 56, 16, "#888888")
    # lockups
    b += f'<rect x="60" y="90" width="730" height="200" fill="{C["paper"]}"/><rect x="810" y="90" width="730" height="200" fill="{C["charcoal"]}"/>'
    for i, (mi, wf, tf) in enumerate(((C["ink"], C["ink"], C["muted"]), (C["paper"], C["paper"], C["stone"]))):
        lk, x0, y0, x1, y1, _ = lockup_body(56, mi, C["vermilion"], wf, tf)
        b += f'<g transform="translate({60 + i * 750 + (730 - x1) / 2:.1f} {190 - (y0 + y1) / 2:.1f})">{lk}</g>'
    b += lab("logo/aurbitworks-logo-tagline-color · -reverse", 60, 312, 13)
    # mono lockups
    b += f'<rect x="60" y="330" width="730" height="150" fill="#FFFFFF" stroke="#E4E4E4"/><rect x="810" y="330" width="730" height="150" fill="#000000"/>'
    for i, f in enumerate((C["ink"], "#FFFFFF")):
        lk, x0, y0, x1, y1, _ = lockup_body(48, f, f, f)
        b += f'<g transform="translate({60 + i * 750 + (730 - x1) / 2:.1f} {405 - (y0 + y1) / 2:.1f})">{lk}</g>'
    b += lab("logo/aurbitworks-logo-ink · -white", 60, 502, 13)
    # symbols
    y = 530
    for i, (bg, mi, ma) in enumerate(((C["paper"], C["ink"], C["vermilion"]), (C["charcoal"], C["paper"], C["vermilion"]),
                                      ("#FFFFFF", C["ink"], C["ink"]), ("#000000", "#FFFFFF", "#FFFFFF"))):
        x = 60 + i * 190
        b += f'<rect x="{x}" y="{y}" width="170" height="170" fill="{bg}" stroke="#E4E4E4"/>' + mark(x + 30, y + 30, 110, mi, ma)
    b += lab("symbol/aurbitworks-symbol-color · -reverse · -ink · -white", 60, y + 194, 13)
    # avatars + favicon
    for i, (bg, mi) in enumerate(((C["charcoal"], C["paper"]), (C["paper"], C["ink"]))):
        x = 860 + i * 190
        b += f'<g transform="translate({x} {y})">' + tile_svg(170, bg, mi, C["vermilion"], pad_ratio=0.21, radius=20).split("</title>", 1)[1].rsplit("</svg>", 1)[0] + "</g>"
    b += lab("avatar/github-avatar-dark · -light", 860, y + 194, 13)
    # pattern
    y2 = 760
    b += f'<rect x="60" y="{y2}" width="730" height="170" fill="{C["paper"]}"/>'
    b += f'<svg x="60" y="{y2}" width="730" height="170">{seam_paths(0, 0, 730, 170, 48, 1.4, "#CFC8B8")}</svg>'
    b += f'<rect x="810" y="{y2}" width="730" height="170" fill="{C["charcoal"]}"/>'
    b += f'<svg x="810" y="{y2}" width="730" height="170">{seam_paths(0, 0, 730, 170, 48, 1.4, C["line_dark"])}</svg>'
    b += lab("pattern/seam-field-light · -dark", 60, y2 + 194, 13)
    # palette
    y3 = 980
    for i, k in enumerate(T.COLORS):
        x = 60 + i * 134
        b += f'<rect x="{x}" y="{y3}" width="120" height="80" fill="{C[k]}" stroke="#00000018"/>'
        b += lab(T.COLORS[k][1], x, y3 + 104, 12, "#333333")
        b += lab(C[k], x, y3 + 124, 12, "#777777")
    base = svg_png(svg_doc(W, H, b))
    # true-size favicon row pasted for honesty
    return base


if __name__ == "__main__":
    build()
