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



# Temporary D01 instrumentation. A failed original process is never
# replaced by a diagnostic success. Only fixed markers and finite
# classifications are published; raw child streams are never printed.
D01_FAILURES = frozenset((
    "M08 exact process status", "M08 exact independent digest",
    "M08 exact output terminator", "M08 exact output shape",
    "M08 exact runtime record", "M08 exact runtime identity",
    "M08 exact String digest", "M08 exact Boolean comparison",
))
D01_STAGES = (
    "entry", "location", "provenance-import", "provenance-manifest",
    "provenance-command", "provenance-origin", "provenance-accepted",
    "resolve-before-digest", "digest", "resolve-before-verify", "verify",
    "resolve-after-verify", "serialize", "complete",
)
D01_MARKERS = (
    ("parser", (b"parsererror", b"parseexception", b"unexpected token", b"missing expression")),
    ("policy", (b"pssecurityexception", b"execution policy", b"running scripts is disabled")),
    ("command-not-found", (b"commandnotfoundexception",)),
    ("module-import", (b"modules_modulenotfound", b"import-module",)),
    ("location", (b"set-location", b"pathnotfound")),
    ("provenance-import", (b"m08 utility-stage=import",)),
    ("provenance-manifest", (b"m08 utility-stage=manifest",)),
    ("provenance-command", (b"m08 utility-stage=command",)),
    ("provenance-origin", (b"m08 utility-stage=origin",)),
    ("resolution-count", (b"m08 exact resolution count",)),
    ("resolution-identity", (b"m08 exact resolution identity",)),
    ("function-origin", (b"m08 exact function origin",)),
    ("cmdlet-origin", (b"m08 exact cmdlet origin",)),
    ("clixml", (b"#< clixml",)),
)

# Emit only counts and comparisons, never a discovered path/name or raw
# exception. No command discovered by this diagnostic is invoked by it.
D01_RESOLUTION = r"""  [Console]::WriteLine('D01 count=' + [Math]::Min($direct.Count, 99))
  foreach ($item in @($direct | Select-Object -First 4)) {
    $kind = if ($item -is [System.Management.Automation.FunctionInfo]) { 'FunctionInfo' }
      elseif ($item -is [System.Management.Automation.CmdletInfo]) { 'CmdletInfo' }
      elseif ($item -is [System.Management.Automation.AliasInfo]) { 'AliasInfo' }
      else { 'Other' }
    $hasModule = $null -ne $item.Module
    $sameModule = $hasModule -and $item.ModuleName -ceq $hashCommand.ModuleName -and
      $item.Module.Name -ceq $hashCommand.Module.Name -and $item.Module.ModuleType -eq $hashCommand.Module.ModuleType
    $samePath = $hasModule -and $item.Module.Path -ieq $hashCommand.Module.Path
    $sameBase = $hasModule -and $item.Module.ModuleBase -ieq $hashCommand.Module.ModuleBase
    $sameVersion = $hasModule -and $item.Module.Version -eq $hashCommand.Module.Version
    $sameGuid = $hasModule -and $item.Module.Guid -eq $hashCommand.Module.Guid
    $sameScript = $false; $sameFile = $false; $sameAst = $false; $sameImpl = $false
    if ($kind -eq 'FunctionInfo' -and $desktop) {
      $sameScript = [object]::ReferenceEquals($item.ScriptBlock, $hashCommand.ScriptBlock)
      $sameFile = $item.ScriptBlock.File -ieq $hashCommand.ScriptBlock.File
      $sameAst = $item.ScriptBlock.Ast.Extent.File -ieq $hashCommand.ScriptBlock.Ast.Extent.File
    } elseif ($kind -eq 'CmdletInfo' -and -not $desktop) {
      $sameImpl = $item.ImplementingType -eq $hashCommand.ImplementingType
    }
    [Console]::WriteLine('D01 candidate=' + $kind + ' name=' + ($item.Name -ceq $hashCommand.Name) +
      ' type=' + ($item.GetType() -eq $hashCommand.GetType()) +
      ' commandType=' + ($item.CommandType -eq $hashCommand.CommandType) +
      ' module=' + $sameModule + ' path=' + $samePath + ' base=' + $sameBase +
      ' version=' + $sameVersion + ' guid=' + $sameGuid + ' script=' + $sameScript +
      ' file=' + $sameFile + ' ast=' + $sameAst + ' implementation=' + $sameImpl)
  }
"""



