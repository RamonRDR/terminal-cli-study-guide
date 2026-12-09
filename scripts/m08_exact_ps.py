"""Fixed supplemental Windows evidence for four M08 catalog HOLD cells.

This module never reads or executes catalog text. The four child processes
and eight direct expression evaluations are separate from M08 native slots.
"""
import hashlib
import os
import re
import sys

from scripts import m08_smoke as m

LABELS = ("Windows PowerShell", "PowerShell 7")
FIXTURES = {"abc": b"abc", "abd": b"abd"}
EXPECTED = "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad"
CHANGED = "a52d159f262b2c6ddb724a61840befc36eb30c88877a4030b65cbe86298449c9"
SCRIPT_NAME = "m08-exact-ps.ps1"

# Fixed literal teaching expressions, independent of the catalog at runtime.
DIGEST_EXPRESSION = "(Get-FileHash -LiteralPath note.txt -Algorithm SHA256).Hash"
VERIFY_EXPRESSION = DIGEST_EXPRESSION + " -ieq '" + EXPECTED + "'"

# A qualified export alone does not establish unqualified resolution. Recheck
# immediately before each literal expression (and afterwards); fail closed
# on aliases, additional matches, different module or implementation.
EXACT_RESOLUTION = r"""function Assert-M08ExactResolution {
  $direct = @(Get-Command -Name Get-FileHash -All -ErrorAction Stop)
  if ($direct.Count -ne 1) { throw 'M08 exact resolution count' }
  $candidate = $direct[0]
  if ($null -eq $candidate.Module -or
      $candidate.Name -cne $hashCommand.Name -or
      $candidate.GetType() -ne $hashCommand.GetType() -or
      $candidate.CommandType -ne $hashCommand.CommandType -or
      $candidate.ModuleName -cne $hashCommand.ModuleName -or
      $candidate.Module.Name -cne $hashCommand.Module.Name -or
      $candidate.Module.ModuleType -ne $hashCommand.Module.ModuleType -or
      $candidate.Module.Path -ine $hashCommand.Module.Path -or
      $candidate.Module.ModuleBase -ine $hashCommand.Module.ModuleBase -or
      $candidate.Module.Version -ne $hashCommand.Module.Version -or
      $candidate.Module.Guid -ne $hashCommand.Module.Guid) {
    throw 'M08 exact resolution identity'
  }
  if ($desktop) {
    if ($candidate -isnot [System.Management.Automation.FunctionInfo] -or
        -not [object]::ReferenceEquals($candidate.ScriptBlock, $hashCommand.ScriptBlock) -or
        $candidate.ScriptBlock.File -ine $hashCommand.ScriptBlock.File -or
        $candidate.ScriptBlock.Ast.Extent.File -ine $hashCommand.ScriptBlock.Ast.Extent.File) {
      throw 'M08 exact function origin'
    }
  } elseif ($candidate -isnot [System.Management.Automation.CmdletInfo] -or
            $candidate.ImplementingType -ne $hashCommand.ImplementingType) {
    throw 'M08 exact cmdlet origin'
  }
}
"""


def script(label):
    m.require(label in LABELS, "M08 exact unsupported shell")
    edition = "Desktop" if label == LABELS[0] else "Core"
    prefix = (
        "$ErrorActionPreference = 'Stop'\n$ProgressPreference = 'SilentlyContinue'\n"
        "$env:PSModulePath = $env:M04_MODULES\n"
        "Set-Location -LiteralPath '../data/m08'\n"
        "$module = Join-Path $env:M04_MODULES "
        "'Microsoft.PowerShell.Utility/Microsoft.PowerShell.Utility.psd1'\n"
        "$expectedEdition = '" + edition + "'\n")
    body = (
        "Assert-M08ExactResolution\n"
        "$digest = " + DIGEST_EXPRESSION + "\n"
        "if ($null -eq $digest -or $digest.GetType() -ne [string]) { exit 71 }\n"
        "Assert-M08ExactResolution\n"
        "$comparison = " + VERIFY_EXPRESSION + "\n"
        "if ($null -eq $comparison -or $comparison.GetType() -ne [bool]) { exit 72 }\n"
        "Assert-M08ExactResolution\n"
        "[Console]::WriteLine('runtime=' + $PSVersionTable.PSVersion.ToString() + "
        "' utility=' + $loaded.Version.ToString() + ' command=' + $hashCommand.GetType().Name)\n"
        "[Console]::WriteLine('digest-type=' + $digest.GetType().FullName + ' value=' + $digest)\n"
        "[Console]::WriteLine('verify-type=' + $comparison.GetType().FullName + "
        "' value=' + $comparison.ToString())\nexit 0\n")
    return (prefix + m.PS_UTILITY_PROVENANCE + EXACT_RESOLUTION + body).encode("ascii")


