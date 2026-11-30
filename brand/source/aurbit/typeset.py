"""Set text as SVG outlines (HarfBuzz shaping + fontTools outlines).

Logo artwork never relies on installed fonts: every glyph is converted to a path.
"""
import os
from functools import lru_cache
import uharfbuzz as hb
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen

_FONT_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "fonts")
FONTS = {
    "archivo": os.path.join(_FONT_DIR, "Archivo-Variable.ttf"),
    "plexmono": os.path.join(_FONT_DIR, "IBMPlexMono-Regular.ttf"),
}


@lru_cache(None)
def _load(key):
    path = FONTS[key]
    return TTFont(path), hb.Face(hb.Blob.from_file_path(path))


def text_path(text, font, size, variations=None, tracking=0.0):
    """Return (path_d, advance_width, cap_height) with the baseline at y = 0.

    `tracking` is in em (0.01 = +1 % of the font size between letters).
    """
    if not text:
        return "", 0.0, 0.0
    tt, face = _load(font)
    hbfont = hb.Font(face)
    if variations:
        hbfont.set_variations(variations)
    buf = hb.Buffer()
    buf.add_str(text)
    buf.guess_segment_properties()
    hb.shape(hbfont, buf, {"kern": True, "liga": False})
    upem = tt["head"].unitsPerEm
    scale = size / upem
    gs = tt.getGlyphSet(location=variations or None)
    order = tt.getGlyphOrder()
    pen = SVGPathPen(gs, ntos=lambda v: (f"{v:.2f}").rstrip("0").rstrip("."))
    x = 0.0
    n = len(buf.glyph_infos)
    for i, (info, pos) in enumerate(zip(buf.glyph_infos, buf.glyph_positions)):
        t = TransformPen(pen, (scale, 0, 0, -scale, x + pos.x_offset * scale, -pos.y_offset * scale))
        gs[order[info.codepoint]].draw(t)
        x += pos.x_advance * scale
        if i < n - 1:
            x += tracking * size
    bp = BoundsPen(gs)
    gs["H"].draw(bp)
    return pen.getCommands(), x, bp.bounds[3] * scale
