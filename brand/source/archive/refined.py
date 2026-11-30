"""AurbitWorks: refined Joint identity, approval boards and preview SVGs.

Usage: python -I refined.py <brand_dir>
Writes <brand_dir>/refinement/03-*.png, 04-*.png and <brand_dir>/refinement/preview/*.svg
"""
import io, os, sys
sys.path.insert(0, "/tmp/aw-build")
import cairosvg
from PIL import Image
from shapely.ops import unary_union
from marks import to_svg_path
from typeset import text_path, x_height
from joint import joint_pieces, PRIMARY, SMALL16, MASTERS

OUT = os.path.join(sys.argv[1], "refinement")
PREV = os.path.join(OUT, "preview")
os.makedirs(PREV, exist_ok=True)

# ------------------------------------------------------------------ tokens
T = dict(
    ink="#17181A", paper="#F4F1EA", vermilion="#D4502A",
    vermilion_deep="#B5431F", vermilion_bright="#E5693F",
    charcoal="#121314", graphite="#2A2C30",
    muted="#5E6166", stone="#A3A6AB",
    line="#DDD8CC", line_dark="#33363A",
)
GH_L, GH_D = "#FFFFFF", "#0D1117"

def _lin(c):
    c /= 255
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
def lum(h):
    h = h.lstrip("#"); r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
    return .2126 * _lin(r) + .7152 * _lin(g) + .0722 * _lin(b)
def cr(a, b):
    x, y = sorted((lum(a), lum(b)), reverse=True); return (x + .05) / (y + .05)

# ------------------------------------------------------------------ wordmark spec
WORD = dict(text="AurbitWorks", font="archivo", var={"wght": 600, "wdth": 108}, tracking=-0.005)
TAG = dict(font="archivo", var={"wght": 420, "wdth": 100})
SYMBOL_TO_CAP = 1.32      # symbol height = 1.32 x cap height
GAP_TO_SYMBOL = 0.50      # gap between symbol and wordmark = 0.5 x symbol height

def wm(size):
    d, w, cap = text_path(WORD["text"], WORD["font"], size, WORD["var"], WORD["tracking"])
    return d, w, cap

# ------------------------------------------------------------------ primitives
def sym(x, y, h, ink, acc, master="primary"):
    """Symbol with its *content box* top-left at (x, y), content height h."""
    k = MASTERS["m16" if master == "small" else master]
    ip, ap = joint_pieces(**k)
    x0, y0, x1, _ = k["box"]
    s = h / (x1 - x0)
    ox, oy = x - x0 * s, y - y0 * s
    return (f'<path fill="{ink}" d="{to_svg_path(ip, s, ox, oy)}"/>'
            f'<path fill="{acc}" d="{to_svg_path(ap, s, ox, oy)}"/>')

def text(t, font, size, x, y, fill, var=None, tr=0.0, anchor="start"):
    d, w, _ = text_path(t, font, size, var, tr)
    if anchor == "middle": x -= w / 2
    if anchor == "end": x -= w
    return f'<path fill="{fill}" transform="translate({x:.2f} {y:.2f})" d="{d}"/>', w

def lockup(x, base, size, ink, acc, tagline=None, tag_fill=None):
    """Horizontal lockup; returns (svg, width, top, bottom)."""
    d, w, cap = wm(size)
    h = cap * SYMBOL_TO_CAP
    top = base - cap / 2 - h / 2
    gap = h * GAP_TO_SYMBOL
    s = sym(x, top, h, ink, acc)
    s += f'<path fill="{ink}" transform="translate({x + h + gap:.2f} {base:.2f})" d="{d}"/>'
    bottom = top + h
    width = h + gap + w
    if tagline:
        ts = size * 0.36
        t_, tw = text(tagline, TAG["font"], ts, x + h + gap, base + ts * 1.9, tag_fill or ink, TAG["var"])
        s += t_
        bottom = base + ts * 1.9 + ts * 0.3
        width = max(width, h + gap + tw)
    return s, width, top, bottom

def svg(w, h, body, bg=None):
    b = f'<rect width="{w}" height="{h}" fill="{bg}"/>' if bg else ""
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{b}{body}</svg>'

