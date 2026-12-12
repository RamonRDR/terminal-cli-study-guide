"""Discriminating mock contract regressions; no learner execution or grading."""
import copy
import unittest

from scripts.validate import ROOT, tracked_regular_files
from scripts.validate_assessments import MANIFEST, strict_json
from scripts.validate_mocks import (
    CATALOG, SCHEMA, SPEC, SUFFIXES, LOCALES, PINS,
    check_catalog, check_projection, check_pins,
)


class MockTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.catalog, cls.schema, cls.manifest = [
            strict_json((ROOT / p).read_bytes()) for p in (CATALOG, SCHEMA, MANIFEST)
        ]
        cls.specs = {l: (ROOT / (SPEC + s + ".md")).read_text(encoding="utf-8")
                     for l, s in zip(LOCALES, SUFFIXES)}
        cls.paths, errors = tracked_regular_files(ROOT)
        if errors:
            raise ValueError("unsafe tracked paths")

    def validate(self, catalog=None, manifest=None, specs=None, tracked=None):
        check_catalog(self.catalog if catalog is None else catalog, self.schema,
                      self.manifest if manifest is None else manifest,
                      self.specs if specs is None else specs,
                      self.paths if tracked is None else tracked)

    def reject(self, mutate):
        candidate = copy.deepcopy(self.catalog)
        mutate(candidate)
        with self.assertRaises(ValueError):
            self.validate(catalog=candidate)

    def test_approved_mock_contract_and_projection(self):
        self.validate()
        check_pins(lambda p: (ROOT / p).read_bytes())
        check_projection(self.catalog, self.manifest, self.paths,
                         lambda p: (ROOT / p).read_bytes())

    def test_strict_mock_json(self):
        for value in (b'{"records":[],"records":[]}', b'{"prompt":{"en":"a","en":"b"}}',
                      b'{"minutes":NaN}', b'{"minutes":1e999}', b'\xff'):
            with self.subTest(value=value), self.assertRaises(ValueError):
                strict_json(value)

    def test_mock_inventory_shape_and_order(self):
        for mutate in (
            lambda r: r.pop(),
            lambda r: r.append(copy.deepcopy(r[0])),
            lambda r: r.__setitem__(1, copy.deepcopy(r[0])),
            lambda r: r.reverse(),
            lambda r: r[0].__setitem__("order", True),
            lambda r: r[0].__setitem__("difficulty", "advanced"),
            lambda r: r[0].__setitem__("recommendedSeniority", "senior"),
            lambda r: r[0].__setitem__("parentEntryId", "m09.mock-senior"),
            lambda r: r[0].__setitem__("unexpected", 1),
            lambda r: r[0].pop("scenario"),
        ):
            with self.subTest(mutate=mutate):
                self.reject(lambda c: mutate(c["records"]))

    def test_mock_round_order_and_agenda(self):
        for mutate in (
            lambda r: r.__setitem__("durationMinutes", 45),
            lambda r: r.__setitem__("openingMinutes", 4),
            lambda r: r.__setitem__("closingMinutes", 0),
            lambda r: r["rounds"].pop(),
            lambda r: r["rounds"].reverse(),
            lambda r: r["rounds"].__setitem__(1, copy.deepcopy(r["rounds"][0])),
            lambda r: r["rounds"][0].__setitem__("minutes", True),
            lambda r: r["rounds"][0].__setitem__("minutes", 8),
            lambda r: r["rounds"][0].__setitem__("order", 2),
        ):
            with self.subTest(mutate=mutate):
                self.reject(lambda c: mutate(c["records"][0]))

    def test_mock_locale_and_anchors(self):
        for mutate in (
            lambda r: r["prompt"].pop("es"),
            lambda r: r["prompt"].__setitem__("es", " "),
            lambda r: r["prompt"].__setitem__("es", 1),
            lambda r: r["prompt"].__setitem__("fr", "extra"),
            lambda r: r["prompt"].__setitem__("es", "[bad](../../secret)"),
            lambda r: r["prompt"].__setitem__("es", "<script>bad</script>"),
            lambda r: r["prompt"].__setitem__("es", "bad " + chr(96) + "token" + chr(96)),
            lambda r: r.__setitem__("prompt", dict(reversed(list(r["prompt"].items())))),
            lambda r: r["evaluationAnchors"].pop("V"),
            lambda r: r["evaluationAnchors"].__setitem__("S", r["evaluationAnchors"]["J"]),
            lambda r: r.__setitem__("evaluationAnchors", dict(reversed(list(r["evaluationAnchors"].items())))),
        ):
            with self.subTest(mutate=mutate):
                self.reject(lambda c: mutate(c["records"][0]["rounds"][0]))

    def test_mock_independent_spec_and_followup(self):
        for old, new in (
            ("MI-J01 · 30 min", "MI-J01 · 31 min"),
            ("m00.terminal-concepts", "m00.shell-history"),
            ("Terminal and shell fundamentals", "Different target"),
            ("Distinguishes all four roles and one argument.", "Different anchor"),
            ("A zero status alone is not proof of the report.", "Different answer."),
            ("not blind success.", "blind success."),
        ):
            specs = dict(self.specs)
            specs["en"] = specs["en"].replace(old, new, 1)
            self.assertNotEqual(specs["en"], self.specs["en"])
            with self.subTest(old=old), self.assertRaises(ValueError):
                self.validate(specs=specs)
        for key in ("title", "prompt", "modelAnswer", "commonError", "followUp", "expectedFollowUp"):
            with self.subTest(key=key):
                self.reject(lambda c: c["records"][0]["rounds"][0][key].__setitem__("en", "Different text"))
        for refs in (["m09.mock-junior"], ["m00.terminal-concepts"] * 2, ["m00.missing"]):
            with self.subTest(refs=refs):
                self.reject(lambda c: c["records"][0]["rounds"][0].__setitem__("sourceIds", refs))

    def test_mock_manifest_paths_and_publication(self):
        for mutate in (
            lambda m, e: m.__setitem__("status", "in-progress"),
            lambda m, e: e["m09.mock-junior"].__setitem__("status", "planned"),
            lambda m, e: e["m00.terminal-concepts"].__setitem__("status", "planned"),
            lambda m, e: e["m09.mock-junior"]["localizedPaths"].__setitem__("es", "../README.es.md"),
            lambda m, e: e["m09.mock-junior"]["localizedPaths"].__setitem__("es", "/README.es.md"),
            lambda m, e: e["m09.mock-junior"]["localizedPaths"].__setitem__(
                "es", e["m09.mock-mid"]["localizedPaths"]["es"]),
            lambda m, e: e["m09.mock-junior"].__setitem__("prerequisites", ["m09.quiz-senior"]),
        ):
            manifest = copy.deepcopy(self.manifest)
            mutate(manifest, {e["id"]: e for m in manifest["modules"] for e in m["entries"]})
            with self.subTest(mutate=mutate), self.assertRaises(ValueError):
                self.validate(manifest=manifest)
        entries = {e["id"]: e for m in self.manifest["modules"] for e in m["entries"]}
        for eid in ("m00.terminal-concepts", "m09.mock-junior"):
            with self.subTest(eid=eid), self.assertRaisesRegex(ValueError, "tracked path"):
                self.validate(tracked=set(self.paths) - {entries[eid]["localizedPaths"]["es"]})

    def test_mock_rubric_and_documentary_credit(self):
        for key, value in (("scores", [0, 1, 3]), ("sessionMaximum", 25),
                           ("roundMaximum", 9), ("criticalVeto", False),
                           ("assessment", "automatic"), ("dimensions", ["C", "J", "V", "V"])):
            with self.subTest(key=key):
                self.reject(lambda c: c["rubric"].__setitem__(key, value))
        self.reject(lambda c: c["rubric"]["bands"][2].__setitem__("min", 20))
        self.reject(lambda c: c["rubric"]["description"].__setitem__("en", "No veto"))
        for key, value in (("execution", "native"), ("assessment", "automatic"),
                           ("evidence", "planned-native"), ("verified", True),
                           ("nativeCredit", True), ("nativeCredit", 0)):
            with self.subTest(key=key):
                self.reject(lambda c: c["records"][0].__setitem__(key, value))

    def test_mock_projection_and_pin_drift(self):
        entries = {e["id"]: e for m in self.manifest["modules"] for e in m["entries"]}
        for record in self.catalog["records"]:
            for path in entries[record["parentEntryId"]]["localizedPaths"].values():
                with self.subTest(path=path), self.assertRaisesRegex(ValueError, "projection mismatch"):
                    check_projection(self.catalog, self.manifest, self.paths,
                                     lambda p: (ROOT / p).read_bytes() + (b"\n" if p == path else b""))
        for path in PINS:
            with self.subTest(path=path), self.assertRaisesRegex(ValueError, "approved mock blob drift"):
                check_pins(lambda p: (ROOT / p).read_bytes() + (b"\n" if p == path else b""))