def check_result(label, fixture, result):
    """Independent strict oracle: reject wrong types, values, status or output."""
    m.require(label in LABELS and fixture in FIXTURES, "M08 exact unknown case")
    m.require(result.returncode == 0 and result.stderr == b"", "M08 exact process status")
    expected = EXPECTED if fixture == "abc" else CHANGED
    m.require(hashlib.sha256(FIXTURES[fixture]).hexdigest() == expected,
              "M08 exact independent digest")
    m.require(result.stdout.endswith((b"\n", b"\r\n")), "M08 exact output terminator")
    output = result.stdout.replace(b"\r\n", b"\n")
    lines = output.split(b"\n")
    m.require(len(lines) == 4 and lines[-1] == b"", "M08 exact output shape")
    header = re.fullmatch(
        rb"runtime=([0-9]+(?:\.[0-9]+){1,3}) utility=([0-9]+(?:\.[0-9]+){1,3}) command=(FunctionInfo|CmdletInfo)",
        lines[0])
    m.require(header is not None, "M08 exact runtime record")
    runtime, module, command = header.groups()
    desktop = label == LABELS[0]
    m.require((runtime.startswith(b"5.1.") and module == b"3.1.0.0" and command == b"FunctionInfo")
              if desktop else (runtime.startswith(b"7.") and module == b"7.0.0.0" and command == b"CmdletInfo"),
              "M08 exact runtime identity")
    digest = re.fullmatch(rb"digest-type=System\.String value=([0-9A-Fa-f]{64})", lines[1])
    m.require(digest is not None and digest[1].lower() == expected.encode("ascii"),
              "M08 exact String digest")
    value = b"True" if fixture == "abc" else b"False"
    m.require(lines[2] == b"verify-type=System.Boolean value=" + value,
              "M08 exact Boolean comparison")
    return (runtime.decode("ascii"), module.decode("ascii"), command.decode("ascii"),
            digest[1].lower().decode("ascii"), value.decode("ascii"))


def run_case(label, fixture):
    m.require(sys.platform == "win32" and label in LABELS and fixture in FIXTURES,
              "M08 exact unsupported case")
    executable = m.shell_runtime(label)
    m.utility_preflight(label, executable)
    content = script(label)
    initial = {"note.txt": FIXTURES[fixture], "expected.sha256": m.CHECKSUM}
    with m.owned_tree(initial, {key: False for key in initial}) as (lab, tree):
        path = lab.work / SCRIPT_NAME
        m.exclusive(path, content)
        lab.files[SCRIPT_NAME] = (m.identity(path), content)
        before_work = m.work_snapshot(lab)
        before = tree.expect(initial)
        parent = dict(os.environ)
        env = m.environment(lab, label, executable)
        result = m.bounded([str(executable), "-NoProfile", "-NonInteractive",
                            "-File", ".\\" + SCRIPT_NAME], lab.work, env, timeout=15)
        m.require(dict(os.environ) == parent and m.work_snapshot(lab) == before_work,
                  "M08 exact parent or work mutation")
        m.same_state(before, tree.expect(initial))
        observed = check_result(label, fixture, result)
    # Log only parsed fixed evidence, after external sentinel and cleanup.
    runtime, module, command, digest, comparison = observed
    print(f"M08-EXACT label={label} fixture={fixture} runtime={runtime} utility={module} "
          f"command={command} resolution=unique status=0 "
          f"script-sha256={hashlib.sha256(content).hexdigest()} "
          f"digest-type=System.String digest={digest} verify-type=System.Boolean "
          f"verify={comparison} source-sentinel=unchanged cleanup=verified "
          "evaluations=2 native-credit=none", flush=True)
    return observed


def run():
    m.require(sys.platform == "win32", "M08 exact Windows only")
    results = []
    for label in LABELS:
        for fixture in ("abc", "abd"):
            results.append(run_case(label, fixture))
    m.require(len(results) == 4, "M08 exact process count")
    print("M08-EXACT summary processes=4 expressions=8 native-credit=none", flush=True)
    return results
