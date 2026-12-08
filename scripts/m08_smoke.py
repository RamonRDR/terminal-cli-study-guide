"""M08 fixed archive and SHA-256 gap scenarios; no catalog or learner execution."""
from contextlib import contextmanager
import hashlib
import io
import os
from pathlib import Path
import re
import stat
import sys
import tarfile
import zipfile

from scripts.shell_smoke import cases
from scripts.m04_smoke import (
    LABELS, POSIX, PS, Lab, GuardError, bounded, environment, exclusive,
    identity, require, shell_runtime, system_root, verified_executable, plain,
)
from scripts.m05_smoke import work_snapshot
from scripts.m07_smoke import version_of

GROUPS = ("A1", "A2")
A1_PHASES = ("create", "extract", "occupied", "missing-source")
A2_PHASES = ("digest-good", "verify-good", "digest-changed", "verify-changed", "missing")
ABC = b"abc"
CHANGED = b"abd"
EXPECTED = "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad"
CHECKSUM = (EXPECTED + "  note.txt\n").encode("ascii")
MEMBERS = {"demo": None, "demo/note.txt": ABC, "demo/report.txt": b"\x00\xffdemo\n"}
MAX_ARCHIVE = 65536
PS_MISSING_ID = b"FileNotFound,Microsoft.PowerShell.Commands.GetFileHashCommand"


def phases(label, group):
    require(label in LABELS and group in GROUPS, "M08 unknown slot")
    if group == "A1":
        return A1_PHASES
    # certutil computes a digest; the independent oracle compares it.
    return ("digest-good", "digest-changed", "missing") if label == "CMD" else A2_PHASES


def archive_name(label):
    require(label in LABELS, "M08 unknown shell")
    return "demo.zip" if label in PS else "demo.tar"


def zip_member_name(member, legacy_ps51=False):
    """Only exact fixture names; never normalize arbitrary archive paths."""
    raw = member.orig_filename
    canonical = {"demo/": "demo/", "demo/note.txt": "demo/note.txt",
                 "demo/report.txt": "demo/report.txt"}
    legacy = {"demo\\": "demo/", "demo\\note.txt": "demo/note.txt",
              "demo\\report.txt": "demo/report.txt"}
    if raw in canonical:
        name, style = canonical[raw], "slash"
        require(member.filename == name, "M08 ZIP ambiguous member name")
    elif legacy_ps51 and raw in legacy:
        name, style = legacy[raw], "legacy-backslash"
        require(member.filename in (raw, name), "M08 ZIP ambiguous member name")
    else:
        raise GuardError("M08 ZIP ambiguous member name")
    require("\x00" not in raw, "M08 ZIP ambiguous member name")
    return name, style


def inspect_archive(data, kind, *, legacy_ps51=False, report=False):
    """Inspect only bounded self-created bytes. Never extract using Python."""
    require(isinstance(data, bytes) and 0 < len(data) <= MAX_ARCHIVE,
            "M08 archive size")
    require(kind in ("tar", "zip"), "M08 archive format")
    require(not legacy_ps51 or kind == "zip", "M08 legacy ZIP scope")
    seen = {}
    def add(name, directory, size, reader):
        key = name[:-1] if directory and name.endswith("/") else name
        require(key in MEMBERS and key not in seen and
                (MEMBERS[key] is None) == directory,
                "M08 archive member name, type or duplicate")
        expected = MEMBERS[key]
        require(size == (0 if directory else len(expected)), "M08 member size")
        if directory:
            seen[key] = None
        else:
            with reader() as stream:
                value = stream.read(len(expected) + 1)
            require(value == expected, "M08 archive member bytes")
            seen[key] = value
    try:
        if kind == "tar":
            with tarfile.open(fileobj=io.BytesIO(data), mode="r:") as archive:
                for member in archive:
                    require(member.isdir() or member.isreg(), "M08 TAR special or link member")
                    require(not getattr(member, "sparse", None), "M08 sparse member")
                    add(member.name, member.isdir(), member.size,
                        lambda member=member: archive.extractfile(member))
        else:
            with zipfile.ZipFile(io.BytesIO(data)) as archive:
                styles = set()
                for member in archive.infolist():
                    name, style = zip_member_name(member, legacy_ps51)
                    styles.add(style)
                    require(len(styles) == 1, "M08 ZIP mixed member separators")
                    mode = member.external_attr >> 16
                    directory = name.endswith("/")
                    require(stat.S_IFMT(mode) in (0, stat.S_IFDIR if directory else stat.S_IFREG)
                            and not (member.external_attr & 0x400)
                            and not (member.flag_bits & 1), "M08 ZIP special, link or encrypted member")
                    # Opening every entry also checks its local-header name against
                    # the central-directory original name, including directories.
                    if directory:
                        with archive.open(member) as stream:
                            require(stream.read(1) == b"", "M08 ZIP directory data")
                    add(name, directory, member.file_size,
                        lambda member=member: archive.open(member))
                if report and styles:
                    print("M08 ZIP member representation=" + next(iter(styles)), flush=True)
                # ZIP may represent a parent implicitly; exact child names
                # prove the single intended directory, not arbitrary members.
                if "demo" not in seen and set(seen) == set(MEMBERS) - {"demo"}:
                    seen["demo"] = None
    except (OSError, ValueError, EOFError, RuntimeError, tarfile.TarError,
            zipfile.BadZipFile, NotImplementedError) as exc:
        if isinstance(exc, GuardError):
            raise
        raise GuardError("M08 invalid archive") from None
    require(seen == MEMBERS, "M08 archive exact inventory")
    return seen


