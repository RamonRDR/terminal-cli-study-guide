"""Synthetic M08 structural/oracle contrasts; no native CI credit."""
import base64
import hashlib
import io
from pathlib import Path
import stat
import subprocess
import sys
import tarfile
import unittest
import warnings
import zipfile

from scripts import m08_smoke as m
from scripts import m08_exact_ps as exact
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
                                           b"ModulePath = [string]$loaded.Path",
                                           b"$loaded.ExportedCommands['Get-FileHash']",
                                           b"Get-Command -Name", b"ImplementingType.FullName",
                                           b"GlobalAssemblyCache", b"Module.ModuleBase",
                                           b"Test-UtilityEvidence", b"ScriptBlock.Ast.Extent.File"):
                                self.assertIn(marker, body)
                            if phase == "probe":
                                self.assertIn(b"$loaded.Version.ToString()", body)
                            else:
                                self.assertIn(b"& $hashCommand -LiteralPath note.txt -Algorithm SHA256", body)
                            if phase == "missing":
                                for field in m.PS_MISSING[label]:
                                    self.assertIn(field.encode("ascii"), body)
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
            missing = result(2, err=m.missing_record(label) + b"\r\n") if label in m.PS else result(1, err=b"missing")
            self.assertEqual(m.check_digest(label, "missing", missing), "missing-rejected")
            if label in m.PS:
                record = m.missing_record(label)
                for wrong in (result(1, err=record + b"\n"), result(2, err=b"other error"),
                              result(2, good, record + b"\n"), result(2, err=record + b"\nextra")):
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

    def test_ps_missing_oracle_runtime_specific(self):
        expected = {
            "Windows PowerShell": b"PathNotFound,Microsoft.PowerShell.Commands.ResolvePathCommand|ObjectNotFound|System.Management.Automation.ItemNotFoundException",
            "PowerShell 7": b"FileNotFound,Microsoft.PowerShell.Commands.GetFileHashCommand|ObjectNotFound|System.IO.FileNotFoundException",
        }
        for label, record in expected.items():
            other = next(v for k, v in expected.items() if k != label)
            self.assertEqual(m.missing_record(label), record)
            for ending in (b"\n", b"\r\n"):
                self.assertEqual(m.check_digest(label, "missing", result(2, err=record + ending)), "missing-rejected")
            fields = record.split(b"|")
            for index in range(3):
                wrong = fields[:]
                wrong[index] = b"unrelated"
                with self.assertRaises(GuardError):
                    m.check_digest(label, "missing", result(2, err=b"|".join(wrong) + b"\n"))
            for wrong in (other + b"\n", record, record + b"\n\n"):
                with self.assertRaises(GuardError):
                    m.check_digest(label, "missing", result(2, err=wrong))
        with self.assertRaises(GuardError):
            m.missing_record("CMD")

    def test_ps_utility_preflight_exact_implementation(self):
        for label in m.PS:
            with m.owned_tree({}, {}) as (lab, tree):
                # Fake installed layout only; no system path mutations.
                # Use a separate temporary directory owned by this test for
                # fake runtime files; do not modify the lab allowlist.
                import tempfile
                with tempfile.TemporaryDirectory() as tmp:
                    root = Path(tmp).resolve(strict=True)
                    exe = root / "shell.exe"
                    exe.write_bytes(b"fictional")
                    manifest = root / "Modules" / "Microsoft.PowerShell.Utility" / "Microsoft.PowerShell.Utility.psd1"
                    manifest.parent.mkdir(parents=True)
                    manifest.write_bytes(b"fictional")
                    implementation = (manifest.with_suffix(".psm1") if label == "Windows PowerShell"
                                      else root / "Microsoft.PowerShell.Commands.Utility.dll")
                    with self.assertRaises(FileNotFoundError) as missing:
                        m.utility_preflight(label, exe)
                    self.assertIs(type(missing.exception), FileNotFoundError)
                    self.assertEqual(Path(missing.exception.filename), implementation)
                    implementation.mkdir()
                    with self.assertRaisesRegex(RuntimeError, r"^unsafe fixture type or alias$") as rejected:
                        m.utility_preflight(label, exe)
                    self.assertIs(type(rejected.exception), RuntimeError)
                    self.assertEqual(str(rejected.exception), "unsafe fixture type or alias")
                    implementation.rmdir()
                    implementation.write_bytes(b"fictional")
                    self.assertEqual(m.utility_preflight(label, exe), implementation)
                tree.expect({})

    def test_ps_utility_contract_native_comparator(self):
        # The comparison routine is shared with the actual production guard.
        # Run synthetic metadata contrasts in both real Windows engines.
        # POSIX performs no PowerShell execution and earns no native credit.
        if sys.platform != "win32":
            return
        source = m.PS_UTILITY_CONTRACT + r"""$ErrorActionPreference = 'Stop'
$env:PSModulePath = $env:M04_MODULES
$manifest = [IO.Path]::Combine($PSHOME, 'Modules\Microsoft.PowerShell.Utility\Microsoft.PowerShell.Utility.psd1')
$count = 0
foreach ($edition in @('Desktop','Core')) {
  $contracts = Get-UtilityContract $edition $PSHOME $manifest
  foreach ($group in @('Manifest','Command','Origin')) {
    $expected = $contracts[$group]
    if (-not (Test-UtilityEvidence ($expected.Clone()) $expected)) { exit 61 }
    $count++
    foreach ($key in $expected.Keys) {
      $bad = $expected.Clone()
      $value = $expected[$key]
      if ($value -is [bool]) { $bad[$key] = -not $value }
      elseif ($value -is [int]) { $bad[$key] = $value + 1 }
      else { $bad[$key] = 'different-value' }
      if (Test-UtilityEvidence $bad $expected) { exit 62 }
      $count++
      $bad = $expected.Clone()
      $bad.Remove($key)
      if (Test-UtilityEvidence $bad $expected) { exit 63 }
      $count++
      $bad = $expected.Clone()
      $bad[$key] = $null
      if (Test-UtilityEvidence $bad $expected) { exit 64 }
      $count++
      $bad = $expected.Clone()
      $bad[$key] = @($value)
      if (Test-UtilityEvidence $bad $expected) { exit 65 }
      $count++
    }
    $bad = $expected.Clone()
    $bad['UnexpectedField'] = $true
    if (Test-UtilityEvidence $bad $expected) { exit 66 }
    $count++
  }
}
[Console]::WriteLine('RC10-COMPARATOR=' + $count)
"""
        encoded = base64.b64encode(source.encode("utf-16-le")).decode("ascii")
        for label in m.PS:
            executable = m.shell_runtime(label)
            with m.owned_tree({}, {}) as (lab, tree):
                before = tree.expect({})
                outcome = m.bounded([str(executable), "-NoProfile", "-NonInteractive",
                                     "-EncodedCommand", encoded], lab.work,
                                    m.environment(lab, label, executable), timeout=15)
                self.assertEqual(outcome.returncode, 0)
                self.assertEqual(outcome.stderr, b"")
                self.assertEqual(outcome.stdout.rstrip(b"\r\n"), b"RC10-COMPARATOR=400")
                m.same_state(before, tree.expect({}))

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


    def test_exact_ps_fixed_source_and_oracle(self):
        # Test the literal source contract and output oracle on every runner.
        expected_commands = {
            "(Get-FileHash -LiteralPath note.txt -Algorithm SHA256).Hash",
            "(Get-FileHash -LiteralPath note.txt -Algorithm SHA256).Hash -ieq "
            "'ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad'",
        }
        paths, errors = tracked_regular_files(ROOT.resolve(strict=True))
        self.assertEqual(errors, [])
        catalog = parse_json(paths["curriculum/command-catalog.json"].read_bytes().decode("utf-8"))
        claims = [v for record in catalog["records"] for v in record["variants"]
                  if record["intentId"] in ("m08.archive-integrity.compute-sha256",
                                            "m08.archive-integrity.verify-sha256")
                  and v["environmentId"] in ("windows-powershell-5.1", "windows-powershell-7")]
        self.assertEqual(len(claims), 4)
        self.assertEqual({v["syntax"] for v in claims}, expected_commands)
        for label, version, module, command in (
                ("Windows PowerShell", "5.1.26100.33822", "3.1.0.0", "FunctionInfo"),
                ("PowerShell 7", "7.6.10", "7.0.0.0", "CmdletInfo")):
            content = exact.script(label)
            self.assertIn(m.PS_UTILITY_PROVENANCE.encode("ascii"), content)
            self.assertIn(b"Get-Command -Name Get-FileHash -All", content)
            self.assertIn(("$digest = " + exact.DIGEST_EXPRESSION + "\n").encode("ascii"), content)
            self.assertIn(("$comparison = " + exact.VERIFY_EXPRESSION + "\n").encode("ascii"), content)
            self.assertEqual(content.splitlines().count(b"Assert-M08ExactResolution"), 3)
            self.assertNotIn(b"ExecutionPolicy", content)
            for fixture, digest, boolean in (("abc", exact.EXPECTED, "True"),
                                             ("abd", exact.CHANGED, "False")):
                header = f"runtime={version} utility={module} command={command}"
                lines = [header, f"digest-type=System.String value={digest.upper()}",
                         f"verify-type=System.Boolean value={boolean}"]
                good = ("\r\n".join(lines) + "\r\n").encode("ascii")
                self.assertEqual(exact.check_result(label, fixture, result(0, good)),
                                 (version, module, command, digest, boolean))
                self.assertEqual(exact.check_result(label, fixture, result(0, good.replace(b"\r\n", b"\n"))),
                                 (version, module, command, digest, boolean))
                bad_outputs = (
                    good.replace(b"System.String", b"System.Object"),
                    good.replace(b"System.Boolean", b"System.String"),
                    good.replace(digest.upper().encode("ascii"), b"0" * 64),
                    good.replace(boolean.encode("ascii"), b"False" if boolean == "True" else b"True"),
                    good.replace(command.encode("ascii"), b"AliasInfo"),
                    good.replace(module.encode("ascii"), b"9.9.9.9"),
                    good.replace(version.encode("ascii"), b"4.0.0"),
                    good + b"extra\n", good.rstrip(b"\r\n"), b"",
                )
                for bad in bad_outputs:
                    with self.assertRaises(GuardError):
                        exact.check_result(label, fixture, result(0, bad))
                for bad in (result(2, good), result(0, good, b"error")):
                    with self.assertRaises(GuardError):
                        exact.check_result(label, fixture, bad)
        with self.assertRaises(GuardError):
            exact.script("CMD")
        with self.assertRaises(GuardError):
            exact.check_result("Windows PowerShell", "arbitrary", result(0))

    def test_exact_ps_resolution_source_and_four_case_fail_closed(self):
        from unittest.mock import patch
        from contextlib import redirect_stdout
        desktop, core = exact.LABELS
        source = exact.script(desktop)
        self.assertIn(exact.DESKTOP_BINDING.encode("ascii"), source)
        self.assertIn(exact.DESKTOP_RESOLUTION.encode("ascii"), source)
        self.assertEqual(hashlib.sha256(exact.script(core)).hexdigest(),
                         "bc8895b36f48f906fd45891c8c74df3437203b430234ca3483e43754eb448c30")
        self.assertNotIn(b"Test-M08DesktopBinding", exact.script(core))
        for label in exact.LABELS:
            content = exact.script(label)
            for guard in (b"exit 31", b"exit 32", b"exit 33", b"exit 34", b"exit 71",
                          b"exit 72", b"throw 'M08 exact resolution count'"):
                self.assertIn(guard, content)
            self.assertNotIn(b"D01 ", content)
            self.assertNotIn(b"D02 ", content)
            self.assertEqual(content.splitlines().count(b"Assert-M08ExactResolution"), 3)
        self.assertIn(b"$candidate -isnot [System.Management.Automation.FunctionInfo]", source)
        self.assertIn(b"[object]::ReferenceEquals($candidate.ScriptBlock, $export.ScriptBlock)", source)
        self.assertIn(b"Test-M08DesktopBinding $candidate $hashCommand $loaded $script[0] $contract", source)
        cases = [(label, fixture) for label in exact.LABELS for fixture in ("abc", "abd")]
        observations = [("observation", i) for i in range(4)]
        with patch.object(exact.sys, "platform", "win32"), \
                patch.object(exact, "run_case", side_effect=observations) as runner, \
                redirect_stdout(io.StringIO()) as output:
            self.assertEqual(exact.run(), observations)
        self.assertEqual([call.args for call in runner.call_args_list], cases)
        self.assertIn("processes=4 expressions=8 native-credit=none", output.getvalue())
        for failed in range(4):
            bad = list(observations)
            bad[failed] = GuardError("M08 cleanup incomplete")
            with patch.object(exact.sys, "platform", "win32"), \
                    patch.object(exact, "run_case", side_effect=bad) as runner, \
                    redirect_stdout(io.StringIO()) as output:
                with self.assertRaisesRegex(GuardError, "^M08 exact process count$"):
                    exact.run()
            self.assertEqual([call.args for call in runner.call_args_list], cases)
            self.assertNotIn("processes=4 expressions=8", output.getvalue())
            self.assertNotIn("cleanup incomplete", output.getvalue())

    def test_exact_ps_desktop_binding_native_comparator(self):
        # Fixed fictional metadata, not discovery or invocation of any command.
        # The same production binding function is executed in Desktop.
        if sys.platform != "win32":
            return
        source = m.PS_UTILITY_CONTRACT + exact.DESKTOP_BINDING + r"""$ErrorActionPreference = 'Stop'
$env:PSModulePath = $env:M04_MODULES
$manifestPath = [IO.Path]::Combine($PSHOME, 'Modules\Microsoft.PowerShell.Utility\Microsoft.PowerShell.Utility.psd1')
$scriptPath = [IO.Path]::ChangeExtension($manifestPath, '.psm1')
$contract = Get-UtilityContract 'Desktop' $PSHOME $manifestPath
function New-M08BindingFixture {
  $manifest = @{
    Name='Microsoft.PowerShell.Utility'; ModuleType='Manifest'; Path=$manifestPath
    ModuleBase=$PSHOME; Version=[version]'3.1.0.0'; Guid=[guid]'1da87e53-152b-403e-98dc-74d7b4d63d59'
  }
  $nested = @{
    Name='Microsoft.PowerShell.Utility'; ModuleType='Script'; Path=$scriptPath
    ModuleBase=$PSHOME; Version=[version]'0.0'; Guid=[guid]'00000000-0000-0000-0000-000000000000'
  }
  $block = @{File=$scriptPath; Ast=@{Extent=@{File=$scriptPath}}}
  $candidate = @{Name='Get-FileHash'; CommandType='Function'; ModuleName='Microsoft.PowerShell.Utility'
    Module=$manifest.Clone(); ScriptBlock=$block}
  $export = @{Name='Get-FileHash'; CommandType='Function'; ModuleName='Microsoft.PowerShell.Utility'
    Module=$nested.Clone(); ScriptBlock=$block}
  return @{Candidate=$candidate; Export=$export; Manifest=$manifest; Nested=$nested}
}
function Test-M08Fixture($f) {
  return (Test-M08DesktopBinding $f.Candidate $f.Export $f.Manifest $f.Nested $contract)
}
$count = 0
$f = New-M08BindingFixture
if (-not (Test-M08Fixture $f)) { exit 81 }
$count++
foreach ($role in @('Candidate','Export','Manifest','Nested')) {
  foreach ($field in @('Name','ModuleType','Path','ModuleBase','Version','Guid')) {
    $f = New-M08BindingFixture
    $target = if ($role -in @('Candidate','Export')) { $f[$role].Module } else { $f[$role] }
    $target[$field] = 'wrong-value'
    if (Test-M08Fixture $f) { exit 82 }
    $count++
  }
}
foreach ($role in @('Candidate','Export')) {
  foreach ($field in @('Name','ModuleName','CommandType')) {
    $f = New-M08BindingFixture
    $f[$role][$field] = 'wrong-value'
    if (Test-M08Fixture $f) { exit 83 }
    $count++
  }
  $f = New-M08BindingFixture
  $f[$role].Module = $null
  if (Test-M08Fixture $f) { exit 84 }
  $count++
}
$f = New-M08BindingFixture
$f.Candidate.ScriptBlock = $f.Export.ScriptBlock.Clone()
if (Test-M08Fixture $f) { exit 85 }
$count++
$f = New-M08BindingFixture
$f.Candidate.ScriptBlock.File = 'wrong-file'
if (Test-M08Fixture $f) { exit 86 }
$count++
$f = New-M08BindingFixture
$f.Candidate.ScriptBlock.Ast.Extent.File = 'wrong-file'
if (Test-M08Fixture $f) { exit 87 }
$count++
$f = New-M08BindingFixture
$f.Candidate.Module = $f.Nested.Clone()
if (Test-M08Fixture $f) { exit 88 }
$count++
$f = New-M08BindingFixture
$f.Export.Module = $f.Manifest.Clone()
if (Test-M08Fixture $f) { exit 89 }
$count++
[Console]::WriteLine('C01-DESKTOP-COMPARATOR=' + $count)
"""
        encoded = base64.b64encode(source.encode("utf-16-le")).decode("ascii")
        label = exact.LABELS[0]
        executable = m.shell_runtime(label)
        with m.owned_tree({}, {}) as (lab, tree):
            before = tree.expect({})
            before_work = m.work_snapshot(lab)
            outcome = m.bounded([str(executable), "-NoProfile", "-NonInteractive",
                                 "-EncodedCommand", encoded], lab.work,
                                m.environment(lab, label, executable), timeout=15)
            self.assertEqual(outcome.returncode, 0)
            self.assertEqual(outcome.stderr, b"")
            self.assertEqual(outcome.stdout.rstrip(b"\r\n"), b"C01-DESKTOP-COMPARATOR=38")
            self.assertEqual(m.work_snapshot(lab), before_work)
            m.same_state(before, tree.expect({}))
        print("C01-DESKTOP-COMPARATOR=38 source-sentinel=unchanged cleanup=verified native-credit=none",
              flush=True)

    def test_exact_ps_supplemental_native(self):
        if sys.platform != "win32":
            print("M08-EXACT not-applicable POSIX native-credit=none", flush=True)
            return
        observed = exact.run()
        self.assertEqual(len(observed), 4)
        self.assertEqual([(item[2], item[3], item[4]) for item in observed], [
            ("FunctionInfo", exact.EXPECTED, "True"),
            ("FunctionInfo", exact.CHANGED, "False"),
            ("CmdletInfo", exact.EXPECTED, "True"),
            ("CmdletInfo", exact.CHANGED, "False"),
        ])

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
        decisions = {"PENDING": 0, "VERIFIED": 0, "HOLD": 0}
        for v, row in zip(variants, mapping["records"]):
            self.assertEqual((row["environment"], row["catalogStatus"], row["syntax"]),
                             (v["environmentId"], v["status"], v["syntax"]))
            if row["classification"] == "planned-gap":
                literal = (v["environmentId"] in ("windows-powershell-5.1", "windows-powershell-7")
                           and v["variantId"].startswith(("m08.archive-integrity.compute-sha256.",
                                                           "m08.archive-integrity.verify-sha256.")))
                decision = "VERIFIED"
                self.assertIs(row["nativeCredit"], True)
                self.assertEqual(v["status"], "native-verified")
                self.assertEqual(row["adjudication"]["decision"], decision)
                if literal:
                    self.assertEqual(row["adjudication"]["harnessBlob"], blob("scripts/m08_exact_ps.py"))
                    self.assertEqual(row["historicalA2"]["harnessBlob"], blob("scripts/m08_smoke.py"))
                    self.assertEqual(row["historicalA2"]["decision"], "HOLD")
                else:
                    self.assertNotIn("historicalA2", row)
                    self.assertEqual(row["adjudication"]["harnessBlob"], blob("scripts/m08_smoke.py"))
            else:
                decision = "PENDING"
                self.assertIs(row["nativeCredit"], False)
                self.assertNotIn("adjudication", row)
                self.assertNotEqual(v["status"], "native-verified")
            self.assertEqual(row["candidateEvidence"], decision)
            decisions[decision] += 1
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
        self.assertEqual(decisions, {"PENDING": 696, "VERIFIED": 24, "HOLD": 0})
        self.assertEqual(counts, mapping["counts"])
        self.assertEqual(counts, {"related-source-only": 615, "no-exact-variant": 53,
                                  "baseline-exact-candidate": 6, "lexical-hint-only": 22,
                                  "planned-gap": 24})


if __name__ == "__main__":
    unittest.main()
