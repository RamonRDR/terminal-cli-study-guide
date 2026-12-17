"""Sprint 14C: offline consumer contract; no learner execution or native credit."""
import contextlib
import copy
import io
import json
import os
from pathlib import Path
import subprocess
import tempfile
import time
import unittest
from unittest.mock import patch

from scripts import learning_hub_consumer as consumer

ROOT = consumer.ROOT
REFERENCE = json.loads((ROOT / consumer.REFERENCE).read_bytes())
EXPECTED = (535, 140, 18503519)


def deadline():
    return time.monotonic() + 60


def git(repo, *args, data=None):
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    env.update(GIT_CONFIG_NOSYSTEM="1", GIT_CONFIG_GLOBAL=os.devnull,
               GIT_ALLOW_PROTOCOL="", GIT_NO_REPLACE_OBJECTS="1",
               GIT_AUTHOR_NAME="Fixture", GIT_AUTHOR_EMAIL="fixture@example.invalid",
               GIT_COMMITTER_NAME="Fixture", GIT_COMMITTER_EMAIL="fixture@example.invalid")
    return subprocess.run(["git", "-C", str(repo), *args], input=data,
                          stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                          env=env, check=True, timeout=60).stdout


class LockTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.lock = Path(self.tmp.name) / "lock.json"

    def write(self, obj):
        self.lock.write_text(json.dumps(obj), encoding="utf-8")
        return self.lock

    def test_reference_exact(self):
        self.assertEqual(consumer.strict_lock(self.write(REFERENCE)), REFERENCE)

    def test_strict_shape_and_values(self):
        for key, value in (("lockVersion", "2.0.0"), ("guideId", "other"),
                           ("revision", "main"), ("revision", "a" * 39),
                           ("tree", "A" * 40), ("tree", "a" * 40 + "\n"),
                           ("tree", "a" * 40), ("versions", {}),
                           ("blobs", {}), ("extra", 1)):
            with self.subTest(key=key, value=value):
                invalid = copy.deepcopy(REFERENCE)
                invalid[key] = value
                with self.assertRaises(ValueError):
                    consumer.strict_lock(self.write(invalid))
        for key in REFERENCE:
            with self.subTest(missing=key):
                invalid = copy.deepcopy(REFERENCE)
                del invalid[key]
                with self.assertRaises(ValueError):
                    consumer.strict_lock(self.write(invalid))

    def test_schema_only_sha1_fields(self):
        # Exercise the published schema's supported keyword subset directly.
        # No strict_lock, oid, reference-pin comparison or Git object oracle.
        schema = json.loads((ROOT / consumer.LOCK_SCHEMA).read_bytes())
        fields = [("revision",), ("tree",)]
        fields += [("blobs", name) for name in schema["properties"]["blobs"]["properties"]]
        self.assertEqual(len(fields), 13)
        consumer.assessments.check_node(REFERENCE, schema, {})
        for field in fields:
            for value in ("a" * 39, "a" * 41, "a" * 40 + "\n",
                          "a" * 40 + "\r\n", "a" * 40 + "x",
                          "A" * 40, "g" * 40, "main", 42):
                with self.subTest(field=field, value=value):
                    candidate = copy.deepcopy(REFERENCE)
                    parent = candidate if len(field) == 1 else candidate[field[0]]
                    parent[field[-1]] = value
                    with self.assertRaisesRegex(ValueError, "pattern|type"):
                        consumer.assessments.check_node(candidate, schema, {})
            with self.subTest(field=field, positive=True):
                candidate = copy.deepcopy(REFERENCE)
                parent = candidate if len(field) == 1 else candidate[field[0]]
                parent[field[-1]] = "0123456789abcdef" * 2 + "01234567"
                consumer.assessments.check_node(candidate, schema, {})

    def test_duplicate_nonfinite_fraction_invalid_utf8(self):
        for data in (b'{"x":1,"x":1}', b'{"x":NaN}', b'{"x":Infinity}',
                     b'{"x":1e999}', b'{"x":1.5}', b'\xff'):
            with self.subTest(data=data):
                self.lock.write_bytes(data)
                with self.assertRaises(ValueError):
                    consumer.strict_lock(self.lock)

    def test_lock_bound_and_alias(self):
        self.lock.write_bytes(b"x" * (consumer.MAX_LOCK + 1))
        with self.assertRaisesRegex(ValueError, "size"):
            consumer.strict_lock(self.lock)
        self.write(REFERENCE)
        alias = self.lock.with_name("alias.json")
        os.link(self.lock, alias)
        with self.assertRaisesRegex(ValueError, "type"):
            consumer.strict_lock(alias)

    def test_mixed_reference_blob(self):
        invalid = copy.deepcopy(REFERENCE)
        invalid["blobs"]["curriculum/manifest.json"] = "a" * 40
        with self.assertRaisesRegex(ValueError, "mixed"):
            consumer.strict_lock(self.write(invalid))

    def test_cli_diagnostics_do_not_disclose_exception_payload(self):
        secret = "FICTIONAL_PRIVATE_SENTINEL"
        failures = (
            (OSError(2, secret, "/private/" + secret), "local input or cleanup unavailable"),
            (subprocess.TimeoutExpired(["git", secret], 1, output=secret, stderr=secret),
             "operation deadline exceeded"),
            (subprocess.CalledProcessError(1, ["git", secret], output=secret, stderr=secret),
             "Git operation unavailable"),
            (ValueError(secret + "\n" + "x" * 1000), "invalid or incompatible input"),
        )
        for failure, category in failures:
            with self.subTest(category=category), patch.object(consumer, "consume", side_effect=failure):
                out, err = io.StringIO(), io.StringIO()
                with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
                    result = consumer.main(["--repository", secret, "--lock", secret])
                self.assertEqual(result, 1)
                self.assertEqual(out.getvalue(), "")
                self.assertEqual(err.getvalue(), "Learning Hub consumer: HOLD: " + category + "\n")
                self.assertNotIn(secret, err.getvalue())
                self.assertNotIn("Traceback", err.getvalue())

    def test_cli_syntax_diagnostics_and_help(self):
        secret = "FICTIONAL_PRIVATE_SENTINEL"
        valid = ["--repository", "/private/" + secret, "--lock", secret]
        cases = (
            valid + [secret],
            valid + ["--" + secret],
            valid + ["--" + secret * 200],
            ["--repository", secret],
            ["--lock", secret],
            ["--repository", secret, "--lock"],
            ["--lock", secret, "--repository"],
            [],
        )
        with patch.object(consumer, "consume") as consume:
            for argv in cases:
                with self.subTest(case=len(argv)):
                    out, err = io.StringIO(), io.StringIO()
                    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
                        with self.assertRaises(SystemExit) as result:
                            consumer.main(argv)
                    self.assertEqual(result.exception.code, 2)
                    self.assertEqual(out.getvalue(), "")
                    self.assertEqual(err.getvalue(),
                                     "Learning Hub consumer: HOLD: invalid command syntax\n")
                    self.assertNotIn(secret, err.getvalue())
                    self.assertNotIn("Traceback", err.getvalue())
            out, err = io.StringIO(), io.StringIO()
            with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
                with self.assertRaises(SystemExit) as result:
                    consumer.main(["--help"])
            self.assertEqual(result.exception.code, 0)
            self.assertIn("--repository", out.getvalue())
            self.assertIn("--lock", out.getvalue())
            self.assertEqual(err.getvalue(), "")
            consume.assert_not_called()

    def test_cli_rejects_missing_lock_without_traceback(self):
        error = io.StringIO()
        with contextlib.redirect_stderr(error):
            result = consumer.main(["--repository", str(ROOT), "--lock", str(self.lock)])
        self.assertNotIn(str(self.lock), error.getvalue())
        self.assertEqual(result, 1)
        self.assertIn("HOLD", error.getvalue())
        self.assertNotIn("Traceback", error.getvalue())


class StageTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        raw = b"fixed bytes\n"
        digest = consumer.object_hash("blob", raw)
        self.files = {"dir/file.txt": digest}
        self.dirs = {"dir"}
        self.data = {digest: raw}
        consumer.stage(self.root, self.files, self.dirs, self.data, deadline())

    def verify(self):
        return consumer.verify_stage(self.root, self.files, self.dirs, deadline())

    def test_exact(self):
        self.verify()

    def test_missing(self):
        (self.root / "dir/file.txt").unlink()
        with self.assertRaisesRegex(ValueError, "incomplete"):
            self.verify()

    def test_extra(self):
        (self.root / "extra").write_bytes(b"x")
        with self.assertRaisesRegex(ValueError, "unexpected"):
            self.verify()

    def test_changed(self):
        (self.root / "dir/file.txt").write_bytes(b"other bytes")
        with self.assertRaisesRegex(ValueError, "blob mismatch"):
            self.verify()

    def test_hardlink(self):
        os.link(self.root / "dir/file.txt", self.root / "alias")
        with self.assertRaises(ValueError):
            self.verify()

    def test_symlink_when_supported(self):
        target = self.root / "dir/file.txt"
        target.unlink()
        try:
            target.symlink_to(self.root / "missing")
        except OSError as exc:
            if os.name == "nt" and getattr(exc, "winerror", None) == 1314:
                self.skipTest("Windows symlink privilege unavailable; raw tree mode tested separately")
            raise
        with self.assertRaises(ValueError):
            self.verify()

    def test_reparse_metadata_rejected(self):
        from types import SimpleNamespace
        import stat
        info = SimpleNamespace(st_mode=stat.S_IFDIR, st_file_attributes=0x400)
        self.assertFalse(consumer.plain(info, directory=True))

    def test_stage_exclusive_write(self):
        with self.assertRaises(FileExistsError):
            consumer.stage(self.root, self.files, set(), self.data, deadline())

    def test_deadline(self):
        with self.assertRaisesRegex(ValueError, "deadline"):
            consumer.verify_stage(self.root, self.files, self.dirs, time.monotonic() - 1)


class GitObjectTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.repo = Path(self.tmp.name)
        git(self.repo, "init", "--bare", "--object-format=sha1")
        self.reader = consumer.Git(self.repo, deadline())

    def blob(self, raw):
        return git(self.repo, "hash-object", "-w", "--stdin", data=raw).decode().strip()

    def test_raw_blob_and_replacement_disabled(self):
        original = self.blob(b"original")
        other = self.blob(b"other")
        git(self.repo, "replace", original, other)
        self.assertEqual(self.reader.objects([original], "blob", 100), {original: b"original"})

    def test_raw_blob_no_filters(self):
        raw = b"one\r\ntwo\r\n"
        digest = self.blob(raw)
        git(self.repo, "config", "core.autocrlf", "true")
        git(self.repo, "config", "filter.poison.smudge", "not-a-real-command")
        self.assertEqual(self.reader.objects([digest], "blob", 100), {digest: raw})

    def test_missing_and_wrong_type(self):
        with self.assertRaisesRegex(ValueError, "type|metadata"):
            self.reader.objects(["a" * 40], "blob", 100)
        digest = self.blob(b"x")
        with self.assertRaisesRegex(ValueError, "type"):
            self.reader.objects([digest], "tree", 100)

    def test_size_rejected_before_batch_read(self):
        digest = self.blob(b"x" * 32)
        with patch.object(self.reader, "run", wraps=self.reader.run) as run:
            with self.assertRaisesRegex(ValueError, "size"):
                self.reader.objects([digest], "blob", 100, limit=31)
            self.assertEqual(run.call_count, 1)
            self.assertEqual(run.call_args.args[0], ["cat-file", "--batch-check"])

    def test_duplicate_expansion_budget(self):
        digest = self.blob(b"12345678")
        with patch.object(self.reader, "run", wraps=self.reader.run) as run:
            with self.assertRaisesRegex(ValueError, "budget"):
                self.reader.objects([digest, digest], "blob", 15)
            self.assertEqual(run.call_count, 1)

    def test_wrong_hash_and_extra_bytes(self):
        digest = self.blob(b"abc")
        header = (digest + " blob 3\n").encode()
        for raw in (header + b"abd\n", header + b"abc\nextra", header + b"ab"):
            with self.subTest(raw=raw), patch.object(self.reader, "run",
                    side_effect=[header, raw]):
                with self.assertRaises(ValueError):
                    self.reader.objects([digest], "blob", 100)

    def test_promisor_configuration(self):
        git(self.repo, "config", "remote.origin.promisor", "true")
        with self.assertRaisesRegex(ValueError, "promisor"):
            consumer.Git(self.repo, deadline())

    def test_no_network_environment(self):
        self.assertEqual(self.reader.env["GIT_ALLOW_PROTOCOL"], "")
        self.assertEqual(self.reader.env["GIT_NO_LAZY_FETCH"], "1")
        self.assertEqual(self.reader.env["GIT_NO_REPLACE_OBJECTS"], "1")
        self.assertEqual(self.reader.env["GIT_OPTIONAL_LOCKS"], "0")

    def test_output_cap(self):
        digest = self.blob(b"x" * 256)
        with self.assertRaises(ValueError):
            self.reader.run(["cat-file", "blob", digest], cap=16)

    def test_expired_git_deadline(self):
        self.reader.deadline = time.monotonic() - 1
        with self.assertRaisesRegex(ValueError, "deadline"):
            self.reader.run(["rev-parse", "--show-object-format"])

    def test_live_process_timeout_and_reap(self):
        import sys
        real_popen = subprocess.Popen
        children = []

        def sleeping_child(*args, **kwargs):
            child = real_popen([sys.executable, "-c", "import time; time.sleep(10)"], **kwargs)
            children.append(child)
            return child

        with patch.object(consumer, "MAX_GIT_SECONDS", 0.5), \
                patch.object(consumer.subprocess, "Popen", side_effect=sleeping_child):
            with self.assertRaises(subprocess.TimeoutExpired):
                self.reader.run(["rev-parse", "--show-object-format"])
        self.assertEqual(len(children), 1)
        self.assertIsNotNone(children[0].poll())

    def test_tree_count_limit(self):
        digest = "1" * 40
        tree = "2" * 40
        lock = {"revision": digest, "tree": tree, "blobs": {}}
        raw = b"100644 a\0" + b"\0" * 20 + b"100644 b\0" + b"\0" * 20
        commit = ("tree " + tree + "\n\nfixture\n").encode()
        with patch.object(consumer, "MAX_FILES", 1), \
                patch.object(self.reader, "objects", side_effect=[{digest: commit}, {tree: raw}]):
            with self.assertRaisesRegex(ValueError, "file count"):
                consumer.snapshot(self.reader, lock)

    def test_invalid_tree_modes_and_paths(self):
        for mode, name in ((b"100755", b"run"), (b"120000", b"link"),
                           (b"160000", b"sub"), (b"100644", b".."),
                           (b"100644", b"CON.txt"), (b"100644", b".git"),
                           (b"100644", b"a/b"), (b"100644", b"a\\b"),
                           (b"100644", b"bad."), (b"100644", b"\x01")):
            with self.subTest(mode=mode, name=name):
                with self.assertRaises(ValueError):
                    list(consumer.tree_entries(mode + b" " + name + b"\0" + b"\0" * 20))

    def test_truncated_tree(self):
        with self.assertRaises(ValueError):
            list(consumer.tree_entries(b"100644 a\0" + b"\0" * 19))

    def test_case_and_prefix_collisions(self):
        raw = b"100644 A\0" + b"\0" * 20 + b"40000 a\0" + b"\0" * 20
        lock = {"revision": "1" * 40, "tree": "2" * 40, "blobs": {}}
        commit = ("tree " + lock["tree"] + "\n\nfixture\n").encode()
        with patch.object(self.reader, "objects",
                          side_effect=[{lock["revision"]: commit}, {lock["tree"]: raw}]):
            with self.assertRaisesRegex(ValueError, "collision"):
                consumer.snapshot(self.reader, lock)

    def test_commit_tree_mismatch(self):
        lock = {"revision": "1" * 40, "tree": "2" * 40, "blobs": {}}
        with patch.object(self.reader, "objects", return_value={lock["revision"]: b"tree wrong\n"}):
            with self.assertRaisesRegex(ValueError, "commit/tree"):
                consumer.snapshot(self.reader, lock)


class RealPinTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(cls.tmp.cleanup)
        cls.work = Path(cls.tmp.name)
        cls.repo = cls.work / "objects.git"
        cls.repo.mkdir()
        # Local, independent synthetic object store; no checkout or network.
        git(cls.repo, "init", "--bare", "--object-format=sha1")
        common = git(ROOT, "rev-parse", "--path-format=absolute", "--git-common-dir").decode().strip()
        source_objects = (Path(common) / "objects").resolve(strict=True)
        if not source_objects.is_dir():
            raise ValueError("fixture source object directory unavailable")
        alternate = source_objects.as_posix()
        if "\r" in alternate or "\n" in alternate or not Path(alternate).is_absolute():
            raise ValueError("unsafe fixture alternate path")
        alternate_file = cls.repo / "objects/info/alternates"
        payload = (alternate + "\n").encode("utf-8")
        alternate_file.write_bytes(payload)
        if alternate_file.read_bytes() != payload or b"\r" in payload:
            raise ValueError("fixture alternate bytes mismatch")
        # Check both stores independently; no fetch or symbolic-ref fallback.
        source_type = git(ROOT, "cat-file", "-t", REFERENCE["revision"]).strip()
        alternate_type = git(cls.repo, "cat-file", "-t", REFERENCE["revision"]).strip()
        if source_type != b"commit" or alternate_type != b"commit":
            raise ValueError("fixture pinned commit unavailable")
        # Share only snapshot data, never a reader with an absolute deadline.
        cls.original = cls.read_snapshot(REFERENCE)

    @classmethod
    def read_snapshot(cls, lock):
        # Each independent operation owns its reader and deadline.
        return consumer.snapshot(consumer.Git(cls.repo, deadline()), lock)

    def lock_file(self, lock, name="lock.json"):
        path = self.work / name
        path.write_text(json.dumps(lock), encoding="utf-8")
        return path

    def synthetic(self, path, data):
        # Create a distinct commit using a private index in the disposable store.
        git(self.repo, "read-tree", REFERENCE["tree"])
        digest = git(self.repo, "hash-object", "-w", "--stdin", data=data).decode().strip()
        git(self.repo, "update-index", "--add", "--cacheinfo", "100644," + digest + "," + path)
        tree = git(self.repo, "write-tree").decode().strip()
        revision = git(self.repo, "commit-tree", tree, "-p", REFERENCE["revision"],
                       data=b"synthetic fixture only\n").decode().strip()
        lock = copy.deepcopy(REFERENCE)
        lock.update(revision=revision, tree=tree)
        if path in lock["blobs"]:
            lock["blobs"][path] = digest
        return lock

    def test_compile_and_real_pin_cli(self):
        compile((ROOT / "scripts/learning_hub_consumer.py").read_bytes(),
                "learning_hub_consumer.py", "exec")
        lock = self.lock_file(REFERENCE, "real.json")
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            self.assertEqual(consumer.main(["--repository", str(ROOT), "--lock", str(lock)]), 0)
        self.assertIn("PASS; 535 files; 140 directories; 18503519 bytes", out.getvalue())

    def test_repeat_and_local_rollback(self):
        a = self.lock_file(REFERENCE, "a.json")
        selected = None

        def select(path):
            nonlocal selected
            counts = consumer.consume(self.repo, path)
            pin = consumer.strict_lock(path)
            image = consumer.snapshot(consumer.Git(self.repo, deadline()), pin)
            selected = (pin, counts, image)

        refs_before = git(ROOT, "show-ref")
        select(a)
        baseline = selected
        self.assertEqual(baseline[1], EXPECTED)
        invalid = copy.deepcopy(REFERENCE)
        invalid["revision"] = "a" * 40
        with self.assertRaises(ValueError):
            select(self.lock_file(invalid, "invalid.json"))
        self.assertEqual(selected, baseline)
        b = self.synthetic("fixture-only.txt", b"inert synthetic B\n")
        self.assertNotEqual(b["revision"], REFERENCE["revision"])
        select(self.lock_file(b, "b.json"))
        self.assertEqual(selected[1][0], EXPECTED[0] + 1)
        self.assertNotEqual(selected[2], baseline[2])
        select(a)
        self.assertEqual(selected, baseline)
        self.assertEqual(git(ROOT, "show-ref"), refs_before)
        self.assertEqual(consumer.snapshot(consumer.Git(ROOT, deadline()), REFERENCE),
                         self.original)

    def test_snapshot_python_is_inert(self):
        path = "scripts/validate_curriculum.py"
        lock = self.synthetic(path, b'raise RuntimeError("snapshot code must not execute")\n')
        counts = consumer.consume(self.repo, self.lock_file(lock, "inert.json"))
        self.assertEqual(counts[:2], EXPECTED[:2])

    def test_manifest_relationship_drift(self):
        path = consumer.PAIRS["manifest"][0]
        manifest = json.loads(self.original[2][self.original[0][path]])
        first = manifest["modules"][0]["entries"][0]
        first["prerequisites"] = [first["id"]]
        lock = self.synthetic(path, json.dumps(manifest).encode())
        with self.assertRaisesRegex(ValueError, "manifest"):
            consumer.consume(self.repo, self.lock_file(lock, "relation.json"))

    def test_schema_drift_even_with_matching_lock(self):
        path = consumer.PAIRS["manifest"][1]
        raw = self.original[2][self.original[0][path]]
        lock = self.synthetic(path, raw + b"\n")
        with self.assertRaisesRegex(ValueError, "schema bytes"):
            consumer.consume(self.repo, self.lock_file(lock, "schema.json"))

    def test_independent_snapshot_reader_lifecycle(self):
        self.assertNotIn("reader", vars(type(self)))
        expired = consumer.Git(self.repo, deadline())
        # Inject elapsed time into a disposable reader; never renew it.
        past = time.monotonic() - 1
        with patch.object(expired, "deadline", past):
            with self.assertRaisesRegex(ValueError, "^total deadline exceeded$"):
                consumer.snapshot(expired, REFERENCE)
            # Even if an expired reader is present, the shared helper must
            # create a distinct reader rather than reusing or resetting it.
            with patch.object(type(self), "reader", expired, create=True):
                with patch.object(consumer, "Git", wraps=consumer.Git) as factory:
                    self.assertEqual(self.read_snapshot(REFERENCE), self.original)
                    factory.assert_called_once()
                    self.assertEqual(factory.call_args.args[0], self.repo)
                self.assertEqual(expired.deadline, past)
                with self.assertRaisesRegex(ValueError, "^total deadline exceeded$"):
                    consumer.snapshot(expired, REFERENCE)
        self.assertNotIn("reader", vars(type(self)))

    def test_projection_drift(self):
        manifest = json.loads(self.original[2][self.original[0][consumer.PAIRS["manifest"][0]]])
        path = manifest["modules"][8]["entries"][0]["localizedPaths"]["en"]
        raw = self.original[2][self.original[0][path]]
        # CRLF drift is invisible to normalized historical reference checks
        # but must be rejected by the new byte-exact projection check.
        self.assertNotIn(b"\r", raw)
        changed = raw.replace(b"\n", b"\r\n")
        self.assertNotEqual(changed, raw)
        self.assertEqual(changed.replace(b"\r\n", b"\n"), raw)
        lock = self.synthetic(path, changed)
        files, _, objects = self.read_snapshot(lock)
        contents = {p: objects[oid].decode("utf-8")
                    for p, oid in files.items() if p.endswith(".md")}
        def read_json(p):
            return json.loads(objects[files[p]])
        manifest_schema = read_json(consumer.PAIRS["manifest"][1])
        self.assertEqual(consumer.curriculum.validate_manifest(
            manifest, manifest_schema, files, contents), [])
        catalog = read_json(consumer.PAIRS["commands"][0])
        schema = read_json(consumer.PAIRS["commands"][1])
        self.assertEqual(consumer.commands.validate_catalog(
            catalog, schema, manifest, files, contents,
            consumer.curriculum.schema_errors, consumer.curriculum.meaningful_prose), [])
        with self.assertRaisesRegex(ValueError, "^command projection bytes mismatch$"):
            consumer.consume(self.repo, self.lock_file(lock, "projection.json"))

    def test_local_reference_drift(self):
        lock = self.synthetic("fixture-only.md", b"# Fixture\n\n[missing](absent.txt)\n")
        with self.assertRaisesRegex(ValueError, "local reference"):
            consumer.consume(self.repo, self.lock_file(lock, "link.json"))

    def test_reference_resource_bounds(self):
        # Deterministic work accounting, not wall-clock performance thresholds.
        short = "# x" + " " * 100 + "x"
        long = "# x" + " " * 800 + "x"
        for value in (short, long):
            budget = consumer.ReferenceBudget(deadline())
            targets, anchors = consumer.document_references(value, budget)
            self.assertEqual(targets, [])
            self.assertEqual(len(anchors), 1)
            self.assertEqual(budget.work, len(value))
        with self.assertRaisesRegex(ValueError, "reference line size bound"):
            consumer.document_references("# x" + " " * consumer.MAX_REFERENCE_LINE,
                                         consumer.ReferenceBudget(deadline()))
        with self.assertRaisesRegex(ValueError, "reference line work bound"):
            consumer.document_references("[" * 2048, consumer.ReferenceBudget(deadline()))
        # Closing-label scans are also charged before contextual parsing.
        value = "[x](README.md)"
        budget = consumer.ReferenceBudget(deadline())
        self.assertEqual(consumer.document_references(value, budget)[0], ["README.md"])
        self.assertEqual(budget.work, 3 * len(value))
        with self.assertRaisesRegex(ValueError, "reference line work bound"):
            consumer.document_references("](" * 2048, consumer.ReferenceBudget(deadline()))
        with patch.object(consumer, "MAX_REFERENCE_WORK", 16):
            budget = consumer.ReferenceBudget(deadline())
            consumer.document_references("12345678", budget)
            consumer.document_references("12345678", budget)
            with self.assertRaisesRegex(ValueError, "reference total work bound"):
                consumer.document_references("x", budget)
        with patch.object(consumer, "MAX_REFERENCE_LINES", 2):
            with self.assertRaisesRegex(ValueError, "reference document line bound"):
                consumer.document_references("\n\n\n", consumer.ReferenceBudget(deadline()))
        with patch.object(consumer, "MAX_REFERENCE_TOTAL_LINES", 2):
            budget = consumer.ReferenceBudget(deadline())
            consumer.document_references("\n\n", budget)
            with self.assertRaisesRegex(ValueError, "reference total line bound"):
                consumer.document_references("\n", budget)
        with self.assertRaisesRegex(ValueError, "deadline"):
            consumer.document_references("# Heading", consumer.ReferenceBudget(time.monotonic() - 1))

    def test_contextual_reference_positives_end_to_end(self):
        raw = (
            '# [Topic][ref]\n'
            '# [Other][]\n'
            '# [Short]\n'
            '# Inline \x60<!--\x60 example\n\n'
            '[ref]: README.md\n[Other]: README.md\n[Short]: README.md\n\n'
            '[one](#topic) [two](#other) [three](#short)\n'
            '<img alt="\x60" src="LICENSE" title="\x60">\n'
            '<img alt="[literal](absent.md)" src="LICENSE" title="<!--">\n'
            '[angle](<LICENSE> "title")\n'
            '\x60<!--\x60 \x60<img src="absent.png">\x60\n'
            '<!-- \x60<img src="absent.png">\x60\n'
            'still a comment -->\n'
            '[real](README.md)\n'
        ).encode()
        lock = self.synthetic("fixture-only.md", raw)
        self.assertEqual(consumer.consume(self.repo, self.lock_file(lock, "context-positive.json"))[0],
                         EXPECTED[0] + 1)

    def test_contextual_reference_negatives_end_to_end(self):
        cases = (
            ('<img alt="\x60" src="absent.png" title="\x60">', "invalid local reference"),
            ('<img alt="[literal](README.md)" src="absent.png" title="<!--">',
             "invalid local reference"),
            ('# [Topic][ref]\n\n[ref]: README.md\n\n[jump](#topicref)',
             "invalid local reference anchor"),
            ('# [Topic][]\n\n[Topic]: README.md\n\n[jump](#topictopic)',
             "invalid local reference anchor"),
            ('\x60<!--\x60 [real](absent.md)', "invalid local reference"),
            ('<!-- real comment --> <a href="absent.md">jump</a>', "invalid local reference"),
            ('<!-- unclosed', "unclosed HTML comment"),
            ('<img\nsrc="absent.png">', "unsupported active HTML tag syntax"),
            ('# x' + ' ' * consumer.MAX_REFERENCE_LINE, "reference line size bound"),
        )
        for index, (body, reason) in enumerate(cases):
            with self.subTest(index=index):
                lock = self.synthetic("fixture-only.md", ("# Fixture\n\n" + body + "\n").encode())
                with self.assertRaisesRegex(ValueError, "^" + reason + "$"):
                    consumer.consume(self.repo, self.lock_file(lock, f"context-negative-{index}.json"))

    def test_markdown_title_context_positives_end_to_end(self):
        raw = (
            '# Fixture\n\n'
            '[ok](README.md "a \x60") [second](LICENSE "b \x60")\n'
            '[ok](README.md "a <!--") [second](LICENSE "b -->")\n'
            "[ok](README.md 'a \x60') ![second](LICENSE 'b \x60')\n"
            '[ok](README.md (a <!--)) [second](LICENSE (b -->))\n'
            '[angle](<README.md> "a \x60<!--") [second](LICENSE)\n'
            '[\x60label\x60](README.md "a \x60") [second](LICENSE "b \x60")\n'
            '[![image](LICENSE "a \x60")](README.md "b \x60")\n'
            '[ok](README.md "<img src=absent.png>")\n'
            '\x60[example](absent.md "a <!--")\x60\n'
            '<!-- [example](absent.md "b \x60") -->\n'
            '[first][a] [second][b]\n\n'
            '[a]: README.md "a \x60<!--"\n'
            '[b]: LICENSE "b \x60-->"\n'
        ).encode()
        lock = self.synthetic("fixture-only.md", raw)
        self.assertEqual(consumer.consume(self.repo, self.lock_file(lock, "titles-positive.json"))[0],
                         EXPECTED[0] + 1)

    def test_markdown_title_context_negatives_end_to_end(self):
        cases = (
            ('[ok](README.md "a \x60") [bad](absent.md "b \x60")', "invalid local reference"),
            ('[ok](README.md "a <!--") [bad](absent.md "b -->")', "invalid local reference"),
            ("[ok](README.md 'a \x60') ![bad](absent.png 'b \x60')", "invalid local reference"),
            ('[ok](README.md (a <!--)) [bad](absent.md (b -->))', "invalid local reference"),
            ('[\x60label\x60](README.md "a \x60") [bad](absent.md "b \x60")', "invalid local reference"),
            ('[![image](absent.png "a \x60")](README.md "b \x60")', "invalid local reference"),
            ('[a]: README.md "a <!--"\n[b]: absent.md "b -->"\n\n[a] [b]', "invalid local reference"),
            ('[a]: README.md "a \x60"\n[b]: absent.md "b \x60"\n\n[a] [b]', "invalid local reference"),
            ('[ok](README.md "a <!--") [bad](absent.md)', "invalid local reference"),
        )
        for index, (body, reason) in enumerate(cases):
            with self.subTest(index=index):
                lock = self.synthetic("fixture-only.md", ("# Fixture\n\n" + body + "\n").encode())
                with self.assertRaisesRegex(ValueError, "^" + reason + "$"):
                    consumer.consume(self.repo, self.lock_file(lock, f"titles-negative-{index}.json"))

    def test_nested_title_token_extraction(self):
        # Compare exact destinations, not just successful parsing: an omitted
        # existing destination would otherwise make a positive fixture pass.
        for title in ("plain", "[", "[[", "]", "]]", "[]", "][", "[[]]"):
            for outer in ("\x60", "<!--"):
                ending = "\x60" if outer == "\x60" else "-->"
                body = (f'[![i](LICENSE "{title}")](README.md "{outer}") '
                        f'[bad](absent.md "{ending}")')
                with self.subTest(title=title, outer=outer):
                    targets, anchors = consumer.document_references(
                        body, consumer.ReferenceBudget(deadline()))
                    self.assertCountEqual(targets, ["LICENSE", "README.md", "absent.md"])
                    self.assertEqual(anchors, set())
        body = '# [Topic ![i](LICENSE "]]")](README.md "\x60")'
        targets, anchors = consumer.document_references(
            body, consumer.ReferenceBudget(deadline()))
        self.assertCountEqual(targets, ["LICENSE", "README.md"])
        self.assertEqual(anchors, {"topic-i"})
        # Unsupported nested links cannot silently lose an owned suffix.
        with self.assertRaisesRegex(ValueError, "^unsupported active Markdown reference$"):
            consumer.document_references(
                "[outer [inner](LICENSE)](README.md)",
                consumer.ReferenceBudget(deadline()))

    def test_nested_title_tokens_positives_end_to_end(self):
        lines = ['# [Topic ![i](LICENSE "]]")](README.md "\x60")',
                 '[jump](#topic-i)']
        for title in ("plain", "[", "[[", "]", "]]", "[]", "][", "[[]]"):
            lines.append(f'[![i](LICENSE "{title}")](README.md "\x60") '
                         '[ok](LICENSE "\x60")')
            lines.append(f'[![i](LICENSE "{title}")](README.md "<!--") '
                         '[ok](LICENSE "-->")')
        lines.extend((
            '[![i](<LICENSE> "\x60]]<!--")](README.md "\x60") [ok](LICENSE "\x60")',
            '<img alt="]]" src="LICENSE" title="\x60">',
            '\x60[![i](absent.png "]]")](absent.md)\x60',
            '<!-- [![i](absent.png "]]")](absent.md) -->',
        ))
        raw = ("\n".join(lines) + "\n").encode()
        lock = self.synthetic("fixture-only.md", raw)
        self.assertEqual(consumer.consume(self.repo, self.lock_file(lock, "nested-positive.json"))[0],
                         EXPECTED[0] + 1)

    def test_nested_title_tokens_negatives_end_to_end(self):
        cases = []
        for title in ("plain", "[", "[[", "]", "]]", "[]", "][", "[[]]"):
            cases.append((f'[![i](LICENSE "{title}")](README.md "\x60") '
                          '[bad](absent.md "\x60")', "invalid local reference"))
        cases.extend((
            ('[![i](LICENSE "]]")](README.md "<!--") [bad](absent.md "-->")',
             "invalid local reference"),
            ('[![i](absent.png "]]")](README.md "\x60") [ok](LICENSE "\x60")',
             "invalid local reference"),
            ('[![i](LICENSE "]]")](absent.md "\x60") [ok](LICENSE "\x60")',
             "invalid local reference"),
            ('# [Topic ![i](LICENSE "]]")](README.md "\x60")\n\n[jump](#topic-i-license)',
             "invalid local reference anchor"),
        ))
        for index, (body, reason) in enumerate(cases):
            with self.subTest(index=index):
                lock = self.synthetic("fixture-only.md", ("# Fixture\n\n" + body + "\n").encode())
                with self.assertRaisesRegex(ValueError, "^" + reason + "$"):
                    consumer.consume(self.repo, self.lock_file(lock, f"nested-negative-{index}.json"))

    def test_reference_entity_extraction(self):
        body = (
            '<a id="a&amp;amp;b"></a><a href="#a&amp;amp;b">html</a>\n'
            '<a name="n&amp;#38;b"></a><a href="#n&amp;#38;b">numeric</a>\n'
            '[inline](#a&amp;amp;b) [full][ref] [ref][] [ref]\n'
            '![image](&#76;ICENSE) <img src="&#76;ICENSE">\n'
            '[![i](LICENSE "]]")](#a&amp;amp;b "\x60")\n'
            '[percent](#p%2526q) <a id="p%26q"></a>\n\n'
            '[ref]: #n&amp;#38;b "title"\n'
        )
        targets, anchors = consumer.document_references(
            body, consumer.ReferenceBudget(deadline()))
        self.assertCountEqual(targets, [
            "#a&amp;b", "#n&#38;b", "#a&amp;b", "#n&#38;b",
            "#n&#38;b", "#n&#38;b", "#n&#38;b", "LICENSE",
            "LICENSE", "LICENSE", "#a&amp;b", "#p%2526q",
        ])
        self.assertEqual(anchors, {"a&amp;b", "n&#38;b", "p%26q"})
        for literal, expected in (("&amp;", "amp"), ("&lt;", "lt"),
                                  ("&#65;", "65"), ("&amp;amp;", "ampamp")):
            with self.subTest(literal=literal):
                targets, anchors = consumer.document_references(
                    "# \x60" + literal + "\x60", consumer.ReferenceBudget(deadline()))
                self.assertEqual(targets, [])
                self.assertEqual(anchors, {expected})
        self.assertEqual(consumer.document_references(
            "# Text &amp; More", consumer.ReferenceBudget(deadline()))[1],
            {"text--more"})

    def test_reference_entity_positives_end_to_end(self):
        raw = (
            '# Fixture\n\n'
            '<a id="a&amp;b"></a><a href="#a&amp;b">ordinary</a>\n'
            '<a id="a&amp;amp;b"></a><a href="#a&amp;amp;b">nested</a>\n'
            '<a name="n&amp;#38;b"></a><a href="#n&amp;#38;b">numeric nested</a>\n'
            '<a id="num&#38;b"></a><a href="#num&#38;b">numeric</a>\n'
            '<a id="p%26q"></a><a href="#p%2526q">percent literal</a>\n'
            '<a href="#a%26b">percent</a>\n'
            '[inline](#a&amp;amp;b) [full][ref] [ref][] [ref]\n'
            '![image](&#76;ICENSE) <img src="&#76;ICENSE">\n'
            '[path](%52EADME.md) <a href="%52EADME.md">path</a>\n'
            '[![i](LICENSE "]]")](#a&amp;amp;b "\x60")\n\n'
            '[ref]: #n&amp;#38;b "title"\n\n'
            '# \x60&amp;\x60\n\n[code](#amp)\n\n'
            '# \x60&lt;\x60\n\n[code](#lt)\n\n'
            '# \x60&#65;\x60\n\n[code](#65)\n\n'
            '# \x60&amp;amp;\x60\n\n[code](#ampamp)\n\n'
            '# Text &amp; More\n\n[heading](#text--more)\n'
        ).encode()
        lock = self.synthetic("fixture-only.md", raw)
        self.assertEqual(consumer.consume(self.repo, self.lock_file(lock, "entities-positive.json"))[0],
                         EXPECTED[0] + 1)

    def test_reference_entity_negatives_end_to_end(self):
        anchor = "invalid local reference anchor"
        path = "invalid local reference"
        cases = (
            ('<a id="a&amp;b"></a><a href="#a&amp;amp;b">jump</a>', anchor),
            ('<a id="a&amp;b"></a><a href="#a&amp;#38;b">jump</a>', anchor),
            ('<a id="a&amp;amp;b"></a><a href="#a&amp;b">jump</a>', anchor),
            ('<a name="a&amp;b"></a>[jump](#a&amp;amp;b)', anchor),
            ('<a id="a&amp;b"></a>[jump][ref]\n\n[ref]: #a&amp;amp;b', anchor),
            ('<a id="a&amp;b"></a><a href="#a%2526b">jump</a>', anchor),
            ('<a id="a&amp;b"></a><a href="#A%26b">jump</a>', anchor),
            ('<img src="&amp;#76;ICENSE">', path),
            ('![image](&amp;#76;ICENSE)', path),
            ('[path](%2552EADME.md)', path),
            ('<a href="README.md#%ZZ">jump</a>', path),
            ('<a href="README.md&#9;">jump</a>', path),
            ('[path](README.md&#9;)', path),
            ('# \x60&#65;\x60\n\n[jump](#a)', anchor),
            ('# \x60&amp;amp;\x60\n\n[jump](#amp)', anchor),
        )
        for index, (body, reason) in enumerate(cases):
            with self.subTest(index=index):
                lock = self.synthetic("fixture-only.md", ("# Fixture\n\n" + body + "\n").encode())
                with self.assertRaisesRegex(ValueError, "^" + reason + "$"):
                    consumer.consume(self.repo, self.lock_file(lock, f"entities-negative-{index}.json"))

    def test_supported_references_end_to_end(self):
        # Every local target exists in the pinned inventory; code examples are inert.
        raw = (
            '# Fixture heading\n\n'
            '[titled](README.md "title")\n'
            '![titled](LICENSE "asset")\n'
            '[full][ref] [ref][] [ref]\n\n'
            '[ref]: README.md "title"\n\n'
            '<a id="explicit"></a><a href="#explicit">jump</a>\n'
            '<img src="LICENSE" alt="example">\n'
            '[heading](#fixture-heading)\n'
            '[remote](https://example.invalid/path)\n'
            '\x60[example](missing.md)\x60\n\n'
            '\x60\x60\x60text\n![example](missing.png)\n<a href="missing.md">example</a>\n\x60\x60\x60\n'
        ).encode()
        lock = self.synthetic("fixture-only.md", raw)
        self.assertEqual(consumer.consume(self.repo, self.lock_file(lock, "refs-positive.json"))[0],
                         EXPECTED[0] + 1)

    def test_active_reference_negatives_end_to_end(self):
        cases = (
            ('[titled](absent.md "title")', "invalid local reference"),
            ('![titled](absent.png "title")', "invalid local reference"),
            ('[full][ref]\n\n[ref]: absent.md', "invalid local reference"),
            ('[ref][]\n\n[ref]: absent.md', "invalid local reference"),
            ('[ref]\n\n[ref]: absent.md', "invalid local reference"),
            ('<img src="absent.png">', "invalid local reference"),
            ('<a href="absent.md">jump</a>', "invalid local reference"),
            ('[jump](#absent)', "invalid local reference anchor"),
            ('[jump](readme.md)', "invalid local reference"),
            ('[jump](README.md#absent)', "invalid local reference anchor"),
            ('[jump][missing]', "undefined Markdown reference"),
            ('<img srcset="README.md 1x">', "unsupported active HTML reference"),
            ('[jump](README.md "unterminated)', "unsupported active Markdown reference"),
            ('- item\n    [jump](absent.md)', "invalid local reference"),
            ('> [jump](absent.md)', "invalid local reference"),
            ('[jump](README.md/)', "invalid local reference"),
            ('<a id="fixture"></a>', "duplicate HTML anchor"),
        )
        for index, (body, reason) in enumerate(cases):
            with self.subTest(body=body):
                lock = self.synthetic("fixture-only.md", ("# Fixture\n\n" + body + "\n").encode())
                with self.assertRaisesRegex(ValueError, "^" + reason + "$"):
                    consumer.consume(self.repo, self.lock_file(lock, f"refs-negative-{index}.json"))

    def test_evidence_drift(self):
        raw = self.original[2][self.original[0][consumer.EVIDENCE]]
        evidence = json.loads(raw)
        # A wrong root contract, consistently repinned, must not be accepted.
        evidence = {"invalid": evidence}
        lock = self.synthetic(consumer.EVIDENCE, json.dumps(evidence).encode())
        with self.assertRaisesRegex(ValueError, "evidence map"):
            consumer.consume(self.repo, self.lock_file(lock, "evidence.json"))

    def test_cleanup_on_failure(self):
        lock = self.lock_file(REFERENCE, "cleanup.json")
        stage_paths = []
        original_stage = consumer.stage

        def record(root, *args):
            stage_paths.append(root)
            original_stage(root, *args)

        with patch.object(consumer, "stage", side_effect=record), \
                patch.object(consumer, "validate_content", side_effect=ValueError("fixture rejection")):
            with self.assertRaisesRegex(ValueError, "fixture rejection"):
                consumer.consume(self.repo, lock)
        self.assertEqual(len(stage_paths), 1)
        self.assertFalse(stage_paths[0].exists())


if __name__ == "__main__":
    unittest.main()
