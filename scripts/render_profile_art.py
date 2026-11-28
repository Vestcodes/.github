"""Renders the org profile artwork in light and dark from one layout.

Run from the repository root: python3 scripts/render_profile_art.py
"""

from dataclasses import dataclass
from pathlib import Path

ASSETS = Path(__file__).resolve().parent.parent / "profile" / "assets"

SANS = "'Atkinson Hyperlegible Next', 'Atkinson Hyperlegible', -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
MONO = "'Atkinson Hyperlegible Mono', ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"

LOGO_VIEWBOX = "0 0 380 453"
LOGO_TRANSFORM = "translate(-310 722.77) scale(0.5 -0.5)"
LOGO_PATH = (
    "M1225 1445 l-67 -1 -5 -5 c-4 -4 -5 -7 -6 -25 -3 -40 -26 -71 -66 -86 -17 -6 -149 -6 -166 0 -40 15 -61 42 -62 80 -2 38 2 36 -86 36 "
    "l-69 0 -5 -5 -5 -5 0 -89 c0 -117 1 -113 -43 -157 l-25 -25 0 -178 c0 -121 1 -180 2 -186 4 -16 9 -20 77 -66 14 -10 28 -19 30 -21 "
    "1 -1 5 -4 7 -5 4 -2 18 -12 46 -31 12 -8 53 -36 91 -62 39 -25 72 -48 74 -50 2 -2 5 -4 6 -4 1 0 11 -6 18 -12 14 -11 45 -10 63 3 "
    "4 3 10 7 13 9 25 16 70 47 72 49 1 1 13 9 26 18 13 9 36 25 52 35 15 10 29 20 32 22 2 2 9 6 14 10 6 4 26 17 46 31 60 40 63 42 72 50 "
    "5 4 11 11 14 16 l4 8 1 171 c0 213 4 187 -29 220 -15 15 -28 31 -30 35 -10 19 -10 18 -11 118 -1 53 -1 96 -2 96 -1 1 -16 7 -17 7 "
    "0 -1 -30 -1 -66 -1z m-319 -261 c-1 -31 0 -29 -17 -31 -29 -3 -33 -9 -35 -68 -1 -26 -2 -46 -4 -48 -1 -3 -2 -6 -2 -8 0 -6 -9 -16 "
    "-20 -25 -14 -10 -14 -9 -2 -16 10 -6 22 -21 22 -27 0 -2 1 -5 2 -8 2 -2 3 -21 4 -49 l2 -45 6 -8 c7 -10 16 -15 30 -15 14 0 15 -1 14 "
    "-32 l-1 -19 -26 -1 c-37 0 -58 10 -73 37 l-7 12 -1 51 c-2 59 -3 66 -16 75 -4 3 -10 5 -12 5 -3 0 -8 1 -12 1 l-6 2 0 29 1 29 13 2 "
    "c27 3 34 22 34 89 l0 43 8 12 c9 14 17 21 32 28 17 8 19 9 44 8 l23 0 -1 -23z m245 19 c21 -8 34 -20 43 -37 l6 -12 0 -44 c0 -64 6 "
    "-80 32 -83 l12 -1 1 -15 c1 -8 1 -21 1 -30 l-1 -16 -11 -1 c-27 -1 -34 -18 -34 -82 0 -52 -2 -58 -21 -77 -18 -17 -29 -21 -59 -21 "
    "l-25 1 0 25 0 25 11 1 c13 2 20 4 25 10 11 12 13 24 13 63 0 50 8 70 33 82 l6 4 -6 4 c-27 19 -31 30 -32 82 -1 41 -2 47 -10 59 -7 "
    "8 -14 12 -28 13 -11 2 -11 2 -11 8 -1 12 0 44 1 46 2 3 43 0 54 -4z"
)


@dataclass(frozen=True)
class Theme:
    name: str
    bg_alt: str
    surface: str
    card: str
    fg: str
    muted: str
    hair: str
    accent: str
    accent_text: str
    on_accent: str
    accent_wash: str
    stage_bg: str
    stage_dot: str
    chip_fill: str
    chip_fg: str
    success: str
    success_wash: str
    shadow: str


