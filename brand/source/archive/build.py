"""Build AurbitWorks Phase 3 visual-identity concept assets and review boards.

Usage: python -I build.py <output_dir>
Every asset is generated from the geometry in marks.py and the fonts in /tmp/aw-fonts.
"""
import io, os, sys, math
sys.path.insert(0, "/tmp/aw-build")
import cairosvg
from PIL import Image
from shapely.ops import unary_union
from shapely.geometry import box, Point
import marks as M
from typeset import text_path, x_height

OUT = sys.argv[1]
GH_LIGHT, GH_DARK = "#ffffff", "#0d1117"

# ------------------------------------------------------------------ colour utils
def _lin(c):
    c /= 255
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4

def lum(hexc):
    h = hexc.lstrip("#")
    r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
    return 0.2126 * _lin(r) + 0.7152 * _lin(g) + 0.0722 * _lin(b)

def contrast(a, b):
    la, lb = sorted((lum(a), lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)

# ------------------------------------------------------------------ symbol parts
def joint_parts():
    seam = [(9, 3), (9, 12), (15, 12), (15, 21)]
    l, r = M._seam_split(seam)
    return [M._shrink(l)], [M._shrink(r)]          # (primary, accent)

def benchmark_parts():
    g = M.benchmark()
    bar = g.intersection(box(0, 0, 24, 3.5 + 3.2 + 0.01))
    arrow = g.difference(box(0, 0, 24, 3.5 + 3.2 + 0.01))
    return [arrow], [bar]                            # the datum line is the accent

def keystone_parts():
    g = M.keystone_flush()
    key = g.intersection(box(8.5, 0, 15.5, 8))
    return [g.difference(key)], [key]                # the keystone is the accent

CONCEPTS = [
    dict(id="1-joint", name="Joint", parts=joint_parts,
         idea="Two equal blocks, fitted along a stepped seam: a lap joint. Joinery holds because the parts are shaped to carry each other's load.",
         word=dict(text="AurbitWorks", font="archivo", var={"wght": 640, "wdth": 100}, tracking=-0.012, ref="cap", k=1.32),
         sub=dict(font="archivo", var={"wght": 420, "wdth": 100}, tracking=0.0),
         tagline="Software built to be kept.",
         pal=dict(name="Workshop", ink="#17181A", paper="#F4F1EA", muted="#5E6166", accent="#D4502A", accent_name="Vermilion",
                  dark_bg="#121314", dark_ink="#F1EEE7", dark_muted="#A3A6AB")),
    dict(id="2-benchmark", name="Benchmark", parts=benchmark_parts,
         idea="A surveyor's benchmark: a datum line cut into stone, with a broad arrow pointing up to it. A fixed reference that later work is measured from.",
         word=dict(text="aurbitworks", font="plexmono", var=None, tracking=-0.02, ref="x", k=2.05),
         sub=dict(font="plexmono-regular", var=None, tracking=0.0),
         tagline="Fewer products. Built deeper.",
         pal=dict(name="Survey", ink="#0F1418", paper="#F5F6F3", muted="#5A636B", accent="#2E8A58", accent_name="Datum green",
                  dark_bg="#0D1117", dark_ink="#E8ECEA", dark_muted="#97A1A8")),
    dict(id="3-keystone", name="Keystone", parts=keystone_parts,
         idea="A round arch of three stones. The keystone goes in last and is what lets the arch carry weight. Leads with the wordmark; the arch is the seal.",
         word=dict(text="AURBITWORKS", font="sourceserif", var={"wght": 600, "opsz": 48}, tracking=0.13, ref="cap", k=1.75),
         sub=dict(font="sourceserif", var={"wght": 400, "opsz": 20}, tracking=0.0),
         tagline="Built to be kept. Kept improving.",
         pal=dict(name="Stone", ink="#1E1C19", paper="#EEEAE2", muted="#6B655C", accent="#4A5BC8", accent_name="Lapis",
                  dark_bg="#131211", dark_ink="#EEEAE2", dark_muted="#A39C91")),
]

# ------------------------------------------------------------------ svg helpers
def geom_d(geoms, x, y, h):
    """Path data for symbol geometry scaled so the 24-unit grid's content height = h."""
    g = unary_union(geoms)
    return M.to_svg_path(g, h / 18.0, x - 3 * h / 18.0, y - 3 * h / 18.0)

def symbol_bounds_w(c, h):
    prim, acc = c["parts"]()
    minx, _, maxx, _ = unary_union(prim + acc).bounds
    return (maxx - minx) * h / 18.0, minx

def symbol_svg_el(c, x, y, h, ink, accent=None):
    """Symbol whose content box (grid 3..21) has top-left at (x, y) and height h."""
    prim, acc = c["parts"]()
    _, minx = symbol_bounds_w(c, h)
    x -= (minx - 3) * h / 18.0
    if accent is None:
        return f'<path fill="{ink}" fill-rule="evenodd" d="{geom_d(prim + acc, x, y, h)}"/>'
    return (f'<path fill="{ink}" fill-rule="evenodd" d="{geom_d(prim, x, y, h)}"/>'
            f'<path fill="{accent}" fill-rule="evenodd" d="{geom_d(acc, x, y, h)}"/>')

def text_el(text, font, size, x, y, fill, var=None, tracking=0.0, anchor="start"):
    d, w, _ = text_path(text, font, size, var, tracking)
    if anchor == "middle":
        x -= w / 2
    elif anchor == "end":
        x -= w
    return f'<path fill="{fill}" transform="translate({x:.2f} {y:.2f})" d="{d}"/>', w

def wordmark_metrics(c, size):
    w = c["word"]
    _, width, cap = text_path(w["text"], w["font"], size, w["var"], w["tracking"])
    ref = cap if w["ref"] == "cap" else x_height(w["font"], size, w["var"])
    return width, ref

def lockup(c, x, baseline, size, ink, accent=None, stacked=False):
    """Horizontal (or stacked) lockup. Returns (svg, width, top, bottom)."""
    w = c["word"]
    width, ref = wordmark_metrics(c, size)
    h = ref * w["k"]
    sw, _ = symbol_bounds_w(c, h)
    if not stacked:
        sym_top = baseline - ref / 2 - h / 2
        gap = h * 0.55
        s = symbol_svg_el(c, x, sym_top, h, ink, accent)
        t, _ = text_el(w["text"], w["font"], size, x + sw + gap, baseline, ink, w["var"], w["tracking"])
        return s + t, sw + gap + width, sym_top, sym_top + h
    h *= 1.9
    sw, _ = symbol_bounds_w(c, h)
    cx = x + width / 2
    sym_top = baseline - ref - h * 0.30 - h
    s = symbol_svg_el(c, cx - sw / 2, sym_top, h, ink, accent)
    t, _ = text_el(w["text"], w["font"], size, x, baseline, ink, w["var"], w["tracking"])
    return s + t, width, sym_top, baseline

def svg_doc(w, h, body, bg=None):
    bgr = f'<rect width="{w}" height="{h}" fill="{bg}"/>' if bg else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'
            f'{bgr}{body}</svg>')

