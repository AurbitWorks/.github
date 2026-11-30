"""AurbitWorks Joint symbol: the single source of truth for the mark's geometry.

The mark is a square split by one stepped seam into two identical pieces;
each piece is the other rotated 180 degrees about the centre of the mark.

Approved 2026-11-30:
  * primary master: 18 x 18 unit mark on a 24-unit grid, 3-unit margin,
    seam centre lines on the thirds (x = 9 and 15), 2-unit seam
  * 32 px and 16 px pixel masters for small sizes (optical sizing)
"""
from shapely.geometry import Polygon, box as _box
from shapely import affinity

# ---------------------------------------------------------------- masters
MASTERS = {
    # Crisp at 24, 48, 72, 96 px and every multiple of 24. Used for all vector artwork.
    "primary": dict(grid=24, box=(3, 3, 21, 21), a=9, b=15, gap=2.0),
    # 32 px: 25 px mark (odd, so a 3 px seam lands on whole pixels around the
    # half-pixel centre). Seam centres 11.5 / 19.5 keep the thirds.
    "m32": dict(grid=32, box=(3, 3, 28, 28), a=11.5, b=19.5, gap=3.0),
    # 16 px: 14 px mark, 2 px seam. A slightly heavier seam keeps the joint visible.
    "m16": dict(grid=16, box=(1, 1, 15, 15), a=6, b=10, gap=2.0),
}


def master_for(px):
    """Pick the pixel master for a rendering size in CSS pixels."""
    if px <= 20:
        return "m16"
    if 28 <= px <= 40:
        return "m32"
    return "primary"


def joint_pieces(grid=24, box=(3, 3, 21, 21), a=9, b=15, gap=2.0):
    """Return (ink_piece, accent_piece) as shapely polygons in grid units.

    Only the seam is cut; the mark's outer edges stay exactly on `box`.
    """
    x0, y0, x1, y1 = box
    e = gap / 2
    mid = (y0 + y1) / 2
    seam = [(a, y0 - e), (a, mid), (b, mid), (b, y1 + e)]
    outer = _box(x0 - e, y0 - e, x1 + e, y1 + e)
    left = Polygon([(x0 - e, y0 - e), *seam, (x0 - e, y1 + e)])
    right = outer.difference(left)
    shrink = lambda p: p.buffer(-e, join_style="mitre", mitre_limit=10)
    return shrink(left), shrink(right)


def path_d(geom, scale=1.0, dx=0.0, dy=0.0, ndp=3):
    """SVG path data for a (Multi)Polygon, scaled then translated."""
    g = affinity.affine_transform(geom, [scale, 0, 0, scale, dx, dy])
    out = []
    for p in getattr(g, "geoms", [g]):
        for ring in [p.exterior, *p.interiors]:
            pts = list(ring.coords)[:-1]
            fmt = lambda v: (f"{v:.{ndp}f}").rstrip("0").rstrip(".")
            out.append("M" + " ".join(f"{fmt(x)} {fmt(y)}" for x, y in pts) + "Z")
    return "".join(out)


def symbol_paths(master="primary", x=0.0, y=0.0, height=None):
    """(ink_d, accent_d) for the mark whose visible top-left is (x, y) and visible height is `height`.

    With height=None the paths are returned in the master's own grid units.
    """
    k = MASTERS[master]
    ink, acc = joint_pieces(**k)
    x0, y0, x1, _ = k["box"]
    s = 1.0 if height is None else height / (x1 - x0)
    dx = x - x0 * s if height is not None else 0.0
    dy = y - y0 * s if height is not None else 0.0
    return path_d(ink, s, dx, dy), path_d(acc, s, dx, dy)


def seam_field(x, y, w, h, unit, ramp=False):
    """Polylines for the 'seam field' pattern inside the rectangle (x, y, w, h).

    Each 24-unit cell carries the mark's seam (enters top at 9, leaves bottom at 15);
    alternate rows are rotated 180 degrees, so every column becomes one continuous
    stepped line. Returns a list of (path_d, column_fraction).
    """
    u = unit / 24
    cols = int(w / unit) + 2
    rows = int(h / unit) + 3
    out = []
    for c in range(-1, cols):
        pts = []
        for r in range(-1, rows):
            cx, cy = x + c * unit, y + r * unit
            seq = [(9, 0), (9, 12), (15, 12), (15, 24)] if r % 2 == 0 else [(15, 0), (15, 12), (9, 12), (9, 24)]
            pts += [(cx + a * u, cy + b * u) for a, b in seq]
        d = "M" + " L".join(f"{px:.2f} {py:.2f}" for px, py in pts)
        frac = max(0.0, min(1.0, (c + 0.5) / max(1, cols - 3))) if ramp else 1.0
        out.append((d, frac))
    return out
