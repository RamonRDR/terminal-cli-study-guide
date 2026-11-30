import copy
import unittest

from scripts.validate import ROOT
from scripts.validate_curriculum import (
    MANIFEST, SCHEMA, parse_json, validate_manifest, validate_repository, schema_errors,
)


class CurriculumTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        errors = validate_repository()
        if errors:
            raise AssertionError(errors)
        cls.manifest = parse_json((ROOT / MANIFEST).read_text(encoding="utf-8"))
        cls.schema = parse_json((ROOT / SCHEMA).read_text(encoding="utf-8"))
        cls.fixtures = parse_json((ROOT / "tests/fixtures/curriculum/negative-cases.json").read_text(encoding="utf-8"))

    def test_repository_manifest(self):
        self.assertEqual(validate_repository(), [])

    def test_planned_inventory(self):
        modules = self.manifest["modules"]
        self.assertEqual(len(modules), 10)
        entries = [e for m in modules for e in m["entries"]]
        self.assertEqual(len(entries), 88)
        self.assertEqual(sum(e["type"] == "lesson" for e in entries), 58)
        self.assertEqual(sum(e["type"] == "project" for e in entries), 8)
        self.assertEqual(sum(e["type"] == "reference-category" for e in entries), 14)
        self.assertEqual(sum(e["type"] == "assessment" for e in entries), 8)
        self.assertTrue(all(e["status"] == "planned" for e in entries))

    def test_negative_fixtures(self):
        for fixture in self.fixtures:
            with self.subTest(case=fixture["name"]):
                data = copy.deepcopy(self.manifest)
                target = data
                for component in fixture["path"][:-1]:
                    target = target[component]
                key = fixture["path"][-1]
                if fixture.get("remove"):
                    del target[key]
                else:
                    target[key] = fixture["value"]
                errors = validate_manifest(data, self.schema)
                self.assertTrue(any(fixture["expect"] in error for error in errors), errors)

    def test_duplicate_json_keys(self):
        for document in ('{"a":1,"a":2}', '{"nested":{"x":1,"x":2}}'):
            with self.assertRaisesRegex(ValueError, "duplicate JSON key"):
                parse_json(document)

    def test_nonstandard_json_constants(self):
        for token in ("NaN", "Infinity", "-Infinity"):
            with self.assertRaisesRegex(ValueError, "invalid JSON constant"):
                parse_json('{"a":' + token + '}')

    def test_planned_path_is_not_published(self):
        path = self.manifest["modules"][0]["entries"][0]["localizedPaths"]["en"]
        self.assertTrue(any("planned path already tracked" in e
                            for e in validate_manifest(self.manifest, self.schema, [path])))

    def test_unknown_schema_keyword(self):
        self.assertTrue(schema_errors({}, {"unsupported": True}))


if __name__ == "__main__":
    unittest.main()
