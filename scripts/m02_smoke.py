"""Fixed M02 stream cases in fresh disposable fixtures; never execute Markdown."""
from dataclasses import dataclass
from pathlib import Path
import platform
import re
import shutil
import stat
import subprocess
import sys
import tempfile

from scripts import m01_smoke
from scripts.shell_smoke import cases

CASE_NAMES = ("streams", "redirection", "pipelines", "read-text",
              "filter-text", "transform-text", "encoding")
RECORDS = ("beta", "alpha", "beta", "gamma")
SORTED = ("alpha", "beta", "beta", "gamma")
CONTRAST = ("beta", "alpha", "beta", "gamma", "Beta", "betamax",
            "prebeta", "a.*", "aZ", "za", "betabeta", "Alpha", "a.*")
UTF8 = "café\n".encode("utf-8")
BOM = b"\xef\xbb\xbf" + UTF8
CRLF = UTF8[:-1] + b"\r\n"


def fixture(label):
    eol = b"\n" if label in ("Bash", "Zsh") else b"\r\n"
    return {name: ("file", content) for name, content in {
        "records.txt": eol.join(x.encode("ascii") for x in RECORDS) + eol,
        "contrast.txt": eol.join(x.encode("ascii") for x in CONTRAST) + eol,
        "fields.txt": eol.join((b"name,value", b"a,1", b"b,2")) + eol,
        "sentinel.txt": b"untouched fictional sentinel\n",
        "utf8.txt": UTF8, "utf8-copy.txt": UTF8,
        "bom.txt": BOM, "crlf.txt": CRLF,
    }.items()}


@dataclass(frozen=True)
class Step:
    command: str
    stdout: tuple = ()
    stderr: tuple = ()
    code: int = 0
    writes: tuple = ()
    hex_bytes: bytes | None = None


def redirected_bytes(label, *records):
    if label == "Windows PowerShell":
        return b"\xff\xfe" + ("\r\n".join(records) + "\r\n").encode("utf-16-le")
    eol = "\n" if label in ("Bash", "Zsh") else "\r\n"
    return (eol.join(records) + eol).encode("ascii")


def redirection_steps(label, first, append, diagnostic, err_bytes):
    return (
        Step(first, writes=(("out.txt", redirected_bytes(label, "alpha")),)),
        Step(append, writes=(("out.txt", redirected_bytes(label, "alpha", "beta")),)),
        Step(first, writes=(("out.txt", redirected_bytes(label, "alpha")),)),
        Step(diagnostic, writes=(("err.txt", err_bytes),)),
    )


