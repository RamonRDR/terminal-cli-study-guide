"""Synthetic M08 structural/oracle contrasts; no native CI credit."""
import hashlib
import io
from pathlib import Path
import stat
import subprocess
import tarfile
import unittest
import warnings
import zipfile

from scripts import m08_smoke as m
from scripts.m04_smoke import GuardError
from scripts.shell_smoke import cases
from scripts.validate import ROOT, tracked_regular_files
from scripts.validate_curriculum import parse_json


def result(code, out=b"", err=b""):
    return subprocess.CompletedProcess([], code, out, err)


def tar_bytes(records):
    out = io.BytesIO()
    with tarfile.open(fileobj=out, mode="w") as archive:
        for name, value in records:
            item = tarfile.TarInfo(name)
            if value is None:
                item.type = tarfile.DIRTYPE
                archive.addfile(item)
            elif value == "link":
                item.type = tarfile.SYMTYPE
                item.linkname = "../sentinel.txt"
                archive.addfile(item)
            else:
                item.size = len(value)
                archive.addfile(item, io.BytesIO(value))
    return out.getvalue()


def zip_bytes(records):
    out = io.BytesIO()
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", UserWarning)
        with zipfile.ZipFile(out, "w") as archive:
            for name, value in records:
                if value == "link":
                    item = zipfile.ZipInfo(name)
                    item.create_system = 3
                    item.external_attr = (stat.S_IFLNK | 0o777) << 16
                    archive.writestr(item, b"../sentinel.txt")
                else:
                    archive.writestr(name, value)
    return out.getvalue()


