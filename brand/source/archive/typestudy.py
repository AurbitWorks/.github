"""Wordmark typeface study: 'AurbitWorks' in candidate sans-serifs, with the symbol and tagline."""
import io, sys
sys.path.insert(0, "/tmp/aw-build")
import cairosvg
from PIL import Image
from marks import to_svg_path
from typeset import text_path
from joint import joint_pieces

INK, ACC, MUTED = "#17181A", "#D4502A", "#5E6166"
CANDS = [
    ("T1 · Archivo 640 · width 100 (Phase 3)", "archivo", {"wght": 640, "wdth": 100}, -0.012),
    ("T2 · Archivo 600 · width 108 (semi-expanded)", "archivo", {"wght": 600, "wdth": 108}, -0.005),
    ("T3 · Archivo 700 · width 112", "archivo", {"wght": 700, "wdth": 112}, -0.005),
    ("T4 · Inter Tight 640", "intertight", {"wght": 640}, -0.015),
    ("T5 · Hanken Grotesk 650", "hanken", {"wght": 650}, -0.015),
    ("T6 · Schibsted Grotesk 650", "schibsted", {"wght": 650}, -0.015),
    ("T7 · IBM Plex Sans 600", "plexsans", {"wght": 600, "wdth": 100}, -0.01),
]
W, RH = 1600, 190
parts = []
def t(text, font, size, x, y, fill, var=None, tr=0.0):
    d, w, cap = text_path(text, font, size, var, tr)
    parts.append(f'<path fill="{fill}" transform="translate({x:.1f} {y:.1f})" d="{d}"/>')
    return w, cap
t("AURBITWORKS / PHASE 3B / WORDMARK TYPEFACE STUDY", "plexmono-regular", 18, 60, 60, "#888888")
t("Same symbol, size and colour in every row. Only the typeface changes. All fonts are SIL Open Font License.", "plexmono-regular", 16, 60, 92, "#555555")
for i, (name, font, var, tr) in enumerate(CANDS):
    y = 130 + i * RH
    parts.append(f'<rect x="40" y="{y}" width="{W-80}" height="{RH-16}" fill="#FFFFFF"/>')
    t(name, "plexmono-regular", 15, 60, y + 28, "#777777")
    size = 64
    _, _, cap = text_path("AurbitWorks", font, size, var, tr)
    h = cap * 1.32
    base = y + 120
    top = base - cap / 2 - h / 2
    ink, ac = joint_pieces()
    s = h / 18
    parts.append(f'<path fill="{INK}" d="{to_svg_path(ink, s, 60 - 3*s, top - 3*s)}"/><path fill="{ACC}" d="{to_svg_path(ac, s, 60 - 3*s, top - 3*s)}"/>')
    w, _ = t("AurbitWorks", font, size, 60 + h * 1.55, base, INK, var, tr)
    wt = dict(var); wt["wght"] = 420
    t("Software built to be kept.", font, 26, 60 + h * 1.55 + w + 60, base - 4, MUTED, wt, 0)
    t("Fewer products. Built deeper. 0123456789", font, 18, 60 + h * 1.55 + w + 60, base + 30, "#999999", wt, 0)
H = 130 + RH * len(CANDS) + 20
svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}"><rect width="{W}" height="{H}" fill="#FAFAFA"/>{"".join(parts)}</svg>'
Image.open(io.BytesIO(cairosvg.svg2png(bytestring=svg.encode()))).convert("RGB").save(sys.argv[1], optimize=True)
print(sys.argv[1])
