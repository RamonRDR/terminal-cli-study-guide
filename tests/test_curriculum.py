import copy
import unittest

from scripts.validate import ROOT
from scripts.validate_curriculum import (
    MANIFEST, SCHEMA, parse_json, validate_manifest, validate_repository, schema_errors,
    windows_reserved_component,
)


class CurriculumTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        errors = validate_repository()
        if errors:
            raise AssertionError(errors)
        cls.published = parse_json((ROOT / MANIFEST).read_text(encoding="utf-8"))
        cls.manifest = copy.deepcopy(cls.published)
        cls.manifest["status"] = "planned"
        for module in cls.manifest["modules"]:
            for entry in module["entries"]:
                entry["status"] = "planned"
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
        actual = [e for m in self.published["modules"] for e in m["entries"]]
        self.assertEqual([e["id"] for e in actual if e["status"] == "published"],
                         [e["id"] for e in actual if e["moduleId"] == "M00"])
        self.assertEqual(self.published["status"], "in-progress")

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

    def test_case_insensitive_tracked_path_collisions(self):
        path = self.manifest["modules"][0]["entries"][0]["localizedPaths"]["en"]
        for tracked in (path.lower(), path.upper(), path.replace("README", "ReadMe")):
            with self.subTest(tracked=tracked):
                errors = validate_manifest(self.manifest, self.schema, [tracked])
                self.assertTrue(any("planned path already tracked" in e for e in errors), errors)

    def test_tracked_file_directory_conflicts(self):
        path = self.manifest["modules"][0]["entries"][0]["localizedPaths"]["en"]
        folder = path.rsplit("/", 1)[0]
        for tracked in (folder, folder.upper(), "modules/M00",
                        path + "/nested.md", path.lower() + "/nested.md"):
            with self.subTest(tracked=tracked):
                errors = validate_manifest(self.manifest, self.schema, [tracked])
                self.assertTrue(any("tracked file/directory conflict" in e for e in errors), errors)
        # A shared directory and a similar but distinct sibling are legal.
        self.assertEqual(validate_manifest(self.manifest, self.schema,
                         [folder + "/notes.txt", folder + "-extra/README.md"]), [])

    def test_windows_reserved_names_rejected(self):
        # Pure metadata mutations: no reserved filesystem paths are created.
        original = self.manifest["modules"][0]["entries"][0]["id"]
        names = ("con", "prn", "aux", "nul",
                 *("com" + str(i) for i in range(1, 10)),
                 *("lpt" + str(i) for i in range(1, 10)))
        for name in names:
            with self.subTest(name=name):
                data = copy.deepcopy(self.manifest)
                entry = data["modules"][0]["entries"][0]
                entry["id"] = "m00." + name
                for locale, suffix in zip(("en", "pt-BR", "es"), ("", ".pt-BR", ".es")):
                    entry["localizedPaths"][locale] = "modules/m00/" + name + "/README" + suffix + ".md"
                for module in data["modules"]:
                    for item in module["entries"]:
                        item["prerequisites"] = [entry["id"] if p == original else p
                                                 for p in item["prerequisites"]]
                errors = validate_manifest(data, self.schema)
                self.assertTrue(any("Windows reserved path component" in e for e in errors), errors)
        for component in ("CON.txt", "NUL", "COM¹", "LPT².log", "CONIN$", "CONOUT$"):
            with self.subTest(component=component):
                self.assertEqual(windows_reserved_component("folder/" + component + "/README.md"), component)
        for component in ("console", "com0", "com10", "lpt10", "auxiliary"):
            self.assertIsNone(windows_reserved_component("folder/" + component + "/README.md"))

    def publication_data(self):
        paths = [p for m in self.published["modules"] for e in m["entries"]
                 if e["status"] == "published" for p in e["localizedPaths"].values()]
        contents = {p: (ROOT / p).read_text(encoding="utf-8") for p in paths}
        return paths, contents

    def test_published_trilingual_files(self):
        paths, contents = self.publication_data()
        self.assertEqual(len(paths), 24)
        self.assertEqual(validate_manifest(self.published, self.schema, paths, contents), [])

    def test_missing_published_locale_and_wrong_case(self):
        paths, contents = self.publication_data()
        missing = paths[1]
        for tracked in (paths[:1] + paths[2:], paths[:1] + [missing.upper()] + paths[2:],
                        paths + [missing.upper()]):
            with self.subTest(tracked=tracked):
                errors = validate_manifest(self.published, self.schema, tracked, contents)
                self.assertTrue(any("published path" in e for e in errors), errors)

    def test_invalid_published_content(self):
        paths, contents = self.publication_data()
        path = paths[0]
        original = contents[path]
        for invalid in (" ", "# Heading only\n", original.replace("## Objective", "## Other", 1),
                        original.replace("(README.es.md)", "(missing.md)", 1)):
            with self.subTest(invalid=invalid[:30]):
                data = dict(contents, **{path: invalid})
                self.assertTrue(any("lesson" in e for e in
                                    validate_manifest(self.published, self.schema, paths, data)))

    def test_planned_collision_after_publication(self):
        paths, contents = self.publication_data()
        planned = self.published["modules"][1]["entries"][0]["localizedPaths"]["en"]
        self.assertTrue(any("planned path already tracked" in e for e in
                            validate_manifest(self.published, self.schema, paths + [planned], contents)))

    def test_guide_status_and_unpublished_dependency(self):
        paths, contents = self.publication_data()
        data = copy.deepcopy(self.published)
        data["status"] = "planned"
        self.assertIn("guide status mismatch", validate_manifest(data, self.schema, paths, contents))
        data = copy.deepcopy(self.published)
        data["modules"][0]["entries"][0]["status"] = "planned"
        self.assertTrue(any("unpublished prerequisite" in e for e in
                            validate_manifest(data, self.schema, paths, contents)))

    def test_unknown_schema_keyword(self):
        self.assertTrue(schema_errors({}, {"unsupported": True}))


if __name__ == "__main__":
    unittest.main()
