"""Fixed M01 filesystem cases; disposable fixtures only, never execute Markdown."""
import os
import platform
from pathlib import Path
import re
import shutil
import stat
import subprocess
import sys
import tempfile

from scripts.shell_smoke import cases

DATA = {
    "workspace/note.txt": b"fictional note\n",
    "workspace/.hidden.txt": b"fictional dot name\n",
    "workspace/disposable.txt": b"fictional disposable\n",
    "workspace/keep.txt": b"fictional sentinel\n",
    "workspace/image.bin": b"fictional bytes\n",
    "workspace/nested/report.txt": b"fictional report\n",
}
DIRECTORIES = ("workspace", "workspace/nested")
CASE_NAMES = ("paths", "navigation", "listing", "create-files", "copy-move",
              "delete-safely", "search-files", "metadata-links")


def fixed_commands(label, platform_name=None):
    """All argv tails are literals; no paths or commands supplied by learners."""
    platform_name = sys.platform if platform_name is None else platform_name
    if label == "CMD":
        return {
            "paths": ("cd",),
            "navigation": ("cd workspace && cd",),
            "listing": ("dir /b /a workspace",),
            "create-files": (r"mkdir draft", r"echo sample>draft\new.txt"),
            "copy-move": (r"copy /-y workspace\note.txt workspace\copy.txt",
                          r"move /-y workspace\copy.txt workspace\renamed.txt"),
            "delete-safely": (r"dir /b workspace\disposable.txt",
                              r"del workspace\disposable.txt"),
            "search-files": (r"dir /b /s /a-d workspace\*.txt",),
            "metadata-links": (r"for %I in (workspace\note.txt) do @echo %~nxI %~zI %~aI",),
        }
    if label in ("Windows PowerShell", "PowerShell 7"):
        return {
            "paths": ("(Get-Location).Path",),
            "navigation": ("Set-Location -LiteralPath workspace; (Get-Location).Path",),
            "listing": ("Get-ChildItem -LiteralPath workspace -Force | ForEach-Object { $_.Name }",),
            "create-files": ("New-Item -ItemType Directory -Path draft | Out-Null",
                             "New-Item -ItemType File -Path draft/new.txt | Out-Null"),
            "copy-move": ("Copy-Item -LiteralPath workspace/note.txt -Destination workspace/copy.txt",
                          "Move-Item -LiteralPath workspace/copy.txt -Destination workspace/renamed.txt"),
            "delete-safely": ("(Get-Item -LiteralPath workspace/disposable.txt).Name",
                              "Remove-Item -LiteralPath workspace/disposable.txt"),
            "search-files": ("Get-ChildItem -LiteralPath workspace -Force -Filter '*.txt' -File -Recurse | ForEach-Object { $_.FullName }",),
            "metadata-links": ("$item = Get-Item -LiteralPath workspace/note.txt; "
                               "'{0}|{1}|{2}|{3}' -f $item.Name, $item.Length, "
                               "$item.PSIsContainer, ([int]$item.Attributes)",),
        }
    if label in ("Bash", "Zsh"):
        # BSD stat uses octal mode; GNU stat uses hexadecimal raw mode.
        if platform_name == "darwin":
            metadata = "stat -f '%N|%z|%Op' workspace/note.txt"
            link_mode = "stat -f '%N|%Op' workspace/link.txt"
        elif platform_name.startswith("linux"):
            metadata = "stat -c '%n|%s|%f' workspace/note.txt"
            link_mode = "stat -c '%n|%f' workspace/link.txt"
        else:
            raise ValueError("unsupported POSIX metadata platform: " + platform_name)
        return {
            "paths": ("pwd -P",),
            "navigation": ("cd workspace && pwd -P",),
            "listing": ("ls -a workspace",),
            "create-files": ("mkdir draft", "touch draft/new.txt"),
            "copy-move": ("cp -i workspace/note.txt workspace/copy.txt",
                          "mv -i workspace/copy.txt workspace/renamed.txt"),
            "delete-safely": ("ls -l workspace/disposable.txt", "rm workspace/disposable.txt"),
            "search-files": ("find workspace -type f -name '*.txt'",),
            "metadata-links": (metadata, "ln -s note.txt workspace/link.txt",
                               link_mode, "readlink -n workspace/link.txt"),
        }
    raise ValueError("unknown shell: " + label)


def junction(path):
    return getattr(path, "is_junction", lambda: False)()


def reparse_point(info):
    # Python exposes Windows attributes on lstat; POSIX lacks this field.
    return bool(getattr(info, "st_file_attributes", 0) &
                stat.FILE_ATTRIBUTE_REPARSE_POINT)