def digest_line(label, stdout):
    """Parse observed digest, not a fabricated hash or localized banner."""
    require(label in LABELS, "M08 unknown digest shell")
    if label == "CMD":
        # Localized certutil banners are not interpreted. Accept exactly one
        # entire digest line, with optional spaces between byte pairs.
        lines = stdout.splitlines()
        matches = [line.replace(b" ", b"").lower() for line in lines
                   if re.fullmatch(rb"[0-9a-fA-F]{64}|(?:[0-9a-fA-F]{2} ){31}[0-9a-fA-F]{2}",
                                   line.strip())]
        matches = [value.strip() for value in matches]
    elif label in POSIX:
        matches = re.findall(rb"^([0-9a-fA-F]{64}) [ *]note\.txt\r?$", stdout, re.M)
    else:
        matches = re.findall(rb"^([0-9a-fA-F]{64})\r?$", stdout, re.M)
    require(len(matches) == 1, "M08 missing or ambiguous digest")
    return matches[0].lower().decode("ascii")


def check_digest(label, phase, result):
    require(phase in phases(label, "A2"), "M08 unknown digest phase")
    if phase == "missing":
        if label in PS:
            require(result.returncode == 2 and not result.stdout and
                    result.stderr.rstrip(b"\r\n") == PS_MISSING_ID,
                    "M08 PowerShell missing-file identity")
            return "missing-rejected"
        require(result.returncode != 0 and bool(result.stdout or result.stderr),
                "M08 missing file falsely accepted")
        # An error must not present a valid digest for the absent target.
        require(not re.search(rb"(?i)(?<![0-9a-f])[0-9a-f]{64}(?![0-9a-f])",
                              result.stdout.replace(b" ", b"")), "M08 missing file digest fabricated")
        return "missing-rejected"
    changed = phase.endswith("changed")
    independent = hashlib.sha256(CHANGED if changed else ABC).hexdigest()
    require(hashlib.sha256(ABC).hexdigest() == EXPECTED and
            hashlib.sha256(CHANGED).hexdigest() != EXPECTED,
            "M08 fixed digest oracle")
    if phase.startswith("digest-"):
        require(result.returncode == 0 and not result.stderr,
                "M08 digest native status")
        observed = digest_line(label, result.stdout)
        require(observed == independent, "M08 actual digest mismatch")
        require((observed == EXPECTED) == (not changed), "M08 checksum contrast")
        return "digest-rejected" if changed else "digest-matched"
    if label in POSIX:
        expected = b"note.txt: FAILED" if changed else b"note.txt: OK"
        require(result.returncode == (1 if changed else 0) and
                result.stdout.rstrip(b"\r\n") == expected,
                "M08 native checksum contrast")
        require(changed or not result.stderr, "M08 unexpected checksum diagnostic")
    else:
        require(result.returncode == (2 if changed else 0) and not result.stderr and
                result.stdout.rstrip(b"\r\n") == (b"MISMATCH" if changed else b"MATCH"),
                "M08 PowerShell digest predicate")
    return "verify-rejected" if changed else "verify-matched"


def tool_path(label, group, platform_id):
    require(label in LABELS and group in GROUPS and
            label in [item[0] for item in cases(platform_id)], "M08 invalid tool selection")
    if label in POSIX:
        path = "/usr/bin/tar" if group == "A1" else (
            "/usr/bin/shasum" if platform_id == "darwin" else "/usr/bin/sha256sum")
        return verified_executable(path)
    if label == "CMD":
        return verified_executable(system_root() / "System32" /
                                   ("tar.exe" if group == "A1" else "certutil.exe"))
    return None


def module_manifest(executable, group):
    name = "Microsoft.PowerShell.Archive" if group == "A1" else "Microsoft.PowerShell.Utility"
    root = executable.parent / "Modules"
    path = root / name / (name + ".psd1")
    plain(root, directory=True)
    plain(path.parent, directory=True)
    plain(path, single_link=False)
    require(path.resolve(strict=True).is_relative_to(root.resolve(strict=True)),
            "M08 module outside trusted root")
    return path