def png(s):
    return Image.open(io.BytesIO(cairosvg.svg2png(bytestring=s.encode()))).convert("RGBA")

LB = "plexmono-regular"
def lab(t, x, y, size=15, fill="#777777", anchor="start"):
    return text(t, LB, size, x, y, fill, None, 0, anchor)[0]
def body(t, x, y, size=19, fill="#333333", w=None):
    return text(t, "archivo", size, x, y, fill, {"wght": 420, "wdth": 100})[0]
def head(t, x, y, size=30, fill="#111111"):
    return text(t, "archivo", size, x, y, fill, {"wght": 600, "wdth": 108})[0]

# ------------------------------------------------------------------ pattern
def seam_field(w, h, unit, stroke, colour, opacity=1.0, ox=0, oy=0, ramp=False):
    """Columns of continuous stepped seams: each 24-unit tile's seam enters the top at 9
    and leaves the bottom at 15; alternate rows are rotated 180 degrees so the line runs on."""
    u = unit / 24
    paths = []
    cols = int(w / unit) + 2
    rows = int(h / unit) + 2
    for c in range(-1, cols):
        pts = []
        for r_ in range(-1, rows):
            x0, y0 = ox + c * unit, oy + r_ * unit
            if r_ % 2 == 0:
                seq = [(9, 0), (9, 12), (15, 12), (15, 24)]
            else:
                seq = [(15, 0), (15, 12), (9, 12), (9, 24)]
            pts += [(x0 + a * u, y0 + b * u) for a, b in seq]
        d = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts)
        op = opacity
        if ramp:
            op = opacity * max(0.0, min(1.0, (c + 0.5) / max(1, cols - 3)))
        paths.append(f'<path d="{d}" fill="none" stroke="{colour}" stroke-width="{stroke}" stroke-linejoin="miter" opacity="{op:.2f}"/>')
    return f'<g>{"".join(paths)}</g>'

# ------------------------------------------------------------------ banner (transparent)
def banner(mode):
    W, H = 1280, 320
    ink = T["ink"] if mode == "light" else T["paper"]
    sub = T["muted"] if mode == "light" else T["stone"]
    pat = T["line"] if mode == "light" else T["line_dark"]
    clip = f'<clipPath id="bp"><rect x="760" y="0" width="{W - 760}" height="{H}"/></clipPath>'
    # pattern fades in from left to right (per-column opacity), clipped to the banner
    b = f'<defs>{clip}</defs><g clip-path="url(#bp)">{seam_field(W - 760, H, 64, 1.5, pat, 1.0, 760, -8, ramp=True)}</g>'
    lk, lw, top, bot = lockup(96, 160, 68, ink, T["vermilion"])
    b += lk
    t_, _ = text("Software built to be kept.", TAG["font"], 28, 96, 228, sub, TAG["var"])
    b += t_
    return svg(W, H, b)

