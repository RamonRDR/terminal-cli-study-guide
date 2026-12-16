"""Sprint 16 visual identity asset validator: positive and discriminating negative cases."""
import json
import shutil
import tempfile
import unittest
from pathlib import Path

from scripts import validate_assets as assets

ROOT = Path(__file__).resolve().parents[1]
HUB = assets.HUB
COPY = ("docs/assets", "docs/specs/visual-identity", "scripts/visual_identity")
FILES = ("LICENSE", ".github/workflows/quality.yml", "curriculum/manifest.json",
         "curriculum/command-catalog.json", "curriculum/assessment-catalog.json")


class AssetValidatorTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        for rel in COPY:
            shutil.copytree(ROOT / rel, self.root / rel)
        for rel in FILES:
            (self.root / rel).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy(ROOT / rel, self.root / rel)

    def tearDown(self):
        self.tmp.cleanup()

    def errors(self):
        return assets.validate(self.root)

    def assertFlags(self, fragment):
        found = self.errors()
        self.assertTrue(any(fragment in e for e in found), f"{fragment!r} not in {found}")

    def edit(self, rel, old, new):
        path = self.root / rel
        text = path.read_text(encoding="utf-8")
        self.assertIn(old, text)
        path.write_text(text.replace(old, new, 1), encoding="utf-8", newline="")

    def provenance(self, change):
        path = self.root / assets.PROVENANCE
        data = json.loads(path.read_text(encoding="utf-8"))
        change(data)
        path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    def test_repository_assets_are_valid(self):
        self.assertEqual(assets.validate(ROOT), [])
        self.assertEqual(self.errors(), [])

    def test_inventory_and_hashes(self):
        (self.root / HUB / "logo.png").unlink()
        (self.root / HUB / "extra.svg").write_text("<svg/>", encoding="utf-8")
        found = self.errors()
        self.assertIn(f"{HUB}/logo.png: missing asset", found)
        self.assertIn(f"{HUB}/extra.svg: unexpected asset", found)
        (self.root / HUB / "extra.svg").unlink()
        (self.root / HUB / "drafts").mkdir()
        (self.root / HUB / "drafts" / "extra.svg").write_text("<svg/>", encoding="utf-8")
        found = self.errors()
        self.assertIn(f"{HUB}/drafts: subdirectories are not allowed in asset folders", found)
        self.assertIn(f"{HUB}/drafts/extra.svg: unexpected asset", found)

    def test_byte_tamper_is_detected(self):
        self.edit(f"{HUB}/logo-mark.svg", "#17C964", "#17C965")
        self.assertFlags("logo-mark.svg: SHA-256 differs from provenance")

    def test_shared_copy_must_match_source(self):
        self.provenance(lambda d: d["sharedCopies"][0].update(sourceSha256="0" * 64))
        self.assertFlags("shared copy is not byte-identical to its recorded source")

    def test_svg_safety(self):
        cases = {
            "<script>alert(1)</script>": "forbidden element script",
            '<image href="https://example.com/a.png"/>': "forbidden element image",
            '<g onload="x()"/>': "event handler attribute onload",
            '<path d="M0 0" fill="url(https://example.com/#a)"/>': "external or data reference",
            '<path d="M0 0" fill="URL(https://example.com/#a)"/>': "external or data reference",
            '<path d="M0 0" fill="&#x55;rl(https://example.com/#a)"/>': "external or data reference",
            '<path d="M0 0" fill="u\\72l(https://example.com/#a)"/>': "escaped attribute value",
            "<style>path{fill:red}</style>": "forbidden element style",
            '<animate attributeName="x"/>': "forbidden element animate",
            '<text x="0" y="0">live</text>': "forbidden element text",
        }
        prefixed = {
            '<?xml-stylesheet href="https://example.com/a.css"?>': "stylesheet instruction",
            '<!DOCTYPE svg [<!ENTITY a "b">]>': "DOCTYPE, entity",
        }
        rel = f"{HUB}/logo-mark.svg"
        original = (self.root / rel).read_text(encoding="utf-8")
        for snippet, fragment in cases.items():
            with self.subTest(snippet=snippet):
                (self.root / rel).write_text(original.replace("</svg>", snippet + "</svg>"), encoding="utf-8")
                self.assertFlags(fragment)
        for snippet, fragment in prefixed.items():
            with self.subTest(snippet=snippet):
                (self.root / rel).write_text(snippet + original, encoding="utf-8")
                self.assertFlags(fragment)

    def test_dimensions(self):
        self.edit(f"{HUB}/banner.svg", 'width="1280" height="400" viewBox="0 0 1280 400"',
                  'width="1280" height="401" viewBox="0 0 1280 401"')
        self.assertFlags("banner.svg: size (1280, 401) differs from required (1280, 400)")
        shutil.copy(self.root / HUB / "logo-mark.png", self.root / HUB / "logo.png")
        self.assertFlags("logo.png: PNG size (384, 384) differs from required (1000, 300)")

    def test_viewbox_and_title(self):
        self.edit(f"{HUB}/logo.svg", 'viewBox="0 0 1000 300"', 'viewBox="0 0 900 240"')
        self.assertFlags("logo.svg: viewBox does not match 1000x300")
        self.edit(f"{HUB}/study-terminal-es.svg", "<title id=\"title\">Estudia Terminal</title>",
                  "<title id=\"title\">Study Terminal</title>")
        self.assertFlags("study-terminal-es.svg: alt text must be 'Estudia Terminal'")

    def test_card_metrics_follow_curriculum(self):
        self.provenance(lambda d: d["cardMetrics"].update(quizzes=35))
        self.assertFlags("card metrics")
        path = self.root / "curriculum/command-catalog.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        data["records"].pop()
        path.write_text(json.dumps(data), encoding="utf-8")
        self.assertFlags("study-guide-card.svg: alt text must state '10 modules, 119 cataloged command intents")

    def test_readme_parity_and_private_urls(self):
        self.edit(f"{HUB}/README.es.md", "[PNG](banner.png)", "PNG")
        self.assertFlags("README.es.md: does not link banner.png")
        self.assertFlags("README locales link different own assets")
        self.edit(f"{HUB}/README.pt-BR.md", "## Assets", "[Drive](https://drive.google.com/x)\n\n## Assets")
        self.assertFlags("README.pt-BR.md: private Drive URL is not allowed")
        self.edit(f"{HUB}/README.md", "[Logo](logo.svg)", "[Logo](logo-missing.svg)")
        self.assertFlags("README.md: broken link logo-missing.svg")

    def test_generator_hash_and_ci_exclusion(self):
        self.edit(assets.GENERATOR, "Maintainer tool only", "Maintainer tool")
        self.assertFlags("generate_assets.py: hash differs from provenance")
        with (self.root / assets.WORKFLOW).open("a", encoding="utf-8") as fh:
            fh.write("\n# python scripts/visual_identity/generate_assets.py\n")
        self.assertFlags("the maintainer generator must stay out of CI")


if __name__ == "__main__":
    unittest.main()
