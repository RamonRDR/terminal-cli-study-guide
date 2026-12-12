"""M09 discriminating structural and guard regressions, not native slot credit."""
import copy
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

from scripts.validate import ROOT
from scripts.validate_assessments import (
    CATALOG, SCHEMA, MANIFEST, LOCALES, strict_json, check_catalog, check_repository,
    check_node, grade, rubric_score, locale_fields, git_blob, SCHEMA_BLOB, check_projection,
)
from scripts.render_assessments import render_page
from scripts.m09_smoke import (
    FixtureTree, fixture, fixed_script, fixed_argv, digest_line, check_hash,
    NOTE, GOOD, CHANGED, guarded, invoke,
)
from scripts.m04_smoke import Lab, GuardError, bounded, environment, shell_runtime
from scripts.m05_smoke import verify_streams
from scripts.shell_smoke import cases


class AssessmentTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.catalog, cls.schema, cls.manifest = [
            strict_json((ROOT / p).read_bytes()) for p in (CATALOG, SCHEMA, MANIFEST)]
        cls.specs = {l: (ROOT / ("docs/specs/quizzes-challenges/README" + s + ".md")).read_text(encoding="utf-8")
                     for l, s in zip(LOCALES, ("", ".pt-BR", ".es"))}

    def validate(self, catalog=None, manifest=None):
        check_catalog(self.catalog if catalog is None else catalog, self.schema,
                      self.manifest if manifest is None else manifest, self.specs)

    def test_contract_and_projection(self):
        self.validate()
        check_repository()
        entries = {e["id"]: e for m in self.manifest["modules"] for e in m["entries"]}
        for entry_id in ("m09.quiz-junior", "m09.quiz-mid", "m09.quiz-senior", "m09.challenges"):
            for locale in LOCALES:
                path = ROOT / entries[entry_id]["localizedPaths"][locale]
                expected = render_page(self.catalog, self.manifest, entry_id, locale).encode("utf-8")
                self.assertEqual(path.read_bytes(), expected)
                with self.assertRaisesRegex(ValueError, "projection mismatch"):
                    check_projection(self.catalog, self.manifest, lambda p: (ROOT / p).read_bytes() +
                                     (b"\n" if ROOT / p == path else b""))
        self.assertEqual(git_blob((ROOT / SCHEMA).read_bytes()), SCHEMA_BLOB)

    def test_strict_json(self):
        for value in (b'{"a":1,"a":2}', b'{"a":{"x":1,"x":2}}', b'[NaN]',
                      b'[Infinity]', b'[-Infinity]', b'[1e999]', b'\xff',
                      b'\xef\xbb\xbf{}', b'{}{}'):
            with self.subTest(value=value), self.assertRaises(ValueError):
                strict_json(value)
        self.assertEqual(strict_json(b'{"a":true,"b":1,"c":"1"}'),
                         {"a": True, "b": 1, "c": "1"})

    def test_record_count_order_id(self):
        for mutate in (
            lambda r: r.pop(),
            lambda r: r.append(copy.deepcopy(r[0])),
            lambda r: r.__setitem__(1, copy.deepcopy(r[0])),
            lambda r: r.reverse(),
            lambda r: r[0].__setitem__("order", True),
            lambda r: r[0].__setitem__("entryId", "m09.challenges"),
            lambda r: r[0].__setitem__("difficulty", "advanced"),
            lambda r: r[0].__setitem__("recommendedSeniority", "senior"),
            lambda r: r[0].__setitem__("sourceIds", ["m09.mock-junior"]),
            lambda r: r[0].__setitem__("format", "boolean"),
            lambda r: r[0].__setitem__("unexpected", 1),
        ):
            data = copy.deepcopy(self.catalog)
            mutate(data["records"])
            with self.subTest(mutate=mutate), self.assertRaises(ValueError):
                self.validate(data)

    def test_locale_order_tokens_and_markup(self):
        for mutate in (
            lambda x: x.pop("es"),
            lambda x: x.__setitem__("es", " "),
            lambda x: x.__setitem__("es", "<script>bad</script>"),
            lambda x: x.__setitem__("es", "[bad](../../secret)"),
            lambda x: x.__setitem__("es", "new code " + chr(96) + "bad" + chr(96)),
        ):
            data = copy.deepcopy(self.catalog)
            mutate(data["records"][0]["prompt"])
            with self.subTest(mutate=mutate), self.assertRaises(ValueError):
                self.validate(data)
        data = copy.deepcopy(self.catalog)
        item = data["records"][0]["prompt"]
        data["records"][0]["prompt"] = {k: item[k] for k in reversed(LOCALES)}
        with self.assertRaisesRegex(ValueError, "locale order"):
            self.validate(data)

    def test_choice_options_and_answers(self):
        for level in ("J", "M", "S"):
            keys = [r["answer"]["optionId"] for r in self.catalog["records"]
                    if r["id"].startswith("Q" + level) and r["format"] == "choice"]
            self.assertEqual(sorted(keys), list("AABBCCDD"))
            self.assertNotEqual(keys[:4], keys[4:], "periodic choice keys")
        for mutate in (
            lambda r: r["options"].pop(),
            lambda r: r["options"][1].__setitem__("id", "A"),
            lambda r: r["options"].reverse(),
            lambda r: r["options"][1].__setitem__("text", r["options"][0]["text"]),
            lambda r: r["answer"].__setitem__("optionId", "E"),
            lambda r: r["answer"].__setitem__("optionId", 1),
        ):
            data = copy.deepcopy(self.catalog)
            mutate(data["records"][0])
            with self.subTest(mutate=mutate), self.assertRaises(ValueError):
                self.validate(data)

    def test_typed_exact_grading_all_quizzes(self):
        for r in self.catalog["records"][:36]:
            a = r["answer"]
            value = a["optionId"] if r["format"] == "choice" else a["value"] if r["format"] == "boolean" else a["accepted"][0]
            self.assertEqual(grade(r, value), 1, r["id"])
            for wrong in (None, [], {}, 0, 1, 1.0, "wrong", ""):
                self.assertEqual(grade(r, wrong), 0, r["id"])
            if type(value) is bool:
                for wrong in (not value, "true", "false", int(value)):
                    self.assertEqual(grade(r, wrong), 0, r["id"])
            else:
                for wrong in (True, False, " " + value, value + "\n", value + " "):
                    self.assertEqual(grade(r, wrong), 0, r["id"])
                if value.swapcase() != value:
                    self.assertEqual(grade(r, value.swapcase()), 0, r["id"])

    def test_boolean_text_schema_types(self):
        for index, key, wrong in (
            (8, "value", 0), (8, "value", "false"), (8, "value", None),
            (10, "accepted", [7]), (10, "accepted", ["7", "7"]),
            (10, "accepted", [""]), (10, "accepted", ["7\n"]),
            (10, "normalization", "trim"),
        ):
            data = copy.deepcopy(self.catalog)
            data["records"][index]["answer"][key] = wrong
            with self.subTest(index=index, wrong=wrong), self.assertRaises(ValueError):
                self.validate(data)

    def test_rubric_scores_and_veto(self):
        for r in self.catalog["records"][36:]:
            ids = [c["id"] for c in r["rubric"]["criteria"]]
            all_true = dict.fromkeys(ids, True)
            self.assertEqual(rubric_score(r, all_true, False), (100, "pass"))
            self.assertEqual(rubric_score(r, all_true, True), (100, "disqualified"))
            self.assertEqual(rubric_score(r, dict.fromkeys(ids, False), False), (0, "insufficient"))
            partial = {**all_true, "F1": False, "F2": False}
            self.assertEqual(rubric_score(r, partial, False), (65, "revision"))
            with self.assertRaises(ValueError):
                rubric_score(r, {**all_true, "F1": 1}, False)
            with self.assertRaises(ValueError):
                rubric_score(r, all_true, 0)
        for key, value in (("points", 21), ("id", "F2"), ("evidenceField", "repeat")):
            data = copy.deepcopy(self.catalog)
            data["records"][36]["rubric"]["criteria"][0][key] = value
            with self.assertRaises(ValueError):
                self.validate(data)
        data = copy.deepcopy(self.catalog)
        data["records"][36]["rubric"]["criticalSafetyDisqualifies"] = False
        with self.assertRaises(ValueError):
            self.validate(data)

    def test_native_credit_and_environment_mutations(self):
        for index, key, value in (
            (36, "status", "native-verified"), (36, "verified", True),
            (36, "nativeCredit", 1), (37, "status", "planned-native"),
            (37, "environmentId", "windows-cmd"), (37, "verified", 0),
        ):
            data = copy.deepcopy(self.catalog)
            data["records"][index]["evidence"][0][key] = value
            with self.subTest(key=key, value=value), self.assertRaises(ValueError):
                self.validate(data)
        data = copy.deepcopy(self.catalog)
        data["records"][36]["evidence"].reverse()
        with self.assertRaises(ValueError):
            self.validate(data)

    def test_manifest_status_path_reference(self):
        # Keep the six historical mutations and distinguish the actual rejection.
        for name, mutate, reason in (
            ("unpublished", lambda m: m["modules"][9]["entries"][0].__setitem__(
                "status", "planned"), "publication inventory"),
            ("escape", lambda m: m["modules"][9]["entries"][0]["localizedPaths"].__setitem__(
                "es", "../escape.md"), "reserved path drift"),
            ("collision", lambda m: m["modules"][9]["entries"][0]["localizedPaths"].__setitem__(
                "es", "quizzes/junior/README.md"), "path collision"),
            ("published forward", lambda m: m["modules"][9]["entries"][0].__setitem__(
                "prerequisites", ["m09.mock-senior"]), "forward prerequisite: m09.quiz-junior"),
            ("self cycle", lambda m: m["modules"][9]["entries"][0].__setitem__(
                "prerequisites", ["m09.quiz-junior"]), "prerequisite cycle"),
            ("version", lambda m: m.__setitem__("schemaVersion", "1.0.0"), "manifest contract"),
            ("unknown", lambda m: m["modules"][9]["entries"][0].__setitem__(
                "prerequisites", ["m09.nonexistent"]), "unpublished prerequisite"),
            ("two-node cycle", lambda m: m["modules"][9]["entries"][0].__setitem__(
                "prerequisites", ["m09.mock-junior"]), "prerequisite cycle"),
            ("cross-module forward", lambda m: m["modules"][8]["entries"][0].__setitem__(
                "prerequisites", ["m09.mock-senior"]), "forward prerequisite: m08.command-discovery"),
        ):
            manifest = copy.deepcopy(self.manifest)
            mutate(manifest)
            self.assertNotEqual(manifest, self.manifest)
            with self.subTest(case=name), self.assertRaisesRegex(ValueError, reason):
                self.validate(manifest=manifest)

        # The real manifest and an earlier published edge must still pass.
        self.validate()
        earlier = copy.deepcopy(self.manifest)
        earlier["modules"][9]["entries"][1]["prerequisites"] = ["m09.quiz-junior"]
        self.assertNotEqual(earlier, self.manifest)
        self.validate(manifest=earlier)

    def test_schema_keyword_fail_closed(self):
        for node in ({"type": "integer", "unexpected": True},
                     {"$ref": "#/$defs/no-such-ref"}, {"$ref": "https://example.invalid"},
                     {"$ref": "#/$defs/localized", "type": "object"}):
            with self.assertRaises(ValueError):
                check_node({}, node, self.schema["$defs"])