# D02: compare four independently identified metadata objects without changing
# resolution or accepting an alternative identity. Paths are classified against
# the already validated contract, not printed. Reference ModuleName is N/A;
# pairwise ModuleName comparisons use the reference module's Name.
D02_HELPERS = r"""function Get-M08D02Token([string]$value) {
  if ([string]::IsNullOrEmpty($value)) { return '!empty' }
  if ($value -cmatch '\A[A-Za-z0-9_.-]{1,96}\z') { return $value }
  return '!other'
}
function Get-M08D02Path([string]$value) {
  if ([string]::IsNullOrEmpty($value)) { return 'empty' }
  if ($value -ieq $contract.Manifest.ModulePath) { return 'manifest' }
  if ($value -ieq $contract.Origin.NestedScriptPath) { return 'nested-script' }
  if ($value -ieq $contract.Manifest.ModuleBase) { return 'trusted-home' }
  if ($value -ieq [IO.Path]::GetDirectoryName($contract.Manifest.ModulePath)) { return 'utility-directory' }
  return 'other'
}
function Write-M08D02Identity($row) {
  $obj = $row.module
  $mn = if ($row.reference) { '!na' } else { Get-M08D02Token $row.moduleName }
  $version = if ($obj.Version -is [version]) { $obj.Version.ToString() } else { '!other' }
  $guid = if ($obj.Guid -is [guid]) { $obj.Guid.ToString('D') } else { '!other' }
  [Console]::WriteLine('D02 identity=' + $row.label + ' moduleName=' + $mn +
    ' name=' + (Get-M08D02Token $obj.Name) + ' moduleType=' + (Get-M08D02Token ([string]$obj.ModuleType)) +
    ' path=' + (Get-M08D02Path $obj.Path) + ' base=' + (Get-M08D02Path $obj.ModuleBase) +
    ' version=' + $version + ' guid=' + $guid)
}
function Write-M08D02Pair($left, $right) {
  $a = $left.module; $b = $right.module
  [Console]::WriteLine('D02 pair=' + $left.label + ':' + $right.label +
    ' moduleName=' + ($left.moduleName -ceq $right.moduleName) +
    ' name=' + ($a.Name -ceq $b.Name) + ' moduleType=' + ($a.ModuleType -eq $b.ModuleType) +
    ' path=' + ($a.Path -ieq $b.Path) + ' base=' + ($a.ModuleBase -ieq $b.ModuleBase) +
    ' version=' + ($a.Version -eq $b.Version) + ' guid=' + ($a.Guid -eq $b.Guid))
}
"""
D02_RESOLUTION = r"""  if ($direct.Count -eq 1 -and $null -ne $direct[0].Module) {
    $d02Rows = @(
      @{label='candidate'; module=$direct[0].Module; moduleName=$direct[0].ModuleName; reference=$false}
      @{label='export'; module=$hashCommand.Module; moduleName=$hashCommand.ModuleName; reference=$false}
      @{label='manifest'; module=$loaded; moduleName=$loaded.Name; reference=$true}
      @{label='nested'; module=$script[0]; moduleName=$script[0].Name; reference=$true}
    )
    foreach ($d02Row in $d02Rows) { Write-M08D02Identity $d02Row }
    for ($d02I = 0; $d02I -lt $d02Rows.Count; $d02I++) {
      for ($d02J = $d02I + 1; $d02J -lt $d02Rows.Count; $d02J++) {
        Write-M08D02Pair $d02Rows[$d02I] $d02Rows[$d02J]
      }
    }
  }
"""


