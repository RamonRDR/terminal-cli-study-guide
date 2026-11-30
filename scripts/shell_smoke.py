"""Fixed, isolated bootstrap smoke tests. Not a compatibility certification."""
import platform
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

MARKER = "terminal-cli-bootstrap"


def cases(platform_id):
    """Return (label, smoke argv, version argv) for each required shell."""
    if platform_id == "win32":
        return [
            ("CMD", ["cmd.exe", "/d", "/c", "echo " + MARKER],
             ["cmd.exe", "/d", "/c", "ver"]),
            ("Windows PowerShell", ["powershell.exe", "-NoProfile", "-NonInteractive", "-Command", "Write-Output '" + MARKER + "'"],
             ["powershell.exe", "-NoProfile", "-NonInteractive", "-Command", "$PSVersionTable.PSVersion.ToString()"]),
            ("PowerShell 7", ["pwsh", "-NoProfile", "-NonInteractive", "-Command", "Write-Output '" + MARKER + "'"],
             ["pwsh", "-NoProfile", "-NonInteractive", "-Command", "$PSVersionTable.PSVersion.ToString()"]),
        ]
    bash = ("Bash", ["bash", "--noprofile", "--norc", "-c", "printf '%s\\n' " + MARKER],
            ["bash", "--version"])
    if platform_id == "darwin":
        return [("Zsh", ["zsh", "-f", "-c", "printf '%s\\n' " + MARKER],
                 ["zsh", "--version"]), bash]
    if platform_id.startswith("linux"):
        return [bash]
    raise ValueError("unsupported runner platform")


def execute(executable, args, directory):
    return subprocess.run([executable, *args[1:]], cwd=directory,
                          capture_output=True, text=True, timeout=15, check=True)


def run(platform_id=None):
    platform_id = sys.platform if platform_id is None else platform_id
    print("OS: " + platform.platform())
    with tempfile.TemporaryDirectory(prefix="terminal-cli-") as directory:
        for label, args, version_args in cases(platform_id):
            if args[0] != version_args[0]:
                raise RuntimeError("version probe shell mismatch: " + label)
            located = shutil.which(args[0])
            if located is None:
                raise RuntimeError("required shell missing: " + label)
            executable = str(Path(located).resolve(strict=True))
            version = execute(executable, version_args, directory)
            version_lines = [line.strip() for line in version.stdout.splitlines() if line.strip()]
            if not version_lines or version.stderr.strip():
                raise RuntimeError("missing or invalid shell version evidence: " + label)
            print(label + ": executable=" + executable)
            # CMD's built-in VER reports the Windows version/build, not a
            # separate shell semantic version. PowerShell returns its own version.
            version_kind = "Windows version/build" if label == "CMD" else "shell version"
            print(label + ": " + version_kind + "=" + version_lines[0])
            result = execute(executable, args, directory)
            if result.stdout.strip() != MARKER or result.stderr.strip():
                raise RuntimeError("unexpected smoke result: " + label)
            print(label + ": fixed command passed")
    print("Smoke scope only; no WSL, Git Bash, emulator or full compatibility claim.")


if __name__ == "__main__":
    run()
