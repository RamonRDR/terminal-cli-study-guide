"""Discriminating interview regressions; no learner execution or native credit."""
import copy
import unittest

from scripts.validate import ROOT, tracked_regular_files
from scripts.validate_assessments import MANIFEST, strict_json
from scripts.validate_interviews import (
    CATALOG, SCHEMA, SPEC, SUFFIXES, LOCALES, LABELS, PINS, ENTRY,
    check_catalog, check_projection, check_policy, check_pins,
)


class InterviewTests(unittest.TestCase):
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

    def test_approved_contract_and_projection(self):
        self.validate()
        check_policy(LABELS)
        check_pins(lambda p: (ROOT / p).read_bytes())
        check_projection(self.catalog, self.manifest, lambda p: (ROOT / p).read_bytes())

    def test_strict_interview_json(self):
        for value in (b'{"records":[],"records":[]}', b'{"prompt":{"en":"a","en":"b"}}',
                      b'{"order":NaN}', b'{"order":1e999}', b'\xff'):
            with self.subTest(value=value), self.assertRaises(ValueError):
                strict_json(value)

    def test_inventory_order_and_record_shape(self):
        for mutate in (
            lambda r: r.pop(),
            lambda r: r.append(copy.deepcopy(r[0])),
            lambda r: r.__setitem__(1, copy.deepcopy(r[0])),
            lambda r: r.reverse(),
            lambda r: r[0].__setitem__("order", True),
            lambda r: r[0].__setitem__("order", 2),
            lambda r: r[0].__setitem__("difficulty", "advanced"),
            lambda r: r[0].__setitem__("recommendedSeniority", "senior"),
            lambda r: r[0].__setitem__("format", "choice"),
            lambda r: r[0].__setitem__("unexpected", 1),
            lambda r: r[0].pop("modelAnswer"),
            lambda r: r[0].__setitem__("commonErrors", []),
            lambda r: r[0]["commonErrors"].append(copy.deepcopy(r[0]["commonErrors"][0])),
        ):
            candidate = copy.deepcopy(self.catalog)
            mutate(candidate["records"])
            with self.subTest(mutate=mutate), self.assertRaises(ValueError):
                self.validate(candidate)

    def test_locale_and_anchors(self):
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
            candidate = copy.deepcopy(self.catalog)
            mutate(candidate["records"][0])
            with self.subTest(mutate=mutate), self.assertRaises(ValueError):
                self.validate(candidate)

    def test_independent_spec_and_source_drift(self):
        for old, new in (
            ("| TJ01 |", "| TJ02 |"),
            ("| TJ01 | foundational |", "| TJ01 | advanced |"),
            ("m00.terminal-concepts", "m00.shell-history"),
            ("Explain which layer interprets a command in a terminal window", "Different target"),
        ):
            specs = dict(self.specs)
            specs["en"] = specs["en"].replace(old, new, 1)
            self.assertNotEqual(specs["en"], self.specs["en"])
            with self.subTest(old=old), self.assertRaises(ValueError):
                self.validate(specs=specs)
        for field in ("title", "objective", "followUp"):
            candidate = copy.deepcopy(self.catalog)
            candidate["records"][0][field]["en"] = "Different text"
            with self.subTest(field=field), self.assertRaises(ValueError):
                self.validate(candidate)
        for refs in (["m09.mock-junior"], ["m00.terminal-concepts"] * 2,
                     ["m00.shell-selection", "m00.terminal-concepts"]):
            candidate = copy.deepcopy(self.catalog)
            candidate["records"][0]["sourceIds"] = refs
            with self.subTest(refs=refs), self.assertRaises(ValueError):
                self.validate(candidate)

    def test_paths_and_publication(self):
        for mutate in (
            lambda e: e["m00.terminal-concepts"].__setitem__("status", "planned"),
            lambda e: e[ENTRY].__setitem__("status", "planned"),
            lambda e: e["m09.mock-junior"].__setitem__("status", "published"),
            lambda e: e[ENTRY]["localizedPaths"].__setitem__("es", "../README.es.md"),
            lambda e: e["m00.terminal-concepts"]["localizedPaths"].__setitem__("es", "/README.es.md"),
            lambda e: e["m00.terminal-concepts"]["localizedPaths"].__setitem__("es", e["m00.terminal-concepts"]["localizedPaths"]["en"]),
        ):
            manifest = copy.deepcopy(self.manifest)
            mutate({e["id"]: e for m in manifest["modules"] for e in m["entries"]})
            with self.subTest(mutate=mutate), self.assertRaises(ValueError):
                self.validate(manifest=manifest)
        source = self.manifest["modules"][0]["entries"][0]["localizedPaths"]["es"]
        with self.assertRaisesRegex(ValueError, "tracked publication status"):
            self.validate(tracked=set(self.paths) - {source})

    def test_documentary_credit_and_policy(self):
        for field, value in (("assessment", "automatic"), ("execution", "native"),
                             ("evidence", "planned-native"), ("verified", True),
                             ("nativeCredit", True), ("nativeCredit", 0)):
            candidate = copy.deepcopy(self.catalog)
            candidate["records"][0][field] = value
            with self.subTest(field=field, value=value), self.assertRaises(ValueError):
                self.validate(candidate)
        for locale, old, new in (
            ("en", "7–8 satisfactory", "6–8 satisfactory"),
            ("pt-BR", "0–4 insuficiente", "0–3 insuficiente"),
            ("es", "Máximo 64 por nivel", "Máximo 65 por nivel"),
            ("en", "overrides the result to insufficient regardless of score", "does not override the result"),
            ("es", "No es evaluador automático", "Es evaluador automático"),
        ):
            labels = copy.deepcopy(LABELS)
            labels["rubric"][locale] = labels["rubric"][locale].replace(old, new)
            self.assertNotEqual(labels["rubric"][locale], LABELS["rubric"][locale])
            with self.subTest(locale=locale, old=old), self.assertRaisesRegex(ValueError, "rubric policy"):
                check_policy(labels)

    def test_projection_and_pin_drift(self):
        entry = next(e for m in self.manifest["modules"] for e in m["entries"] if e["id"] == ENTRY)
        for path in entry["localizedPaths"].values():
            with self.subTest(path=path), self.assertRaisesRegex(ValueError, "projection mismatch"):
                check_projection(self.catalog, self.manifest,
                                 lambda p: (ROOT / p).read_bytes() + (b"\n" if p == path else b""))
        for path in PINS:
            with self.subTest(path=path), self.assertRaisesRegex(ValueError, "approved interview blob drift"):
                check_pins(lambda p: (ROOT / p).read_bytes() + (b"\n" if p == path else b""))