def d02_records(result):
    """Only bounded, delimited identities and relations; never raw paths."""
    token = rb"(?:[A-Za-z0-9_.-]{1,96}|!empty|!other)"
    path = rb"(?:empty|manifest|nested-script|trusted-home|utility-directory|other)"
    version = rb"(?:[0-9]{1,10}(?:\.[0-9]{1,10}){1,3}|!other)"
    guid = rb"(?:[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}|!other)"
    identity = (rb"D02 identity=(candidate|export|manifest|nested) moduleName=("
                + token + rb"|!na) name=" + token + rb" moduleType=" + token
                + rb" path=" + path + rb" base=" + path + rb" version=" + version
                + rb" guid=" + guid)
    pair = (rb"D02 pair=(candidate:export|candidate:manifest|candidate:nested|"
            rb"export:manifest|export:nested|manifest:nested)"
            + b"".join(b" " + field + rb"=(?:True|False)" for field in (
                b"moduleName", b"name", b"moduleType", b"path", b"base", b"version", b"guid")))
    records, seen = [], set()
    for line in result.stdout.splitlines():
        match = re.fullmatch(identity, line)
        if match:
            reference = match[1] in (b"manifest", b"nested")
            if reference != (match[2] == b"!na"):
                continue
            key = (b"identity", match[1])
        else:
            match = re.fullmatch(pair, line)
            if not match:
                continue
            key = (b"pair", match[1])
        if key not in seen:
            seen.add(key)
            records.append(line.decode("ascii"))
        if len(records) == 10:
            break
    return records


def diagnostic_script(label):
    """Insert observations in the original script; retain every rejection."""
    text = script(label).decode("ascii")

    def insert(anchor, prefix="", suffix=""):
        nonlocal text
        m.require(text.count(anchor) == 1, "M08 D01 anchor mismatch")
        text = text.replace(anchor, prefix + anchor + suffix, 1)

    def stage(value):
        return "[Console]::WriteLine('D01 stage=" + value + "')\n"

    insert("$ErrorActionPreference = 'Stop'\n", suffix=stage("entry"))
    insert("Set-Location -LiteralPath '../data/m08'\n", prefix=stage("location"))
    for name in ("import", "manifest", "command", "origin"):
        insert("$stage = '" + name + "'\n", prefix=stage("provenance-" + name))
    insert("function Assert-M08ExactResolution {\n", prefix=stage("provenance-accepted") +
           (D02_HELPERS if label == LABELS[0] else ""))
    insert("  $direct = @(Get-Command -Name Get-FileHash -All -ErrorAction Stop)\n",
           suffix=D01_RESOLUTION + (D02_RESOLUTION if label == LABELS[0] else ""))
    insert("Assert-M08ExactResolution\n$digest = ", prefix=stage("resolve-before-digest"),
           suffix="")
    insert("$digest = " + DIGEST_EXPRESSION + "\n", prefix=stage("digest"),
           suffix=(
               "$kind = if ($null -eq $digest) { 'Null' } elseif ($digest -is [string]) { 'String' } else { 'Other' }\n"
               "$value = if ($kind -eq 'String' -and $digest -ieq '" + EXPECTED + "') { 'abc' } "
               "elseif ($kind -eq 'String' -and $digest -ieq '" + CHANGED + "') { 'abd' } else { 'Other' }\n"
               "[Console]::WriteLine('D01 digest-type=' + $kind + ' value=' + $value)\n"))
    insert("Assert-M08ExactResolution\n$comparison = ", prefix=stage("resolve-before-verify"))
    insert("$comparison = " + VERIFY_EXPRESSION + "\n", prefix=stage("verify"),
           suffix=(
               "$kind = if ($null -eq $comparison) { 'Null' } elseif ($comparison -is [bool]) { 'Boolean' } else { 'Other' }\n"
               "$value = if ($kind -eq 'Boolean') { $comparison.ToString() } else { 'Other' }\n"
               "[Console]::WriteLine('D01 verify-type=' + $kind + ' value=' + $value)\n"))
    insert("Assert-M08ExactResolution\n[Console]::WriteLine('runtime=", prefix=stage("resolve-after-verify"))
    insert("[Console]::WriteLine('runtime=", prefix=stage("serialize"))
    insert("\nexit 0\n", prefix="\n" + stage("complete").rstrip("\n"))
    return text.encode("ascii")