# Trusted system module manifest is prechecked by module_manifest and environment.
# Explicitly validate its imported identity, exported command and binary origin.
PS_UTILITY_PROVENANCE = r"""$stage = 'import'
try {
  $module = [IO.Path]::GetFullPath($module)
  $loaded = @(Import-Module -Name $module -PassThru -ErrorAction Stop)
  if ($loaded.Count -ne 1) { exit 31 }
  $loaded = $loaded[0]
  $stage = 'manifest'
  $base = Split-Path -Parent $module
  if ($loaded.Name -cne 'Microsoft.PowerShell.Utility' -or
      $loaded.ModuleBase -ine $base -or $loaded.Path -ine $module -or
      $null -eq $loaded.Version) { exit 32 }
  $stage = 'command'
  $hashCommand = $loaded.ExportedCommands['Get-FileHash']
  $matches = @(Get-Command -Name 'Microsoft.PowerShell.Utility\Get-FileHash' -CommandType Cmdlet -ErrorAction Stop)
  if ($matches.Count -ne 1) { exit 33 }
  $resolved = $matches[0]
  if ($null -eq $hashCommand -or $hashCommand.CommandType -ne 'Cmdlet' -or
      $hashCommand.Name -cne 'Get-FileHash' -or
      $hashCommand.ModuleName -cne $loaded.Name -or $resolved.ModuleName -cne $loaded.Name -or
      $hashCommand.ImplementingType -ne $resolved.ImplementingType -or
      $hashCommand.ImplementingType.FullName -cne 'Microsoft.PowerShell.Commands.GetFileHashCommand') { exit 33 }
  $stage = 'binary'
  $assembly = $hashCommand.ImplementingType.Assembly
  if ($assembly.GetName().Name -cne 'Microsoft.PowerShell.Commands.Utility') { exit 34 }
  $assemblyDir = Split-Path -Parent $assembly.Location
  $trusted = $assembly.Location -ieq (Join-Path $PSHOME 'Microsoft.PowerShell.Commands.Utility.dll')
  if ($PSVersionTable.PSEdition -eq 'Desktop') {
    $token = [BitConverter]::ToString($assembly.GetName().GetPublicKeyToken()).Replace('-', '').ToLowerInvariant()
    $trusted = $trusted -or ($assembly.GlobalAssemblyCache -and $token -ceq '31bf3856ad364e35')
  }
  if (-not $trusted -or $null -eq $hashCommand.Module -or $null -eq $resolved.Module -or
      $hashCommand.Module.ModuleBase -ine $resolved.Module.ModuleBase -or
      ($resolved.Module.ModuleBase -ine $base -and $resolved.Module.ModuleBase -ine $assemblyDir)) { exit 34 }
} catch {
  [Console]::Error.WriteLine('M08 utility-stage=' + $stage)
  throw
}
"""


def probe_version(label, group, result):
    if label in PS and group == "A2":
        stages = {31: "import-count", 32: "manifest", 33: "command", 34: "binary"}
        stage = stages.get(result.returncode, "none")
        for value in ("import", "manifest", "command", "binary"):
            if ("M08 utility-stage=" + value).encode("ascii") in result.stderr:
                stage = value
        print(f"M08 utility-probe label={label} status={result.returncode} "
              f"stderr={'nonempty' if result.stderr else 'empty'} stage={stage}", flush=True)
        require(result.returncode == 0 and not result.stderr, "M08 Utility probe status")
        require(re.fullmatch(rb"[0-9]+(?:\.[0-9]+){1,3}\r?\n?", result.stdout) is not None,
                "M08 Utility probe version")
    return version_of(result)


