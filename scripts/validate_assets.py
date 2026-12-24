"""Validate the Sprint 16 visual identity assets against their provenance record.

Checks, standard library only:
- exact inventory of docs/assets/learning-hub and docs/assets/language-badges;
- SHA-256 of every asset equals the provenance record; shared copies equal their source hash;
- exact dimensions per asset, SVG width/height/viewBox agreement, PNG IHDR agreement with its SVG;
- SVG safety (own exports also text-as-outlines; byte-identical shared copies keep their
  original live text): vector only, no raster, script, animation, font, foreignObject, style, event
  handler, external or data reference;
- localized, non-empty <title> alt text, with the study badges in EN/PT-BR/ES wording;
- asset README parity across EN/PT-BR/ES (same targets, navigation line, no private Drive URL);
- card metrics equal to manifest and catalogs, and stated in the card alt text;
- maintainer generator hash recorded and the generator kept out of the CI workflow.
"""

from __future__ import annotations

import hashlib
import html
import json
import re
import struct
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HUB = "docs/assets/learning-hub"
LANG = "docs/assets/language-badges"
PROVENANCE = "docs/specs/visual-identity/asset-provenance.json"
GENERATOR = "scripts/visual_identity/generate_assets.py"
WORKFLOW = ".github/workflows/quality.yml"
SVG_NS = "{http://www.w3.org/2000/svg}"
READMES = ("README.md", "README.pt-BR.md", "README.es.md")
NAV = "[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)"

OWN_SIZES = {
    "logo": (1000, 300),
    "logo-mark": (384, 384),
    "logo-mark-light": (384, 384),
    "logo-mark-mono-dark": (384, 384),
    "logo-mark-mono-light": (384, 384),
    "banner": (1280, 400),
    "repository-preview": (1280, 640),
    "study-guide-card": (640, 400),
    "study-terminal-en": (207, 34),
    "study-terminal-pt-br": (207, 34),
    "study-terminal-es": (207, 34),
}
BADGE_TITLES = {
    "study-terminal-en": "Study Terminal",
    "study-terminal-pt-br": "Estude Terminal",
    "study-terminal-es": "Estudia Terminal",
}
SOURCES = ("RamonRDR/git-study-guide@", "RamonRDR/learning-hub@")
SHARED = tuple(f"{HUB}/{n}-{l}.svg"
               for n in ("badge", "study-python", "study-git", "study-sql", "study-http-api", "study-fastapi",
                         "study-software-testing")
               for l in ("en", "pt-br", "es")) + tuple(f"{LANG}/language-{l}-v2.svg" for l in ("en", "pt-br", "es"))
ALLOWED_ELEMENTS = {"svg", "title", "desc", "g", "path", "rect", "circle", "ellipse", "line",
                    "polyline", "polygon", "defs", "linearGradient", "radialGradient", "stop",
                    "clipPath", "mask"}
PRIVATE_URL = re.compile(r"(drive|docs)\.google\.com", re.I)
LINK = re.compile(r"\]\(([^)\s]+)\)")
SHA = re.compile(r"^[0-9a-f]{64}$")


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def png_size(data: bytes) -> tuple[int, int] | None:
    if data[:8] != b"\x89PNG\r\n\x1a\n" or data[12:16] != b"IHDR":
        return None
    return struct.unpack(">II", data[16:24])


