"""AurbitWorks concept symbols, constructed on a 24-unit grid (y axis points down).

Each function returns a shapely geometry in 0..24 space. Pieces are drawn on
their shared centre line, then shrunk with a mitred negative buffer, so the
gap between pieces is exactly GAP units at every angle.
"""
import math
from shapely.geometry import Polygon, LineString, box
from shapely.ops import unary_union
from shapely import affinity

GAP = 2.0  # 2 grid units = 2px at 24px rendering


def _shrink(poly, gap=GAP):
    return poly.buffer(-gap / 2, join_style="mitre", mitre_limit=10)


# ---------------------------------------------------------------- 1. Joint
def joint_dovetail():
    """Two blocks locked by a single dovetail.

    The right block's tail flares as it enters the left block, so the pieces
    can't be pulled apart sideways. Joinery that resists load, built to hold.
    """
    outer = box(3, 3, 21, 21)
    cx = 13.5           # joint line
    tip = 6.5           # how far the tail reaches into the left block
    # tail: narrow at the joint line, wide at the tip (dovetail flare)
    tail = Polygon([(cx + 0.01, 9.5), (tip, 7.0), (tip, 17.0), (cx + 0.01, 14.5)])
    right = unary_union([box(cx, 3, 21, 21), tail])
    left = outer.difference(right)
    return unary_union([_shrink(left), _shrink(right)])


def joint_finger():
    """Alternative: finger (box) joint, three interlocking fingers."""
    outer = box(3, 3, 21, 21)
    right = unary_union([box(14, 3, 21, 21), box(10, 9, 14, 15)])
    left = outer.difference(right)
    return unary_union([_shrink(left), _shrink(right)])


def _seam_split(seam, outer=(3, 3, 21, 21)):
    """Split the outer square into left/right pieces along a top-to-bottom seam polyline."""
    x0, y0, x1, y1 = outer
    left = Polygon([(x0, y0), *seam, (x0, y1)])
    right = box(*outer).difference(left)
    return left, right


def joint_scarf():
    """Hooked scarf joint: two congruent pieces (180-degree rotations of each other).

    Each hooks into the other. Scarf joints join timbers end to end to make a
    beam longer than any single piece: the long build, as a piece of joinery.
    """
    seam = [(10, 3), (10, 7), (16, 7), (16, 12), (8, 12), (8, 17), (14, 17), (14, 21)]
    l, r = _seam_split(seam)
    return unary_union([_shrink(l), _shrink(r)])


def joint_step():
    """Simplest lap: a single stepped seam through the centre."""
    seam = [(9, 3), (9, 12), (15, 12), (15, 21)]
    l, r = _seam_split(seam)
    return unary_union([_shrink(l), _shrink(r)])


def joint_pegged():
    """Pegged lap joint: two congruent blocks fitted along a stepped seam, locked by one peg.

    Traditional joinery locks a lap with a wooden peg (trenail) instead of nails or glue,
    so it can be taken apart, repaired, and still hold for generations.
    """
    from shapely.geometry import Point
    seam = [(9, 3), (9, 12), (15, 12), (15, 21)]
    l, r = _seam_split(seam)
    body = unary_union([_shrink(l), _shrink(r)])
    peg = Point(12, 12)
    return unary_union([body.difference(peg.buffer(4.2, 64)), peg.buffer(2.2, 64)])


# ------------------------------------------------------------ 2. Benchmark
def benchmark():
    """Surveyor's benchmark: a datum bar, with a broad arrow pointing up at it.

    A permanent reference line that later work is measured from.
    """
    w = 3.2  # stroke weight in grid units
    bar = box(3, 3.5, 21, 3.5 + w)
    apex_y = 3.5 + w + GAP
    apex = (12, apex_y)
    base_y = 21
    legs = [
        LineString([apex, (12, base_y + 3)]),
        LineString([apex, (3.4, base_y + 3)]),
        LineString([apex, (20.6, base_y + 3)]),
    ]
    arrow = unary_union([l.buffer(w / 2, cap_style="flat", join_style="mitre") for l in legs])
    # flat top at the apex, flat feet on the baseline
    arrow = arrow.intersection(box(0, apex_y, 24, base_y))
    return unary_union([bar, arrow])