class NativeGuardTests(unittest.TestCase):
    def test_fixed_script_and_argv_allowlist(self):
        for platform in ("linux", "darwin", "win32"):
            for label, _, _ in cases(platform):
                for slot, phase, args in (("CJ01", "read", ()), ("CM01", "child", ("green",)),
                                          ("CS01", "good", ()), ("CS01", "changed", ())):
                    name, data = fixed_script(label, slot, phase, platform)
                    self.assertTrue(data.isascii())
                    self.assertEqual(fixed_argv(label, Path("/fixed/shell"), name, args)[0],
                                     str(Path("/fixed/shell")))
                    with self.assertRaises(GuardError):
                        fixed_argv(label, Path("/fixed/shell"), name, ("unknown",))
                    with self.assertRaises(GuardError):
                        fixed_script(label, slot, "../escape", platform)
                    with self.assertRaises(GuardError):
                        fixed_argv(label, Path("/fixed/shell"), "../escape", args)

    def test_read_and_child_exact_streams(self):
        for label, expected, status, stdout, stderr in (
            ("Bash", b"violet\n", 0, ("violet",), ()),
            ("CMD", b"result=green\r\n", 0, ("result=green",), ()),
            ("PowerShell 7", b"", 6, (), ("error=bad",)),
        ):
            err = b"error=bad\r\n" if stderr else b""
            verify_streams(label, subprocess.CompletedProcess([], status, expected, err),
                           status, stdout, stderr)
            for rc, out, baderr in ((status + 1, expected, err),
                                     (status, expected + b"extra", err),
                                     (status, expected, err + b"extra")):
                with self.assertRaises(GuardError):
                    verify_streams(label, subprocess.CompletedProcess([], rc, out, baderr),
                                   status, stdout, stderr)

    def test_digest_oracles_and_false_success(self):
        for label, render in (
            ("Bash", lambda h, n: f"{h}  {n}\n".encode()),
            ("Zsh", lambda h, n: f"{h}  {n}\n".encode()),
            ("CMD", lambda h, n: f"header\r\n{h}\r\nfooter\r\n".encode()),
            ("Windows PowerShell", lambda h, n: f"{h.upper()}\r\n".encode()),
            ("PowerShell 7", lambda h, n: f"{h.upper()}\n".encode()),
        ):
            for name, digest, outcome in (("good.txt", GOOD, "MATCH"), ("changed.txt", CHANGED, "MISMATCH")):
                data = render(digest, name)
                self.assertEqual(check_hash(label, name, subprocess.CompletedProcess([], 0, data, b"")),
                                 (digest, outcome))
                for rc, out, err in ((1, data, b""), (0, data + data, b""),
                                     (0, render(CHANGED if digest == GOOD else GOOD, name), b""),
                                     (0, data, b"error"), (0, b"OK\n", b"")):
                    with self.subTest(label=label, name=name), self.assertRaises(GuardError):
                        check_hash(label, name, subprocess.CompletedProcess([], rc, out, err))

    def test_certutil_unique_digest_in_localized_output(self):
        def spaced(value):
            return " ".join(value[i:i+2] for i in range(0, len(value), 2))

        for name, digest, outcome in (("good.txt", GOOD, "MATCH"),
                                      ("changed.txt", CHANGED, "MISMATCH")):
            for middle in (digest, spaced(digest.upper())):
                header = "SHA256 hash of " + name + ":"
                footer = "CertUtil: command completed successfully."
                def render(first, last):
                    return (first + "\r\n" + middle + "\r\n" + last + "\r\n").encode("ascii")
                for first, last in ((header, footer), ("SHA256 de " + name, "CertUtil: operacao concluida.")):
                    good = render(first, last)
                    self.assertEqual(check_hash("CMD", name, subprocess.CompletedProcess([], 0, good, b"")),
                                     (digest, outcome))
                # Additional digest in either banner, both representations,
                # embedded in localized text or standing alone.
                for extra in (GOOD, CHANGED, spaced(GOOD), spaced(CHANGED.upper())):
                    for banner in (extra, "prefix " + extra + " suffix"):
                        for first, last in ((banner, footer), (header, banner)):
                            with self.subTest(name=name, middle=middle, banner=banner, first=first):
                                with self.assertRaisesRegex(GuardError, "ambiguous certutil digest"):
                                    check_hash("CMD", name, subprocess.CompletedProcess(
                                        [], 0, render(first, last), b""))
                for rc, data, err in ((1, good, b""), (0, good, b"error"), (0, good + good, b"")):
                    with self.assertRaises(GuardError):
                        check_hash("CMD", name, subprocess.CompletedProcess([], rc, data, err))

    def test_guards_no_invocation(self):
        for variant, reason in (("missing-read", "missing"), ("wrong-type", "wrong-type")):
            with fixture(variant) as (_, tree):
                label = cases(sys.platform)[0][0]
                with patch("scripts.m09_smoke.bounded") as call:
                    guarded(tree, NOTE, reason)
                    with self.assertRaisesRegex(GuardError, "blocked native target"):
                        invoke(tree.lab, tree, label, Path("/not-invoked"), "CJ01", "read")
                    call.assert_not_called()
                self.assertEqual(tree.snapshot(), tree.initial)
        with fixture("hash") as (_, tree):
            self.assertEqual(tree.guard("missing.txt"), "missing")
            with self.assertRaises(GuardError):
                tree.guard("../sentinel.txt")

    def test_fixture_same_size_mutation_rejected(self):
        with fixture("hash") as (_, tree):
            target = tree.root / "good.txt"
            with patch.object(tree, "initial", tree.initial):
                # Pure synthetic contrast: do not mutate the real fixture and
                # make safe cleanup dependent on restoring timestamps.
                with patch.object(Path, "read_bytes", autospec=True) as read:
                    original = {tree.root / "good.txt": b"car",
                                tree.root / "changed.txt": b"car"}
                    read.side_effect = lambda p: original[p]
                    with self.assertRaisesRegex(GuardError, "fixture bytes/type"):
                        tree.snapshot()

    def test_unexpected_inventory_rejects_cleanup(self):
        with fixture("read") as (_, tree):
            extra = tree.root / "extra.txt"
            extra.write_bytes(b"X")
            try:
                with self.assertRaisesRegex(GuardError, "fixture inventory"):
                    tree.close()
                self.assertTrue(extra.exists())
            finally:
                extra.unlink()

    def test_hardlink_alias_rejected_before_read(self):
        # Synthetic metadata contrast is deterministic on all runners; no
        # modification of an owned fixture's ctime or real link is needed.
        from scripts.m03_smoke import plain
        from types import SimpleNamespace
        import stat
        with fixture("read") as (_, tree):
            path = tree.root / NOTE
            original = Path.lstat
            def metadata(p):
                info = original(p)
                if p == path:
                    return SimpleNamespace(st_mode=stat.S_IFREG | 0o600, st_nlink=2,
                                           st_file_attributes=0)
                return info
            with patch.object(Path, "lstat", autospec=True, side_effect=metadata):
                with self.assertRaisesRegex(RuntimeError, "unsafe fixture type or alias"):
                    plain(path)
                with self.assertRaises(RuntimeError):
                    tree.snapshot()
            self.assertEqual(tree.snapshot(), tree.initial)

    def test_replaced_identity_rejected(self):
        with fixture("read") as (_, tree):
            expected = tree.ids[NOTE]
            tree.ids[NOTE] = (expected[0], expected[1] + 1)
            try:
                with self.assertRaisesRegex(GuardError, "fixture identity"):
                    tree.snapshot()
            finally:
                tree.ids[NOTE] = expected

    def test_bounded_timeout_and_output(self):
        label = cases(sys.platform)[0][0]
        executable = shell_runtime(label)
        with fixture("child") as (lab, tree):
            env = environment(lab, label, executable)
            with self.assertRaisesRegex(GuardError, "shell timeout"):
                bounded([sys.executable, "-I", "-S", "-c", "import time;time.sleep(5)"],
                        lab.work, env, timeout=0.1)
            with self.assertRaisesRegex(GuardError, "shell output limit"):
                bounded([sys.executable, "-I", "-S", "-c", "import sys;sys.stdout.buffer.write(b'x'*65537)"],
                        lab.work, env, timeout=10)
            self.assertEqual(tree.snapshot(), tree.initial)


if __name__ == "__main__":
    unittest.main()