def original_cases(label):
    if label in ("Bash", "Zsh"):
        return {
            "streams": (
                Step("cat < records.txt", RECORDS),
                Step("printf 'out\\n'; printf 'err\\n' >&2", ("out",), ("err",)),
            ),
            "redirection": redirection_steps(
                label, "printf 'alpha\\n' > out.txt", "printf 'beta\\n' >> out.txt",
                "{ printf 'err\\n' >&2; } 2> err.txt", b"err\n"),
            "pipelines": (
                Step("cat records.txt | grep -Fx beta", ("beta", "beta")),
                Step("cat records.txt | grep -Fx absent", code=1),
            ),
            "read-text": (
                Step("cat records.txt", RECORDS),
                Step("head -n 2 records.txt", RECORDS[:2]),
                Step("tail -n 2 records.txt", RECORDS[-2:]),
            ),
            "filter-text": (
                Step("grep -Fx beta records.txt", ("beta", "beta")),
                Step("grep -Fx absent records.txt", code=1),
                Step("grep -Ex 'a.*' records.txt", ("alpha",)),
            ),
            "transform-text": (
                Step("LC_ALL=C sort records.txt", SORTED),
                Step("grep -c -Fx beta records.txt", ("2",)),
                Step("LC_ALL=C sort records.txt | uniq", ("alpha", "beta", "gamma")),
                Step("cut -d, -f1 fields.txt", ("name", "a", "b")),
            ),
            "encoding": (
                Step("od -An -tx1 -v utf8.txt", hex_bytes=UTF8),
                Step("od -An -tx1 -v bom.txt", hex_bytes=BOM),
                Step("od -An -tx1 -v crlf.txt", hex_bytes=CRLF),
                Step("cmp -s utf8.txt utf8-copy.txt"),
                Step("cmp -s utf8.txt bom.txt", code=1),
                Step("cmp -s utf8.txt crlf.txt", code=1),
            ),
        }
    if label == "CMD":
        return {
            "streams": (
                Step('findstr /x /l /c:"alpha" < records.txt', ("alpha",)),
                Step("echo out&echo err>&2", ("out",), ("err",)),
            ),
            "redirection": redirection_steps(
                label, "echo alpha>out.txt", "echo beta>>out.txt",
                "2>err.txt 1>&2 echo err", b"err\r\n"),
            "pipelines": (
                Step('type records.txt | findstr /x /l /c:"beta"', ("beta", "beta")),
                Step('type records.txt | findstr /x /l /c:"absent"', code=1),
            ),
            "read-text": (
                Step("type records.txt", RECORDS),
                Step('for /f "usebackq skip=1 tokens=*" %I in ("records.txt") do @echo %I',
                     RECORDS[1:]),
            ),
            "filter-text": (
                Step('findstr /x /l /c:"beta" records.txt', ("beta", "beta")),
                Step('findstr /x /l /c:"absent" records.txt', code=1),
                Step('findstr /x /r /c:"a.*" records.txt', ("alpha",)),
            ),
            "transform-text": (
                Step("sort records.txt", SORTED),
                Step('find /c "beta" < records.txt', ("2",)),
                Step('for /f "tokens=1 delims=," %I in (fields.txt) do @echo %I',
                     ("name", "a", "b")),
            ),
            "encoding": (
                Step("fc /b utf8.txt utf8-copy.txt >nul"),
                Step("fc /b utf8.txt bom.txt >nul", code=1),
                Step("fc /b utf8.txt crlf.txt >nul", code=1),
            ),
        }
    if label in ("Windows PowerShell", "PowerShell 7"):
        read = "Get-Content -LiteralPath records.txt"
        objects = "Get-ChildItem -LiteralPath . -File | Where-Object { $_.Name -eq 'records.txt' } | ForEach-Object { $_.Name }"
        return {
            "streams": (
                Step(read + " | Select-Object -First 1", ("beta",)),
                Step("Write-Output 'out'; [Console]::Error.WriteLine('err')",
                     ("out",), ("err",)),
            ),
            "redirection": redirection_steps(
                label, "Write-Output 'alpha' > out.txt", "Write-Output 'beta' >> out.txt",
                "Write-Output 'err' > err.txt", redirected_bytes(label, "err")),
            "pipelines": (
                Step(objects, ("records.txt",)),
                Step(objects.replace("'records.txt'", "'absent'")),
            ),
            "read-text": (
                Step(read, RECORDS),
                Step(read + " -TotalCount 2", RECORDS[:2]),
                Step(read + " -Tail 2", RECORDS[-2:]),
            ),
            "filter-text": (
                Step(read + " | Where-Object { $_ -ceq 'beta' }", ("beta", "beta")),
                Step(read + " | Where-Object { $_ -ceq 'absent' }"),
                Step(read + " | Where-Object { $_ -cmatch '^a.*$' }", ("alpha",)),
            ),
            "transform-text": (
                Step(read + " | Sort-Object", SORTED),
                Step("(" + read + " | Where-Object { $_ -ceq 'beta' } | Measure-Object).Count",
                     ("2",)),
                Step("Import-Csv -LiteralPath fields.txt | ForEach-Object { $_.name }",
                     ("a", "b")),
            ),
            "encoding": tuple(
                Step("[BitConverter]::ToString([IO.File]::ReadAllBytes((Get-Item -LiteralPath "
                     + name + ").FullName))", ("-".join(f"{byte:02X}" for byte in value),))
                for name, value in (("utf8.txt", UTF8), ("bom.txt", BOM), ("crlf.txt", CRLF))
            ) + (
                Step("$value = [string](Get-Content -LiteralPath utf8.txt -Encoding UTF8); [int][char]($value[3])",
                     ("233",)),
            ),
        }
    raise ValueError("unknown shell: " + label)