# ------------------------------------------------------------- 3. Keystone
def keystone():
    """A round arch of three stones: two springers and a raised keystone.

    The keystone is the last stone set and the one that lets the arch carry
    load. It sits slightly proud of the arch, as real keystones often do.
    """
    c = (12, 13.0)
    r_out, r_in = 9.4, 3.4
    base = 21

    def ring(r1, r2, a0, a1, n=96):
        # angles in degrees, measured counter-clockwise from +x with y pointing UP
        pts = []
        for i in range(n + 1):
            a = math.radians(a0 + (a1 - a0) * i / n)
            pts.append((c[0] + r2 * math.cos(a), c[1] - r2 * math.sin(a)))
        for i in range(n, -1, -1):
            a = math.radians(a0 + (a1 - a0) * i / n)
            pts.append((c[0] + r1 * math.cos(a), c[1] - r1 * math.sin(a)))
        return Polygon(pts)

    half = 19  # keystone half-angle (degrees)
    left_stone = unary_union([ring(r_in, r_out, 90 + half, 180), box(c[0] - r_out, c[1] - 0.5, c[0] - r_in, base)])
    right_stone = unary_union([ring(r_in, r_out, 0, 90 - half), box(c[0] + r_in, c[1] - 0.5, c[0] + r_out, base)])
    key = ring(r_in - 0.8, r_out + 2.0, 90 - half, 90 + half)
    pieces = [left_stone, right_stone, key]
    # cut the joints: each piece shrinks by GAP/2 on every side
    return unary_union([_shrink(p) for p in pieces])


def _arch_ring(c, r1, r2, a0, a1, n=96):
    pts = []
    for i in range(n + 1):
        a = math.radians(a0 + (a1 - a0) * i / n)
        pts.append((c[0] + r2 * math.cos(a), c[1] - r2 * math.sin(a)))
    for i in range(n, -1, -1):
        a = math.radians(a0 + (a1 - a0) * i / n)
        pts.append((c[0] + r1 * math.cos(a), c[1] - r1 * math.sin(a)))
    return Polygon(pts)


def keystone_flush():
    """Round arch of three stones, keystone flush with the arch, legs to the ground."""
    c, r_out, r_in, base, half = (12, 12.5), 9.5, 3.8, 21, 20
    L = unary_union([_arch_ring(c, r_in, r_out, 90 + half, 180), box(c[0] - r_out, c[1] - 0.5, c[0] - r_in, base)])
    R = unary_union([_arch_ring(c, r_in, r_out, 0, 90 - half), box(c[0] + r_in, c[1] - 0.5, c[0] + r_out, base)])
    K = _arch_ring(c, r_in, r_out, 90 - half, 90 + half)
    return unary_union([_shrink(p) for p in (L, R, K)])


def keystone_span():
    """A single span: half-ring of three stones resting on a solid ground course."""
    c, r_out, r_in, half = (12, 16.5), 9.5, 4.0, 20
    L = _arch_ring(c, r_in, r_out, 90 + half, 180)
    R = _arch_ring(c, r_in, r_out, 0, 90 - half)
    K = _arch_ring(c, r_in, r_out, 90 - half, 90 + half)
    ground = box(1.5, 16.5, 22.5, 21.5)
    stones = unary_union([_shrink(p) for p in (L, R, K)])
    return unary_union([stones.difference(box(0, 16.5 - GAP / 2, 24, 24)), _shrink(ground)])


def keystone_a():
    """An 'A' built as an arch: two leaning stones locked at the apex by a keystone wedge."""
    apex_y, base, w = 2.5, 21.5, 5.2
    def leg(x_foot, sign):
        x_top = 12
        return Polygon([(x_foot - w / 2, base), (x_foot + w / 2, base), (x_top + sign * 0.0 + w * 0.0, apex_y), ])
    # whole A silhouette as a triangle band, then cut keystone + crossbar course
    outer = Polygon([(2.5, base), (21.5, base), (12, apex_y)])
    inner = Polygon([(9.0, base), (15.0, base), (12, 11.5)])
    a = outer.difference(inner)
    key = Polygon([(8.5, 0), (15.5, 0), (13.6, 9.2), (10.4, 9.2)])
    left = a.intersection(box(0, 0, 12, 24)).difference(key)
    right = a.intersection(box(12, 0, 24, 24)).difference(key)
    return unary_union([_shrink(left), _shrink(right), _shrink(a.intersection(key))])


MARKS = {
    "joint-step": joint_step,
    "keystone-flush": keystone_flush,
    "keystone-span": keystone_span,
    "keystone-a": keystone_a,
}


def to_svg_path(geom, scale=1.0, dx=0.0, dy=0.0, ndp=3):
    """Even-odd SVG path data for a (Multi)Polygon."""
    geom = affinity.affine_transform(geom, [scale, 0, 0, scale, dx, dy])
    polys = getattr(geom, "geoms", [geom])
    parts = []
    for p in polys:
        for ring in [p.exterior, *p.interiors]:
            coords = list(ring.coords)[:-1]
            parts.append("M" + " L".join(f"{x:.{ndp}f} {y:.{ndp}f}" for x, y in coords) + " Z")
    return " ".join(parts)


def symbol_svg(name, fill="#111111", size=240, bg=None, pad=0):
    geom = MARKS[name]()
    s = (size - 2 * pad) / 24
    bgrect = f'<rect width="{size}" height="{size}" fill="{bg}"/>' if bg else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {size} {size}" width="{size}" height="{size}">'
            f'{bgrect}<path fill="{fill}" fill-rule="evenodd" d="{to_svg_path(geom, s, pad, pad)}"/></svg>')
