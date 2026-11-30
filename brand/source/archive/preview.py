"""Quick preview: each mark large, plus true-size renders magnified with nearest-neighbour."""
import io, sys
import cairosvg
from PIL import Image
sys.path.insert(0, "/tmp/aw-build")
from marks import MARKS, symbol_svg

def render(name, px, fg, bg):
    png = cairosvg.svg2png(bytestring=symbol_svg(name, fill=fg, size=240, bg=bg).encode(), output_width=px, output_height=px)
    return Image.open(io.BytesIO(png)).convert("RGB")

names = list(MARKS)
W = 1400
rowh = 360
sheet = Image.new("RGB", (W, rowh * len(names)), "#ffffff")
for i, n in enumerate(names):
    y = i * rowh
    sheet.paste(render(n, 240, "#111111", "#ffffff"), (20, y + 30))
    x = 300
    for px in (16, 20, 24, 32):
        for j, (fg, bg) in enumerate((("#111111", "#ffffff"), ("#e6edf3", "#0d1117"))):
            im = render(n, px, fg, bg).resize((px * 5, px * 5), Image.NEAREST)
            sheet.paste(im, (x, y + 20 + j * 170))
        x += 32 * 5 + 30
out = sys.argv[1]
sheet.save(out)
print(out)