# ------------------------------------------------------------------ board 03
def board_identity():
    W, H = 1600, 2240
    b = lab("AURBITWORKS / PHASE 3B / REFINED IDENTITY · FOR APPROVAL", 60, 64, 16, "#888888")
    b += lab("1 / 2", W - 60, 64, 16, "#888888", "end")
    b += head("Joint: refined symbol and wordmark", 60, 128, 44)
    b += body("Same mark, refined as a system: corrected proportions, a primary master plus two small-size pixel masters, and lockup rules.", 60, 170, 20, "#444444")

    # --- construction
    y0 = 240
    b += lab("A · PRIMARY SYMBOL CONSTRUCTION · 24-UNIT GRID", 60, y0)
    gx, gy, gs = 60, y0 + 20, 480
    u = gs / 24
    b += f'<rect x="{gx}" y="{gy}" width="{gs}" height="{gs}" fill="#fff" stroke="#e2e2e2"/>'
    for i in range(25):
        col = "#bcd0e6" if i in (3, 9, 12, 15, 21) else "#efefef"
        b += f'<line x1="{gx+i*u}" y1="{gy}" x2="{gx+i*u}" y2="{gy+gs}" stroke="{col}"/>'
        b += f'<line x1="{gx}" y1="{gy+i*u}" x2="{gx+gs}" y2="{gy+i*u}" stroke="{col}"/>'
    ip, ap = joint_pieces(**PRIMARY)
    b += f'<path fill="{T["ink"]}" fill-opacity=".92" d="{to_svg_path(ip, u, gx, gy)}"/>'
    b += f'<path fill="{T["vermilion"]}" fill-opacity=".92" d="{to_svg_path(ap, u, gx, gy)}"/>'
    # annotations
    def dim(x1, x2, y, t):
        s = f'<line x1="{x1}" y1="{y}" x2="{x2}" y2="{y}" stroke="#4a6fa5" stroke-width="1.2"/>'
        s += f'<line x1="{x1}" y1="{y-5}" x2="{x1}" y2="{y+5}" stroke="#4a6fa5"/><line x1="{x2}" y1="{y-5}" x2="{x2}" y2="{y+5}" stroke="#4a6fa5"/>'
        s += lab(t, (x1 + x2) / 2, y - 8, 13, "#4a6fa5", "middle")
        return s
    b += dim(gx + 3 * u, gx + 9 * u, gy + gs + 24, "6")
    b += dim(gx + 9 * u, gx + 15 * u, gy + gs + 24, "6")
    b += dim(gx + 15 * u, gx + 21 * u, gy + gs + 24, "6")
    b += dim(gx, gx + 3 * u, gy + gs + 52, "margin 3")
    b += dim(gx + 8 * u, gx + 10 * u, gy + gs + 52, "seam 2")
    notes = [
        "Visible mark: 18 × 18 units on a 24-unit grid; 3-unit margin.",
        "Seam steps on thirds (9 and 15) and crosses at the exact centre.",
        "The two pieces are identical: each is the other rotated 180°.",
        "Seam = 2 units. Wider read as two loose blocks; finer blurred.",
        "Sharp, square corners; no studs, bevels or rounding",
        "  (keeps it from reading as a toy brick).",
        "Colour: ink piece + vermilion piece. Mono: both ink,",
        "  so the mark reads as one fitted object.",
    ]
    for i, n in enumerate(notes):
        b += body(n, 600, y0 + 52 + i * 30, 18, "#333333")

    # pixel masters for small sizes
    for mi, (key, title) in enumerate((("m16", "16 PX MASTER · 14 PX MARK · 2 PX SEAM"), ("m32", "32 PX MASTER · 25 PX MARK · 3 PX SEAM"))):
        k = MASTERS[key]; g = k["grid"]
        ss = 200
        sx, sy = 600 + mi * 330, y0 + 330
        b += lab(title, sx, sy - 14, 12)
        u2 = ss / g
        b += f'<rect x="{sx}" y="{sy}" width="{ss}" height="{ss}" fill="#fff" stroke="#e2e2e2"/>'
        for i in range(g + 1):
            b += f'<line x1="{sx+i*u2}" y1="{sy}" x2="{sx+i*u2}" y2="{sy+ss}" stroke="#efefef"/>'
            b += f'<line x1="{sx}" y1="{sy+i*u2}" x2="{sx+ss}" y2="{sy+i*u2}" stroke="#efefef"/>'
        ip2, ap2 = joint_pieces(**k)
        b += f'<path fill="{T["ink"]}" d="{to_svg_path(ip2, u2, sx, sy)}"/><path fill="{T["vermilion"]}" d="{to_svg_path(ap2, u2, sx, sy)}"/>'
    b += body("Every edge on a whole pixel.", 1270, y0 + 360, 16, "#333333")
    b += body("16 px master → 16–20 px (favicon, tabs).", 1270, y0 + 390, 16, "#333333")
    b += body("32 px master → 28–40 px (small avatars).", 1270, y0 + 420, 16, "#333333")
    b += body("Primary → 24 px, 48 px and above.", 1270, y0 + 450, 16, "#333333")
    b += body("Seam share: 14% / 12% / 11%. Smaller", 1270, y0 + 490, 16, "#666666")
    b += body("sizes get a slightly heavier seam", 1270, y0 + 514, 16, "#666666")
    b += body("so it stays visible (optical sizing).", 1270, y0 + 538, 16, "#666666")

    # --- size ladder (placeholder labels; renders pasted below)
    ly = 880
    b += lab("B · SIZE TEST · TRUE PIXELS (TOP) AND MAGNIFIED (BOTTOM) · CORRECT MASTER PER SIZE", 60, ly)

    # --- lockups
    ky = 1240
    b += lab("C · PRIMARY HORIZONTAL LOCKUP · ARCHIVO 600, WIDTH 108 · ‘AurbitWorks’", 60, ky)
    panels = [("Light · colour", T["paper"], T["ink"], T["vermilion"]),
              ("Dark · colour", T["charcoal"], T["paper"], T["vermilion"]),
              ("Monochrome · black", "#FFFFFF", "#000000", "#000000"),
              ("Monochrome · white", T["charcoal"], "#FFFFFF", "#FFFFFF")]
    for i, (nm, bg, ink, acc) in enumerate(panels):
        px_ = 60 + (i % 2) * 750
        py_ = ky + 20 + (i // 2) * 210
        b += f'<rect x="{px_}" y="{py_}" width="730" height="190" fill="{bg}" stroke="#e4e4e4"/>'
        b += lab(nm.upper(), px_ + 16, py_ + 26, 12, "#999999")
        lk, lw, t0, b0 = lockup(0, 0, 60, ink, acc)
        b += f'<g transform="translate({px_ + (730 - lw)/2:.1f} {py_ + 95 - (t0 + b0)/2:.1f})">{lk}</g>'

    # --- with tagline + clear space
    cy = 1700
    b += lab("D · LOCKUP WITH TAGLINE", 60, cy)
    b += f'<rect x="60" y="{cy+20}" width="730" height="220" fill="{T["paper"]}" stroke="#e4e4e4"/>'
    lk, lw, t0, b0 = lockup(0, 0, 56, T["ink"], T["vermilion"], "Software built to be kept.", T["muted"])
    b += f'<g transform="translate({60 + (730-lw)/2:.1f} {cy + 20 + 110 - (t0+b0)/2:.1f})">{lk}</g>'

    b += lab("E · CLEAR SPACE AND MINIMUM SIZE", 810, cy)
    b += f'<rect x="810" y="{cy+20}" width="730" height="220" fill="#fff" stroke="#e4e4e4"/>'
    size = 44
    d, w, cap = wm(size)
    h = cap * SYMBOL_TO_CAP
    X = h / 3
    lk, lw, t0, b0 = lockup(0, 0, size, T["ink"], T["vermilion"])
    ox, oy = 810 + (730 - lw) / 2, cy + 20 + 110 - (t0 + b0) / 2
    b += f'<rect x="{ox - X:.1f}" y="{oy + t0 - X:.1f}" width="{lw + 2*X:.1f}" height="{b0 - t0 + 2*X:.1f}" fill="none" stroke="#4a6fa5" stroke-dasharray="4 4"/>'
    for (qx, qy) in ((ox - X, oy + t0 - X), (ox + lw, oy + t0 - X), (ox - X, oy + b0), (ox + lw, oy + b0)):
        b += f'<rect x="{qx:.1f}" y="{qy:.1f}" width="{X:.1f}" height="{X:.1f}" fill="#4a6fa5" fill-opacity=".15"/>'
    b += f'<g transform="translate({ox:.1f} {oy:.1f})">{lk}</g>'
    b += lab("X = 1/3 symbol height (one ‘third’ of the grid). Clear space ≥ 1X.", 830, cy + 222, 13, "#4a6fa5")
    b += body("Symbol height = 1.32 × cap height · gap = ½ symbol height · minimum lockup 120 px wide (30 mm print) · minimum symbol 16 px", 60, cy + 290, 17, "#444444")
    b += body("Optional uppercase treatment ‘AURBITWORKS’ is for graphic or display use only, never as the logo.", 60, cy + 320, 17, "#444444")

    base = png(svg(W, H, b, "#FAFAFA"))
    # size ladder pastes
    x = 60
    for px, master in ((16, "m16"), (24, "primary"), (32, "m32"), (48, "primary")):
        for j, (bg, ink) in enumerate(((T["paper"], T["ink"]), (T["charcoal"], T["paper"]), ("#FFFFFF", "#000000"))):
            acc = T["vermilion"] if j < 2 else "#000000"
            k = MASTERS[master]; g = k["grid"]; bx0, by0, bx1, _ = k["box"]
            ch = px * (bx1 - bx0) / g
            im = png(svg(px, px, sym(px * bx0 / g, px * by0 / g, ch, ink, acc, master), bg))
            mag = {16: 6, 24: 4, 32: 3, 48: 2}[px]
            xx = x + j * (px * mag + 12)
            base.paste(im, (int(xx), ly + 24), im)
            big = im.resize((px * mag, px * mag), Image.NEAREST)
            base.paste(big, (int(xx), ly + 90), big)
        lbl, _ = text(f"{px} px · {'16-grid master' if master == 'small' else 'primary master'}", LB, 13, x, ly + 90 + 96 * 1 + 120, "#777777")
        x += 3 * (px * {16: 6, 24: 4, 32: 3, 48: 2}[px] + 12) + 36
    lab_layer = png(svg(W, H, "".join(
        lab(f"{px} PX · {dict(m16='16 PX MASTER', m32='32 PX MASTER', primary='PRIMARY (24-GRID)')[m]}", xx, ly + 90 + 96 + 30, 12)
        for px, m, xx in ((16, "m16", 60), (24, "primary", 60 + 3 * (16*6+12) + 36),
                          (32, "m32", 60 + 3 * (16*6+12) + 36 + 3 * (24*4+12) + 36),
                          (48, "primary", 60 + 3 * (16*6+12) + 36 + 3 * (24*4+12) + 36 + 3 * (32*3+12) + 36)))))
    base.paste(lab_layer, (0, 0), lab_layer)
    return base

# ------------------------------------------------------------------ board 04
def board_colour_type_apps():
    W, H = 1600, 2380
    b = lab("AURBITWORKS / PHASE 3B / REFINED IDENTITY · FOR APPROVAL", 60, 64, 16, "#888888")
    b += lab("2 / 2", W - 60, 64, 16, "#888888", "end")
    b += head("Colour, typography and applications", 60, 128, 44)
    b += body("Black-and-vermilion, with vermilion kept to one element per composition.", 60, 170, 20, "#444444")

    # --- palette
    y0 = 230
    b += lab("F · COLOUR TOKENS · CONTRAST RATIOS (WCAG 2.x)", 60, y0)
    rows = [
        ("Ink", "ink", "Primary text, symbol, wordmark", ("paper", "#FFFFFF")),
        ("Paper", "paper", "Primary light ground", ("ink", "charcoal")),
        ("Vermilion", "vermilion", "Brand accent: symbol piece, one highlight. Graphics only on white / Paper", ("#FFFFFF", "charcoal")),
        ("Vermilion Deep", "vermilion_deep", "Accent text and links on light grounds", ("#FFFFFF", "paper")),
        ("Vermilion Bright", "vermilion_bright", "Accent text and links on dark grounds", ("charcoal", GH_D)),
        ("Charcoal", "charcoal", "Primary dark ground", ("paper", "stone")),
        ("Graphite", "graphite", "Raised dark surfaces, code blocks", ("paper", "stone")),
        ("Muted", "muted", "Secondary text on light (refined)", ("paper", "#FFFFFF")),
        ("Stone", "stone", "Secondary text on dark (new)", ("charcoal", GH_D)),
        ("Line", "line", "Rules, borders, pattern on light", ("paper",)),
        ("Line Dark", "line_dark", "Rules, borders, pattern on dark", ("charcoal",)),
    ]
    for i, (nm, key, use, against) in enumerate(rows):
        yy = y0 + 22 + i * 62
        hx = T[key]
        b += f'<rect x="60" y="{yy}" width="52" height="52" fill="{hx}" stroke="#00000022"/>'
        b += text(nm, "archivo", 19, 130, yy + 22, "#111111", {"wght": 600, "wdth": 108})[0]
        b += lab(hx.upper(), 330, yy + 22, 15, "#333333")
        b += body(use, 130, yy + 46, 15, "#666666")
        cs = []
        for a in against:
            ah = T.get(a, a)
            nmA = a if a in T else ah.lower()
            c = cr(hx, ah)
            ok = "AA" if c >= 4.5 else ("graphics" if c >= 3 else "decor")
            cs.append(f"{c:4.1f}:1 vs {nmA} ({ok})")
        b += lab("   ".join(cs), 760, yy + 30, 14, "#444444")

    # --- typography
    ty = 960
    b += lab("G · TYPOGRAPHY", 60, ty)
    b += f'<rect x="60" y="{ty+20}" width="1480" height="520" fill="#fff" stroke="#e4e4e4"/>'
    b += lab("ARCHIVO · OFL · VARIABLE (WEIGHT 100–900, WIDTH 62–125)", 90, ty + 60, 13)
    b += text("Fewer products. Built deeper.", "archivo", 54, 90, ty + 130, T["ink"], {"wght": 600, "wdth": 108})[0]
    b += lab("DISPLAY · 600 / WIDTH 108 · TRACKING −0.5%", 90, ty + 160, 12, "#999999")
    b += text("We build substantial products and keep improving them.", "archivo", 30, 90, ty + 220, T["ink"], {"wght": 560, "wdth": 104})[0]
    b += lab("HEADING · 560 / WIDTH 104", 90, ty + 248, 12, "#999999")
    b += text("Body text is set in Archivo 400 at width 100 for comfortable reading in", "archivo", 19, 90, ty + 300, "#2b2b2b", {"wght": 400, "wdth": 100})[0]
    b += text("documentation, product interfaces and presentations. Line height 1.55.", "archivo", 19, 90, ty + 328, "#2b2b2b", {"wght": 400, "wdth": 100})[0]
    b += lab("BODY · 400 / WIDTH 100", 90, ty + 356, 12, "#999999")
    b += lab("IBM PLEX MONO · OFL · CODE, CLI OUTPUT, DATA, ANNOTATIONS", 90, ty + 410, 13)
    b += text("$ aurbit schema check ./models   # illustrative only", "plexmono-regular", 22, 90, ty + 450, T["graphite"])[0]
    b += lab("MONO · 400 · NEVER USED FOR THE WORDMARK OR HEADINGS", 90, ty + 480, 12, "#999999")
    b += lab("FALLBACKS", 1080, ty + 60, 13)
    for i, ln in enumerate(["Archivo, ‘Helvetica Neue’,", "Arial, system-ui, sans-serif", "", "‘IBM Plex Mono’, ui-monospace,", "SFMono-Regular, Menlo, monospace"]):
        b += lab(ln, 1080, ty + 92 + i * 24, 14, "#444444")

    # --- applications
    ay = 1530
    b += lab("H · APPLICATIONS · PREVIEW", 60, ay)
    b += lab("GITHUB AVATAR (ROUNDED / CIRCLE)", 60, ay + 36, 12)
    b += lab("FAVICON 16 · 32", 560, ay + 36, 12)
    b += lab("PATTERN · ‘SEAM FIELD’", 860, ay + 36, 12)
    # pattern swatches
    b += f'<rect x="860" y="{ay+50}" width="330" height="200" fill="{T["paper"]}"/>'
    b += f'<svg x="860" y="{ay+50}" width="330" height="200">{seam_field(330, 200, 48, 1.4, "#C9C2B2")}</svg>'
    b += f'<rect x="1210" y="{ay+50}" width="330" height="200" fill="{T["charcoal"]}"/>'
    b += f'<svg x="1210" y="{ay+50}" width="330" height="200">{seam_field(330, 200, 48, 1.4, "#3A3D42")}</svg>'
    b += lab("README BANNER · banner-light.svg · ON GITHUB LIGHT (#FFFFFF) · SERVED VIA <picture> PER THEME", 60, ay + 300, 12)
    b += f'<rect x="60" y="{ay+312}" width="1480" height="370" fill="{GH_L}" stroke="#e4e4e4"/>'
    b += lab("README BANNER · banner-dark.svg · ON GITHUB DARK (#0D1117)", 60, ay + 300 + 400, 12)
    b += f'<rect x="60" y="{ay+712}" width="1480" height="370" fill="{GH_D}"/>'
    H = ay + 712 + 370 + 40
    base = png(svg(W, H, b, "#FAFAFA"))

    def avatar(px, shape, bg, ink, acc):
        pad = px * 0.21          # keeps the square fully inside a circle crop
        h = px - 2 * pad
        clip = (f'<clipPath id="k"><rect width="{px}" height="{px}" rx="{px*0.12}"/></clipPath>' if shape == "r"
                else f'<clipPath id="k"><circle cx="{px/2}" cy="{px/2}" r="{px/2}"/></clipPath>')
        return png(svg(px, px, f'<defs>{clip}</defs><g clip-path="url(#k)"><rect width="{px}" height="{px}" fill="{bg}"/>{sym(pad, pad, h, ink, acc)}</g>'))
    for i, (shape, bg, ink) in enumerate((("r", T["charcoal"], T["paper"]), ("c", T["charcoal"], T["paper"]), ("r", T["paper"], T["ink"]))):
        im = avatar(130, shape, bg, ink, T["vermilion"])
        base.paste(im, (60 + i * 150, ay + 56), im)
    for i, (bg, ink) in enumerate(((T["charcoal"], T["paper"]), (T["paper"], T["ink"]))):
        im = avatar(40, "r", bg, ink, T["vermilion"])
        base.paste(im, (60 + i * 56, ay + 206), im)
    # favicons: true size + magnified
    for i, px in enumerate((16, 32)):
        key = "m16" if px == 16 else "m32"
        k = MASTERS[key]; bx0, by0, bx1, _ = k["box"]
        im = png(svg(px, px, sym(px * bx0 / k["grid"], px * by0 / k["grid"], px * (bx1 - bx0) / k["grid"], T["ink"], T["vermilion"], key), T["paper"]))
        base.paste(im, (560 + i * 48, ay + 56), im)
        big = im.resize((px * (6 if px == 16 else 3), px * (6 if px == 16 else 3)), Image.NEAREST)
        base.paste(big, (560 + i * 120, ay + 110), big)
    for j, mode in enumerate(("light", "dark")):
        bn = png(banner(mode)).resize((1480, 370), Image.LANCZOS)
        base.paste(bn, (60, ay + 312 + j * 400), bn)
    return base

def main():
    board_identity().convert("RGB").save(os.path.join(OUT, "03-refined-symbol-wordmark.png"), optimize=True)
    board_colour_type_apps().convert("RGB").save(os.path.join(OUT, "04-refined-colour-type-applications.png"), optimize=True)
    # preview SVGs (not the final package)
    for nm, ink, acc in (("light", T["ink"], T["vermilion"]), ("dark", T["paper"], T["vermilion"]),
                         ("mono-black", "#000000", "#000000"), ("mono-white", "#FFFFFF", "#FFFFFF")):
        lk, lw, t0, b0 = lockup(0, 0, 64, ink, acc)
        p = 24
        open(os.path.join(PREV, f"lockup-{nm}.svg"), "w").write(svg(round(lw + 2 * p), round(b0 - t0 + 2 * p), f'<g transform="translate({p} {p - t0:.2f})">{lk}</g>'))
    open(os.path.join(PREV, "symbol.svg"), "w").write(svg(240, 240, sym(30, 30, 180, T["ink"], T["vermilion"])))
    open(os.path.join(PREV, "symbol-16.svg"), "w").write(svg(16, 16, sym(1, 1, 14, T["ink"], T["vermilion"], "small")))
    for mode in ("light", "dark"):
        open(os.path.join(PREV, f"banner-{mode}.svg"), "w").write(banner(mode))
    print("ok")

if __name__ == "__main__":
    main()
