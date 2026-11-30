"""Fixed M00 examples; no execution of Markdown or user input."""
import platform
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
from scripts.shell_smoke import cases


def fixed_cases(label, prefix):
    if label == "CMD":
        return [("text", [*prefix, "echo hello world"], 0, "hello world"),
                ("exit", [*prefix, "exit 7"], 7, "")]
    if label in ("Windows PowerShell", "PowerShell 7"):
        return [("text", [*prefix, "Write-Output -InputObject 'hello world'"], 0, "hello world"),
                ("literal", [*prefix, "Write-Output '$name'"], 0, "$name"),
                ("exit", [*prefix, "cmd.exe /d /c exit 7; exit $LASTEXITCODE"], 7, "")]
    if label in ("Bash", "Zsh"):
        return [("text", [*prefix, "printf '%s\\n' 'hello world'"], 0, "hello world"),
                ("literal", [*prefix, "name=student; printf '%s\\n' '$name' \"$name\""], 0, "$name\nstudent"),
                ("exit", [*prefix, "exit 7"], 7, "")]
    raise ValueError("unknown shell: " + label)


def run():
    print("M00 OS: " + platform.platform())
    with tempfile.TemporaryDirectory(prefix="terminal-cli-m00-") as folder:
        for label, smoke, version in cases(sys.platform):
            if smoke[0] != version[0]:
                raise RuntimeError("shell probe mismatch")
            found = shutil.which(smoke[0])
            if found is None:
                raise RuntimeError("required shell missing: " + label)
            exe = str(Path(found).resolve(strict=True))
            version_result = subprocess.run([exe, *version[1:]], cwd=folder, capture_output=True,
                                            text=True, timeout=15, check=True)
            if not version_result.stdout.strip() or version_result.stderr.strip():
                raise RuntimeError("missing version evidence: " + label)
            print(label + ": executable=" + exe + "; version/build=" + version_result.stdout.strip().splitlines()[0])
            for name, argv, code, expected in fixed_cases(label, [exe, *smoke[1:-1]]):
                result = subprocess.run(argv, cwd=folder, capture_output=True, text=True, timeout=15)
                if result.returncode != code or result.stdout.strip() != expected or result.stderr.strip():
                    raise RuntimeError(f"{label} {name}: unexpected result {result.returncode}, {result.stdout!r}, {result.stderr!r}")
                print(f"M00 {label} {name}: {argv!r} -> code={code}, stdout={expected!r}; PASS")
    print("Only fixed M00 cases tested; Git Bash, WSL, emulators and other examples remain unverified.")


if __name__ == "__main__":
    run()