LIGHT = Theme(
    name="light", bg_alt="#f7f4ee", surface="#fdfbf7", card="#f3eee6", fg="#1f1b16", muted="#5e554a",
    hair="rgba(31,27,22,.12)", accent="#2a56db", accent_text="#2a56db", on_accent="#fdfbf7",
    accent_wash="#eef2fd", stage_bg="#2a56db", stage_dot="rgba(253,251,247,.18)",
    chip_fill="rgba(253,251,247,.16)", chip_fg="#fdfbf7", success="#2f6b4f", success_wash="#e4efe8",
    shadow="rgba(31,27,22,.22)",
)
DARK = Theme(
    name="dark", bg_alt="#11141c", surface="#161a23", card="#1a1e28", fg="#eef0f5", muted="#a3a9b8",
    hair="rgba(238,240,245,.10)", accent="#7aa7ff", accent_text="#8fb5ff", on_accent="#07080d",
    accent_wash="#121a2e", stage_bg="#1e48c8", stage_dot="rgba(253,251,247,.14)",
    chip_fill="rgba(253,251,247,.14)", chip_fg="#fdfbf7", success="#5cc28f", success_wash="rgba(92,194,143,.14)",
    shadow="rgba(0,0,0,.55)",
)


def text(x, y, content, size, fill, weight=400, family=SANS, anchor="start"):
    return (
        f'<text x="{x}" y="{y}" font-family="{family}" font-size="{size}" font-weight="{weight}" '
        f'fill="{fill}" text-anchor="{anchor}">{content}</text>'
    )


def label(x, y, content, t):
    return f'<circle cx="{x + 5}" cy="{y - 5}" r="5" fill="{t.accent}"/>' + text(x + 18, y, content, 16, t.muted, family=MONO)


def logo(x, y, height, fill):
    width = round(height * 380 / 453)
    return (
        f'<svg x="{x}" y="{y}" width="{width}" height="{height}" viewBox="{LOGO_VIEWBOX}">'
        f'<path transform="{LOGO_TRANSFORM}" d="{LOGO_PATH}" fill="{fill}"/></svg>'
    )


def chip(x, y, content, fill, fg, family=MONO, size=14):
    width = round(len(content) * size * 0.62) + 24
    return (
        f'<rect x="{x}" y="{y}" width="{width}" height="30" rx="15" fill="{fill}"/>'
        + text(x + width / 2, y + 20, content, size, fg, family=family, anchor="middle"),
        width,
    )


def record_row(x, y, width, key, value, t):
    return (
        f'<line x1="{x}" y1="{y}" x2="{x + width}" y2="{y}" stroke="{t.hair}"/>'
        + text(x, y + 30, key, 14, t.muted, family=MONO)
        + text(x + 128, y + 30, value, 16, t.fg)
    )


def consent_card(t):
    x, y, w = 718, 112, 384
    rows = [("ABHA address", "asha.devi@sbx"), ("Requester", "HIU · Laboratory"), ("Records", "Diagnostic reports")]
    parts = [
        f'<rect x="{x}" y="{y}" width="{w}" height="392" rx="18" fill="{t.surface}" filter="url(#shadow)"/>',
        text(x + 28, y + 42, "ABHA app", 14, t.muted, family=MONO),
        f'<rect x="{x + w - 116}" y="{y + 22}" width="88" height="28" rx="14" fill="{t.success_wash}"/>',
        text(x + w - 72, y + 41, "Granted", 14, t.success, 600, anchor="middle"),
        text(x + 28, y + 88, "Consent request", 14, t.muted, family=MONO),
        text(x + 28, y + 118, "City Diagnostics, Patna", 22, t.fg, 600),
        text(x + 28, y + 144, "wants to see your records", 16, t.muted),
    ]
    for index, (key, value) in enumerate(rows):
        parts.append(record_row(x + 28, y + 168 + index * 46, w - 56, key, value, t))
    button_y = y + 324
    parts += [
        f'<rect x="{x + 28}" y="{button_y}" width="150" height="44" rx="10" fill="none" stroke="{t.hair}"/>',
        text(x + 103, button_y + 28, "Deny", 16, t.muted, anchor="middle"),
        f'<rect x="{x + 190}" y="{button_y}" width="166" height="44" rx="10" fill="{t.accent}"/>',
        text(x + 273, button_y + 28, "Approved", 16, t.on_accent, 600, anchor="middle"),
    ]
    return "".join(parts)