def snapshot(root):
    """Read only regular fixture bytes, without following links or junctions."""
    info = root.lstat()
    if (root.is_symlink() or junction(root) or reparse_point(info) or
            not stat.S_ISDIR(info.st_mode)):
        raise RuntimeError("invalid fixture root")
    result = {}

    def walk(folder):
        for path in folder.iterdir():
            name = path.relative_to(root).as_posix()
            info = path.lstat()
            if junction(path):
                raise RuntimeError("unexpected fixture junction: " + name)
            if reparse_point(info):
                raise RuntimeError("unexpected fixture reparse point: " + name)
            if stat.S_ISLNK(info.st_mode):
                result[name] = ("link", os.readlink(path))
            elif stat.S_ISDIR(info.st_mode):
                result[name] = ("dir", None)
                walk(path)
            elif stat.S_ISREG(info.st_mode):
                result[name] = ("file", path.read_bytes())
            else:
                raise RuntimeError("unexpected fixture entry: " + name)

    walk(root)
    return result


def expected_fixture():
    return {**{name: ("dir", None) for name in DIRECTORIES},
            **{name: ("file", value) for name, value in DATA.items()}}


def prepare(root):
    for name in DIRECTORIES:
        (root / name).mkdir()
    for name, value in DATA.items():
        (root / name).write_bytes(value)
    require_state(root, expected_fixture())


def require_state(root, expected):
    actual = snapshot(root)
    if actual != expected:
        raise RuntimeError("unexpected filesystem state: " + repr(actual))


def decode_exact_output(label, raw):
    """Decode a single fixed ASCII record without universal-newline translation."""
    if not raw:
        return ""
    if label in ("CMD", "Windows PowerShell", "PowerShell 7") and raw.endswith(b"\r\n"):
        payload = raw[:-2]
    elif raw.endswith(b"\n"):
        payload = raw[:-1]
    else:
        raise RuntimeError("missing metadata record terminator: " + repr(raw))
    if b"\r" in payload or b"\n" in payload:
        raise RuntimeError("invalid metadata record boundary: " + repr(raw))
    try:
        return payload.decode("ascii")
    except UnicodeDecodeError as error:
        raise RuntimeError("non-ASCII metadata record: " + repr(raw)) from error


def invoke(label, prefix, command, root, *, exact_output=False, raw_target=False):
    if exact_output and raw_target:
        raise ValueError("record and literal target output are mutually exclusive")
    if label in ("Windows PowerShell", "PowerShell 7"):
        command = "$ErrorActionPreference = 'Stop'; " + command
    argv = [*prefix, command]
    result = subprocess.run(argv, cwd=root, stdin=subprocess.DEVNULL,
                            capture_output=True, text=not (exact_output or raw_target), timeout=15)
    print(f"M01 {label} command={argv!r}; code={result.returncode}; stdout={result.stdout!r}")
    if result.returncode or result.stderr.strip():
        raise RuntimeError(f"fixed M01 command failed: {result.returncode}, {result.stderr!r}")
    if raw_target:
        # readlink -n emits the target itself, not a delimited record.
        return result.stdout
    if exact_output:
        return decode_exact_output(label, result.stdout)
    return result.stdout.strip()


def verify_location(output, expected):
    actual = Path(output)
    if not actual.is_absolute() or actual.resolve(strict=True) != expected.resolve(strict=True):
        raise RuntimeError("incorrect current directory: " + output)


def verify_search(output, root):
    expected = {name for name in DATA if name.endswith(".txt")}
    actual = set()
    for line in output.splitlines():
        path = Path(line.strip())
        if not path.is_absolute():
            path = root / path
        actual.add(path.resolve(strict=True).relative_to(root).as_posix())
    if actual != expected:
        raise RuntimeError("unexpected search membership: " + repr(actual))


def posix_mode_format(platform_name):
    if platform_name == "darwin":
        # mode_t is 16 bits on the supported BSD runner (0o177777 max).
        return r"[01][0-7]{5}", 8
    if platform_name.startswith("linux"):
        return r"[0-9a-fA-F]{4}", 16
    raise ValueError("unsupported POSIX metadata platform: " + platform_name)


def verify_metadata(label, output, platform_name=None):
    """Validate exact fixed-fixture identity, size and regular-file metadata."""
    platform_name = sys.platform if platform_name is None else platform_name
    size = len(DATA["workspace/note.txt"])
    valid = False
    if label == "CMD":
        # Only the 11-position normal/archive formats of the fixed Windows
        # fixture are supported. Do not accept arbitrary letters or widths.
        match = re.fullmatch(r"note\.txt ([0-9]+) (--a--------|-----------)", output)
        valid = bool(match and int(match[1]) == size)
    elif label in ("Windows PowerShell", "PowerShell 7"):
        # Fresh ordinary files: Archive (32) or Normal (128, valid alone).
        # Reject all other flags rather than accepting unknown/reserved bits.
        match = re.fullmatch(r"note\.txt\|([0-9]+)\|False\|(32|128)", output)
        valid = bool(match and int(match[1]) == size)
    elif label in ("Bash", "Zsh"):
        mode_pattern, radix = posix_mode_format(platform_name)
        match = re.fullmatch(r"workspace/note\.txt\|([0-9]+)\|(" +
                             mode_pattern + r")", output)
        valid = bool(match and int(match[1]) == size and
                     stat.S_ISREG(int(match[2], radix)))
    if not valid:
        raise RuntimeError("incorrect metadata evidence: " + repr(output))