def contrast_cases(label):
    # Explicit ordered outputs, not computed by the command under test.
    exact = ("beta", "beta")
    substring = ("beta", "beta", "betamax", "prebeta", "betabeta")
    folded = ("beta", "beta", "Beta")
    literal = ("a.*", "a.*")
    regex = ("alpha", "a.*", "aZ", "a.*")
    all_a = ("beta", "alpha", "beta", "gamma", "Beta", "betamax",
             "prebeta", "a.*", "aZ", "za", "betabeta", "Alpha", "a.*")
    if label in ("Bash", "Zsh"):
        return {
            "pipelines": (Step("cat contrast.txt | grep -Fx beta", exact),),
            "filter-text": (
                Step("grep -Fx beta contrast.txt", exact),
                Step("grep -F beta contrast.txt", substring),
                Step("grep -Fix beta contrast.txt", folded),
                Step("grep -Fx 'a.*' contrast.txt", literal),
                Step("grep -Ex 'a.*' contrast.txt", regex),
                Step("grep -Fx bet contrast.txt", code=1),
                Step("grep -E 'a.*' contrast.txt", all_a),
                Step("grep -F bet contrast.txt", substring),
            ),
            "transform-text": (Step("grep -c -Fx beta contrast.txt", ("2",)),),
        }
    if label == "CMD":
        return {
            "pipelines": (Step('type contrast.txt | findstr /x /l /c:"beta"', exact),),
            "filter-text": (
                Step('findstr /x /l /c:"beta" contrast.txt', exact),
                Step('findstr /l /c:"beta" contrast.txt', substring),
                Step('findstr /i /x /l /c:"beta" contrast.txt', folded),
                Step('findstr /x /l /c:"a.*" contrast.txt', literal),
                Step('findstr /x /r /c:"a.*" contrast.txt', regex),
                Step('findstr /x /l /c:"bet" contrast.txt', code=1),
                Step('findstr /r /c:"a.*" contrast.txt', all_a),
                Step('findstr /l /c:"bet" contrast.txt', substring),
            ),
            "transform-text": (Step('find /c "beta" < contrast.txt', ("5",)),),
        }
    if label in ("Windows PowerShell", "PowerShell 7"):
        read = "Get-Content -LiteralPath contrast.txt"
        def where(predicate):
            return read + " | Where-Object { " + predicate + " }"
        return {
            "pipelines": (Step(where("$_ -ceq 'beta'"), exact),),
            "filter-text": (
                Step(where("$_ -ceq 'beta'"), exact),
                Step(where("$_ -clike '*beta*'"), substring),
                Step(where("$_ -ieq 'beta'"), folded),
                Step(where("$_ -ceq 'a.*'"), literal),
                Step(where("$_ -cmatch '^a.*$'"), regex),
                Step(where("$_ -ceq 'bet'")),
                Step(where("$_ -cmatch 'a.*'"), all_a),
                Step(where("$_ -clike '*bet*'"), substring),
            ),
            "transform-text": (Step("(" + where("$_ -ceq 'beta'") +
                                    " | Measure-Object).Count", ("2",)),),
        }
    raise ValueError("unknown shell: " + label)


def fixed_cases(label):
    original = original_cases(label)
    extra = contrast_cases(label)
    return {name: steps + extra.get(name, ()) for name, steps in original.items()}


def require_state(root, expected):
    """M02 flat regular-file fixtures: reject aliases before reading bytes."""
    info = root.lstat()
    if (not stat.S_ISDIR(info.st_mode) or root.is_symlink()
            or m01_smoke.junction(root) or m01_smoke.reparse_point(info)):
        raise RuntimeError("invalid fixture root")
    actual = {}
    for path in root.iterdir():
        info = path.lstat()
        if (path.name not in expected or not stat.S_ISREG(info.st_mode)
                or m01_smoke.junction(path) or m01_smoke.reparse_point(info)):
            raise RuntimeError("unexpected filesystem state: " + path.name)
        # Use Path.lstat rather than DirEntry.stat for native Windows metadata.
        # Fail closed on missing or zero link count.
        if getattr(info, "st_nlink", 0) != 1:
            raise RuntimeError("unexpected filesystem state: hard link or unknown link count: " + path.name)
        actual[path.name] = ("file", path.read_bytes())
    if actual != expected:
        raise RuntimeError("unexpected filesystem state: " + repr(actual))


def prepare(root, label):
    require_state(root, {})
    expected = fixture(label)
    for name, (_, data) in expected.items():
        (root / name).write_bytes(data)
    require_state(root, expected)
    return expected


def line_bytes(lines, eol):
    return b"".join(line.encode("ascii") + eol for line in lines)


def verify_lines(label, observed, expected):
    # Only console records permit either consistent Windows terminator.
    # Never strip, collapse duplicates, or normalize arbitrary control bytes.
    allowed = [line_bytes(expected, b"\n")]
    if label in ("CMD", "Windows PowerShell", "PowerShell 7"):
        allowed.append(line_bytes(expected, b"\r\n"))
    if observed not in allowed:
        raise RuntimeError("incorrect stream records: " + repr((observed, expected)))


