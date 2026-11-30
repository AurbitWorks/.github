"""Parametric Joint symbol for AurbitWorks.

The mark is a square split by one stepped seam into two identical pieces
(each is the other rotated 180 degrees about the centre of the mark).

  box       (x0, y0, x1, y1): the visible mark's outer edges, in grid units
  a, b      x of the upper and lower vertical seam centre lines
  gap       seam width in grid units

Only the seam is cut. The outer edges of the mark stay exactly on the box.
(The Phase 3 concepts also shrank the outer edges by gap/2. That bug is fixed here.)
"""
from shapely.geometry import Polygon, box as _box


def joint_pieces(grid=24, box=(3, 3, 21, 21), a=9, b=15, gap=2.0, margin=None):
    if margin is not None:                       # backwards-compatible: square box from a margin
        box = (margin, margin, grid - margin, grid - margin)
    x0, y0, x1, y1 = box
    e = gap / 2
    mid = (y0 + y1) / 2
    seam = [(a, y0 - e), (a, mid), (b, mid), (b, y1 + e)]
    outer = _box(x0 - e, y0 - e, x1 + e, y1 + e)
    left = Polygon([(x0 - e, y0 - e), *seam, (x0 - e, y1 + e)])
    right = outer.difference(left)
    s = lambda p: p.buffer(-e, join_style="mitre", mitre_limit=10)
    return s(left), s(right)            # (ink piece, accent piece)


# Variants compared in the refinement study. Each entry is (label, kwargs, note).
STUDY = [
    ("R0 · Phase 3 original", dict(a=9, b=15, gap=2.0), "Thirds; 2-unit seam"),
    ("R1 · Wide seam", dict(a=9, b=15, gap=3.0), "3-unit seam (reviewer suggestion)"),
    ("R2 · Fine seam", dict(a=9, b=15, gap=1.5), "1.5-unit seam"),
    ("R3 · Deep lap", dict(a=8, b=16, gap=2.0), "Overlap widened to 8 units"),
    ("R4 · Shallow lap", dict(a=10, b=14, gap=2.0), "Overlap narrowed to 4 units"),
]

# Pixel masters. Every edge lands on a whole pixel at the master's own size.
MASTERS = {
    # 24-grid primary: 18-unit mark, seam on thirds (9, 15), 2-unit seam (11.1% of the mark).
    # Crisp at 24, 48, 72, 96 px and any multiple of 24.
    "primary": dict(grid=24, box=(3, 3, 21, 21), a=9, b=15, gap=2.0),
    # 32 px master: 25 px mark (odd, so a 3 px seam can sit on whole pixels around the
    # half-pixel centre), seam 3 px (12% of the mark), seam centres 11.5 / 19.5 = thirds.
    # The mark sits 0.5 px left/up of centre in the 32 px frame, which is imperceptible.
    "m32": dict(grid=32, box=(3, 3, 28, 28), a=11.5, b=19.5, gap=3.0),
    # 16 px master: 14 px mark, 2 px seam (14% of the mark): a small-size hint.
    "m16": dict(grid=16, box=(1, 1, 15, 15), a=6, b=10, gap=2.0),
}
PRIMARY = MASTERS["primary"]
SMALL16 = MASTERS["m16"]


def master_for(px):
    if px <= 20:
        return "m16"
    if 28 <= px <= 40:
        return "m32"
    return "primary"
