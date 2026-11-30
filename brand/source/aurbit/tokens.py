"""AurbitWorks design tokens (approved 2026-11-30). Change values here, then rebuild."""

COLORS = {
    # key:              (hex,       name,               role)
    "ink":              ("#17181A", "Ink",              "Primary text, symbol, wordmark"),
    "paper":            ("#F4F1EA", "Paper",            "Primary light ground"),
    "vermilion":        ("#D4502A", "Vermilion",        "Brand accent. Graphics only: the symbol's accent piece and at most one highlight per composition"),
    "vermilion_deep":   ("#B5431F", "Vermilion Deep",   "Accent text and links on light grounds"),
    "vermilion_bright": ("#E5693F", "Vermilion Bright", "Accent text and links on dark grounds"),
    "charcoal":         ("#121314", "Charcoal",         "Primary dark ground (websites, presentations)"),
    "graphite":         ("#2A2C30", "Graphite",         "Raised dark surfaces, code blocks on dark"),
    "muted":            ("#5E6166", "Muted",            "Secondary text on light grounds"),
    "stone":            ("#A3A6AB", "Stone",            "Secondary text on dark grounds"),
    "line":             ("#DDD8CC", "Line",             "Rules, borders and pattern on light grounds (decorative)"),
    "line_dark":        ("#33363A", "Line Dark",        "Rules, borders and pattern on dark grounds (decorative)"),
}
HEX = {k: v[0] for k, v in COLORS.items()}

GITHUB = {"light": "#FFFFFF", "dark": "#0D1117"}

WORDMARK = dict(text="AurbitWorks", font="archivo", variations={"wght": 600, "wdth": 108}, tracking=-0.005)
WORDMARK_UPPER = dict(text="AURBITWORKS", font="archivo", variations={"wght": 600, "wdth": 108}, tracking=0.08)
TAGLINE = dict(text="Software built to be kept.", font="archivo", variations={"wght": 420, "wdth": 100}, tracking=0.0)
PHILOSOPHY = "Fewer products. Built deeper."

# Lockup proportions, measured against the VISIBLE mark (not the 24-unit grid box)
MARK_TO_CAP = 1.32        # mark height = 1.32 x wordmark cap height
GAP_TO_MARK = 0.50        # space between mark and wordmark = 0.5 x mark height
CLEAR_TO_MARK = 1 / 3     # clear space X = 1/3 mark height, on every side
TAGLINE_TO_SIZE = 0.36    # tagline size = 0.36 x wordmark font size
TAGLINE_BASELINE = 1.9    # tagline baseline sits 1.9 x tagline size below the wordmark baseline


def _lin(c):
    c /= 255
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def luminance(hexc):
    h = hexc.lstrip("#")
    r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
    return 0.2126 * _lin(r) + 0.7152 * _lin(g) + 0.0722 * _lin(b)


def contrast(a, b):
    la, lb = sorted((luminance(a), luminance(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def rgb(hexc):
    h = hexc.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))