def png(svg, scale=1.0):
    return Image.open(io.BytesIO(cairosvg.svg2png(bytestring=svg.encode(), scale=scale))).convert("RGBA")

def write(path, data):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as f:
        f.write(data)

# ------------------------------------------------------------------ banners
def banner(c, mode, color):
    """1280x320 README banner sketch. mode: 'light' | 'dark'."""
    p = c["pal"]
    W, H = 1280, 320
    if color:
        bg, ink, muted, acc = (p["paper"], p["ink"], p["muted"], p["accent"]) if mode == "light" else (p["dark_bg"], p["dark_ink"], p["dark_muted"], p["accent"])
    else:
        bg, ink, muted, acc = ("#FFFFFF", "#111111", "#666666", None) if mode == "light" else ("#0D1117", "#E6EDF3", "#8B949E", None)
    tint = acc if acc else muted
    s = c["sub"]
    body = ""
    if c["id"] == "1-joint":
        # big cropped joint on the right, low emphasis; lockup + tagline left
        prim, accg = c["parts"]()
        big = 560
        op = "0.10" if not color else "0.12"
        body += f'<g opacity="{op}">{symbol_svg_el(c, 860, -60, big, ink)}</g>'
        lk, lw, _, _ = lockup(c, 96, 158, 64, ink, acc)
        body += lk
        t, _ = text_el(c["tagline"], s["font"], 30, 96 + 0, 224, muted, s["var"])
        body += t
    elif c["id"] == "2-benchmark":
        # a full-width datum line with survey ticks; arrow sits on it
        y = 196
        body += f'<rect x="0" y="{y}" width="{W}" height="4" fill="{tint}"/>'
        for i, x in enumerate(range(96, W, 32)):
            hh = 14 if i % 5 == 0 else 7
            body += f'<rect x="{x}" y="{y + 4}" width="1.5" height="{hh}" fill="{muted}"/>'
        lk, lw, _, _ = lockup(c, 96, 150, 56, ink, acc)
        body += lk
        t, _ = text_el(c["tagline"], s["font"], 22, 96, 252, ink, s["var"])
        body += t
        t, _ = text_el("github.com/AurbitWorks", s["font"], 16, W - 96, 252, muted, s["var"], anchor="end")
        body += t
    else:
        # centred inscription: seal above, tracked serif wordmark, rule, tagline
        width, ref = wordmark_metrics(c, 52)
        lk, lw, top, bot = lockup(c, 0, 0, 52, ink, acc, stacked=True)
        total_h = bot - top
        dy = 40 - top + (H - 80 - total_h - 70) / 2
        body += f'<g transform="translate({(W - width) / 2:.2f} {dy:.2f})">{lk}</g>'
        base = dy
        body += f'<rect x="{W / 2 - 28}" y="{base + 30}" width="56" height="1.5" fill="{tint}"/>'
        t, _ = text_el(c["tagline"], s["font"], 26, W / 2, base + 76, muted, {"wght": 400, "opsz": 20}, anchor="middle")
        body += t
    return svg_doc(W, H, body, bg)