def script_spec(label, group, phase, platform_id):
    require(label in LABELS and group in GROUPS and
            label in [item[0] for item in cases(platform_id)], "M08 unknown script")
    require(phase in (*phases(label, group), "probe"), "M08 unknown phase")
    if label in POSIX:
        prefix = "cd ../data/m08 || exit 9\n"
        tool = "/usr/bin/tar" if group == "A1" else (
            "/usr/bin/shasum" if platform_id == "darwin" else "/usr/bin/sha256sum")
        if phase == "probe":
            body = tool + " --version\n"
        elif group == "A1":
            body = {
                "create": '[ -d demo ] && [ ! -e demo.tar ] && [ ! -L demo.tar ] || exit 2\n' +
                          tool + " -cf demo.tar demo\n",
                "extract": '[ -d fresh ] && [ ! -e fresh/demo ] && [ ! -L fresh/demo ] || exit 2\n' +
                           tool + " -xf demo.tar -C fresh\n",
                "occupied": '[ -d fresh ] && [ ! -e fresh/demo ] && [ ! -L fresh/demo ] || exit 2\n' +
                            tool + " -xf demo.tar -C fresh\n",
                "missing-source": '[ -d demo ] && [ ! -e demo.tar ] && [ ! -L demo.tar ] || exit 2\n' +
                                  tool + " -cf demo.tar demo\n",
            }[phase]
        else:
            alg = " -a 256" if platform_id == "darwin" else ""
            body = tool + alg + (" -c expected.sha256\n" if phase.startswith("verify-") else " note.txt\n")
        suffix = ".sh"
    elif label == "CMD":
        prefix = '@echo off\nsetlocal EnableExtensions DisableDelayedExpansion\nset ERRORLEVEL=\ncd /d ..\\data\\m08\nif errorlevel 1 exit /b 9\n'
        tar = '"%SystemRoot%\\System32\\tar.exe"'
        cert = '"%SystemRoot%\\System32\\certutil.exe"'
        if phase == "probe":
            body = tar + " --version\n" if group == "A1" else "ver\n"
        elif group == "A1":
            body = {
                "create": "if not exist demo\\note.txt exit /b 2\nif exist demo.tar exit /b 2\n" + tar + " -cf demo.tar demo\n",
                "extract": "if not exist fresh exit /b 2\nif exist fresh\\demo exit /b 2\n" + tar + " -xf demo.tar -C fresh\n",
                "occupied": "if not exist fresh exit /b 2\nif exist fresh\\demo exit /b 2\n" + tar + " -xf demo.tar -C fresh\n",
                "missing-source": "if not exist demo\\note.txt exit /b 2\nif exist demo.tar exit /b 2\n" + tar + " -cf demo.tar demo\n",
            }[phase]
        else:
            body = cert + " -hashfile note.txt SHA256\n"
        body += "exit /b %ERRORLEVEL%\n"
        suffix = ".cmd"
    else:
        prefix = ("$ErrorActionPreference = 'Stop'\n$ProgressPreference = 'SilentlyContinue'\n"
                  "$env:PSModulePath = $env:M04_MODULES\n"
                  "Set-Location -LiteralPath '../data/m08'\n")
        module = "Microsoft.PowerShell.Archive" if group == "A1" else "Microsoft.PowerShell.Utility"
        prefix += "$module = Join-Path $env:M04_MODULES '" + module + "/" + module + ".psd1'\n"
        if group == "A2":
            # Utility is a binary-backed manifest; bind the exported CmdletInfo,
            # not a possibly ambiguous unqualified command or guessed version.
            prefix += PS_UTILITY_PROVENANCE
        else:
            prefix += ("Import-Module -Name $module -ErrorAction Stop\n"
                       "foreach ($name in @('Compress-Archive','Expand-Archive')) {\n"
                       "  $resolved = Get-Command -Name $name -ErrorAction Stop\n"
                       "  if ($resolved.ModuleName -cne '" + module + "' -or "
                       "$resolved.Module.ModuleBase -ine (Split-Path -Parent $module)) { exit 9 }\n}\n")
        if phase == "probe":
            body = ("$loaded.Version.ToString()\nexit 0\n" if group == "A2" else
                    "(Get-Module -Name '" + module + "').Version.ToString()\nexit 0\n")
        elif group == "A1":
            create = ("if (-not (Test-Path -LiteralPath demo -PathType Container) -or "
                      "(Test-Path -LiteralPath demo.zip)) { exit 2 }\n"
                      "Compress-Archive -Path demo -DestinationPath demo.zip -ErrorAction Stop\nexit 0\n")
            extract = ("if (-not (Test-Path -LiteralPath fresh -PathType Container) -or "
                       "@(Get-ChildItem -LiteralPath fresh -Force).Count -ne 0) { exit 2 }\n"
                       "Expand-Archive -LiteralPath demo.zip -DestinationPath fresh -ErrorAction Stop\nexit 0\n")
            body = {"create": create, "missing-source": create,
                    "extract": extract, "occupied": extract}[phase]
        else:
            call = "(& $hashCommand -LiteralPath note.txt -Algorithm SHA256 -ErrorAction Stop).Hash"
            if phase == "missing":
                body = ("if (Test-Path -LiteralPath note.txt) { exit 9 }\n"
                        "try { $digest = " + call + " } catch {\n"
                        "  if ($_.FullyQualifiedErrorId -ceq '" + PS_MISSING_ID.decode("ascii") + "') {\n"
                        "    [Console]::Error.WriteLine($_.FullyQualifiedErrorId); exit 2\n"
                        "  }\n  throw\n}\n$digest\nexit 0\n")
            else:
                body = "$digest = " + call + "\n"
                if phase.startswith("verify-"):
                    body += ("if ($digest -ieq '" + EXPECTED + "') { 'MATCH'; exit 0 }\n"
                             "'MISMATCH'; exit 2\n")
                else:
                    body += "$digest\nexit 0\n"
        suffix = ".ps1"
    source = prefix + body
    if label == "CMD":
        source = source.replace("\n", "\r\n")
    return "m08-" + group.lower() + "-" + phase + suffix, source.encode("ascii")


def argv_for(label, executable, name):
    require(label in LABELS, "M08 unknown shell")
    suffix = ".cmd" if label == "CMD" else ".ps1" if label in PS else ".sh"
    allowed = {"m08-" + group.lower() + "-" + phase + suffix
               for group in GROUPS for phase in (*phases(label, group), "probe")}
    require(name in allowed, "M08 invalid script name")
    if label == "CMD":
        return [str(executable), "/d", "/e:on", "/v:off", "/s", "/c", name]
    if label in PS:
        return [str(executable), "-NoProfile", "-NonInteractive", "-File", ".\\" + name]
    return [str(executable), *(["--noprofile", "--norc"] if label == "Bash" else ["-f"]), "./" + name]


FIXED_PATHS = {"note.txt", "expected.sha256", "fresh", "demo.tar", "demo.zip",
               *MEMBERS, *("fresh/" + name for name in MEMBERS)}


def validate_fixture_plan(initial, allowed):
    require(set(allowed) <= FIXED_PATHS and all(type(value) is bool for value in allowed.values()),
            "M08 invalid fixed allowlist")
    for name, directory in allowed.items():
        if "/" in name:
            require(allowed.get(name.rpartition("/")[0]) is True, "M08 missing allowed parent")
    for name, value in initial.items():
        require(name in allowed and allowed[name] == (value is None)
                and (value is None or isinstance(value, bytes) and len(value) <= MAX_ARCHIVE),
                "M08 invalid initial fixture")
        if "/" in name:
            parent = name.rpartition("/")[0]
            require(parent in initial and initial[parent] is None, "M08 missing initial parent")