def verify_link_output(mode_output, target_output, platform_name=None):
    """Check the non-dereferenced stat record and the literal target bytes."""
    platform_name = sys.platform if platform_name is None else platform_name
    mode_pattern, radix = posix_mode_format(platform_name)
    match = re.fullmatch(r"workspace/link\.txt\|(" + mode_pattern + r")", mode_output)
    if not (match and stat.S_ISLNK(int(match[1], radix)) and target_output == b"note.txt"):
        raise RuntimeError("incorrect link evidence: " + repr((mode_output, target_output)))


def verify_case(label, prefix, name, root):
    """Operate only on a fresh, known fixture; validate before each mutation."""
    commands = fixed_commands(label)[name]
    state = expected_fixture()
    require_state(root, state)

    def step(index):
        require_state(root, state)
        if name == "metadata-links":
            if label in ("Bash", "Zsh") and index == 3:
                return invoke(label, prefix, commands[index], root, raw_target=True)
            return invoke(label, prefix, commands[index], root, exact_output=True)
        return invoke(label, prefix, commands[index], root)

    out = step(0)
    if name == "paths":
        verify_location(out, root)
    elif name == "navigation":
        verify_location(out, root / "workspace")
    elif name == "listing":
        expected = {Path(p).name for p in DATA if p.count("/") == 1} | {"nested"}
        if set(out.splitlines()) - {".", ".."} != expected:
            raise RuntimeError("unexpected directory listing: " + out)
    elif name == "create-files":
        state["draft"] = ("dir", None)
        step(1)
        # CMD echo writes fictional text and a platform line ending; other
        # illustrated commands create an empty file. Check exact observed bytes.
        if label == "CMD":
            created = (root / "draft/new.txt").read_bytes()
            if created != b"sample\r\n":
                raise RuntimeError("unexpected CMD file contents")
        else:
            created = b""
        state["draft/new.txt"] = ("file", created)
    elif name == "copy-move":
        state["workspace/copy.txt"] = ("file", DATA["workspace/note.txt"])
        step(1)
        state["workspace/renamed.txt"] = state.pop("workspace/copy.txt")
    elif name == "delete-safely":
        if "disposable.txt" not in out:
            raise RuntimeError("target preview missing")
        # Exact fixture target, no wildcard, force, recursion or link.
        # Interactive examples are intentionally not automated.
        step(1)
        del state["workspace/disposable.txt"]
    elif name == "search-files":
        verify_search(out, root)
    elif name == "metadata-links":
        verify_metadata(label, out)
        if label in ("Bash", "Zsh"):
            step(1)
            state["workspace/link.txt"] = ("link", "note.txt")
            link_mode = step(2)
            link_target = step(3)
            verify_link_output(link_mode, link_target)
    else:
        raise ValueError("unknown case")
    require_state(root, state)
    print(f"M01 {label} {name}: PASS")


def run():
    print("M01 OS: " + platform.platform())
    for label, smoke, version in cases(sys.platform):
        if smoke[0] != version[0]:
            raise RuntimeError("shell probe mismatch")
        found = shutil.which(smoke[0])
        if found is None:
            raise RuntimeError("required shell missing: " + label)
        exe = str(Path(found).resolve(strict=True))
        prefix = [exe, *smoke[1:-1]]
        with tempfile.TemporaryDirectory(prefix="terminal-cli-m01-version-") as folder:
            probe = subprocess.run([exe, *version[1:]], cwd=folder, stdin=subprocess.DEVNULL,
                                   capture_output=True, text=True, timeout=15, check=True)
            if not probe.stdout.strip() or probe.stderr.strip():
                raise RuntimeError("missing version evidence: " + label)
            print(label + ": executable=" + exe + "; version/build=" + probe.stdout.strip().splitlines()[0])
        for name in CASE_NAMES:
            with tempfile.TemporaryDirectory(prefix="terminal-cli-m01-") as folder:
                root = Path(folder).resolve(strict=True)
                prepare(root)
                verify_case(label, prefix, name, root)
    print("Only fixed M01 cases tested; no general compatibility or interactive deletion certification.")


if __name__ == "__main__":
    run()
