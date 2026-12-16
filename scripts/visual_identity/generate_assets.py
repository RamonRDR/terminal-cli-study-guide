"""Deterministic generator for the Terminal & CLI Study Guide visual identity V1.

Maintainer tool only: it is not imported by validators, tests or CI, and learners
never need it. It rebuilds the Learning Hub parent-mark V1 geometry exactly as in
the approved Git Study Guide V1 submark, changing only the central glyph, the
accent tokens and the product words. Text is emitted as Inter outlines (SIL OFL
1.1); the fonts are read from a local directory and are never versioned.
Use the OTF files of the official Inter 4.1 release (Inter-4.1.zip, sha256
9883fdd4a49d4fb66bd8177ba6625ef9a64aa45899767dde3d36aa425756b11e; extras/otf):
Inter-Bold.otf 9fc6261e817d0b1b2bf1953d8799bb1c837d11aeebbf83ae352e7b4d6de6425d and
Inter-Regular.otf d4f2b9e148059a15f014cb0f0b8fea8cd11bfa447dd483bedf1b0adc0e2ba799.

Usage:
  python scripts/visual_identity/generate_assets.py --fonts DIR --out DIR
  python scripts/visual_identity/generate_assets.py --fonts DIR --selfcheck GIT_ASSET_DIR

--out also exports each SVG to a PNG at native size with rsvg-convert (librsvg
2.58), the exporter that reproduces the approved Git V1 symbol and banner PNGs
byte-for-byte.

--selfcheck rebuilds the eleven approved Git V1 SVGs with the Git parameters and
fails unless every byte matches, proving the shared geometry and typesetting.
"""

from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

UPM = 2048
NAVY, LIGHT, CYAN, MUTED, RULE = "#06111F", "#F1F5F9", "#00D0C9", "#B7C9DA", "#31475C"
FRAME_LIGHT = "#007D80"  # parent light-variant token used by the Git V1 symbol

HEX = "M 164 21 Q 180 12 196 21 L 328 99 Q 340 106 340 120 L 340 240 Q 340 254 328 262 L 196 339 Q 180 348 164 339 L 32 262 Q 20 254 20 240 L 20 120 Q 20 106 32 99 L 164 21 Z"
BRACE_L = "M 89 115 C 71 115 67 128 67 143 L 67 152 Q 67 170 51 176 Q 67 182 67 200 L 67 209 C 67 224 71 237 89 237"
BRACE_R = "M 271 115 C 289 115 293 128 293 143 L 293 152 Q 293 170 309 176 Q 293 182 293 200 L 293 209 C 293 224 289 237 271 237"
CODE = "M 153 207 L 138 218 L 153 229 M 167 231 L 180 204 M 194 207 L 209 218 L 194 229"
BOOK_FILL = "M 180 271 Q 147 237 101 250 L 86 263 Q 144 250 180 286 Q 216 250 274 263 L 259 250 Q 213 237 180 271 Z"
BOOK_LINE = "M 82 281 Q 138 268 180 300 Q 222 268 278 281"
ROUND = 'stroke-linecap="round" stroke-linejoin="round"'


def stroke(d: str, colour: str, width: str, extra: str = ROUND) -> str:
    return f'<path d="{d}" fill="none" stroke="{colour}" stroke-width="{width}" {extra}/>'


def git_glyph(accent: str, node: str) -> str:
    out = stroke("M 148 84 L 148 179 M 148 153 C 148 121 211 145 211 98", accent, "15")
    for cx, cy in ((148, 80), (148, 181), (211, 95)):
        out += f'<circle cx="{cx}" cy="{cy}" r="17" fill="{node}" stroke="{accent}" stroke-width="11"/>'
    return out


def terminal_glyph(accent: str, node: str) -> str:
    # Approved 16A direction: terminal prompt ">_" in the technology-glyph slot.
    return (stroke("M 128 96 L 178 133 L 128 170", accent, "16")
            + stroke("M 192 170 L 236 170", accent, "16", 'stroke-linecap="round"'))


def git_badge_icon(deep: str) -> str:
    out = stroke("M 12 9 V 25 M 12 20 C 12 13 24 17 24 10", LIGHT, "1.7")
    for cx, cy in ((12, 9), (12, 25), (24, 10)):
        out += f'<circle cx="{cx}" cy="{cy}" r="2.5" fill="{deep}" stroke="{LIGHT}" stroke-width="1.5"/>'
    return out


def terminal_badge_icon(deep: str) -> str:
    return (stroke("M 11 11 L 17 17 L 11 23", LIGHT, "1.7")
            + stroke("M 19 23 L 25 23", LIGHT, "1.7", 'stroke-linecap="round"'))