class Tree:
    """Exact private fixture inventory; no arbitrary path adopted or followed."""
    def __init__(self, lab, initial, allowed):
        validate_fixture_plan(initial, allowed)
        self.lab = lab
        self.root = lab.root / "data" / "m08"
        self.allowed = dict(allowed)
        self.seen = {}
        lab.check()
        require(not any(self.root.parent.iterdir()), "M08 nonempty data root")
        self.root.mkdir()
        self.root_id = identity(self.root, True)
        for key, value in sorted(initial.items(), key=lambda x: (x[0].count("/"), x[0])):
            require(key in self.allowed and self.allowed[key] == (value is None),
                    "M08 invalid fixture")
            if value is None:
                (self.root / key).mkdir()
            else:
                exclusive(self.root / key, value)
        self.expect(initial)

    def snapshot(self):
        for p, expected in self.lab.dirs.items():
            require(identity(p, True) == expected, "M08 ancestor replaced")
        require(identity(self.root, True) == self.root_id, "M08 root replaced")
        require({p.name for p in self.root.parent.iterdir()} == {"m08"}, "M08 data sibling")
        observed = {}
        def visit(path, name, directory):
            current = identity(path, directory)
            info = path.lstat()
            require(self.seen.setdefault(name, current) == current, "M08 entry replaced")
            value = None
            if not directory:
                require(info.st_size <= MAX_ARCHIVE, "M08 fixture bound")
                value = path.read_bytes()
                require(len(value) == info.st_size and identity(path) == current,
                        "M08 fixture changed while read")
            observed[name] = (value, current, info.st_mtime_ns, info.st_ctime_ns,
                              info.st_mode, getattr(info, "st_file_attributes", 0))
            if directory:
                for child in path.iterdir():
                    key = name + "/" + child.name if name else child.name
                    require(key in self.allowed, "M08 unexpected path")
                    visit(child, key, self.allowed[key])
        visit(self.root, "", True)
        self.lab.check()
        return observed

    def expect(self, expected):
        result = self.snapshot()
        require({k: v[0] for k, v in result.items() if k} == expected,
                "M08 exact state mismatch")
        return result


@contextmanager
def owned_tree(initial, allowed):
    validate_fixture_plan(initial, allowed)
    lab = Lab()
    tree = Tree(lab, initial, allowed)
    try:
        yield lab, tree
    finally:
        # Unknown paths/links/replacements prevent unsafe automatic deletion.
        tree.snapshot()
        lab.close()
        require(not lab.outer.exists(), "M08 cleanup incomplete")


def invoke(lab, tree, label, executable, group, phase, platform_id):
    name, content = script_spec(label, group, phase, platform_id)
    lab.check()
    require(name not in lab.files, "M08 duplicate phase script")
    p = lab.work / name
    exclusive(p, content)
    lab.files[name] = (identity(p), content)
    before_work = work_snapshot(lab)
    tree.snapshot()
    parent = dict(os.environ)
    env = environment(lab, label, executable)
    if phase != "probe":
        fingerprint = hashlib.sha256(content).hexdigest()
        print(f"M08 phase-start label={label} group={group} phase={phase} script-sha256={fingerprint}", flush=True)
    result = bounded(argv_for(label, executable, name), lab.work, env, timeout=15)
    require(dict(os.environ) == parent and work_snapshot(lab) == before_work,
            "M08 parent or work mutation")
    tree.snapshot()
    if phase != "probe":
        print(f"M08 native label={label} group={group} phase={phase} status={result.returncode}",
              flush=True)
    return result


def same_state(before, after, mutable_parents=(), added=()):
    require(set(after) == set(before) | set(added), "M08 unexpected inventory transition")
    for name, value in before.items():
        if name in mutable_parents:
            require(after[name][:2] == value[:2] and after[name][4:] == value[4:],
                    "M08 parent identity/type changed")
        else:
            require(after[name] == value, "M08 prior state changed")


def windows_file_version(path):
    """Read the exact trusted binary version resource, not an inferred OS build."""
    import ctypes as c
    from ctypes import wintypes as w
    api = c.WinDLL(str(verified_executable(system_root() / "System32/version.dll")), use_last_error=True)
    api.GetFileVersionInfoSizeW.argtypes = [w.LPCWSTR, c.POINTER(w.DWORD)]
    api.GetFileVersionInfoSizeW.restype = w.DWORD
    api.GetFileVersionInfoW.argtypes = [w.LPCWSTR, w.DWORD, w.DWORD, c.c_void_p]
    api.GetFileVersionInfoW.restype = w.BOOL
    api.VerQueryValueW.argtypes = [c.c_void_p, w.LPCWSTR, c.POINTER(c.c_void_p), c.POINTER(w.UINT)]
    api.VerQueryValueW.restype = w.BOOL
    ignored = w.DWORD()
    size = api.GetFileVersionInfoSizeW(str(path), c.byref(ignored))
    require(0 < size <= 1048576, "M08 binary version resource unavailable")
    data = c.create_string_buffer(size)
    require(api.GetFileVersionInfoW(str(path), 0, size, data), "M08 binary version read")
    value = c.c_void_p()
    length = w.UINT()
    require(api.VerQueryValueW(data, "\\", c.byref(value), c.byref(length))
            and bool(value.value) and length.value >= 52, "M08 binary version record")
    words = c.cast(value, c.POINTER(w.DWORD * 13)).contents
    require(words[0] == 0xFEEF04BD, "M08 binary version signature")
    return ".".join(str(n) for n in (words[2] >> 16, words[2] & 65535,
                                      words[3] >> 16, words[3] & 65535))



