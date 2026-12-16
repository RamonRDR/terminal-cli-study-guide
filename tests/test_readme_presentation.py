"""Sprint 17 README presentation: structure, local references and manifest parity."""
import json
import posixpath
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
READMES = {"en": "README.md", "pt-BR": "docs/localized/README.pt-BR.md", "es": "docs/localized/README.es.md"}
BADGE = {"en": "en", "pt-BR": "pt-br", "es": "es"}
REF = re.compile(r'(?:href|src)="([^"]+)"|\]\(([^)\s]+)\)')
ROW = re.compile(r'<tr><td>(\d\d)</td><td><a href="([^"]+)">([^<]+)</a></td><td align="right">(\d+)</td></tr>')
BLOCK = re.compile(r"<!-- learning-hub:start -->(.*?)<!-- learning-hub:end -->", re.S)


def local_refs(rel, text):
    for match in REF.finditer(text):
        target = match.group(1) or match.group(2)
        if not target.startswith(("http://", "https://", "mailto:", "#")):
            yield posixpath.normpath(posixpath.join(posixpath.dirname(rel), target.split("#")[0]))


def roadmap_errors(locale, text, manifest):
    rows = ROW.findall(text)
    expected = [(m["id"][1:], m["entries"][0]["localizedPaths"][locale],
                 m["titles"][locale].replace("&", "&amp;"), str(len(m["entries"])))
                for m in manifest["modules"]]
    base = posixpath.dirname(READMES[locale])
    got = [(o, posixpath.normpath(posixpath.join(base, href)), title, n) for o, href, title, n in rows]
    return [] if got == expected else [f"{READMES[locale]}: roadmap table differs from manifest"]


def block_errors(locale, text):
    errors = []
    found = BLOCK.findall(text)
    if len(found) != 1:
        return [f"{READMES[locale]}: expected one Learning Hub block"]
    block, b = found[0], BADGE[locale]
    for name in ("badge-" + b, "study-python-" + b, "study-git-" + b, "study-sql-" + b, "study-terminal-" + b):
        if f"learning-hub/{name}.svg" not in block:
            errors.append(f"{READMES[locale]}: Learning Hub block lacks {name}.svg")
    if block.count('title="') != 1:
        errors.append(f"{READMES[locale]}: exactly one current-guide badge is required")
    return errors


class ReadmePresentationTests(unittest.TestCase):
    def setUp(self):
        self.manifest = json.loads((ROOT / "curriculum/manifest.json").read_text(encoding="utf-8"))
        self.texts = {loc: (ROOT / rel).read_text(encoding="utf-8") for loc, rel in READMES.items()}

    def test_local_references_exist(self):
        for loc, rel in READMES.items():
            for target in local_refs(rel, self.texts[loc]):
                with self.subTest(readme=rel, target=target):
                    self.assertTrue((ROOT / target).is_file(), target)

    def test_banner_language_badges_and_hub_block(self):
        for loc, text in self.texts.items():
            with self.subTest(locale=loc):
                self.assertTrue(text.startswith("# Terminal & CLI Study Guide\n"))
                self.assertIn("docs/assets/learning-hub/banner.png", text)
                for b in BADGE.values():
                    self.assertIn(f"language-badges/language-{b}-v2.svg", text)
                self.assertEqual(block_errors(loc, text), [])

    def test_roadmap_matches_manifest(self):
        for loc, text in self.texts.items():
            with self.subTest(locale=loc):
                self.assertEqual(roadmap_errors(loc, text, self.manifest), [])

    def test_locales_share_structure(self):
        shape = {loc: (len(ROW.findall(t)), t.count("<img "), t.count("\n## "), len(list(local_refs(READMES[loc], t))))
                 for loc, t in self.texts.items()}
        self.assertEqual(len(set(shape.values())), 1, shape)

    def test_checks_are_discriminating(self):
        text = self.texts["en"]
        self.assertTrue(roadmap_errors("en", text.replace('<td align="right">14</td>', '<td align="right">13</td>', 1), self.manifest))
        self.assertTrue(block_errors("en", text.replace("study-sql-en.svg", "study-sq1-en.svg")))
        self.assertTrue(block_errors("en", text.replace("<!-- learning-hub:end -->", "")))
        bad = list(local_refs("README.md", text.replace("banner.png", "banner-missing.png")))
        self.assertFalse(all((ROOT / t).is_file() for t in bad))


if __name__ == "__main__":
    unittest.main()