IDENTITIES = {
    "git": {
        "name": "Git", "accent": "#F05032", "deep": "#C33B23", "metric": "#FF765B",
        "glyph": git_glyph, "badge_icon": git_badge_icon, "badge_word": "Git",
        "subtitle": "Version Control & Engineering", "title_sizes": (86, 94, 106),
        "metrics": (("18", "Modules"), ("120", "Commands*"), ("8", "Projects"), ("36", "Quizzes")),
        "footnote": "*Cataloged operations",
        "card_alt": "18 modules, 120 cataloged operations, 8 projects, 36 quizzes",
    },
    "terminal": {
        "name": "Terminal & CLI", "accent": "#17C964", "deep": "#0E7A3C", "metric": "#17C964",
        "glyph": terminal_glyph, "badge_icon": terminal_badge_icon, "badge_word": "Terminal",
        "subtitle": "Shells, Scripting & Automation", "title_sizes": (86, 94, 94),
        "metrics": (("10", "Modules"), ("120", "Commands*"), ("8", "Projects"), ("36", "Quizzes")),
        "footnote": "*Cataloged command intents",
        "card_alt": "10 modules, 120 cataloged command intents, 8 projects, 36 quizzes",
    },
}

BADGE_WORDS = {"en": "Study {}", "pt-br": "Estude {}", "es": "Estudia {}"}


class Typesetter:
    def __init__(self, fonts: Path) -> None:
        from fontTools.ttLib import TTFont
        self.fonts = {w: TTFont(str(fonts / f"Inter-{w}.otf")) for w in ("Bold", "Regular")}
        self.cache: dict[tuple[str, str], str] = {}

    def advance(self, weight: str, text: str) -> int:
        font = self.fonts[weight]
        cmap = font.getBestCmap()
        return sum(font["hmtx"][cmap[ord(c)]][0] for c in text)

    def outline(self, weight: str, char: str) -> str:
        key = (weight, char)
        if key not in self.cache:
            from fontTools.pens.svgPathPen import SVGPathPen
            font = self.fonts[weight]
            glyphs = font.getGlyphSet()
            pen = SVGPathPen(glyphs, lambda v: str(round(v)))
            glyphs[font.getBestCmap()[ord(char)]].draw(pen)
            self.cache[key] = pen.getCommands()
        return self.cache[key]

    def text(self, label: str, weight: str, size: float, x: float, y: int, fill: str) -> str:
        scale = size / UPM
        out = (f'<g aria-label="{label.replace("&", "&amp;")}" fill="{fill}" '
               f'transform="translate({x:.3f} {y}) scale({scale:.7f} -{scale:.7f})">')
        pen = 0
        for char in label:
            if char != " ":
                out += f'<path transform="translate({pen} 0)" d="{self.outline(weight, char)}"/>'
            pen += self.advance(weight, char)
        return out + "</g>"

    def width(self, weight: str, size: float, text: str) -> float:
        return self.advance(weight, text) * size / UPM


def mark(ident: dict, variant: str, tx: int, ty: int, scale: str) -> str:
    if variant == "dark":
        frame, glyph, node, book = CYAN, ident["accent"], NAVY, LIGHT
    elif variant == "light":
        frame, glyph, node, book = FRAME_LIGHT, ident["deep"], LIGHT, NAVY
    else:
        frame = glyph = book = LIGHT if variant == "mono-dark" else NAVY
        node = "none"
    return (f'<g transform="translate({tx} {ty}) scale({scale})">'
            + stroke(HEX, frame, "11") + stroke(BRACE_L, frame, "12") + stroke(BRACE_R, frame, "12")
            + ident["glyph"](glyph, node) + stroke(CODE, frame, "6")
            + f'<g transform="translate(27 0) scale(.85 1)"><path fill="{book}" d="{BOOK_FILL}"/>'
            + stroke(BOOK_LINE, book, "12") + "</g></g>")


def head(w: int, h: int, title: str) -> str:
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'role="img" aria-labelledby="title"><title id="title">{title.replace("&", "&amp;")}</title>')


def corner(ident: dict, h: int) -> str:
    return (f'<path d="M 1005 {h} L 1056 {h - 50} H 1130 L 1280 {h - 200} V {h} Z" fill="{ident["deep"]}"/>'
            f'<path d="M 1085 {h} L 1280 {h - 195} V {h - 179} L 1101 {h} Z" fill="{CYAN}"/>'
            f'<path d="M 1126 {h} L 1228 {h - 102} H 1280 V {h} Z" fill="{ident["accent"]}"/>')


HUB = "RAMON RODRIGUEZ LEARNING HUB"
SLOGAN = "Study. Understand. Practice."
LANGS = "EN / PT-BR / ES"


