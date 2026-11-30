"""Fixed, isolated bootstrap smoke tests. Not a compatibility certification."""
import shutil
import subprocess
import sys
import tempfile

MARKER = "terminal-cli-bootstrap"

def cases(platform):
    if platform == "win32":
        return [
            ("CMD", ["cmd.exe", "/d", "/c", "echo " + MARKER]),
            ("Windows PowerShell", ["powershell.exe", "-NoProfile", "-NonInteractive", "-Command", "Write-Output '" + MARKER + "'"]),
            ("PowerShell 7", ["pwsh", "-NoProfile", "-NonInteractive", "-Command", "Write-Output '" + MARKER + "'"]),
        ]
    if platform == "darwin":
        return [("Zsh", ["zsh", "-f", "-c", "printf '%s\\n' " + MARKER]),
                ("Bash", ["bash", "--noprofile", "--norc", "-c", "printf '%s\\n' " + MARKER])]
    if platform.startswith("linux"):
        return [("Bash", ["bash", "--noprofile", "--norc", "-c", "printf '%s\\n' " + MARKER])]
    raise ValueError("unsupported runner platform")

def run():
    with tempfile.TemporaryDirectory(prefix="terminal-cli-") as directory:
        for label, args in cases(sys.platform):
            if shutil.which(args[0]) is None:
                raise RuntimeError("required shell missing: " + label)
            result = subprocess.run(args, cwd=directory, capture_output=True,
                                    text=True, timeout=15, check=True)
            if result.stdout.strip() != MARKER or result.stderr.strip():
                raise RuntimeError("unexpected smoke result: " + label)
            print(label + ": fixed command passed")
    print("Smoke scope only; no WSL, Git Bash, emulator or full compatibility claim.")

if __name__ == "__main__":
    run()
