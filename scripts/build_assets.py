"""Draw the profile's four posters as SVG, each in a wide and a narrow (phone) version.

    uv run --with fonttools --with brotli python scripts/build_assets.py

They share one design with https://downey112.github.io: flat grounds, one dot per
observation, and a name whose eleven letters are the eleven bars of a normal curve.

GitHub shows README images without scripts or outside fonts, so text is drawn as
outlines and motion is plain CSS. Every element is drawn in its final position
first: with reduced motion, or without CSS animation, the picture is complete.
"""
import csv
import math
from datetime import date
from pathlib import Path

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

ROOT = Path(__file__).resolve().parent.parent
ASSETS, DATA, FONTS = ROOT / "assets", ROOT / "data", ROOT / "scripts" / "fonts"

TELANG, SANTAN, KUNYIT = "#2a2dd4", "#f3f5f0", "#ffc21f"
SAMBAL, BANDUNG, INK = "#f0452e", "#ffb4dc", "#14142b"


# ---- text as outlines ------------------------------------------------------------------------------------

def face(filename, **axes):
    font = TTFont(FONTS / filename)
    if axes:
        font = instantiateVariableFont(font, axes)
    return font


FACES = {
    "wide": face("special-gothic-expanded.woff2"),
    "text": face("special-gothic.woff2", wght=450, wdth=100),
    "bold": face("special-gothic.woff2", wght=650, wdth=100),
}


class Poster:
    def __init__(self, name, width, height, ground, title, desc):
        self.name, self.w, self.h = name, width, height
        self.ground, self.title, self.desc = ground, title, desc
        self.defs, self.css, self.body, self.ids = [], [], [], {}

    def add(self, markup):
        self.body.append(markup)

    def glyph(self, style, char):
        key = (style, char)
        if key not in self.ids:
            font = FACES[style]
            glyphs = font.getGlyphSet()
            code = font.getBestCmap().get(ord(char))
            if code is None:
                raise ValueError(f"{style} has no {char!r}")
            pen = SVGPathPen(glyphs, ntos=lambda v: f"{v:.0f}")
            glyphs[code].draw(pen)
            path = pen.getCommands()
            uid = f"g{len(self.ids)}" if path else None
            self.ids[key] = (uid, glyphs[code].width)
            if path:
                self.defs.append(f'<path id="{uid}" d="{path}"/>')
        return self.ids[key]

    def measure(self, string, size, style="text"):
        unit = FACES[style]["head"].unitsPerEm
        return sum(self.glyph(style, c)[1] for c in string) * size / unit

    def text(self, x, y, string, size, style="text", fill=INK, anchor="start"):
        length = self.measure(string, size, style)
        x -= {"start": 0, "middle": length / 2, "end": length}[anchor]
        scale, at, out = size / FACES[style]["head"].unitsPerEm, 0, []
        for char in string:
            uid, advance = self.glyph(style, char)
            if uid:
                out.append(f'<use href="#{uid}" x="{at}"/>')
            at += advance
        self.add(f'<g fill="{fill}" transform="translate({x:.1f} {y:.1f}) scale({scale:.5f} {-scale:.5f})">{"".join(out)}</g>')
        return length

    def dots(self, x, y, count, pitch, radius, fill):
        """A row of dots as one dashed line: zero-length dashes with round caps."""
        if count:
            self.add(f'<path d="M{x:.1f} {y:.1f}h{(count - 1) * pitch + .01:.2f}" stroke="{fill}" fill="none" '
                     f'stroke-width="{radius * 2}" stroke-linecap="round" stroke-dasharray="0 {pitch}"/>')

    def cover(self, x, y, w, h, delay, seconds):
        """A sheet of the ground colour that slides off to the right, showing what was always there."""
        self.add(f'<rect class="cover" x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{self.ground}" '
                 f'style="transform-origin:{x + w:.1f}px 0;animation-delay:{delay:.2f}s;animation-duration:{seconds}s"/>')

    def save(self):
        css = "".join(self.css)
        cover = (".cover{transform:scaleX(0)}@media(prefers-reduced-motion:no-preference){"
                 ".cover{animation:off 1s cubic-bezier(.65,0,.35,1) both}}@keyframes off{from{transform:scaleX(1)}to{transform:scaleX(0)}}")
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" width="{self.w}" height="{self.h}" '
               f'role="img" aria-labelledby="t d"><title id="t">{self.title}</title><desc id="d">{self.desc}</desc>'
               f'<style>{cover}{css}</style><defs>{"".join(self.defs)}</defs>'
               f'<rect width="{self.w}" height="{self.h}" rx="6" fill="{self.ground}"/>{"".join(self.body)}</svg>\n')
        path = ASSETS / f"{self.name}.svg"
        path.write_text(svg, encoding="utf-8", newline="\n")
        print(f"{path.name:22} {len(svg) / 1024:6.0f} KB")