# RC10-03: diagnostic only, never substitutes for the original provenance guard.
PS_UTILITY_DIAGNOSTIC = r"""$ErrorActionPreference = 'Stop'
$ProgressPreference = 'SilentlyContinue'
$env:PSModulePath = $env:M04_MODULES
Set-Location -LiteralPath '../data/m08'
$manifest = [IO.Path]::GetFullPath((Join-Path $env:M04_MODULES 'Microsoft.PowerShell.Utility/Microsoft.PowerShell.Utility.psd1'))
$base = Split-Path -Parent $manifest
function Report($key, $value) {
  if ($null -eq $value) { $value = 'null' }
  $v = [string]$value
  if ($v -notmatch '^[A-Za-z0-9_.+,:/ -]{1,180}$') { $v = 'other' }
  [Console]::WriteLine('RC10-D ' + $key + '=' + $v)
}
function PathKind($path) {
  if ([string]::IsNullOrEmpty($path)) { return 'null' }
  if ($path -ieq $manifest) { return 'manifest' }
  if ($path -ieq $base) { return 'manifest-base' }
  if ($path -ieq $PSHOME) { return 'pshome' }
  $prefix = $PSHOME + '\'
  if ($path.StartsWith($prefix, [StringComparison]::OrdinalIgnoreCase)) {
    return 'pshome/' + $path.Substring($prefix.Length).Replace('\','/')
  }
  return 'outside-pshome'
}
function ModuleInfo($key, $m) {
  Report "$key.present" ($null -ne $m)
  if ($null -eq $m) { return }
  Report "$key.name" $m.Name
  Report "$key.type" $m.ModuleType
  Report "$key.base" (PathKind $m.ModuleBase)
  Report "$key.path" (PathKind $m.Path)
  Report "$key.version" $m.Version
  Report "$key.guid" $m.Guid
}
function CommandInfo($key, $c) {
  Report "$key.present" ($null -ne $c)
  if ($null -eq $c) { return }
  Report "$key.name" $c.Name
  Report "$key.type" $c.CommandType
  Report "$key.object" $c.GetType().FullName
  Report "$key.moduleName" $c.ModuleName
  ModuleInfo "$key.module" $c.Module
  if ($c -is [System.Management.Automation.FunctionInfo]) {
    Report "$key.scriptFile" (PathKind $c.ScriptBlock.File)
    Report "$key.astFile" (PathKind $c.ScriptBlock.Ast.Extent.File)
  }
  if ($c -is [System.Management.Automation.CmdletInfo]) {
    $a = $c.ImplementingType.Assembly
    Report "$key.implementingType" $c.ImplementingType.FullName
    Report "$key.assemblyName" ($a.GetName().Name)
    Report "$key.assemblyVersion" ($a.GetName().Version)
    Report "$key.assemblyPath" (PathKind $a.Location)
    Report "$key.assemblyExpected" ($a.Location -ieq (Join-Path $PSHOME 'Microsoft.PowerShell.Commands.Utility.dll'))
    Report "$key.assemblyGac" $a.GlobalAssemblyCache
    $token = [BitConverter]::ToString($a.GetName().GetPublicKeyToken()).Replace('-', '').ToLowerInvariant()
    Report "$key.assemblyToken" $token
    Report "$key.moduleBaseEqualsAssemblyDir" ($null -ne $c.Module -and $c.Module.ModuleBase -ieq (Split-Path -Parent $a.Location))
  }
}
Report 'runtime.version' $PSVersionTable.PSVersion
Report 'runtime.edition' $PSVersionTable.PSEdition
try {
  $items = @(Import-Module -Name $manifest -PassThru -ErrorAction Stop)
  Report 'import.count' $items.Count
  if ($items.Count -ne 1) { exit 31 }
  $m = $items[0]
  ModuleInfo 'loaded' $m
  Report 'guard.nameFailed' ($m.Name -cne 'Microsoft.PowerShell.Utility')
  Report 'guard.baseFailed' ($m.ModuleBase -ine $base)
  Report 'guard.pathFailed' ($m.Path -ine $manifest)
  Report 'guard.versionFailed' ($null -eq $m.Version)
  $nested = @($m.NestedModules)
  Report 'nested.count' $nested.Count
  for ($i = 0; $i -lt [Math]::Min($nested.Count, 8); $i++) {
    ModuleInfo "nested.$i" $nested[$i]
  }
  $c = $m.ExportedCommands['Get-FileHash']
  CommandInfo 'exported' $c
  try {
    $matches = @(Get-Command -Name 'Microsoft.PowerShell.Utility\Get-FileHash' -All -ErrorAction Stop)
    Report 'resolved.count' $matches.Count
    for ($i = 0; $i -lt [Math]::Min($matches.Count, 4); $i++) {
      CommandInfo "resolved.$i" $matches[$i]
    }
    if ($matches.Count -eq 1 -and $null -ne $c) {
      Report 'relation.sameType' ($c.CommandType -eq $matches[0].CommandType)
      if ($c -is [System.Management.Automation.FunctionInfo] -and $matches[0] -is [System.Management.Automation.FunctionInfo]) {
        Report 'relation.sameScriptBlock' ([object]::ReferenceEquals($c.ScriptBlock, $matches[0].ScriptBlock))
        Report 'relation.sameScriptFile' ($c.ScriptBlock.File -ieq $matches[0].ScriptBlock.File)
      }
      if ($c -is [System.Management.Automation.CmdletInfo] -and $matches[0] -is [System.Management.Automation.CmdletInfo]) {
        Report 'relation.sameImplementingType' ($c.ImplementingType -eq $matches[0].ImplementingType)
      }
    }
  } catch { Report 'resolved.errorType' $_.Exception.GetType().FullName }
  try {
    $data = Import-PowerShellDataFile -LiteralPath $manifest -ErrorAction Stop
    Report 'manifest.version' $data.ModuleVersion
    Report 'manifest.guid' $data.GUID
    Report 'manifest.versionMatches' ([string]$data.ModuleVersion -eq [string]$m.Version)
    Report 'manifest.guidMatches' ([string]$data.GUID -ieq [string]$m.Guid)
    Report 'manifest.rootModule' $data.RootModule
    Report 'manifest.moduleToProcess' $data.ModuleToProcess
    Report 'manifest.exportsFunction' (@($data.FunctionsToExport) -contains 'Get-FileHash')
    Report 'manifest.exportsCmdlet' (@($data.CmdletsToExport) -contains 'Get-FileHash')
    Report 'manifest.functionWildcard' (@($data.FunctionsToExport) -contains '*')
    Report 'manifest.cmdletWildcard' (@($data.CmdletsToExport) -contains '*')
    $entries = @($data.NestedModules)
    Report 'manifest.nestedCount' $entries.Count
    for ($i = 0; $i -lt [Math]::Min($entries.Count, 8); $i++) {
      $entry = $entries[$i]
      if ($entry -is [System.Collections.IDictionary]) { $entry = $entry.ModuleName }
      Report "manifest.nested.$i" $entry
    }
  } catch { Report 'manifest.errorType' $_.Exception.GetType().FullName }
  # Fixed absent fixture in private lab; never access learner or user files.
  if ($null -ne $c -and $c.Name -ceq 'Get-FileHash' -and $c.ModuleName -ceq 'Microsoft.PowerShell.Utility' -and
      ($c -is [System.Management.Automation.FunctionInfo] -or $c -is [System.Management.Automation.CmdletInfo]) -and
      -not (Test-Path -LiteralPath note.txt)) {
    try {
      $null = & $c -LiteralPath note.txt -Algorithm SHA256 -ErrorAction Stop
      Report 'missing.outcome' 'unexpected-success'
    } catch {
      Report 'missing.outcome' 'rejected'
      Report 'missing.errorId' $_.FullyQualifiedErrorId
      Report 'missing.errorCategory' $_.CategoryInfo.Category
      Report 'missing.errorType' $_.Exception.GetType().FullName
    }
  } else { Report 'missing.outcome' 'not-run' }
  Report 'diagnostic.completed' $true
} catch {
  Report 'diagnostic.errorType' $_.Exception.GetType().FullName
  exit 39
}
"""