def receipt(t):
    x, y = 636, 494
    return (
        f'<rect x="{x}" y="{y}" width="236" height="64" rx="14" fill="{t.surface}" filter="url(#shadow)"/>'
        f'<circle cx="{x + 34}" cy="{y + 32}" r="14" fill="{t.success_wash}"/>'
        f'<path d="M{x + 27} {y + 32} l5 5 l10 -10" fill="none" stroke="{t.success}" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/>'
        + text(x + 60, y + 28, "FHIR records shared", 16, t.fg, 600)
        + text(x + 60, y + 48, "3 records · just now", 14, t.muted, family=MONO)
    )


def defs(t):
    return (
        "<defs>"
        f'<pattern id="dots" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1.6" fill="{t.stage_dot}"/></pattern>'
        f'<filter id="shadow" x="-20%" y="-20%" width="140%" height="160%"><feDropShadow dx="0" dy="14" stdDeviation="16" flood-color="{t.shadow}"/></filter>'
        "</defs>"
    )


def hero(t):
    stack = ["ABDM M1–M3", "ABHA", "FHIR R4", "NRCeS IG", "SNOMED CT"]
    chips, cursor = [], 56
    for item in stack:
        markup, width = chip(cursor, 468, item, t.card, t.fg)
        chips.append(markup)
        cursor += width + 10
    synthetic, _ = chip(1004, 76, "Synthetic data", t.chip_fill, t.chip_fg, size=13)
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="600" viewBox="0 0 1200 600" role="img" '
        'aria-label="Vestcodes: Healthcare Software and AI Development Experts">'
        + defs(t)
        + f'<rect width="1200" height="600" rx="28" fill="{t.bg_alt}"/>'
        + f'<rect x="0.5" y="0.5" width="1199" height="599" rx="28" fill="none" stroke="{t.hair}"/>'
        + logo(56, 52, 40, t.fg)
        + text(104, 82, "Vestcodes", 28, t.fg, 600)
        + label(56, 168, "Healthcare software studio · India", t)
        + text(56, 232, "Healthcare Software", 54, t.fg, 600)
        + text(56, 294, "&amp; AI Development", 54, t.fg, 600)
        + text(56, 356, "Experts", 54, t.accent_text, 600)
        + text(56, 404, "Software for India's hospitals, labs and clinics,", 20, t.muted)
        + text(56, 432, "from ABDM integration to AI over medical records.", 20, t.muted)
        + "".join(chips)
        + f'<rect x="660" y="56" width="484" height="488" rx="22" fill="{t.stage_bg}"/>'
        + '<rect x="660" y="56" width="484" height="488" rx="22" fill="url(#dots)"/>'
        + synthetic
        + consent_card(t)
        + receipt(t)
        + "</svg>"
    )


def milestone_tile(x, number, title, detail, t):
    dots = "".join(
        f'<circle cx="{x + 300 + i * 18}" cy="{122}" r="5" fill="{t.accent if i < number else t.hair}"/>' for i in range(3)
    )
    return (
        f'<rect x="{x}" y="96" width="344" height="196" rx="18" fill="{t.surface}"/>'
        + f'<rect x="{x + 0.5}" y="96.5" width="343" height="195" rx="18" fill="none" stroke="{t.hair}"/>'
        + text(x + 28, 170, f"M{number}", 56, t.accent_text, 600)
        + dots
        + text(x + 28, 222, title, 20, t.fg, 600)
        + text(x + 28, 254, detail, 16, t.muted)
    )


def abdm_band(t):
    tiles = [
        (1, "Create and verify ABHA", "Health IDs for patients, linked"),
        (2, "Share records as a provider", "Care contexts out as FHIR R4"),
        (3, "Request records with consent", "Consent first, records second"),
    ]
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="330" viewBox="0 0 1200 330" role="img" '
        'aria-label="ABDM integration, milestone by milestone: M1 create and verify ABHA, M2 share records as a provider, M3 request records with consent">'
        + f'<rect width="1200" height="330" rx="28" fill="{t.accent_wash}"/>'
        + label(48, 62, "ABDM integration, milestone by milestone", t)
        + "".join(milestone_tile(48 + i * 376, *tile, t) for i, tile in enumerate(tiles))
        + "</svg>"
    )


def main():
    ASSETS.mkdir(parents=True, exist_ok=True)
    for theme in (LIGHT, DARK):
        (ASSETS / f"hero-{theme.name}.svg").write_text(hero(theme), encoding="utf-8")
        (ASSETS / f"abdm-{theme.name}.svg").write_text(abdm_band(theme), encoding="utf-8")


if __name__ == "__main__":
    main()