def svg_errors(rel: str, text: str, allow_text: bool = False) -> tuple[list[str], tuple[int, int] | None, str | None]:
    errors: list[str] = []
    if re.search(r"<!ENTITY|<!DOCTYPE|<\?xml-stylesheet|data:", text, re.I):
        return [f"{rel}: DOCTYPE, entity, stylesheet instruction or data URI is not allowed"], None, None
    try:
        root = ET.fromstring(text)
    except ET.ParseError as exc:
        return [f"{rel}: invalid XML ({exc})"], None, None
    if root.tag != SVG_NS + "svg":
        return [f"{rel}: root element is not svg"], None, None
    size = None
    try:
        w, h = int(root.get("width", "")), int(root.get("height", ""))
        size = (w, h)
        if root.get("viewBox") != f"0 0 {w} {h}":
            errors.append(f"{rel}: viewBox does not match {w}x{h}")
    except ValueError:
        errors.append(f"{rel}: width/height must be integers")
    if root.get("role") != "img":
        errors.append(f"{rel}: root role must be img")
    for el in root.iter():
        tag = el.tag.split("}")[-1]
        allowed = ALLOWED_ELEMENTS | ({"text", "tspan"} if allow_text else set())
        if not el.tag.startswith(SVG_NS) or tag not in allowed:
            errors.append(f"{rel}: forbidden element {tag}")
        for name, value in el.attrib.items():
            local = name.split("}")[-1]
            if local.lower().startswith("on"):
                errors.append(f"{rel}: event handler attribute {local}")
            folded = value.lower()
            if "\\" in value:
                errors.append(f"{rel}: escaped attribute value in {local}")
            if local in ("href", "src") or "url(" in folded and not re.fullmatch(r"url\(#[\w-]+\)", folded.strip()):
                errors.append(f"{rel}: external or data reference in {local}")
            if local == "style" or "@import" in value:
                errors.append(f"{rel}: inline style is not allowed")
    title_el = root.find(SVG_NS + "title")
    title = (title_el.text or "").strip() if title_el is not None else ""
    if not title:
        errors.append(f"{rel}: missing <title> alt text")
    if root.get("aria-labelledby") and title_el is not None and title_el.get("id") != root.get("aria-labelledby"):
        errors.append(f"{rel}: aria-labelledby does not point to the title")
    return errors, size, title


def curriculum_metrics(root: Path) -> dict[str, int]:
    manifest = json.loads((root / "curriculum/manifest.json").read_text(encoding="utf-8"))
    commands = json.loads((root / "curriculum/command-catalog.json").read_text(encoding="utf-8"))
    assessments = json.loads((root / "curriculum/assessment-catalog.json").read_text(encoding="utf-8"))
    entries = [e for module in manifest["modules"] for e in module["entries"]]
    return {
        "modules": len(manifest["modules"]),
        "commandIntents": len(commands["records"]),
        "projects": sum(e["type"] == "project" for e in entries),
        "quizzes": sum(r["kind"] == "quiz" for r in assessments["records"]),
    }