def utility_diagnostic(label, executable):
    """Separate bounded probe; no A2 native credit."""
    import base64
    require(label in PS, "RC10 diagnostic shell")
    module_manifest(executable, "A2")
    encoded = base64.b64encode(PS_UTILITY_DIAGNOSTIC.encode("utf-16-le")).decode("ascii")
    with owned_tree({}, {}) as (lab, tree):
        before = tree.expect({})
        before_work = work_snapshot(lab)
        parent = dict(os.environ)
        result = bounded([str(executable), "-NoProfile", "-NonInteractive",
                          "-EncodedCommand", encoded], lab.work,
                         environment(lab, label, executable), timeout=15)
        require(dict(os.environ) == parent and work_snapshot(lab) == before_work,
                "RC10 diagnostic parent or work mutation")
        same_state(before, tree.expect({}))
    lines = result.stdout.splitlines()
    require(len(lines) <= 220, "RC10 diagnostic record count")
    for line in lines:
        require(re.fullmatch(rb"RC10-D [A-Za-z0-9.]{1,80}=[A-Za-z0-9_.+,:/ -]{1,180}", line)
                is not None, "RC10 diagnostic record format")
    for line in lines:
        print("M08 diagnostic label=" + label + " " + line.decode("ascii"), flush=True)
    print(f"M08 diagnostic label={label} status={result.returncode} "
          f"stderr={'nonempty' if result.stderr else 'empty'} native-credit=none", flush=True)


def probe(label, executable, group, platform_id):
    tool = tool_path(label, group, platform_id)
    if tool is None:
        module_manifest(executable, group)
    with owned_tree({}, {}) as (lab, tree):
        before = tree.expect({})
        result = invoke(lab, tree, label, executable, group, "probe", platform_id)
        if label in PS and group == "A2" and (result.returncode != 0 or result.stderr):
            try:
                utility_diagnostic(label, executable)
            except Exception as exc:
                print(f"M08 diagnostic label={label} HOLD {type(exc).__name__} native-credit=none", flush=True)
        version = probe_version(label, group, result)
        same_state(before, tree.expect({}))
    # CMD certutil has no portable --version; read its own version resource
    # and binary fingerprint. The separate ver probe records the host build.
    if label == "CMD" and group == "A2":
        require(tool is not None, "M08 certutil missing")
        digest = hashlib.sha256()
        with tool.open("rb") as stream:
            for block in iter(lambda: stream.read(65536), b""):
                digest.update(block)
        detail = ("version=" + windows_file_version(tool) + " host-build=" + version
                  + " binary-sha256=" + digest.hexdigest())
    else:
        detail = "version=" + version
    resolved = tool.name if tool is not None else (
        "Microsoft.PowerShell.Archive" if group == "A1" else "Microsoft.PowerShell.Utility")
    print(f"M08 tool label={label} group={group} resolved={resolved} {detail}", flush=True)


