"""M08 catalog controls; synthetic mutations never execute shell content."""
import copy
import unittest

from scripts.validate import ROOT, tracked_regular_files
from scripts.validate_curriculum import MANIFEST, parse_json, schema_errors, meaningful_prose
from scripts.validate_catalog import (
    CATALOG, CATALOG_SCHEMA, ENVIRONMENTS, INVENTORY, LOCALES, SUFFIXES,
    reference_page_errors, render_reference, validate_catalog, variant_errors,
    EVIDENCE_MAP, validate_gap_adjudication,
)


class CommandCatalogTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        paths, errors = tracked_regular_files(ROOT.resolve(strict=True))
        if errors:
            raise AssertionError(errors)
        cls.paths = set(paths)
        cls.catalog_bytes = paths[CATALOG].read_bytes()
        cls.catalog = parse_json(cls.catalog_bytes.decode("utf-8"))
        cls.evidence_map = parse_json(paths[EVIDENCE_MAP].read_bytes().decode("utf-8"))
        cls.schema = parse_json(paths[CATALOG_SCHEMA].read_bytes().decode("utf-8"))
        cls.manifest = parse_json(paths[MANIFEST].read_bytes().decode("utf-8"))
        cls.contents = {p: path.read_bytes().decode("utf-8") for p, path in paths.items()
                        if p.endswith(".md")}

    def check(self, catalog=None, paths=None, contents=None):
        return validate_catalog(self.catalog if catalog is None else catalog,
                                self.schema, self.manifest,
                                self.paths if paths is None else paths,
                                self.contents if contents is None else contents,
                                schema_errors, meaningful_prose)

    def test_catalog_and_rendered_pages(self):
        self.assertEqual(self.check(), [])
        records = self.catalog["records"]
        self.assertEqual(len(records), 120)
        self.assertEqual(len({o["intentId"] for o in records}), 120)
        variants = [v for o in records for v in o["variants"]]
        self.assertEqual(len(variants), 720)
        self.assertEqual(len({v["variantId"] for v in variants}), 720)
        entries = self.manifest["modules"][8]["entries"]
        self.assertEqual([e["id"] for e in entries], list(INVENTORY))
        self.assertTrue(all(e["status"] == "published" for e in entries))
        for i, entry in enumerate(entries):
            neighbors = [e for e in entries[max(0, i-1):i+2] if e is not entry]
            for locale in LOCALES:
                with self.subTest(category=entry["id"], locale=locale):
                    path = entry["localizedPaths"][locale]
                    actual = self.contents[path].replace("\r\n", "\n")
                    self.assertEqual(reference_page_errors(entry, locale, actual, neighbors), [])
                    self.assertEqual(reference_page_errors(entry, locale,
                                     actual.replace("\n", "\r\n"), neighbors), [])
                    self.assertEqual(actual, render_reference(self.catalog, self.manifest, entry, locale))

    def test_catalog_discriminating_mutations(self):
        first = self.catalog["records"][0]
        original_variant = first["variants"][0]
        false_native = dict(original_variant, status="native-verified", rationale="native-verified")
        false_plan = dict(original_variant, status="planned-native", rationale="planned-native")
        prefix = ("records", 0)
        v = (*prefix, "variants", 0)
        remove = object()
        cases = [
            (("records", 119), remove, "invalid array length"),
            (("records", 1, "intentId"), first["intentId"], "approved intent IDs"),
            ((*prefix, "order"), 2, "approved intent IDs"),
            ((*prefix, "categoryId"), "m08.file-search", "approved intent IDs"),
            ((*prefix, "title", "es"), remove, "missing es"),
            ((*prefix, "caution", "es"), "   ", "invisible or unsafe localized field"),
            ((*prefix, "intent", "en"), "<!-- hidden -->", "invisible or unsafe localized field"),
            ((*prefix, "fixture", "en"), "fixture\u2028hidden", "invisible or unsafe localized field"),
            ((*prefix, "variants", 5), remove, "invalid array length"),
            ((*prefix, "variants", 1, "environmentId"), ENVIRONMENTS[0], "variant ID or environment mismatch"),
            ((*v, "variantId"), "wrong-id", "variant ID or environment mismatch"),
            (v, false_native, "native evidence metadata incomplete"),
            (v, false_plan, "unapproved native planning scope"),
            ((*v, "evidence", "runId"), "123", "non-native variant claims evidence"),
            ((*prefix, "sourceIds"), ["m99.invalid"], "unknown or unpublished evidence lookup"),
            ((*v, "syntax"), "printf x\nprintf y", "syntax/example mismatch"),
            ((*v, "example"), "printf x", "syntax/example mismatch"),
            ((*v, "parameters"), "wrong operands", "fixed operands mismatch"),
            ((*v, "dependencyMode"), "none", "dependency or IO contract mismatch"),
            ((*v, "status"), "pass", "enum mismatch"),
            ((*prefix, "extra"), "unknown", "unexpected extra"),
        ]
        for i, (path, value, expected) in enumerate(cases):
            with self.subTest(case=i, expected=expected):
                data = copy.deepcopy(self.catalog)
                target = data
                for part in path[:-1]:
                    target = target[part]
                if value is remove:
                    del target[path[-1]]
                else:
                    target[path[-1]] = copy.deepcopy(value)
                errors = self.check(catalog=data)
                self.assertTrue(any(expected in error for error in errors), errors)
        inactive = next((o, v) for o in self.catalog["records"] for v in o["variants"]
                        if v["status"] in ("unverified", "unavailable"))
        record, variant = inactive
        self.assertEqual(variant_errors(record, variant, variant["environmentId"]), [])
        broken = dict(variant, syntax="printf x")
        self.assertTrue(any("inactive variant" in error for error in
                           variant_errors(record, broken, variant["environmentId"])))

    def test_reference_page_projection_mutations(self):
        entries = self.manifest["modules"][8]["entries"]
        entry = entries[0]
        for locale in LOCALES:
            path = entry["localizedPaths"][locale]
            actual = self.contents[path].replace("\r\n", "\n")
            lines = actual.split("\n")
            heading = next(line for line in lines if line.startswith("### "))
            cell = next(line for line in lines if line.startswith("- **"))
            objective = entry["objectives"][locale][0]
            cases = [
                (actual.replace(lines[0], "# Wrong title", 1), "title or locale navigation"),
                (actual.replace(lines[2], "[Wrong](README.md)", 1), "title or locale navigation"),
                (actual.replace(objective, "Wrong objective", 1), "objective mismatch"),
                (actual.replace(lines[-2], "[Wrong](README.md)", 1), "navigation mismatch"),
                (actual.replace(heading, "### Wrong (m08.unknown.operation)", 1), "operation IDs or order"),
                (actual.replace(cell, "- **wrong**", 1), "variant IDs or order"),
                (actual.replace("\n", "\u2028", 1), "physical lines"),
            ]
            for i, (changed, expected) in enumerate(cases):
                with self.subTest(locale=locale, case=i):
                    self.assertNotEqual(changed, actual)
                    errors = reference_page_errors(entry, locale, changed, [entries[1]])
                    self.assertTrue(any(expected in error for error in errors), errors)
            # The complete projection detects even a well-formed local prose change.
            intent = self.catalog["records"][0]["intent"][locale]
            changed = actual.replace(intent, "Changed visible prose.", 1)
            data = dict(self.contents, **{path: changed})
            self.assertTrue(any("Markdown projection mismatch" in error for error in self.check(contents=data)))

    def test_catalog_paths_and_specifications_fail_closed(self):
        path = self.manifest["modules"][8]["entries"][0]["localizedPaths"]["en"]
        for paths, expected in (
            (self.paths - {path}, "missing or unexpected reference path"),
            (self.paths | {"command-reference/extra/README.md"}, "missing or unexpected reference path"),
            (self.paths | {path.upper()}, "missing or unexpected reference path"),
            (self.paths - {CATALOG}, "missing or colliding tracked path"),
            (self.paths | {CATALOG.upper()}, "missing or colliding tracked path"),
        ):
            with self.subTest(expected=expected):
                self.assertTrue(any(expected in error for error in self.check(paths=paths)))
        for suffix in SUFFIXES:
            spec = "docs/specs/command-reference/README" + suffix + ".md"
            data = dict(self.contents)
            data.pop(spec)
            self.assertTrue(any("approved title or intent parity" in error for error in self.check(contents=data)))

    def test_gap_adjudication_controls(self):
        self.assertEqual(validate_gap_adjudication(
            self.catalog, self.evidence_map, self.catalog_bytes), [])
        rows = self.evidence_map["records"]
        good = next(i for i, row in enumerate(rows) if row["candidateEvidence"] == "VERIFIED")
        literal = next(i for i, row in enumerate(rows) if "historicalA2" in row)
        cmd = next(i for i, row in enumerate(rows)
                   if row["variantId"] == "m08.archive-integrity.verify-sha256.windows-cmd")
        other = next(i for i, row in enumerate(rows) if row["candidateEvidence"] == "PENDING")
        remove = object()
        cases = [
            (("catalogBlob",), "0" * 40, "catalog blob"),
            (("candidateAdjudication", "hold"), 4, "decision totals"),
            (("candidateAdjudication", "literalSource", "attempt"), 2, "decision totals"),
            (("candidateAdjudication", "literalSource", "attempt"), True, "decision totals"),
            (("records", good), remove, "missing, duplicate or reordered"),
            (("records", good, "variantId"), rows[literal]["variantId"], "missing, duplicate or reordered"),
            (("records", good, "catalogStatus"), "documentary", "catalog cell"),
            (("records", good, "adjudication"), remove, "malformed"),
            (("records", good, "adjudication", "jobId"), "147538104732", "run, job or commit"),
            (("records", good, "adjudication", "commit"), "0" * 40, "run, job or commit"),
            (("records", good, "adjudication", "phases", 0, "phase"), "other", "phase, status"),
            (("records", good, "adjudication", "phases", 0, "status"), 2, "phase, status"),
            (("records", good, "adjudication", "phases", 0, "scriptSha256"), "invalid", "phase, status"),
            (("records", good, "adjudication", "phases", 0, "invocation"), "", "phase, status"),
            (("records", good, "adjudication", "fixture"), "", "missing native context"),
            (("records", good, "adjudication", "oracle"), "different", "catalog native proof"),
            (("records", literal, "nativeCredit"), False, "decision or native credit"),
            (("records", literal, "adjudication", "jobId"), "147538104732", "C01 literal proof"),
            (("records", literal, "adjudication", "checkout"), "0" * 40, "C01 literal proof"),
            (("records", literal, "adjudication", "harnessBlob"), "0" * 40, "C01 literal proof"),
            (("records", literal, "adjudication", "actualInvocation"), "different", "C01 literal proof"),
            (("records", literal, "adjudication", "scope"), "extra mandatory slot", "C01 literal proof"),
            (("records", literal, "historicalA2", "reason"), "verified", "historical direct PowerShell"),
            (("records", literal, "historicalA2"), remove, "malformed"),
            (("records", cmd, "adjudication", "reason"), "native mismatch status", "CMD verification scope"),
            (("records", other, "nativeCredit"), True, "unapproved native credit"),
        ]
        for path, value, expected in cases:
            with self.subTest(path=path):
                data = copy.deepcopy(self.evidence_map)
                target = data
                for part in path[:-1]:
                    target = target[part]
                if value is remove:
                    del target[path[-1]]
                else:
                    target[path[-1]] = value
                errors = validate_gap_adjudication(self.catalog, data, self.catalog_bytes)
                self.assertTrue(any(expected in error for error in errors), errors)
        for i, row in enumerate(rows):
            if "historicalA2" not in row:
                continue
            for case in range(2):
                for field, bad in (("logLine", 1), ("scriptSha256", "0" * 64),
                                   ("status", 1), ("status", False), ("type", "System.Object"),
                                   ("observed", "wrong"), ("record", "fabricated")):
                    data = copy.deepcopy(self.evidence_map)
                    data["records"][i]["adjudication"]["cases"][case][field] = bad
                    self.assertTrue(validate_gap_adjudication(
                        self.catalog, data, self.catalog_bytes))
            changed = copy.deepcopy(self.catalog)
            variant = next(v for rec in changed["records"] for v in rec["variants"]
                           if v["variantId"] == row["variantId"])
            variant["evidence"]["observed"] = "unsupported result"
            self.assertTrue(validate_gap_adjudication(changed, self.evidence_map, self.catalog_bytes))
        self.assertTrue(validate_gap_adjudication(
            self.catalog, self.evidence_map, self.catalog_bytes + b"\n"))


if __name__ == "__main__":
    unittest.main()