def diagnostic_summary(result):
    """Bounded whitelist extraction, no raw output or arbitrary names."""
    combined = (result.stdout + b"\n" + result.stderr).lower()
    markers = [name for name, needles in D01_MARKERS if any(x in combined for x in needles)]
    stages, records = [], []
    truth = rb"(?:True|False)"
    candidate = (rb"D01 candidate=(?:FunctionInfo|CmdletInfo|AliasInfo|Other)"
                 + b"".join(b" " + key + b"=" + truth for key in (
                     b"name", b"type", b"commandType", b"module", b"path", b"base",
                     b"version", b"guid", b"script", b"file", b"ast", b"implementation")))
    for line in result.stdout.splitlines():
        if line.startswith(b"D01 stage="):
            value = line[10:].decode("ascii", errors="replace")
            if value in D01_STAGES and len(stages) < len(D01_STAGES):
                stages.append(value)
        elif (len(records) < 20 and (
                re.fullmatch(rb"D01 count=[0-9]{1,2}", line)
                or re.fullmatch(candidate, line)
                or re.fullmatch(rb"D01 digest-type=(?:Null|String|Other) value=(?:abc|abd|Other)", line)
                or re.fullmatch(rb"D01 verify-type=(?:Null|Boolean|Other) value=(?:True|False|Other)", line)
                or re.fullmatch(rb"runtime=[0-9.]{1,24} utility=[0-9.]{1,24} command=(?:FunctionInfo|CmdletInfo)", line))):
            records.append(line.decode("ascii"))
    return (f"status={result.returncode} stdout-bytes={len(result.stdout)} "
            f"stderr-bytes={len(result.stderr)} markers={','.join(markers) or 'none'} "
            f"stages={','.join(stages) or 'none'}", records)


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


def run_case(label, fixture, *, diagnostic=False):
    m.require(sys.platform == "win32" and label in LABELS and fixture in FIXTURES,
              "M08 exact unsupported case")
    executable = m.shell_runtime(label)
    m.utility_preflight(label, executable)
    content = diagnostic_script(label) if diagnostic else script(label)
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
        summary, records = diagnostic_summary(result)
        mode = "diagnostic" if diagnostic else "original"
        print(f"M08-D01 label={label} fixture={fixture} mode={mode} "
              f"script-sha256={hashlib.sha256(content).hexdigest()} {summary} "
              "native-credit=none", flush=True)
        for record in records:
            print(f"M08-D01 label={label} fixture={fixture} mode={mode} {record} "
                  "native-credit=none", flush=True)
        if not diagnostic:
            observed = check_result(label, fixture, result)
    if diagnostic:
        if label == LABELS[0]:
            for record in d02_records(result):
                print(f"M08-D02 label={label} fixture={fixture} {record} "
                      "source-sentinel=unchanged cleanup=verified native-credit=none", flush=True)
        print(f"M08-D01 label={label} fixture={fixture} mode=diagnostic "
              "source-sentinel=unchanged cleanup=verified native-credit=none", flush=True)
        return None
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
    failures = diagnostics = 0
    for label in LABELS:
        for fixture in ("abc", "abd"):
            try:
                results.append(run_case(label, fixture))
            except Exception as exc:
                failures += 1
                oracle_failure = isinstance(exc, m.GuardError) and str(exc) in D01_FAILURES
                print(f"M08-D01 label={label} fixture={fixture} original=HOLD "
                      f"category={'result-oracle' if oracle_failure else 'preflight-state-or-cleanup'} "
                      "native-credit=none", flush=True)
                # Only retry a fixed observation after the original lab's
                # cleanup succeeded and an actual result oracle rejected it.
                if oracle_failure:
                    try:
                        run_case(label, fixture, diagnostic=True)
                    except Exception:
                        print(f"M08-D01 label={label} fixture={fixture} diagnostic=HOLD "
                              "native-credit=none", flush=True)
                    else:
                        diagnostics += 1
    print(f"M08-D01 summary original-attempts=4 original-verified={len(results)} "
          f"original-hold={failures} diagnostics-completed={diagnostics} "
          "native-credit=none", flush=True)
    m.require(failures == 0 and len(results) == 4, "M08 exact process count")
    print("M08-EXACT summary processes=4 expressions=8 native-credit=none", flush=True)
    return results