# ---- the name: eleven letters, eleven bars of a normal curve ----------------------------------------------
# Letter shapes follow assets/sample/glyphs.js in the portfolio repository. Each letter is a list of polygons
# whose corner count never changes with height, which is what lets CSS morph one outline into another.

NAME = "LUQMANHAKIM"
WIDTHS = {"L": .86, "I": .34, "H": 1, "U": 1, "A": 1, "Q": 1.04, "N": 1.04, "M": 1.26, "K": 1.06}
ARC = 8


def box(x0, y0, x1, y1):
    y1 = max(y0, y1)
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def ring(cx, cy, ox, oy, ix, iy, quarter):
    angles = [(quarter + i / ARC) * math.pi / 2 for i in range(ARC + 1)]
    outer = [(cx + math.cos(a) * ox, cy + math.sin(a) * oy) for a in angles]
    inner = [(cx + math.cos(a) * ix, cy + math.sin(a) * iy) for a in reversed(angles)]
    return outer + inner


def letter(char, w, h, s, b):
    r = w / 2
    if char == "L":
        return [box(0, 0, s, h), box(0, 0, w, min(b, h))]
    if char == "I":
        return [box(0, 0, w, h)]
    if char == "H":
        return [box(0, 0, s, h), box(w - s, 0, w, h), box(0, (h - b) / 2, w, (h + b) / 2)]
    if char == "U":
        ry = min(r, h)
        iy = max(ry - b, 0)
        return [box(0, ry, s, h), box(w - s, ry, w, h), ring(r, ry, r, ry, r - s, iy, 2), ring(r, ry, r, ry, r - s, iy, 3)]
    if char == "A":
        ry = min(r, h * .72)
        iy, m = max(ry - b, 0), max(h * .3, b * .55)
        return [box(0, 0, s, h - ry), box(w - s, 0, w, h - ry), ring(r, h - ry, r, ry, r - s, iy, 1),
                ring(r, h - ry, r, ry, r - s, iy, 0), box(s / 2, m - b * .42, w - s / 2, m + b * .42)]
    if char == "Q":
        ry = min(r, h / 2)
        iy = max(ry - b, 0)
        t, k = min(ry * 1.02, w / 2), s * .6
        return [box(0, ry, s, h - ry), box(w - s, ry, w, h - ry)] + \
               [ring(r, h - ry if q < 2 else ry, r, ry, r - s, iy, q) for q in range(4)] + \
               [[(w / 2, t), (w / 2 + k, t + k * .4), (w + s * .12, 0), (w - s * .92, 0)]]
    if char == "N":
        d = min(s * 1.18, w * .45)
        k = min(h, d * h / w * 1.02)
        return [box(0, 0, s, h), box(w - s, 0, w, h), [(0, h), (0, h - k), (w, 0), (w, k)]]
    if char == "M":
        t, dep = s * .92, min(h * .96, w * .98)
        k, y = min(dep * .62, s * 1.75), h - dep
        return [box(0, 0, t, h), box(w - t, 0, w, h), [(0, h), (0, h - k), (r, y), (r, min(y + k, h))],
                [(w, h), (r, min(y + k, h)), (r, y), (w, h - k)]]
    if char == "K":
        run, m = w - s, h * .45
        k = (h - m) / run
        d = min(s * math.hypot(1, 1 / k) * .98, run * .8)
        x0 = s + run * .1
        y0 = m + k * (x0 - s)
        e = min(s * math.hypot(1, 1 / (y0 / (run * .5))) * 1.02, run * .86)
        bx = w + s * .04
        slope = y0 / max(bx - e - x0, run * .06)
        x1 = (slope * bx + k * s - m) / (k + slope)
        return [box(0, 0, s, h), [(s, m), (w, h), (w - d, h), (s, h - k * (run - d))],
                [(bx - e, 0), (bx, 0), (x1, m + k * (x1 - s)), (x0, y0)], [(s, m), (x0, y0), (s, max(m - s * .2, 0))]]
    raise ValueError(char)


def outline(polygons, x, base):
    """One path. All polygons run the same way round, so overlaps stay filled."""
    parts = []
    for points in polygons:
        area = sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(points, points[1:] + points[:1]))
        if area < 0:
            points = points[:1] + points[:0:-1]
        parts.append("M" + "L".join(f"{x + px:.1f} {base - py:.1f}" for px, py in points) + "Z")
    return "".join(parts)