def build(ident: dict, ts: Typesetter) -> dict[str, str]:
    name, accent = ident["name"], ident["accent"]
    logo_size, banner_size, preview_size = ident["title_sizes"]
    files: dict[str, str] = {}
    files["logo.svg"] = (head(1000, 300, f"Ramon Rodriguez Learning Hub — {name} Study Guide")
        + f'<rect x="0" y="0" width="1000" height="300" rx="17" fill="{NAVY}"/>'
        + mark(ident, "dark", 21, 8, "0.7888889")
        + ts.text(HUB, "Bold", 22, 310, 64, CYAN) + ts.text(name, "Bold", logo_size, 310, 151, LIGHT)
        + ts.text("Study Guide", "Bold", 78, 310, 234, accent) + "</svg>\n")
    for variant, suffix in (("dark", ""), ("light", "-light"), ("mono-dark", "-mono-dark"), ("mono-light", "-mono-light")):
        files[f"logo-mark{suffix}.svg"] = (head(384, 384, f"{name} Study Guide symbol — {variant}")
            + mark(ident, variant, 12, 12, "1.0000000") + "</svg>\n")
    files["banner.svg"] = (head(1280, 400, f"{name} Study Guide — {SLOGAN}")
        + f'<rect x="0" y="0" width="1280" height="400" rx="0" fill="{NAVY}"/>'
        + mark(ident, "dark", 80, 42, "0.8777778")
        + stroke("M 416 52 V 329", LIGHT, "3")
        + ts.text(HUB, "Bold", 31, 464, 72, CYAN) + ts.text(name, "Bold", banner_size, 464, 168, LIGHT)
        + ts.text("Study Guide", "Bold", 94, 464, 264, accent) + ts.text(SLOGAN, "Regular", 37, 464, 320, LIGHT)
        + corner(ident, 400) + "</svg>\n")
    files["repository-preview.svg"] = (head(1280, 640, f"{name} Study Guide — repository social preview")
        + f'<rect x="0" y="0" width="1280" height="640" rx="14" fill="{NAVY}"/>'
        + mark(ident, "dark", 80, 108, "1.1388889")
        + ts.text(HUB, "Bold", 25, 535, 130, CYAN) + ts.text(name, "Bold", preview_size, 535, 244, LIGHT)
        + ts.text("Study Guide", "Bold", 88, 535, 352, accent) + ts.text(SLOGAN, "Regular", 32, 535, 420, LIGHT)
        + ts.text(LANGS, "Bold", 25, 535, 508, CYAN) + corner(ident, 640) + "</svg>\n")
    card = (head(640, 400, f"{name} Study Guide — {ident['card_alt']}")
        + f'<rect x="0" y="0" width="640" height="400" rx="13" fill="{NAVY}"/>'
        + ts.text(HUB, "Bold", 18, 28, 34, CYAN) + mark(ident, "dark", 36, 48, "0.3500000")
        + ts.text(name, "Bold", 32, 175, 105, LIGHT)
        + ts.text("Study Guide", "Bold", 32, round(175 + ts.width("Bold", 32, name) + 0.27 * 32), 105, accent)
        + ts.text(ident["subtitle"], "Regular", 19, 175, 136, MUTED)
        + stroke("M 28 188 H 612", RULE, "1.5"))
    for (value, label), (bx, by) in zip(ident["metrics"], ((28, 202), (326, 202), (28, 273), (326, 273))):
        card += (f'<rect x="{bx}" y="{by}" width="284" height="60" rx="8" fill="none" stroke="{RULE}" stroke-width="1"/>'
                 + ts.text(value, "Bold", 30, bx + 15, by + 35, ident["metric"])
                 + ts.text(label, "Regular", 20, bx + 96, by + 35, LIGHT))
    card += (ts.text(LANGS, "Bold", 18, 320 - ts.width("Bold", 18, LANGS) / 2, 367, CYAN)
             + ts.text(ident["footnote"], "Regular", 11, 320 - ts.width("Regular", 11, ident["footnote"]) / 2, 385, MUTED)
             + "</svg>\n")
    files["study-guide-card.svg"] = card
    slug = "git" if ident is IDENTITIES["git"] else "terminal"
    for locale, pattern in BADGE_WORDS.items():
        words = pattern.format(ident["badge_word"])
        files[f"study-{slug}-{locale}.svg"] = (head(207, 34, words)
            + f'<rect x="0.5" y="0.5" width="206" height="33" rx="6" fill="{NAVY}" stroke="{accent}" stroke-width="1"/>'
            + f'<rect x="1" y="1" width="34" height="32" rx="5" fill="{ident["deep"]}"/>'
            + ident["badge_icon"](ident["deep"])
            + ts.text(words, "Bold", 13, 121 - ts.width("Bold", 13, words) / 2, 22, LIGHT) + "</svg>\n")
    return files


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--fonts", type=Path, required=True)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--out", type=Path)
    group.add_argument("--selfcheck", type=Path)
    args = parser.parse_args(argv)
    ts = Typesetter(args.fonts)
    if args.selfcheck:
        bad = [n for n, s in build(IDENTITIES["git"], ts).items()
               if (args.selfcheck / n).read_text(encoding="utf-8") != s]
        print("selfcheck:", "FAIL " + ", ".join(bad) if bad else "PASS 11/11 Git V1 SVGs byte-identical")
        return 1 if bad else 0
    args.out.mkdir(parents=True, exist_ok=True)
    for name, svg in build(IDENTITIES["terminal"], ts).items():
        target = args.out / name
        target.write_text(svg, encoding="utf-8", newline="")
        subprocess.run(["rsvg-convert", str(target), "-o", str(target.with_suffix(".png"))], check=True)
        print(name, target.with_suffix(".png").name)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
