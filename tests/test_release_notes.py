"""Sprint 18 release notes: every stated count is recomputed from the canonical catalogs."""
import collections
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NOTES = ("docs/releases/v1.0.0.md", "docs/releases/v1.0.0.pt-BR.md", "docs/releases/v1.0.0.es.md")
CURRENT = tuple(rel.replace("v1.0.0", "v1.1.0") for rel in NOTES)


def load(name):
    return json.loads((ROOT / "curriculum" / name).read_text(encoding="utf-8"))


def facts():
    manifest = load("manifest.json")
    commands = load("command-catalog.json")
    assessments = load("assessment-catalog.json")
    entries = [e for m in manifest["modules"] for e in m["entries"]]
    types = collections.Counter(e["type"] for e in entries)
    kinds = collections.Counter(r["kind"] for r in assessments["records"])
    status = collections.Counter(v["status"] for r in commands["records"] for v in r["variants"])
    interviews = len(load("interview-catalog.json")["records"])
    mocks = len(load("mock-catalog.json")["records"])
    return {
        "modules": len(manifest["modules"]), "entries": len(entries), "lessons": types["lesson"],
        "categories": types["reference-category"], "localized": 3 * len(entries),
        "intents": len(commands["records"]), "environments": len(commands["environments"]),
        "variants": sum(status.values()), "native": status["native-verified"],
        "documentary": status["documentary"], "unverified": status["unverified"],
        "unavailable": status["unavailable"], "records": len(assessments["records"]) + interviews + mocks,
        "quizzes": kinds["quiz"], "challenges": kinds["challenge"], "questions": interviews, "mocks": mocks,
        "projects": types["project"], "assessment_entries": types["assessment"],
        "locales": len(manifest["locales"]),
        "powershell_major": int(commands["environments"][-1].rsplit("-", 1)[1]),
        "findings": len(json.loads((ROOT / "docs/specs/final-curriculum-qa/qa-15c-implementation.json")
                                   .read_text(encoding="utf-8"))["findings"]),
    }


def stated(text):
    numbers = [int(n) for n in re.findall(r"(?<![\w.-])(\d+)(?![\w.])", text.split("## ", 2)[1])]
    return numbers


class ReleaseNotesTests(unittest.TestCase):
    def test_counts_match_catalogs(self):
        f = facts()
        # Every number in the Highlights section, in order, recomputed from canonical sources.
        expected = [f["modules"], f["entries"], f["lessons"], f["categories"], f["projects"],
                    f["assessment_entries"], f["locales"], f["localized"], f["intents"], f["environments"],
                    f["powershell_major"], f["variants"], f["native"], f["documentary"], f["unverified"],
                    f["unavailable"], f["records"], f["quizzes"], f["challenges"], f["questions"], f["mocks"],
                    f["projects"], 15, f["findings"], 16, 17]
        for rel in NOTES:
            with self.subTest(notes=rel):
                self.assertEqual(stated((ROOT / rel).read_text(encoding="utf-8")), expected)

    def test_locales_share_structure(self):
        for notes in (NOTES, CURRENT):
            shapes = set()
            for rel in notes:
                text = (ROOT / rel).read_text(encoding="utf-8")
                shapes.add((text.count("\n## "), text.count("\n- "), tuple(re.findall(r"\d+", text))))
            with self.subTest(notes=notes[0]):
                self.assertEqual(len(shapes), 1)

    def test_changelog_links_notes(self):
        for changelog, note in (("CHANGELOG.md", "docs/releases/v1.0.0.md"),
                                ("docs/localized/CHANGELOG.pt-BR.md", "../releases/v1.0.0.pt-BR.md"),
                                ("docs/localized/CHANGELOG.es.md", "../releases/v1.0.0.es.md")):
            with self.subTest(changelog=changelog):
                text = (ROOT / changelog).read_text(encoding="utf-8")
                for version in ("1.1.0", "1.0.0"):
                    section = text.split(f"\n## {version}\n", 1)[1].split("\n## ", 1)[0]
                    self.assertIn(f"]({note.replace('1.0.0', version)})", section)

    def test_count_check_is_discriminating(self):
        text = (ROOT / NOTES[0]).read_text(encoding="utf-8")
        baseline = stated(text)
        for old, new in (("720 variants", "721 variants"), ("8 practical projects", "9 practical projects"),
                         ("8 assessment entries", "9 assessment entries"), ("3 mock interviews", "4 mock interviews")):
            with self.subTest(change=new):
                self.assertIn(old, text)
                self.assertNotEqual(stated(text.replace(old, new, 1)), baseline)


if __name__ == "__main__":
    unittest.main()
