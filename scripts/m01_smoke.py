"""Fixed M01 filesystem cases; disposable fixtures only, never execute Markdown."""
import platform
from pathlib import Path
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


def fixed_commands(label):
    """All argv tails are literals; no paths or commands supplied by learners."""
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
            "metadata-links": (r"dir /a workspace\note.txt",),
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
            "metadata-links": ("Get-Item -LiteralPath workspace/note.txt | Select-Object -ExpandProperty Name",),
        }
    if label in ("Bash", "Zsh"):
        return {
            "paths": ("pwd -P",),
            "navigation": ("cd workspace && pwd -P",),
            "listing": ("ls -a workspace",),
            "create-files": ("mkdir draft", "touch draft/new.txt"),
            "copy-move": ("cp -i workspace/note.txt workspace/copy.txt",
                          "mv -i workspace/copy.txt workspace/renamed.txt"),
            "delete-safely": ("ls -l workspace/disposable.txt", "rm workspace/disposable.txt"),
            "search-files": ("find workspace -type f -name '*.txt'",),
            "metadata-links": ("stat workspace/note.txt", "ln -s note.txt workspace/link.txt",
                               "ls -ld workspace/link.txt"),
        }
    raise ValueError("unknown shell: " + label)


def junction(path):
    return getattr(path, "is_junction", lambda: False)()


def snapshot(root):
    """Read only regular fixture bytes, without following links or junctions."""
    if root.is_symlink() or junction(root) or not root.is_dir():
        raise RuntimeError("invalid fixture root")
    result = {}

    def walk(folder):
        for path in folder.iterdir():
            name = path.relative_to(root).as_posix()
            info = path.lstat()
            if junction(path):
                raise RuntimeError("unexpected fixture junction: " + name)
            if stat.S_ISLNK(info.st_mode):
                result[name] = ("link", str(path.readlink()))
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


def invoke(label, prefix, command, root):
    if label in ("Windows PowerShell", "PowerShell 7"):
        command = "$ErrorActionPreference = 'Stop'; " + command
    argv = [*prefix, command]
    result = subprocess.run(argv, cwd=root, stdin=subprocess.DEVNULL,
                            capture_output=True, text=True, timeout=15)
    print(f"M01 {label} command={argv!r}; code={result.returncode}; stdout={result.stdout!r}")
    if result.returncode or result.stderr.strip():
        raise RuntimeError(f"fixed M01 command failed: {result.returncode}, {result.stderr!r}")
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


def verify_case(label, prefix, name, root):
    """Operate only on a fresh, known fixture; validate before each mutation."""
    commands = fixed_commands(label)[name]
    state = expected_fixture()
    require_state(root, state)

    def step(index):
        require_state(root, state)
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
        if "note.txt" not in out:
            raise RuntimeError("metadata output missing fixture name")
        if label in ("Bash", "Zsh"):
            step(1)
            state["workspace/link.txt"] = ("link", "note.txt")
            link_output = step(2)
            if "link.txt" not in link_output or "note.txt" not in link_output:
                raise RuntimeError("link inspection missing name or target")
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
