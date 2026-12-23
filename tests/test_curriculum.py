import copy
import unittest

from scripts.validate import ROOT
from scripts.validate_curriculum import (
    MANIFEST, SCHEMA, parse_json, validate_manifest, validate_repository, schema_errors,
    windows_reserved_component, lesson_errors, project_errors, PROJECT_SECTIONS,
    PROJECT_EVIDENCE, GUIDE_READMES,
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
                         [e["id"] for e in actual])
        self.assertEqual(self.published["status"], "published")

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
        contents = {p: (ROOT / p).read_bytes().decode("utf-8") for p in paths}
        # Project pages link their reference solutions, which are not catalog entries.
        solutions = [p.relative_to(ROOT).as_posix()
                     for p in sorted((ROOT / "projects").glob("*/solution/README*.md"))]
        return paths + list(GUIDE_READMES.values()) + solutions, contents

    def test_published_trilingual_files(self):
        paths, contents = self.publication_data()
        self.assertEqual(len(contents), 264)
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
        data = copy.deepcopy(self.published)
        data["status"] = "in-progress"
        entry = data["modules"][9]["entries"][5]
        entry["status"] = "planned"
        reserved = set(entry["localizedPaths"].values())
        clean_paths = [p for p in paths if p not in reserved]
        clean_contents = {p: value for p, value in contents.items() if p not in reserved}
        self.assertEqual(validate_manifest(data, self.schema, clean_paths, clean_contents), [])
        self.assertTrue(any("planned path already tracked" in e for e in
                            validate_manifest(data, self.schema,
                                              clean_paths + [entry["localizedPaths"]["en"]],
                                              clean_contents)))

    def test_guide_status_and_unpublished_dependency(self):
        paths, contents = self.publication_data()
        data = copy.deepcopy(self.published)
        data["status"] = "planned"
        self.assertIn("guide status mismatch", validate_manifest(data, self.schema, paths, contents))
        data = copy.deepcopy(self.published)
        data["modules"][0]["entries"][0]["status"] = "planned"
        self.assertTrue(any("unpublished prerequisite" in e for e in
                            validate_manifest(data, self.schema, paths, contents)))

    def test_visible_navigation_in_all_locales(self):
        paths, contents = self.publication_data()
        entries = self.published["modules"][0]["entries"]
        for index, entry in enumerate(entries):
            neighbors = [e for e in entries[max(0, index-1):index+2] if e is not entry]
            for locale, path in entry["localizedPaths"].items():
                with self.subTest(path=path):
                    original = contents[path]
                    lines = original.splitlines()
                    locale_row = lines[2]
                    nav_row = lines[-1]
                    self.assertIn("README.es.md", locale_row)
                    self.assertTrue(nav_row.startswith("["))
                    self.assertEqual(lesson_errors(entry, locale, original, neighbors), [])
                    for row in (locale_row, nav_row):
                        # A real link must be in the prescribed visible row, not
                        # merely somewhere in the file.
                        for replacement in (
                            "<!-- " + row + " -->",
                            "~~~markdown\n" + row + "\n~~~",
                            "\x60\x60\x60markdown\n" + row + "\n\x60\x60\x60",
                            "\x60" + row + "\x60",
                            "    " + row,
                            "\\" + row,
                            "> " + row,
                            "![image](README.md) " + row,
                            "<div hidden>\n" + row + "\n</div>",
                            row.replace(" · ", " ·  ", 1) if " · " in row else "prefix " + row,
                        ):
                            with self.subTest(row=row, replacement=replacement[:30]):
                                changed = original.replace(row, replacement, 1)
                                errors = lesson_errors(entry, locale, changed, neighbors)
                                self.assertTrue(any("lesson" in e for e in errors), errors)

    def test_navigation_in_wrong_section(self):
        paths, contents = self.publication_data()
        path = paths[0]
        original = contents[path]
        row = original.splitlines()[-1]
        changed = original.replace(row, "Navigation placeholder", 1)
        changed = changed.replace("## Summary\n\n", "## Summary\n\n" + row + "\n\n", 1)
        errors = validate_manifest(self.published, self.schema, paths,
                                   dict(contents, **{path: changed}))
        self.assertTrue(any("lesson navigation" in e for e in errors), errors)

    def test_visible_objectives_and_meaningful_sections(self):
        paths, contents = self.publication_data()
        entry = self.published["modules"][0]["entries"][0]
        path = entry["localizedPaths"]["en"]
        original = contents[path]
        objective = entry["objectives"]["en"][0]
        for replacement in ("<!--\n" + objective + "\n-->",
                            "~~~text\n" + objective + "\n~~~",
                            "\x60\x60\x60\n" + objective + "\n\x60\x60\x60",
                            "\x60" + objective + "\x60", "    " + objective,
                            "\\" + objective, "> " + objective):
            with self.subTest(objective=replacement):
                errors = validate_manifest(self.published, self.schema, paths,
                    dict(contents, **{path: original.replace(objective, replacement, 1)}))
                self.assertTrue(any("lesson" in e for e in errors), errors)
        concepts = original.split("## Concepts\n\n", 1)[1].split("\n\n## Examples", 1)[0]
        for replacement in ("<!-- hidden text -->", "---", "\x60\x60\x60text\ntext\n\x60\x60\x60",
                            "~~~\ntext\n~~~", "\x60hidden\x60", "    indented code",
                            "[//]: # (hidden text)", "[]()", "** **",
                            "![](README.md)", "[ ](README.md)"):
            with self.subTest(body=replacement):
                errors = validate_manifest(self.published, self.schema, paths,
                    dict(contents, **{path: original.replace(concepts, replacement, 1)}))
                self.assertTrue(any("lesson" in e for e in errors), errors)

    def test_hidden_heading_and_unclosed_markup(self):
        paths, contents = self.publication_data()
        path = paths[0]
        original = contents[path]
        for replacement in ("<!--\n## Concepts\n-->", "~~~\n## Concepts\n~~~",
                            "\x60\x60\x60\n## Concepts\n\x60\x60\x60",
                            "    ## Concepts", "\\## Concepts", "> ## Concepts",
                            "<!--\n## Concepts", "\x60\n## Concepts",
                            "\\\x60<!--\x60\n## Concepts"):
            with self.subTest(heading=replacement):
                errors = validate_manifest(self.published, self.schema, paths,
                    dict(contents, **{path: original.replace("## Concepts", replacement, 1)}))
                self.assertTrue(any("lesson" in e for e in errors), errors)

    def test_legitimate_code_examples_are_preserved(self):
        paths, contents = self.publication_data()
        path = paths[0]
        original = contents[path]
        # The existing prose remains visible; code examples may include
        # literal Markdown, headings, comments and backslashes.
        for fence in ("\x60\x60\x60", "~~~", "\x60\x60\x60\x60"):
            example = (fence + "text\n## Not a section\n<!-- literal -->\n"
                       "[literal](README.es.md)\n" + fence + "\n\n")
            changed = original.replace("## Expected results\n", example + "## Expected results\n", 1)
            self.assertEqual(validate_manifest(self.published, self.schema, paths,
                                             dict(contents, **{path: changed})), [])

    def test_fma07_invisible_prose_and_empty_lists(self):
        _, contents = self.publication_data()
        entries = self.published["modules"][0]["entries"]
        headings = {"en": "Concepts", "pt-BR": "Conceitos", "es": "Conceptos"}
        next_headings = {"en": "Examples", "pt-BR": "Exemplos", "es": "Ejemplos"}
        entry = entries[0]
        for locale, path in entry["localizedPaths"].items():
            original = contents[path]
            start = "## " + headings[locale] + "\n\n"
            end = "\n\n## " + next_headings[locale]
            body = original.split(start, 1)[1].split(end, 1)[0]
            for replacement in (
                "&nbsp;", "&#32;", "&#x200B;", "&#8203;", "&ZeroWidthSpace;",
                "&shy;", "\u00a0\u200b\u2060", "\u3164", "1.", "2)",
                "1. \x60only code\x60", "1. &nbsp;", "- [x]", "1. 2.",
                "[&nbsp;](README.md)", "![](README.md)",
            ):
                with self.subTest(locale=locale, replacement=replacement):
                    changed = original.replace(start + body, start + replacement, 1)
                    errors = lesson_errors(entry, locale, changed, [entries[1]])
                    self.assertTrue(any("lesson sections" in e for e in errors), errors)

    def test_fma07_readable_link_labels(self):
        import re
        _, contents = self.publication_data()
        entries = self.published["modules"][0]["entries"]
        entry = entries[0]
        for locale, path in entry["localizedPaths"].items():
            original = contents[path]
            lines = original.splitlines()
            for row in (lines[2], lines[-1]):
                for label in ("&nbsp;", "&#32;", "&#8203;", "&#x200B;",
                              "&ZeroWidthSpace;", "\u200b", "\u3164", " . "):
                    with self.subTest(locale=locale, label=label, row=row):
                        replacement = re.sub(r"\[[^\]]+\]", "[" + label + "]", row, count=1)
                        errors = lesson_errors(entry, locale,
                            original.replace(row, replacement, 1), [entries[1]])
                        self.assertTrue(any("lesson" in e and "navigation" in e
                                            for e in errors), errors)

    def test_fma07_physical_line_endings(self):
        _, contents = self.publication_data()
        entries = self.published["modules"][0]["entries"]
        entry = entries[0]
        headings = {"en": "Concepts", "pt-BR": "Conceitos", "es": "Conceptos"}
        for locale, path in entry["localizedPaths"].items():
            original = contents[path]
            heading = "## " + headings[locale]
            for separator in ("\u2028", "\u2029", "\x85", "\x0b", "\x0c",
                              "\x1c", "\x1d", "\x1e", "\r", "\x00"):
                for changed in (original.replace(heading + "\n\n",
                                                 heading + separator * 2, 1),
                                original.replace("\n", separator)):
                    with self.subTest(locale=locale, separator=repr(separator)):
                        errors = lesson_errors(entry, locale, changed, [entries[1]])
                        self.assertTrue(any("lesson line" in e for e in errors), errors)
            self.assertEqual(lesson_errors(entry, locale, original.replace("\n", "\r\n"),
                                            [entries[1]]), [])

    def test_fma07_legitimate_visible_content(self):
        _, contents = self.publication_data()
        entries = self.published["modules"][0]["entries"]
        entry = entries[0]
        headings = {"en": ("Concepts", "Examples"), "pt-BR": ("Conceitos", "Exemplos"),
                    "es": ("Conceptos", "Ejemplos")}
        prose = {"en": "1. Read the shell &amp; CLI.",
                 "pt-BR": "1. Leia a documentação &amp; os exemplos.",
                 "es": "1. Lee la documentación &amp; los ejemplos."}
        labels = {"en": "Gu&#105;de", "pt-BR": "Gu&#105;a", "es": "Gu&#237;a"}
        for locale, path in entry["localizedPaths"].items():
            original = contents[path]
            start = "## " + headings[locale][0] + "\n\n"
            end = "\n\n## " + headings[locale][1]
            body = original.split(start, 1)[1].split(end, 1)[0]
            nav = original.splitlines()[-1]
            new_nav = "[" + labels[locale] + "]" + nav[nav.index("]") + 1:]
            for replacement in (prose[locale], "2026", "&#65;", "Text \x60&amp;\x60",
                                "Text\n\n~~~text\n&nbsp;\n1.\n~~~"):
                with self.subTest(locale=locale, replacement=replacement):
                    changed = original.replace(start + body, start + replacement, 1)
                    changed = changed.replace(nav, new_nav, 1)
                    self.assertEqual(lesson_errors(entry, locale, changed, [entries[1]]), [])

    def test_m01_publication_and_navigation_regression(self):
        paths, contents = self.publication_data()
        entries = self.published["modules"][1]["entries"]
        self.assertEqual(len(entries), 8)
        self.assertTrue(all(e["status"] == "published" for e in entries))
        for index, entry in enumerate(entries):
            neighbors = [e for e in entries[max(0, index-1):index+2] if e is not entry]
            for locale, path in entry["localizedPaths"].items():
                original = contents[path]
                lines = original.splitlines()
                self.assertEqual(lesson_errors(entry, locale, original, neighbors), [])
                for row in (lines[2], lines[-1]):
                    for replacement in ("<!-- " + row + " -->",
                                        "~~~markdown\n" + row + "\n~~~",
                                        "\x60\x60\x60markdown\n" + row + "\n\x60\x60\x60",
                                        "\x60" + row + "\x60", "    " + row,
                                        "\\" + row, "> " + row,
                                        "![image](README.md) " + row,
                                        "<div hidden>\n" + row + "\n</div>",
                                        row.replace(" · ", " ·  ", 1) if " · " in row else "prefix " + row):
                        with self.subTest(path=path, replacement=replacement[:30]):
                            self.assertTrue(lesson_errors(entry, locale,
                                original.replace(row, replacement, 1), neighbors))
                objective = entry["objectives"][locale][0]
                for replacement in ("<!-- " + objective + " -->", "\x60" + objective + "\x60"):
                    self.assertTrue(lesson_errors(entry, locale,
                        original.replace(objective, replacement, 1), neighbors))
                self.assertTrue(lesson_errors(entry, locale,
                    original.replace("\n", "\u2028"), neighbors))
                self.assertEqual(lesson_errors(entry, locale,
                    original.replace("\n", "\r\n"), neighbors), [])
        first = entries[0]
        for locale, path in first["localizedPaths"].items():
            with self.subTest(locale=locale):
                self.assertTrue(any("published path" in error for error in
                    validate_manifest(self.published, self.schema,
                                      [p for p in paths if p != path], contents)))
        data = copy.deepcopy(self.published)
        data["modules"][0]["entries"][-1]["status"] = "planned"
        self.assertTrue(any("unpublished prerequisite" in error for error in
            validate_manifest(data, self.schema, paths, contents)))

    def test_m02_publication_and_navigation_regression(self):
        paths, contents = self.publication_data()
        entries = self.published["modules"][2]["entries"]
        self.assertEqual(len(entries), 7)
        self.assertTrue(all(e["status"] == "published" for e in entries))
        for index, entry in enumerate(entries):
            neighbors = [e for e in entries[max(0, index-1):index+2] if e is not entry]
            for locale, path in entry["localizedPaths"].items():
                original = contents[path]
                lines = original.splitlines()
                self.assertEqual(lesson_errors(entry, locale, original, neighbors), [])
                for row in (lines[2], lines[-1]):
                    for replacement in ("<!-- " + row + " -->",
                                        "~~~markdown\n" + row + "\n~~~",
                                        "\x60\x60\x60markdown\n" + row + "\n\x60\x60\x60",
                                        "\x60" + row + "\x60", "    " + row,
                                        "\\" + row, "> " + row,
                                        "![image](README.md) " + row,
                                        "<div hidden>\n" + row + "\n</div>",
                                        row.replace(" · ", " ·  ", 1) if " · " in row else "prefix " + row):
                        with self.subTest(path=path, replacement=replacement[:30]):
                            self.assertTrue(lesson_errors(entry, locale,
                                original.replace(row, replacement, 1), neighbors))
                objective = entry["objectives"][locale][0]
                for replacement in ("<!-- " + objective + " -->", "\x60" + objective + "\x60"):
                    self.assertTrue(lesson_errors(entry, locale,
                        original.replace(objective, replacement, 1), neighbors))
                self.assertTrue(lesson_errors(entry, locale,
                    original.replace("\n", "\u2028"), neighbors))
                self.assertEqual(lesson_errors(entry, locale,
                    original.replace("\n", "\r\n"), neighbors), [])
        first = entries[0]
        for locale, path in first["localizedPaths"].items():
            with self.subTest(locale=locale):
                self.assertTrue(any("published path" in error for error in
                    validate_manifest(self.published, self.schema,
                                      [p for p in paths if p != path], contents)))
        data = copy.deepcopy(self.published)
        data["modules"][1]["entries"][-1]["status"] = "planned"
        self.assertTrue(any("unpublished prerequisite" in error for error in
            validate_manifest(data, self.schema, paths, contents)))

    def test_m03_publication_and_navigation_regression(self):
        paths, contents = self.publication_data()
        entries = self.published["modules"][3]["entries"]
        self.assertEqual(len(entries), 7)
        self.assertTrue(all(e["status"] == "published" for e in entries))
        for index, entry in enumerate(entries):
            neighbors = [e for e in entries[max(0, index-1):index+2] if e is not entry]
            for locale, path in entry["localizedPaths"].items():
                original = contents[path]
                lines = original.splitlines()
                self.assertEqual(lesson_errors(entry, locale, original, neighbors), [])
                for row in (lines[2], lines[-1]):
                    for replacement in ("<!-- " + row + " -->",
                                        "~~~markdown\n" + row + "\n~~~",
                                        "\x60\x60\x60markdown\n" + row + "\n\x60\x60\x60",
                                        "\x60" + row + "\x60", "    " + row,
                                        "\\" + row, "> " + row,
                                        "![image](README.md) " + row,
                                        "<div hidden>\n" + row + "\n</div>",
                                        row.replace(" · ", " ·  ", 1) if " · " in row else "prefix " + row):
                        with self.subTest(path=path, replacement=replacement[:30]):
                            self.assertTrue(lesson_errors(entry, locale,
                                original.replace(row, replacement, 1), neighbors))
                objective = entry["objectives"][locale][0]
                for replacement in ("<!-- " + objective + " -->", "\x60" + objective + "\x60"):
                    self.assertTrue(lesson_errors(entry, locale,
                        original.replace(objective, replacement, 1), neighbors))
                self.assertTrue(lesson_errors(entry, locale,
                    original.replace("\n", "\u2028"), neighbors))
                self.assertEqual(lesson_errors(entry, locale,
                    original.replace("\n", "\r\n"), neighbors), [])
        first = entries[0]
        for locale, path in first["localizedPaths"].items():
            with self.subTest(locale=locale):
                self.assertTrue(any("published path" in error for error in
                    validate_manifest(self.published, self.schema,
                                      [p for p in paths if p != path], contents)))
        data = copy.deepcopy(self.published)
        next(e for e in data["modules"][0]["entries"] if e["id"] == "m00.safe-workspace")["status"] = "planned"
        self.assertTrue(any("unpublished prerequisite" in error for error in
            validate_manifest(data, self.schema, paths, contents)))

    def test_m04_publication_and_navigation_regression(self):
        paths, contents = self.publication_data()
        entries = self.published["modules"][4]["entries"]
        self.assertEqual(len(entries), 9)
        self.assertTrue(all(e["status"] == "published" for e in entries))
        self.assertEqual(len([p for p in paths if p.startswith("modules/m04/")]), 27)
        for index, entry in enumerate(entries):
            neighbors = [e for e in entries[max(0, index-1):index+2] if e is not entry]
            for locale, path in entry["localizedPaths"].items():
                original = contents[path]
                rows = original.splitlines()
                self.assertEqual(lesson_errors(entry, locale, original, neighbors), [])
                for row in (rows[2], rows[-1]):
                    for replacement in ("<!-- " + row + " -->", "    " + row,
                                        "> " + row, "~~~markdown\n" + row + "\n~~~",
                                        row.replace(" · ", " ·  ", 1)):
                        self.assertTrue(lesson_errors(entry, locale,
                            original.replace(row, replacement, 1), neighbors))
                objective = entry["objectives"][locale][0]
                self.assertTrue(lesson_errors(entry, locale,
                    original.replace(objective, "incorrect objective", 1), neighbors))
                self.assertTrue(lesson_errors(entry, locale,
                    original.replace("\n", "\u2028"), neighbors))
                self.assertEqual(lesson_errors(entry, locale,
                    original.replace("\n", "\r\n"), neighbors), [])
                heading = next(line for line in rows if line.startswith("## "))
                self.assertTrue(lesson_errors(entry, locale,
                    original.replace(heading, "## Wrong section", 1), neighbors))
                self.assertTrue(any("published path" in error for error in
                    validate_manifest(self.published, self.schema,
                                      [p for p in paths if p != path], contents)))
        data = copy.deepcopy(self.published)
        data["modules"][4]["entries"][0]["status"] = "planned"
        self.assertTrue(any("unpublished prerequisite" in error for error in
            validate_manifest(data, self.schema, paths, contents)))


    def test_m07_project_structure_and_publication(self):
        paths, contents = self.publication_data()
        entries = self.published["modules"][7]["entries"]
        by_id = {e["id"]: e for m in self.published["modules"] for e in m["entries"]}
        self.assertEqual(len(entries), 8)
        self.assertTrue(all(e["status"] == "published" for e in entries))
        self.assertEqual(sum(p.startswith("projects/") for p in contents), 24)
        for index, entry in enumerate(entries):
            neighbors = [e for e in entries[max(0, index-1):index+2] if e is not entry]
            for locale, path in entry["localizedPaths"].items():
                with self.subTest(path=path):
                    original = contents[path]
                    self.assertEqual(project_errors(entry, locale, original, neighbors,
                                                    by_id, set(paths)), [])
                    self.assertEqual(project_errors(entry, locale, original.replace("\n", "\r\n"),
                                                    neighbors, by_id, set(paths)), [])
        first = entries[0]
        for locale, path in first["localizedPaths"].items():
            with self.subTest(locale=locale):
                missing = [p for p in paths if p != path]
                errors = validate_manifest(self.published, self.schema, missing, contents)
                self.assertTrue(any("published path" in error for error in errors), errors)
        data = copy.deepcopy(self.published)
        data["modules"][7]["entries"][0]["status"] = "planned"
        self.assertTrue(any("planned path already tracked" in error for error in
                            validate_manifest(data, self.schema, paths, contents)))

    def test_m07_project_discriminating_mutations(self):
        paths, contents = self.publication_data()
        entries = self.published["modules"][7]["entries"]
        entry = entries[0]
        by_id = {e["id"]: e for m in self.published["modules"] for e in m["entries"]}
        for locale, path in entry["localizedPaths"].items():
            original = contents[path]
            headings = PROJECT_SECTIONS[locale]
            sections = original.split("\n## ")
            rows = original.splitlines()
            objective = entry["objectives"][locale][0]
            positive = "- " + PROJECT_EVIDENCE[locale][0] + ": "
            evidence_row = next(line for line in rows if line.startswith(positive))
            rubric_row = next(line for line in rows if line.startswith("- F1 (20): "))
            prereq_row = sections[2].splitlines()[2]
            context_body = sections[3].split("\n\n", 1)[1].rstrip()
            score_row = next(line for line in rows if "80–100" in line)
            cleanup_row = next(line for line in rows if line.startswith(("Cleanup: ", "Limpeza: ", "Limpieza: ")))
            nav = rows[-1]
            cases = [
                (original.replace(rows[0], "# Wrong", 1), "project title"),
                (original.replace(rows[2], rows[2].replace("README.es.md", "missing.md"), 1), "project locale navigation"),
                (original.replace(objective, "Wrong objective", 1), "project objective"),
                (original.replace("## " + headings[2], "## Other", 1), "project sections"),
                ("\n## ".join(sections[:3] + [sections[4], sections[3]] + sections[5:]), "project sections"),
                (original.replace(context_body, "&nbsp;", 1), "project sections"),
                (original.replace(prereq_row, "[wrong](README.md)", 1), "project prerequisite"),
                (original.replace(nav, "[wrong](README.md)", 1), "project navigation"),
                (original.replace(context_body, "[missing](missing.md)", 1), "invalid project local link"),
                (original.replace(context_body, "[escape](../../../README.md)", 1), "invalid project local link"),
                (original.replace(context_body, "![image](README.md)", 1), "unsupported project link markup"),
                (original.replace("\n", "\u2028"), "project line"),
                (original.replace(evidence_row + "\n", "", 1), "project evidence"),
                (original.replace(evidence_row, positive + "&nbsp;", 1), "empty project evidence"),
                (original.replace(evidence_row, "\n~~~text\n" + evidence_row + "\n~~~\n", 1), "project evidence"),
                (original.replace(rubric_row + "\n", "", 1), "project rubric"),
                (original.replace("- F1 (20): ", "- F1 (21): ", 1), "project rubric"),
                (original.replace(rubric_row, "- F1 (20): &nbsp;", 1), "empty project rubric anchor"),
                (original.replace(rubric_row, "\n~~~text\n" + rubric_row + "\n~~~\n", 1), "project rubric"),
                (original.replace(score_row + "\n", "", 1), "project rubric score bands"),
                (original.replace(cleanup_row + "\n", "", 1), "project cleanup"),
            ]
            for index, (changed, expected) in enumerate(cases):
                with self.subTest(locale=locale, case=index):
                    self.assertNotEqual(changed, original)
                    errors = project_errors(entry, locale, changed, [entries[1]],
                                            by_id, set(paths))
                    self.assertTrue(any(expected in error for error in errors), errors)
            # Correct structure cannot pass with an untracked guide destination.
            self.assertTrue(any("invalid project local link" in error for error in
                project_errors(entry, locale, original, [entries[1]], by_id,
                               set(paths) - {GUIDE_READMES[locale]})))

    def test_unknown_schema_keyword(self):
        self.assertTrue(schema_errors({}, {"unsupported": True}))


if __name__ == "__main__":
    unittest.main()