class M08Tests(unittest.TestCase):
    def test_matrix_and_fixed_transport(self):
        slots, calls = [], []
        for platform in ("linux", "darwin", "win32"):
            matrix = cases(platform)
            slots.append(len(matrix) * len(m.GROUPS))
            calls.append(sum(len(m.phases(label, g)) for label, _, _ in matrix for g in m.GROUPS))
            for label, _, _ in matrix:
                for group in m.GROUPS:
                    for phase in (*m.phases(label, group), "probe"):
                        name, body = m.script_spec(label, group, phase, platform)
                        self.assertTrue(body.decode("ascii"))
                        self.assertTrue(name.startswith("m08-"))
                        self.assertEqual(m.argv_for(label, Path("/fixed-shell"), name)[0], str(Path("/fixed-shell")))
                        self.assertNotIn(b"ExecutionPolicy", body)
                        self.assertNotIn(b"python", body.lower())
                        if label in m.PS and group == "A2":
                            for marker in (b"Import-Module -Name $module -PassThru",
                                           b"$loaded.Path -ine $module",
                                           b"$loaded.ExportedCommands['Get-FileHash']",
                                           b"-CommandType Cmdlet", b"ImplementingType.FullName",
                                           b"GlobalAssemblyCache", b"Module.ModuleBase"):
                                self.assertIn(marker, body)
                            if phase == "probe":
                                self.assertIn(b"$loaded.Version.ToString()", body)
                            else:
                                self.assertIn(b"& $hashCommand -LiteralPath note.txt -Algorithm SHA256", body)
                            if phase == "missing":
                                self.assertIn(m.PS_MISSING_ID, body)
        self.assertEqual(slots, [2, 4, 6])
        self.assertEqual(calls, [9, 18, 25])
        with self.assertRaises(GuardError):
            m.script_spec("CMD", "A1", "create", "linux")
        with self.assertRaises(GuardError):
            m.script_spec("Bash", "A2", "arbitrary", "linux")
        with self.assertRaises(GuardError):
            m.argv_for("CMD", Path("/fixed-shell"), "m08-a1-arbitrary.cmd")
        with self.assertRaises(GuardError):
            m.argv_for("CMD", Path("/fixed-shell"), "m08-a1-create.sh")

    def test_tar_exact_inventory_and_negative_members(self):
        good = list(m.MEMBERS.items())
        self.assertEqual(m.inspect_archive(tar_bytes(good), "tar"), m.MEMBERS)
        for bad in (
            good[:-1], good + [("demo/note.txt", b"abc")],
            good + [("../escape.txt", b"x")], good + [("/escape.txt", b"x")],
            good + [("demo/../escape.txt", b"x")],
            [good[0], ("demo/note.txt", "link"), good[2]],
            [good[0], ("demo/note.txt", b"abd"), good[2]],
            [good[0], ("demo/note.txt", b"abcd"), good[2]],
            good + [("demo/extra.txt", b"x")],
        ):
            with self.subTest(records=bad), self.assertRaises(GuardError):
                m.inspect_archive(tar_bytes(bad), "tar")
        for data in (b"", b"not a tar", b"x" * (m.MAX_ARCHIVE + 1)):
            with self.assertRaises(GuardError):
                m.inspect_archive(data, "tar")

    def test_zip_exact_inventory_and_negative_members(self):
        good = [("demo/note.txt", m.ABC), ("demo/report.txt", m.MEMBERS["demo/report.txt"])]
        self.assertEqual(m.inspect_archive(zip_bytes(good), "zip"), m.MEMBERS)
        self.assertEqual(m.inspect_archive(zip_bytes([("demo/", b""), *good]), "zip"), m.MEMBERS)
        # Rewrite exact equal-length header names after writing so this
        # synthetic legacy representation is stable even on Windows zipfile.
        legacy = zip_bytes(good).replace(b"demo/", b"demo\\")
        self.assertEqual(m.inspect_archive(legacy, "zip", legacy_ps51=True), m.MEMBERS)
        with self.assertRaises(GuardError):
            m.inspect_archive(legacy, "zip")
        explicit = zip_bytes([("demo/", b""), *good]).replace(b"demo/", b"demo\\")
        self.assertEqual(m.inspect_archive(explicit, "zip", legacy_ps51=True), m.MEMBERS)
        for bad_data in (
            zip_bytes(good).replace(b"demo/note.txt", b"demo\\note.txt"),
            zip_bytes(good + [good[0]]).replace(b"demo/", b"demo\\"),
            legacy.replace(b"demo\\note.txt", b"..\\x\\note.txt"),
            legacy.replace(b"demo\\note.txt", b"C:\\x\\note.txt"),
            legacy.replace(b"demo\\note.txt", b"\\\\x\\xnote.txt"),
            legacy.replace(b"demo\\note.txt", b"Demo\\note.txt"),
            legacy.replace(b"demo\\note.txt", b"demo\\note.tx\x00"),
            legacy.replace(b"demo\\note.txt", b"demo/note.txt", 1),
            zip_bytes([("demo/note.txt", "link"), good[1]]).replace(b"demo/", b"demo\\"),
            zip_bytes([("demo/note.txt", b"abd"), good[1]]).replace(b"demo/", b"demo\\"),
            zip_bytes(good + [("demo/extra.txt", b"x")]).replace(b"demo/", b"demo\\"),
        ):
            with self.subTest(legacy_negative=True), self.assertRaises(GuardError):
                m.inspect_archive(bad_data, "zip", legacy_ps51=True)
        for bad in (
            good[:-1], good + [good[0]], good + [("../escape.txt", b"x")],
            good + [("demo\\note.txt", b"abc")], good + [("Demo/note.txt", b"abc")],
            [("demo/note.txt", "link"), good[1]],
            [("demo/note.txt", b"abd"), good[1]], good + [("demo/extra.txt", b"x")],
        ):
            with self.subTest(records=bad), self.assertRaises(GuardError):
                m.inspect_archive(zip_bytes(bad), "zip")

    def test_digest_oracle_discriminates_native_results(self):
        import hashlib
        good, changed = m.EXPECTED.encode("ascii"), hashlib.sha256(m.CHANGED).hexdigest().encode("ascii")
        for label in m.LABELS:
            def output(value):
                if label == "CMD":
                    return b"localized heading\r\n" + value + b"\r\nlocalized footer\r\n"
                if label in m.POSIX:
                    return value + b"  note.txt\n"
                return value.upper() + b"\r\n"
            self.assertEqual(m.check_digest(label, "digest-good", result(0, output(good))), "digest-matched")
            self.assertEqual(m.check_digest(label, "digest-changed", result(0, output(changed))), "digest-rejected")
            missing = result(2, err=m.PS_MISSING_ID + b"\r\n") if label in m.PS else result(1, err=b"missing")
            self.assertEqual(m.check_digest(label, "missing", missing), "missing-rejected")
            if label in m.PS:
                for wrong in (result(1, err=m.PS_MISSING_ID), result(2, err=b"other error"),
                              result(2, good, m.PS_MISSING_ID), result(2, err=m.PS_MISSING_ID + b"\nextra")):
                    with self.assertRaises(GuardError):
                        m.check_digest(label, "missing", wrong)
                self.assertEqual(m.probe_version(label, "A2", result(0, b"3.1.0.0\r\n")), "3.1.0.0")
                for wrong in (result(31, b"3.1.0.0"), result(0, b"3.1.0.0", b"warning"),
                              result(0, b"version 3.1.0.0"), result(0, b"3.1.0.0\n4.0")):
                    with self.assertRaises(GuardError):
                        m.probe_version(label, "A2", wrong)
            for phase, wrong in (
                ("digest-good", result(0, output(changed))),
                ("digest-changed", result(0, output(good))),
                ("digest-good", result(1, output(good))),
                ("digest-good", result(0, b"no digest")),
                ("digest-good", result(0, output(good) * 2)),
                ("missing", result(0, err=b"missing")),
                ("missing", result(1, output(good))),
                ("missing", result(1)),
            ):
                with self.subTest(label=label, phase=phase), self.assertRaises(GuardError):
                    m.check_digest(label, phase, wrong)
            if label in m.POSIX:
                self.assertEqual(m.check_digest(label, "verify-good", result(0, b"note.txt: OK\n")), "verify-matched")
                self.assertEqual(m.check_digest(label, "verify-changed", result(1, b"note.txt: FAILED\n", b"warning")), "verify-rejected")
                with self.assertRaises(GuardError):
                    m.check_digest(label, "verify-changed", result(0, b"note.txt: OK\n"))
            elif label in m.PS:
                self.assertEqual(m.check_digest(label, "verify-good", result(0, b"MATCH\r\n")), "verify-matched")
                self.assertEqual(m.check_digest(label, "verify-changed", result(2, b"MISMATCH\r\n")), "verify-rejected")
                with self.assertRaises(GuardError):
                    m.check_digest(label, "verify-changed", result(0, b"MATCH\r\n"))
        pairs = b" ".join(good[i:i+2] for i in range(0, 64, 2))
        self.assertEqual(m.digest_line("CMD", b"header\r\n" + pairs + b"\r\nfooter\r\n"), m.EXPECTED)

    def test_exact_tree_state_and_cleanup_guard(self):
        initial = {"note.txt": m.ABC}
        for bad in ({"../escape.txt": False}, {"demo/note.txt": False},
                    {"demo\\note.txt": False}, {"note.txt": 0}):
            with self.subTest(allowlist=bad), self.assertRaises(GuardError):
                m.validate_fixture_plan({}, bad)
        with self.assertRaises(GuardError):
            m.validate_fixture_plan({"demo/note.txt": m.ABC}, {"demo": True, "demo/note.txt": False})
        with m.owned_tree(initial, {"note.txt": False, "demo.tar": False}) as (lab, tree):
            before = tree.expect(initial)
            self.assertEqual(before, tree.expect(initial))
            unexpected = tree.root / "unexpected.txt"
            unexpected.write_bytes(b"fictional")
            try:
                with self.assertRaises(GuardError):
                    tree.snapshot()
            finally:
                unexpected.unlink()
            # Same-length corruption must fail exact-state and prior-state checks.
            note = tree.root / "note.txt"
            note.write_bytes(m.CHANGED)
            with self.assertRaises(GuardError):
                tree.expect(initial)
            with self.assertRaises(GuardError):
                m.same_state(before, tree.snapshot(), mutable_parents=("",))
            note.write_bytes(m.ABC)
            tree.expect(initial)
            self.assertEqual(lab.sentinel.read_bytes(), b"external fictional sentinel\n")
        self.assertFalse(lab.outer.exists())

    def test_false_creation_or_restore_cannot_pass(self):
        initial = {**m.MEMBERS, "fresh": None}
        allowed = {k: v is None for k, v in initial.items()}
        allowed["demo.tar"] = False
        with m.owned_tree(initial, allowed) as (_, tree):
            before = tree.expect(initial)
            with self.assertRaises(GuardError):
                m.same_state(before, tree.snapshot(), mutable_parents=("",), added=("demo.tar",))
            with self.assertRaises(GuardError):
                tree.expect({**initial, "demo.tar": b"fake"})
            m.same_state(before, tree.expect(initial))


    def test_evidence_map_covers_every_variant_without_transferred_credit(self):
        paths, errors = tracked_regular_files(ROOT.resolve(strict=True))
        self.assertEqual(errors, [])
        mapping_path = "docs/specs/command-reference/evidence-map.json"
        catalog_path = "curriculum/command-catalog.json"
        mapping = parse_json(paths[mapping_path].read_bytes().decode("utf-8"))
        catalog = parse_json(paths[catalog_path].read_bytes().decode("utf-8"))
        def blob(path):
            data = paths[path].read_bytes()
            return hashlib.sha1(f"blob {len(data)}\0".encode("ascii") + data).hexdigest()
        self.assertEqual(mapping["catalogBlob"], blob(catalog_path))
        self.assertEqual(mapping["baseline"]["commit"], "2d37762c6d74112c6d29246b352d16b4594b3d04")
        self.assertEqual(mapping["baseline"]["runId"], "47843765700")
        self.assertEqual(mapping["baseline"]["attempt"], 1)
        self.assertEqual(mapping["baseline"]["sourceRunConclusion"], "success")
        variants = [v for record in catalog["records"] for v in record["variants"]]
        self.assertEqual(len(variants), 720)
        self.assertEqual([v["variantId"] for v in variants], [r["variantId"] for r in mapping["records"]])
        self.assertEqual(len({r["variantId"] for r in mapping["records"]}), 720)
        counts = {}
        hashes = {}
        for v, row in zip(variants, mapping["records"]):
            self.assertEqual((row["environment"], row["catalogStatus"], row["syntax"]),
                             (v["environmentId"], v["status"], v["syntax"]))
            self.assertFalse(row["nativeCredit"])
            self.assertEqual(row["candidateEvidence"], "PENDING")
            self.assertIn(str(row["baselineJob"]), mapping["baseline"]["logNonblankLines"])
            counts[row["classification"]] = counts.get(row["classification"], 0) + 1
            for item in row["relatedHarnesses"] + [{"path": h["source"], "blob": h["blob"]}
                                                   for h in row["lexicalHints"]]:
                path = item["path"]
                if path not in hashes:
                    hashes[path] = blob(path)
                self.assertEqual(item["blob"], hashes[path])
            if row["classification"] == "baseline-exact-candidate":
                exact = row["exactBaseline"]
                self.assertEqual(exact["command"], v["syntax"])
                self.assertEqual(exact["blob"], blob(exact["source"]))
                self.assertGreater(exact["baselineNonblankLine"], 0)
                self.assertLessEqual(exact["baselineNonblankLine"],
                    mapping["baseline"]["logNonblankLines"][str(row["baselineJob"])])
            else:
                self.assertIsNone(row["exactBaseline"])
            self.assertEqual("planned" in row, row["classification"] == "planned-gap")
        self.assertEqual(counts, mapping["counts"])
        self.assertEqual(counts, {"related-source-only": 615, "no-exact-variant": 53,
                                  "baseline-exact-candidate": 6, "lexical-hint-only": 22,
                                  "planned-gap": 24})


if __name__ == "__main__":
    unittest.main()
