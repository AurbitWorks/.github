"""Set text as SVG outlines, using HarfBuzz for shaping and fontTools for glyph outlines."""
from functools import lru_cache
import uharfbuzz as hb
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen

FONTS = {
    "archivo": "/tmp/aw-fonts/Archivo.ttf",
    "plexmono": "/tmp/aw-fonts/PlexMono-Medium.ttf",
    "plexmono-regular": "/tmp/aw-fonts/PlexMono-Regular.ttf",
    "plexsans": "/tmp/aw-fonts/PlexSans.ttf",
    "sourceserif": "/tmp/aw-fonts/SourceSerif4.ttf",
    "intertight": "/tmp/aw-fonts/InterTight.ttf",
    "hanken": "/tmp/aw-fonts/HankenGrotesk.ttf",
    "schibsted": "/tmp/aw-fonts/SchibstedGrotesk.ttf",
}


@lru_cache(None)
def _load(key):
    path = FONTS[key]
    blob = hb.Blob.from_file_path(path)
    return TTFont(path), hb.Face(blob)


def text_path(text, font, size, variations=None, tracking=0.0):
    """Return (svg_path_d, advance_width, cap_height_px) for text, with baseline at y=0.

    tracking is in em units (0.1 = +10% of the size between letters).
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
    pen = SVGPathPen(gs)
    x = 0.0
    n = len(buf.glyph_infos)
    for i, (info, pos) in enumerate(zip(buf.glyph_infos, buf.glyph_positions)):
        name = order[info.codepoint]
        t = TransformPen(pen, (scale, 0, 0, -scale, x + pos.x_offset * scale, -pos.y_offset * scale))
        gs[name].draw(t)
        x += pos.x_advance * scale
        if i < n - 1:
            x += tracking * size
    os2 = tt["OS/2"]
    cap = getattr(os2, "sCapHeight", 0) or 0.7 * upem
    if variations:  # measure the real cap height at this instance from 'H'
        bp = BoundsPen(gs)
        gs["H"].draw(bp)
        cap = bp.bounds[3]
    return pen.getCommands(), x, cap * scale


def x_height(font, size, variations=None):
    tt, _ = _load(font)
    gs = tt.getGlyphSet(location=variations or None)
    bp = BoundsPen(gs)
    gs["x"].draw(bp)
    return bp.bounds[3] * size / tt["head"].unitsPerEm
