"""Joint refinement study: seam width and lap depth, shown at true pixel sizes."""
import io, sys
sys.path.insert(0, "/tmp/aw-build")
import cairosvg
from PIL import Image
from shapely.ops import unary_union
from marks import to_svg_path
from typeset import text_path
from joint import joint_pieces, STUDY, SMALL16

INK, ACC, PAPER, DARK = "#17181A", "#D4502A", "#F4F1EA", "#121314"

def sym_svg(px, kw, fg, acc, bg, grid=24):
    ink, ac = joint_pieces(**({"grid": grid} | kw))
    s = px / grid
    body = f'<rect width="{px}" height="{px}" fill="{bg}"/>'
    body += f'<path fill="{fg}" d="{to_svg_path(ink, s)}"/><path fill="{acc}" d="{to_svg_path(ac, s)}"/>'
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{px}" height="{px}">{body}</svg>'

def r(svg):
    return Image.open(io.BytesIO(cairosvg.svg2png(bytestring=svg.encode()))).convert("RGB")

def lbl(img, text, x, y, size=18, fill="#333333", font="plexmono-regular"):
    d, w, _ = text_path(text, font, size)
    W, H = img.size
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}"><path fill="{fill}" transform="translate({x} {y})" d="{d}"/></svg>'
    layer = Image.open(io.BytesIO(cairosvg.svg2png(bytestring=svg.encode()))).convert("RGBA")
    img.paste(layer, (0, 0), layer)

rows = STUDY + [("S16 · 16 px pixel master", dict(SMALL16), "16-unit grid; all edges on whole pixels")]
W, RH = 1720, 300
sheet = Image.new("RGB", (W, 140 + RH * len(rows)), "#FAFAFA")
lbl(sheet, "AURBITWORKS / PHASE 3B / JOINT SYMBOL REFINEMENT STUDY", 60, 60, 18, "#888888")
lbl(sheet, "Large · then true pixels at 16 / 24 / 32 / 48 (magnified 4x / 4x / 3x / 2x) · mono and colour, light and dark", 60, 100, 18, "#555555")
for i, (name, kw, note) in enumerate(rows):
    y0 = 140 + i * RH
    grid = kw.pop("grid", 24)
    lbl(sheet, name, 60, y0 + 30, 22, "#111111", "plexsans")
    lbl(sheet, note, 60, y0 + 58, 16, "#666666")
    big = r(sym_svg(200, kw, INK, INK, "#FFFFFF", grid))
    sheet.paste(big, (60, y0 + 80))
    x = 300
    sizes = (16, 24, 32, 48) if grid == 24 else (16,)
    for px in sizes:
        combos = [(INK, INK, "#FFFFFF"), (INK, ACC, PAPER), ("#F1EEE7", ACC, DARK)]
        for j, (fg, ac, bg) in enumerate(combos):
            m = {16: 4, 24: 4, 32: 3, 48: 2}[px]
            im = r(sym_svg(px, kw, fg, ac, bg, grid)).resize((px * m, px * m), Image.NEAREST)
            sheet.paste(im, (x + j * (px * m + 10), y0 + 80))
        x += 3 * (px * m + 10) + 30
        if x > W - 100:
            break
    # true 1x renders for honest viewing
    tx = 300 if grid == 24 else 600
    if grid != 24:
        for j, (fg, ac, bg) in enumerate([(INK, INK, "#FFFFFF"), (INK, ACC, PAPER), ("#F1EEE7", ACC, DARK)]):
            sheet.paste(r(sym_svg(16, kw, fg, ac, bg, 16)), (tx + j * 30, y0 + 110))
        lbl(sheet, "actual size", tx, y0 + 160, 14, "#888888")
sheet.save(sys.argv[1], optimize=True)
print(sys.argv[1])