# ------------------------------------------------------------------ boards
LBL = dict(font="plexmono-regular")

def label(text, x, y, size=18, fill="#555555", anchor="start"):
    return text_el(text, LBL["font"], size, x, y, fill, None, 0.0, anchor)[0]

def grid_view(c, x, y, size):
    """Symbol on its 24-unit construction grid."""
    u = size / 24
    g = f'<rect x="{x}" y="{y}" width="{size}" height="{size}" fill="#FFFFFF" stroke="#DDDDDD"/>'
    for i in range(25):
        col = "#C9D3E0" if i in (3, 12, 21) else "#EEEEEE"
        g += f'<line x1="{x + i * u}" y1="{y}" x2="{x + i * u}" y2="{y + size}" stroke="{col}" stroke-width="1"/>'
        g += f'<line x1="{x}" y1="{y + i * u}" x2="{x + size}" y2="{y + i * u}" stroke="{col}" stroke-width="1"/>'
    prim, acc = c["parts"]()
    d = M.to_svg_path(unary_union(prim + acc), u, x, y)
    g += f'<path fill="#111111" fill-opacity="0.88" fill-rule="evenodd" d="{d}"/>'
    return g

def avatar_svg(c, size, fg, bg, accent=None, shape="rounded"):
    pad = size * 0.2
    h = size - 2 * pad
    sw, _ = symbol_bounds_w(c, h)
    clip = (f'<clipPath id="k"><rect width="{size}" height="{size}" rx="{size * 0.12}"/></clipPath>' if shape == "rounded"
            else f'<clipPath id="k"><circle cx="{size / 2}" cy="{size / 2}" r="{size / 2}"/></clipPath>')
    body = (f'<defs>{clip}</defs><g clip-path="url(#k)"><rect width="{size}" height="{size}" fill="{bg}"/>'
            f'{symbol_svg_el(c, (size - sw) / 2, pad, h, fg, accent)}</g>')
    return svg_doc(size, size, body)