def ease(t):
    return t * t * (3 - 2 * t)


def name_as_curve(poster, left, width, base, height, quiet=()):
    """quiet: (x0, x1, bottom) blocks of text that the letters duck under while they move."""
    gap, word, span, rest = .085, .1, 2.05, .5
    unit = width / (sum(WIDTHS[c] for c in NAME) + gap * (len(NAME) - 1) + word)
    stem, bar = unit * .315, unit * .275
    low, x, columns = max(bar * 1.25, height * .105), 0, []
    for i, char in enumerate(NAME):
        x += word * unit if i == 6 else 0
        columns.append((char, x, WIDTHS[char] * unit))
        x += (WIDTHS[char] + gap) * unit

    # The mean walks in from the left, overshoots to the right-hand tail and comes back to rest.
    stops, steps = [(0, -4.2), (.62, 1.9), (1, rest)], 14
    frames = []
    for i in range(steps + 1):
        t = i / steps
        (t0, m0), (t1, m1) = next((a, b) for a, b in zip(stops, stops[1:]) if t <= b[0])
        frames.append((t, m0 + (m1 - m0) * ease((t - t0) / (t1 - t0))))

    moving = []
    for i, (char, x, w) in enumerate(columns):
        z = ((x + w / 2) / width * 2 - 1) * span

        cap = min([base - bottom for x0, x1, bottom in quiet if left + x < x1 and left + x + w > x0] + [height])

        def shape(mean):
            h = min(low + (height - low) * math.exp(-.5 * (z - mean) ** 2), cap)
            return outline(letter(char, w, h, stem, min(bar, h * .3)), left + x, base)

        poster.add(f'<path class="l{i}" fill="{SANTAN if i < 6 else BANDUNG}" d="{shape(rest)}"/>')
        moving.append(f"@keyframes k{i}{{" + "".join(f'{t * 100:.1f}%{{d:path("{shape(m)}")}}' for t, m in frames) + "}")
        moving.append(f".l{i}{{animation:k{i} 3.4s linear .2s both}}")
    poster.css.append("@media(prefers-reduced-motion:no-preference){" + "".join(moving) + "}")


def header(narrow):
    w, h = (440, 500) if narrow else (880, 420)
    p = Poster("header" + ("-narrow" if narrow else ""), w, h, TELANG, "Luqman Hakim",
               "AI engineer, grounded in statistics. The eleven letters of the name stand as the bars of a normal curve.")
    pad = 22 if narrow else 30
    size, lead = (31, 33) if narrow else (32, 34)
    name_as_curve(p, pad, w - 2 * pad, h - pad, 280 if narrow else 362,
                  () if narrow else ((0, 296, 192), (720, w, 78)))
    for i, line in enumerate(["AI engineer,", "grounded in", "statistics."]):
        p.text(pad, pad + 26 + i * lead, line, size, "wide", SANTAN)
    y = pad + 26 + 3 * lead - 4
    for i, line in enumerate(["Open to graduate roles in", "Kuala Lumpur from March 2027"]):
        p.text(pad, y + i * 23, line, 18, "bold", SANTAN)
    if not narrow:
        for i, line in enumerate(["My name follows", "a normal curve."]):
            p.text(w - pad, pad + 14 + i * 20, line, 16, "bold", SANTAN, "end")
    p.save()


# ---- every test question, one dot -------------------------------------------------------------------------
# name, right before the fix, added by the fix, not right, result in words, what was tested
TESTS = [
    ("Bursa Filing Agent", 8, 0, 3, "8 right, 3 held back, 0 wrong", "company filings read"),
    ("Belanjawan Bot", 27, 6, 1, "33 of 34, up from 27", "budget questions, right page in the top five"),
    ("Datasheet RAG", 13, 7, 10, "20 of 30, up from 13", "chip questions, right answer in the top five"),
    ("GAIA Agent", 17, 0, 3, "17 of 20", "general questions, exact answer only"),
]