def verify_result(label, step, result, platform_id=None):
    platform_id = sys.platform if platform_id is None else platform_id
    if result.returncode != step.code:
        raise RuntimeError("incorrect exit status: " + repr(result.returncode))
    verify_lines(label, result.stderr, step.stderr)
    if step.hex_bytes is None:
        verify_lines(label, result.stdout, step.stdout)
    else:
        # A fixed short fixture has exactly one hexadecimal data row.
        # Darwin BSD od may add one empty final line after its padded row.
        # Allow that presentation only on Darwin; do not strip raw data.
        ending = rb"\n(?:\n)?" if platform_id == "darwin" else rb"\n"
        if (label not in ("Bash", "Zsh")
                or not re.fullmatch(rb"[ \t]*[0-9a-fA-F]{2}(?:[ \t]+[0-9a-fA-F]{2})*[ \t]*" + ending,
                                    result.stdout)
                or bytes.fromhex(result.stdout.decode("ascii")) != step.hex_bytes):
            raise RuntimeError("incorrect hex evidence: " + repr(result.stdout))


def cmd_command_line(prefix, step):
    """Build a raw CMD command line, not an MS C-runtime argument sequence."""
    if (len(prefix) != 3 or tuple(prefix[1:]) != ("/d", "/c")
            or not prefix[0] or any(c in prefix[0] for c in ('"', "\r", "\n", "\x00"))):
        raise ValueError("invalid fixed CMD prefix")
    if not any(step == fixed for group in fixed_cases("CMD").values() for fixed in group):
        raise ValueError("command is not a fixed M02 CMD step")
    # /s removes exactly the wrapper quotes after /c. The interior quotes
    # belong to CMD syntax; list2cmdline would introduce backslash escapes.
    return '"' + prefix[0] + '" /d /s /c "' + step.command + '"'


def invoke(label, prefix, step, root):
    command = step.command
    options = {}
    if label == "CMD":
        argv = cmd_command_line(prefix, step)
        options["executable"] = prefix[0]
    else:
        if label in ("Windows PowerShell", "PowerShell 7"):
            command = "$ErrorActionPreference = 'Stop'; " + command
        argv = [*prefix, command]
    result = subprocess.run(argv, cwd=root, stdin=subprocess.DEVNULL,
                            capture_output=True, timeout=15, **options)
    print(f"M02 {label} command={argv!r}; code={result.returncode}; "
          f"stdout={result.stdout!r}; stderr={result.stderr!r}")
    return result


def verify_case(label, prefix, name, root):
    steps = fixed_cases(label)[name]
    state = fixture(label)
    observed = []
    for step in steps:
        require_state(root, state)
        result = invoke(label, prefix, step, root)
        for path, content in step.writes:
            state[path] = ("file", content)
        require_state(root, state)
        verify_result(label, step, result)
        observed.append(result)
    if name == "filter-text":
        offset = len(original_cases(label)[name])
        extra = steps[offset:]
        for intended, mutant in ((0, 1), (0, 2), (3, 4), (4, 6), (5, 7)):
            try:
                verify_result(label, extra[intended], observed[offset + mutant])
            except RuntimeError:
                pass
            else:
                raise RuntimeError("filter semantic mutation survived")
        print(f"M02 {label} semantic contrasts: 5 rejected")
    print(f"M02 {label} {name}: PASS")


def run():
    print("M02 OS: " + platform.platform())
    for label, smoke, version in cases(sys.platform):
        executable = shutil.which(smoke[0])
        if executable is None or smoke[0] != version[0]:
            raise RuntimeError("required shell or version probe missing: " + label)
        executable = str(Path(executable).resolve(strict=True))
        prefix = [executable, *smoke[1:-1]]
        with tempfile.TemporaryDirectory(prefix="terminal-cli-m02-version-") as folder:
            probe = subprocess.run([executable, *version[1:]], cwd=folder,
                                   stdin=subprocess.DEVNULL, capture_output=True,
                                   text=True, timeout=15, check=True)
            if not probe.stdout.strip() or probe.stderr.strip():
                raise RuntimeError("missing version evidence: " + label)
            print(label + ": executable=" + executable + "; version/build=" +
                  probe.stdout.strip().splitlines()[0])
        for name in CASE_NAMES:
            with tempfile.TemporaryDirectory(prefix="terminal-cli-m02-") as folder:
                root = Path(folder).resolve(strict=True)
                prepare(root, label)
                verify_case(label, prefix, name, root)
    print("Only fixed M02 cases tested; no universal shell compatibility claim.")


if __name__ == "__main__":
    run()