def a1(label, executable, platform_id):
    archive = archive_name(label)
    kind = "zip" if label in PS else "tar"
    initial = {**MEMBERS, "fresh": None}
    restored = {"fresh/" + k: v for k, v in MEMBERS.items()}
    allowed = {k: v is None for k, v in {**initial, **restored, archive: b""}.items()}
    with owned_tree(initial, allowed) as (lab, tree):
        before = tree.expect(initial)
        result = invoke(lab, tree, label, executable, "A1", "create", platform_id)
        require(result.returncode == 0 and not result.stderr, "M08 archive create status")
        after = tree.snapshot()
        require(archive in after, "M08 archive absent")
        data = after[archive][0]
        members = inspect_archive(data, kind, legacy_ps51=(label == "Windows PowerShell"),
                                  report=True)
        print(f"M08 archive label={label} format={kind} members={len(members)} "
              f"files=2 bytes={sum(len(v) for v in members.values() if v is not None)} "
              f"archive-sha256={hashlib.sha256(data).hexdigest()}", flush=True)
        current = {**initial, archive: data}
        same_state(before, tree.expect(current), mutable_parents=("",), added=(archive,))
        # Exact member types, paths, sizes and bytes are checked before
        # native extraction; fresh is verified empty by exact state.
        before = tree.expect(current)
        inspect_archive(before[archive][0], kind, legacy_ps51=(label == "Windows PowerShell"))
        result = invoke(lab, tree, label, executable, "A1", "extract", platform_id)
        require(result.returncode == 0 and not result.stderr, "M08 archive extract status")
        current.update(restored)
        same_state(before, tree.expect(current), mutable_parents=("fresh",),
                   added=tuple(restored))
        before = tree.expect(current)
        result = invoke(lab, tree, label, executable, "A1", "occupied", platform_id)
        require(result.returncode == 2 and not result.stdout and not result.stderr,
                "M08 occupied destination not rejected")
        same_state(before, tree.expect(current))
    with owned_tree({"fresh": None}, allowed) as (lab, tree):
        before = tree.expect({"fresh": None})
        result = invoke(lab, tree, label, executable, "A1", "missing-source", platform_id)
        require(result.returncode == 2 and not result.stdout and not result.stderr,
                "M08 missing source not rejected")
        same_state(before, tree.expect({"fresh": None}))
    print(f"M08 {label} A1 evidence=actual-archive,exact-members-bytes,preflight,"
          "native-extract,occupied-missing-rejected,source-sentinel-unchanged,cleanup", flush=True)


def a2(label, executable, platform_id):
    allowed = {"note.txt": False, "expected.sha256": False}
    for kind, data in (("good", ABC), ("changed", CHANGED), ("missing", None)):
        initial = {"expected.sha256": CHECKSUM}
        if data is not None:
            initial["note.txt"] = data
        group = ("missing",) if data is None else (
            ("digest-" + kind,) if label == "CMD" else ("digest-" + kind, "verify-" + kind))
        with owned_tree(initial, allowed) as (lab, tree):
            for phase in group:
                before = tree.expect(initial)
                result = invoke(lab, tree, label, executable, "A2", phase, platform_id)
                outcome = check_digest(label, phase, result)
                same_state(before, tree.expect(initial))
                if phase.startswith("digest-"):
                    print(f"M08 digest label={label} phase={phase} observed={digest_line(label, result.stdout)} "
                          f"expected={EXPECTED}", flush=True)
                print(f"M08 oracle label={label} group=A2 phase={phase} outcome={outcome}", flush=True)
    mode = "independent-comparison" if label == "CMD" else "native-verification"
    print(f"M08 {label} A2 evidence=observed-sha256,known-bytes,same-size-change,"
          f"missing-rejected,{mode},source-sentinel-unchanged,cleanup", flush=True)


def run():
    matrix = cases(sys.platform)
    planned = len(matrix) * len(GROUPS)
    planned_calls = sum(len(phases(label, g)) for label, _, _ in matrix for g in GROUPS)
    verified = failed = 0
    for label, _, version_args in matrix:
        try:
            executable = shell_runtime(label)
            with owned_tree({}, {}) as (lab, tree):
                result = bounded([str(executable), *version_args[1:]], lab.work,
                                 environment(lab, label, executable), timeout=10)
                version = version_of(result)
                tree.expect({})
            print(f"M08 runtime label={label} version={version} executable=trusted-resolved", flush=True)
        except Exception:
            print(f"M08 {label}: HOLD runtime", flush=True)
            failed += len(GROUPS)
            continue
        for group in GROUPS:
            print(f"M08 {label} {group}: START", flush=True)
            try:
                probe(label, executable, group, sys.platform)
                (a1 if group == "A1" else a2)(label, executable, sys.platform)
            except Exception as exc:
                # GuardError categories are fixed, never raw command output.
                reason = str(exc) if isinstance(exc, GuardError) else type(exc).__name__
                print(f"M08 {label} {group}: HOLD {reason}", flush=True)
                failed += 1
            else:
                verified += 1
                print(f"M08 {label} {group}: VERIFIED", flush=True)
    print(f"M08 summary: planned={planned}; planned_calls={planned_calls}; "
          f"verified={verified}; failed_or_hold={failed}", flush=True)
    return verified == planned and failed == 0


if __name__ == "__main__":
    raise SystemExit(0 if run() else 1)