def board(c, color):
    p = c["pal"]
    W, H = 1600, 2060
    if color:
        L = dict(bg=p["paper"], ink=p["ink"], muted=p["muted"], acc=p["accent"])
        D = dict(bg=p["dark_bg"], ink=p["dark_ink"], muted=p["dark_muted"], acc=p["accent"])
    else:
        L = dict(bg="#FFFFFF", ink="#111111", muted="#666666", acc=None)
        D = dict(bg="#0D1117", ink="#E6EDF3", muted="#8B949E", acc=None)
    b = ""
    num = c["id"].split("-")[0]
    b += label(f"AURBITWORKS / PHASE 3 / CONCEPT {num}", 60, 70, 18, "#888888")
    b += label("COLOUR" if color else "MONOCHROME", W - 60, 70, 18, "#888888", "end")
    b += text_el(c["name"], "plexsans", 64, 60, 150, "#111111", {"wght": 600, "wdth": 100})[0]
    # idea, wrapped
    words, line, lines = c["idea"].split(), "", []
    for wd in words:
        if len(line) + len(wd) > 92:
            lines.append(line); line = wd
        else:
            line = f"{line} {wd}".strip()
    lines.append(line)
    for i, ln in enumerate(lines):
        b += text_el(ln, "plexsans", 22, 60, 196 + i * 32, "#444444", {"wght": 400, "wdth": 100})[0]

    top = 300
    if not color:
        b += label("CONSTRUCTION · 24-UNIT GRID", 60, top, 16)
        b += grid_view(c, 60, top + 16, 400)
    else:
        b += label(f"PALETTE · {p['name'].upper()}", 60, top, 16)
        sw_y = top + 16
        swatches = [("Ink", p["ink"]), ("Paper", p["paper"]), ("Muted", p["muted"]), (p["accent_name"], p["accent"]),
                    ("Dark ground", p["dark_bg"]), ("Dark ink", p["dark_ink"])]
        for i, (nm, hx) in enumerate(swatches):
            yy = sw_y + i * 66
            b += f'<rect x="60" y="{yy}" width="56" height="56" rx="4" fill="{hx}" stroke="#00000022"/>'
            b += text_el(nm, "plexsans", 18, 132, yy + 22, "#222222", {"wght": 600, "wdth": 100})[0]
            cw, cd = contrast(hx, GH_LIGHT), contrast(hx, GH_DARK)
            b += label(f"{hx.upper()}  {cw:4.1f}:1 on #fff  {cd:4.1f}:1 on #0d1117", 132, yy + 48, 14, "#555555")

    # lockups light/dark
    lx, lw_ = 520, 1020
    for j, (T, nm) in enumerate(((L, "LIGHT"), (D, "DARK"))):
        yy = top + 16 + j * 208
        b += label(f"PRIMARY LOCKUP · {nm}", lx, yy - 4 if j == 0 else yy - 4, 16) if j == 0 else ""
        b += f'<rect x="{lx}" y="{yy + (10 if j else 10)}" width="{lw_}" height="190" fill="{T["bg"]}" stroke="#E2E2E2"/>'
        stacked = c["id"] == "3-keystone"
        size = 58 if not stacked else 30
        width, ref = wordmark_metrics(c, size)
        lk, w_, t0, b0 = lockup(c, 0, 0, size, T["ink"], T["acc"], stacked=stacked)
        ox = lx + (lw_ - w_) / 2 - (0 if not stacked else 0)
        oy = yy + 10 + 95 - (t0 + b0) / 2
        b += f'<g transform="translate({ox:.1f} {oy:.1f})">{lk}</g>'

    # size ladder placeholder area (filled by PIL), and avatar mocks
    sy = 760
    b += label("SMALL-SIZE TEST · TRUE PIXELS, MAGNIFIED 5× (16 / 20 / 24 / 32 PX)", 60, sy, 16)
    b += label("GITHUB AVATAR · ROUNDED / CIRCLE CROP · 120 PX AND 40 PX", 1040, sy, 16)
    # banners
    by = 1180
    b += label("README BANNER SKETCH · 1280×320 · LIGHT", 60, by, 16)
    b += label("README BANNER SKETCH · 1280×320 · DARK", 60, by + 440, 16)
    base = png(svg_doc(W, H, b, "#FAFAFA"))

    # true-pixel renders
    def sym_png(px, T):
        return png(avatar_svg(c, px, T["ink"], T["bg"], T["acc"], shape="square"), 1.0)
    x = 60
    for px in (16, 20, 24, 32):
        for j, T in enumerate((L, D)):
            im = sym_png(px, T).resize((px * 5, px * 5), Image.NEAREST)
            base.paste(im, (x, sy + 24 + j * 180))
        x += 32 * 5 + 40
    # avatars
    ax = 1040
    for j, T in enumerate((D, L)):
        for k, shape in enumerate(("rounded", "circle")):
            av = png(avatar_svg(c, 120, T["ink"], T["bg"], T["acc"], shape))
            base.paste(av, (ax + k * 140, sy + 24 + j * 180), av)
        small = png(avatar_svg(c, 40, T["ink"], T["bg"], T["acc"], "rounded"))
        base.paste(small, (ax + 300, sy + 24 + j * 180 + 40), small)
    for j, mode in enumerate(("light", "dark")):
        bn = png(banner(c, mode, color), 1480 / 1280)
        base.paste(bn, (60, by + 20 + j * 440), bn)
    return base