def tests(narrow):
    w, h = (440, 640) if narrow else (880, 482)
    p = Poster("tests" + ("-narrow" if narrow else ""), w, h, KUNYIT, "Every test question, one dot",
               "; ".join(f"{t[0]}: {t[4]}, {t[5]}" for t in TESTS) + ".")
    pad = 22 if narrow else 30
    title = ["Every test", "question, one dot"] if narrow else ["Every test question, one dot"]
    for i, line in enumerate(title):
        p.text(pad, pad + 28 + i * 34, line, 31 if narrow else 34, "wide")
    pitch, radius, per = (23.2, 8.4, 17) if narrow else (24.3, 9.2, 34)
    y = 142 if narrow else 118
    for row, (name, before, added, missed, result, what) in enumerate(TESTS):
        p.text(pad, y, name, 19, "bold")
        p.text(w - pad, y, result, 16 if narrow else 19, "bold", anchor="end")
        if narrow:
            p.text(pad, y + 19, what, 15)
        else:
            p.text(pad + p.measure(name, 19, "bold") + 12, y, what, 17)
        top, kinds = y + (40 if narrow else 25), [INK] * before + [TELANG] * added + [None] * missed
        lines = math.ceil(len(kinds) / per)
        for i, kind in enumerate(kinds):
            cx, cy = pad + radius + i % per * pitch, top + i // per * pitch
            look = f'fill="{kind}" r="{radius}"' if kind else f'fill="none" stroke="{INK}" stroke-width="2" r="{radius - 1}"'
            p.add(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" {look}/>')
        for line in range(lines):
            p.cover(pad - 1, top - 11 + line * pitch, w - 2 * pad + 2, 22, .5 + row * .35 + line * .2, 1.1)
        y = top + (lines - 1) * pitch + (52 if narrow else 58)
    x, y = pad + 7, h - pad - 4
    for kind, label in ((INK, "right"), (TELANG, "added by better search"), (None, "missed or held back" if not narrow else "missed or held")):
        look = f'fill="{kind}" r="6"' if kind else f'fill="none" stroke="{INK}" stroke-width="2" r="5"'
        p.add(f'<circle cx="{x}" cy="{y - 5}" {look}/>')
        x += 12 + p.text(x + 12, y, label, 14 if narrow else 16) + (18 if narrow else 28)
    p.save()


# ---- one hundred graduates from each field ----------------------------------------------------------------
SHORT = {
    "Agriculture, forestry, fisheries and veterinary": "Agriculture",
    "Natural sciences, mathematics and statistics": "Science, maths, stats",
    "Social sciences, journalism and information": "Social sciences",
    "Business, administration and law": "Business and law",
    "Engineering, manufacturing and construction": "Engineering",
    "Health and welfare": "Health",
    "Information and communication technologies": "ICT",
}


def graduates(narrow):
    with open(DATA / "graduates_at_or_below_rm2500.csv", encoding="utf-8", newline="") as handle:
        rows = sorted(((r["field"], float(r["share_at_or_below_rm2500"])) for r in csv.DictReader(handle)), key=lambda r: -r[1])
    w = 440 if narrow else 880
    step, top = (53, 186) if narrow else (35, 146)
    h = top + step * len(rows) + (50 if narrow else 42)
    p = Poster("graduates" + ("-narrow" if narrow else ""), w, h, SAMBAL, "Who earns RM2,500 or less?",
               "Share of 2024 first-degree graduates earning RM2,500 a month or less. "
               + "; ".join(f"{n}: {s} per cent" for n, s in rows) + ". All fields: 49.7 per cent.")
    pad = 22 if narrow else 30
    title = ["Who earns", "RM2,500 or less?"] if narrow else ["Who earns RM2,500 or less?"]
    for i, line in enumerate(title):
        p.text(pad, pad + 28 + i * 34, line, 31 if narrow else 34, "wide")
    sub = ["Every row is 100 graduates of 2024.", "Pale dots earn RM2,500 a month or less."] if narrow else \
          ["Every row is 100 first-degree graduates of 2024. Pale dots earn RM2,500 a month or less."]
    for i, line in enumerate(sub):
        p.text(pad, pad + 58 + (len(title) - 1) * 34 + i * 20, line, 16 if narrow else 18, "bold")
    x0 = pad + 3 if narrow else 268
    pitch = (w - pad - 2 - x0 - (0 if narrow else 66)) / 49
    radius = 3.1 if narrow else 4.2
    for i, (field, share) in enumerate(rows):
        y, n, mine = top + i * step, round(share), field.startswith("Natural")
        label = SHORT.get(field, field) + (" (mine)" if mine else "")
        if narrow:
            p.text(pad, y, label, 16, "bold")
            p.text(w - pad, y, f"{share:.1f}%", 16, "bold", anchor="end")
            cy = y + 17
        else:
            p.text(pad, y + 6, label, 17, "bold")
            p.text(w - pad, y + 6, f"{share:.1f}%", 17, "bold", anchor="end")
            cy = y
        for line in (0, 1):   # exactly 100 dots in two lines of 50, filled column by column
            pale, ly = (n + 1 - line) // 2, cy + (line - .5) * pitch
            p.dots(x0, ly, pale, pitch, radius, SANTAN)
            p.dots(x0 + pale * pitch, ly, 50 - pale, pitch, radius, INK)
        p.cover(x0 - 5, cy - 11, 49 * pitch + 10, 22, .4 + i * .09, 1.2)
    source = ["Ministry of Higher Education, tracer study 2024, table 4o.", "Fields with 1,000 or more respondents."]
    if narrow:
        for i, line in enumerate(source):
            p.text(pad, h - pad - 14 + i * 18, line, 14)
    else:
        p.text(pad, h - pad + 6, " ".join(source), 15)
    p.save()


# ---- every line, every day --------------------------------------------------------------------------------
LINES = [("rail_lrt_kj", "Kelana Jaya"), ("rail_lrt_ampang", "Ampang"), ("rail_mrt_kajang", "Kajang"),
         ("rail_monorail", "Monorail"), ("rail_mrt_pjy", "Putrajaya"), ("rail_lrt_shah_alam", "Shah Alam")]


def rail(narrow):
    with open(DATA / "rail_daily.csv", encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle))
    first, days = date.fromisoformat(rows[0]["date"]), len(rows)
    w, h = (440, 720) if narrow else (880, 620)
    p = Poster("rail" + ("-narrow" if narrow else ""), w, h, BANDUNG, "Every rail line, every day",
               "Daily riders on six Klang Valley rail lines, January 2019 to August 2026. During the free month from 16 June 2022, "
               "riders rose 19 per cent on Ampang, 30 per cent on Kajang and 34 per cent on the Monorail.")
    pad = 22 if narrow else 30
    title = ["Every rail line,", "every day"] if narrow else ["Every rail line, every day"]
    for i, line in enumerate(title):
        p.text(pad, pad + 28 + i * 34, line, 31 if narrow else 34, "wide")
    sub = ["One dot is one line on one day,", "higher with more riders."] if narrow else ["One dot is one line on one day, higher with more riders."]
    for i, line in enumerate(sub):
        p.text(pad, pad + 58 + (len(title) - 1) * 34 + i * 20, line, 16 if narrow else 18, "bold")
    x0, x1 = (pad, w - pad) if narrow else (140, w - pad)
    top, bottom = (206 if narrow else 158), h - pad - 24
    span = lambda iso: x0 + (date.fromisoformat(iso) - first).days / (days - 1) * (x1 - x0)

    series = []
    for key, label in LINES:
        found = [(i, int(r[key])) for i, r in enumerate(rows) if r[key] and int(float(r[key])) > 0]
        series.append((key, label, found, max(v for _, v in found)))
    gap = 30 if narrow else 13
    floor = 0 if narrow else 14
    scale = (bottom - top - gap * len(series) - floor * 2) / sum(s[3] for s in series)

    a, b = span("2022-06-16"), span("2022-07-15")
    p.add(f'<rect x="{a:.1f}" y="{top - 30}" width="{b - a:.1f}" height="{bottom - top + 30}" fill="{KUNYIT}"/>')
    for i, line in enumerate(["Free month, June 2022:", "riders up 19% to 34%" + ("" if narrow else " on three lines")]):
        p.text(b + 6, top - 18 + i * 19, line, 15 if narrow else 16, "bold")

    base = top
    for index, (key, label, found, peak) in enumerate(series):
        base += peak * scale + gap + (floor if index >= 4 else 0)
        p.add(f'<path d="M{x0} {base + 2:.1f}H{x1}" stroke="{INK}" stroke-width="1"/>')
        path, px, py = [], 0, 0
        for i, value in found:   # whole tenths, written as steps from the last dot, to keep the file small
            x, y = round((x0 + i / (days - 1) * (x1 - x0)) * 10), round((base - value * scale) * 10)
            path.append(f"m{(x - px) / 10:g} {(y - py) / 10:g}h0")
            px, py = x, y
        path[0] = "M" + path[0][1:]
        p.add(f'<path d="{"".join(path)}" fill="none" stroke="{TELANG}" stroke-width="{1.3 if narrow else 1.7}" stroke-linecap="round"/>')
        if narrow:
            p.text(x0, base - peak * scale - 5, label, 15, "bold")
        else:
            p.text(pad, base, label, 17, "bold")
    p.cover(x0 - 1, top + 12, x1 - x0 + 3, bottom - top - 8, .4, 2.6)
    for year in range(2019, 2027):
        if not narrow or year % 2:
            p.text(span(f"{year}-01-01"), h - pad + 2, str(year), 15)
    p.save()


if __name__ == "__main__":
    ASSETS.mkdir(exist_ok=True)
    for draw in (header, tests, graduates, rail):
        for is_narrow in (False, True):
            draw(is_narrow)