def validate(root: Path = ROOT) -> list[str]:
    errors: list[str] = []
    try:
        prov = json.loads((root / PROVENANCE).read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        return [f"{PROVENANCE}: unreadable ({exc})"]
    own = {e["path"]: e for e in prov.get("ownExports", [])}
    copies = {e["path"]: e for e in prov.get("sharedCopies", [])}

    expected_own = {f"{HUB}/{n}.{ext}" for n in OWN_SIZES for ext in ("svg", "png")}
    if set(own) != expected_own:
        errors.append(f"provenance own exports differ: missing {sorted(expected_own - set(own))}, "
                      f"extra {sorted(set(own) - expected_own)}")
    if set(copies) != set(SHARED):
        errors.append(f"provenance shared copies differ: missing {sorted(set(SHARED) - set(copies))}, "
                      f"extra {sorted(set(copies) - set(SHARED))}")
    expected = expected_own | set(SHARED) | {f"{HUB}/{r}" for r in READMES}
    present: set[str] = set()
    for d in (HUB, LANG):
        for p in sorted((root / d).rglob("*")) if (root / d).is_dir() else ():
            rel = p.relative_to(root).as_posix()
            if p.is_dir():
                errors.append(f"{rel}: subdirectories are not allowed in asset folders")
            else:
                present.add(rel)
    for rel in sorted(expected - present):
        errors.append(f"{rel}: missing asset")
    for rel in sorted(present - expected):
        errors.append(f"{rel}: unexpected asset")

    for rel, entry in sorted({**own, **copies}.items()):
        path = root / rel
        if not path.is_file():
            continue
        if not SHA.match(str(entry.get("sha256", ""))) or sha256(path) != entry["sha256"]:
            errors.append(f"{rel}: SHA-256 differs from provenance")
        if rel in copies and entry.get("sourceSha256") != entry.get("sha256"):
            errors.append(f"{rel}: shared copy is not byte-identical to its recorded source")
        if rel in copies and not str(entry.get("source", "")).startswith(SOURCES):
            errors.append(f"{rel}: shared copy source is not recorded")

    svg_sizes: dict[str, tuple[int, int]] = {}
    titles: dict[str, str] = {}
    for rel in sorted(p for p in expected if p.endswith(".svg")):
        path = root / rel
        if not path.is_file():
            continue
        errs, size, title = svg_errors(rel, path.read_text(encoding="utf-8"), allow_text=rel in copies)
        errors += errs
        if size:
            svg_sizes[rel] = size
        if title:
            titles[rel] = title
    for name, size in OWN_SIZES.items():
        svg, png = f"{HUB}/{name}.svg", f"{HUB}/{name}.png"
        if svg in svg_sizes and svg_sizes[svg] != size:
            errors.append(f"{svg}: size {svg_sizes[svg]} differs from required {size}")
        if (root / png).is_file():
            got = png_size((root / png).read_bytes()[:24])
            if got != size:
                errors.append(f"{png}: PNG size {got} differs from required {size}")
        entry = own.get(png, {})
        if entry.get("derivedFrom") != svg:
            errors.append(f"{png}: provenance must derive it from {svg}")
        for rel in (svg, png):
            e = own.get(rel, {})
            if e and (e.get("width"), e.get("height")) != size:
                errors.append(f"{rel}: provenance dimensions differ from {size}")
    for name, words in BADGE_TITLES.items():
        rel = f"{HUB}/{name}.svg"
        if rel in titles and titles[rel] != words:
            errors.append(f"{rel}: alt text must be '{words}'")
    for rel, title in titles.items():
        if rel in own and html.unescape(str(own[rel].get("title"))) != title:
            errors.append(f"{rel}: provenance title differs from SVG title")

    metrics = curriculum_metrics(root)
    if prov.get("cardMetrics") != metrics:
        errors.append(f"card metrics {prov.get('cardMetrics')} differ from curriculum {metrics}")
    card_title = titles.get(f"{HUB}/study-guide-card.svg", "")
    stated = (f"{metrics['modules']} modules, {metrics['commandIntents']} cataloged command intents, "
              f"{metrics['projects']} projects, {metrics['quizzes']} quizzes")
    if stated not in card_title:
        errors.append(f"{HUB}/study-guide-card.svg: alt text must state '{stated}'")

    targets = []
    for name in READMES:
        path = root / HUB / name
        if not path.is_file():
            continue
        text = path.read_text(encoding="utf-8")
        if NAV not in text.splitlines()[:3]:
            errors.append(f"{HUB}/{name}: missing locale navigation line")
        if PRIVATE_URL.search(text):
            errors.append(f"{HUB}/{name}: private Drive URL is not allowed")
        links = {l for l in LINK.findall(text) if not l.startswith(("http", "README"))}
        for link in sorted(links):
            if not (root / HUB / link).resolve().is_file():
                errors.append(f"{HUB}/{name}: broken link {link}")
        own_links = {l for l in links if l.split("/")[-1].rsplit(".", 1)[0] in OWN_SIZES}
        targets.append(own_links)
        needed = {f"{n}.svg" for n in OWN_SIZES} | {f"{n}.png" for n in ("logo", "banner", "repository-preview", "study-guide-card")}
        for item in sorted(needed - own_links):
            errors.append(f"{HUB}/{name}: does not link {item}")
    if len(targets) == len(READMES) and any(t != targets[0] for t in targets):
        errors.append(f"{HUB}: README locales link different own assets")
    if PRIVATE_URL.search((root / PROVENANCE).read_text(encoding="utf-8")):
        errors.append(f"{PROVENANCE}: private Drive URL is not allowed")

    gen = root / GENERATOR
    if not gen.is_file() or prov.get("generator", {}).get("sha256") != sha256(gen):
        errors.append(f"{GENERATOR}: hash differs from provenance")
    workflow = root / WORKFLOW
    if workflow.is_file() and "visual_identity" in workflow.read_text(encoding="utf-8"):
        errors.append(f"{WORKFLOW}: the maintainer generator must stay out of CI")
    return errors


def main() -> int:
    errors = validate(ROOT)
    for error in errors:
        print(f"ERROR: {error}")
    print(f"Assets: {len(OWN_SIZES) * 2} own exports, {len(SHARED)} shared copies; {len(errors)} errors.")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