# avatar_svg "square" shape support
_orig_avatar = avatar_svg
def avatar_svg(c, size, fg, bg, accent=None, shape="rounded"):
    if shape == "square":
        pad = size * 0.125   # the 24-grid's own 3-unit margin
        h = size - 2 * pad
        sw, _ = symbol_bounds_w(c, h)
        return svg_doc(size, size, symbol_svg_el(c, (size - sw) / 2, pad, h, fg, accent), bg)
    return _orig_avatar(c, size, fg, bg, accent, shape)

# ------------------------------------------------------------------ main
def main():
    report = []
    for c in CONCEPTS:
        d = os.path.join(OUT, c["id"])
        p = c["pal"]
        # standalone symbol files
        for nm, fg in (("black", "#111111"), ("white", "#FFFFFF")):
            write(f"{d}/symbol-{nm}.svg", svg_doc(240, 240, symbol_svg_el(c, 30 + (180 - symbol_bounds_w(c, 180)[0]) / 2, 30, 180, fg)))
        write(f"{d}/symbol-color.svg", svg_doc(240, 240, symbol_svg_el(c, 30 + (180 - symbol_bounds_w(c, 180)[0]) / 2, 30, 180, p["ink"], p["accent"])))
        # lockups
        stacked = c["id"] == "3-keystone"
        for nm, ink, acc in (("black", "#111111", None), ("white", "#FFFFFF", None), ("color-light", p["ink"], p["accent"]), ("color-dark", p["dark_ink"], p["accent"])):
            lk, w_, t0, b0 = lockup(c, 0, 0, 64, ink, acc, stacked=stacked)
            pad = 24
            desc = 0.28 * 64
            hh = (b0 + desc) - t0
            write(f"{d}/lockup-{nm}.svg", svg_doc(round(w_ + 2 * pad), round(hh + 2 * pad), f'<g transform="translate({pad} {pad - t0:.2f})">{lk}</g>'))
        for mode in ("light", "dark"):
            write(f"{d}/banner-mono-{mode}.svg", banner(c, mode, False))
            write(f"{d}/banner-color-{mode}.svg", banner(c, mode, True))
        board(c, False).convert("RGB").save(f"{d}/board-1-monochrome.png", optimize=True)
        board(c, True).convert("RGB").save(f"{d}/board-2-colour.png", optimize=True)
        rep = {k: (round(contrast(p[k], GH_LIGHT), 2), round(contrast(p[k], GH_DARK), 2)) for k in ("ink", "muted", "accent", "dark_ink", "dark_muted")}
        rep["ink/paper"] = round(contrast(p["ink"], p["paper"]), 2)
        rep["muted/paper"] = round(contrast(p["muted"], p["paper"]), 2)
        rep["dark_ink/dark_bg"] = round(contrast(p["dark_ink"], p["dark_bg"]), 2)
        rep["dark_muted/dark_bg"] = round(contrast(p["dark_muted"], p["dark_bg"]), 2)
        rep["accent/paper"] = round(contrast(p["accent"], p["paper"]), 2)
        rep["accent/dark_bg"] = round(contrast(p["accent"], p["dark_bg"]), 2)
        report.append((c["id"], rep))
    for cid, rep in report:
        print(cid, rep)

if __name__ == "__main__":
    main()
