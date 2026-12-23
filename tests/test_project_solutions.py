"""Run the published reference solutions of the practical projects.

Every shell found on this machine runs every case in a private temporary root.
Python prepares the fixtures and compares the results; it never does the work
of a solution.
"""

import os
import re
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WINDOWS = os.name == "nt"
EOL = b"\r\n" if WINDOWS else b"\n"
REPORT = "demo report.txt"
LOCALES = ("README.md", "README.pt-BR.md", "README.es.md")
FILES = ("solution.sh", "solution.cmd", "solution.ps1")
SENTINEL = b"DO-NOT-TOUCH"

WORKSPACE = {"input": None, "input/" + REPORT: b"READY", "output": None, "logs": None}
DATA = {"data": None, "data/a.txt": b"A", "data/" + REPORT: b"XYZ"}
LOG = b"INFO|task_started\nWARN|retry_requested\nERROR|task_failed\nINFO|task_finished\n"
ORDERS = b"A|2\nB|3\n"
PRIVATE = {"M07_PRIVATE": "DO-NOT-REPORT"}
DEMO = dict(PRIVATE, M07_MODE="demo")


def pair(folder, first=b"ABC"):
    return {folder: None, folder + "/a.txt": first, folder + "/" + REPORT: b"READY"}


def lines(data):
    return data.replace(b"\n", EOL)


def without(tree, name):
    return {key: value for key, value in tree.items() if key != name}


TOTAL = "native total"  # The bytes that the running shell itself wrote.
PUBLISHED = {"orders.txt": lines(ORDERS), "result.txt": TOTAL}

# name: (initial tree, environment, [(arguments, status, stdout lines, error)], final tree)
CASES = {
    "workspace-builder": {
        "create and repeat": ({}, {}, [([], 0, ["created"], ""), ([], 0, ["unchanged"], "")], WORKSPACE),
        "output is a file": ({"output": b"KEEP"}, {}, [([], 2, [], "conflict")], None),
        "partial": ({"input": None}, {}, [([], 2, [], "conflict")], None),
        "extra entry": (dict(WORKSPACE, extra=b"Q"), {}, [([], 2, [], "conflict")], None),
        "wrong bytes": (dict(WORKSPACE, **{"input/" + REPORT: b"READX"}), {}, [([], 2, [], "conflict")], None),
        "command in the file": (dict(WORKSPACE, **{"input/" + REPORT: b'"&ver'}), {}, [([], 2, [], "conflict")], None),
        "used output": (dict(WORKSPACE, **{"output/x.txt": b""}), {}, [([], 2, [], "conflict")], None),
        "odd name only": ({";x": b""}, {}, [([], 2, [], "conflict")], None),
    },
    "file-inventory-reporter": {
        "report and repeat": (DATA, {}, [([], 0, ["data/a.txt|1", "data/demo report.txt|3", "count=2"], "")] * 2, None),
        "extra": (dict(DATA, **{"data/extra.txt": b"Q"}), {}, [([], 2, [], "unexpected-inventory")], None),
        "hidden extra": (dict(DATA, **{"data/.extra": b"Q"}), {}, [([], 2, [], "unexpected-inventory")], None),
        "missing": (without(DATA, "data/a.txt"), {}, [([], 2, [], "unexpected-inventory")], None),
        "odd name": ({**without(DATA, "data/a.txt"), "data/;x": b"A"}, {}, [([], 2, [], "unexpected-inventory")], None),
        "size": (dict(DATA, **{"data/a.txt": b"AA"}), {}, [([], 2, [], "unexpected-inventory")], None),
        "directory": (dict(DATA, **{"data/sub": None}), {}, [([], 2, [], "unexpected-inventory")], None),
        "empty data": ({"data": None}, {}, [([], 2, [], "unexpected-inventory")], None),
        "no data": ({}, {}, [([], 2, [], "unexpected-inventory")], None),
    },
    "environment-inspector": {
        "report and repeat": ({}, DEMO, [([], 0, ["M07_MODE=demo", "M07_REGION=ABSENT"], "")] * 2, None),
        "region present": ({}, dict(DEMO, M07_REGION="DO-NOT-REPORT"),
                           [([], 0, ["M07_MODE=demo", "M07_REGION=PRESENT"], "")], None),
        "mode missing": ({}, PRIVATE, [([], 2, [], "mode-missing-or-invalid")], None),
        "private value in mode": ({}, dict(PRIVATE, M07_MODE="DO-NOT-REPORT"),
                                  [([], 2, [], "mode-missing-or-invalid")], None),
        "command in mode": ({}, dict(PRIVATE, M07_MODE='x" & echo DO-NOT-REPORT & rem "'),
                            [([], 2, [], "mode-missing-or-invalid")], None),
    },
    "log-analyzer": {
        "summary and repeat": ({"events.log": lines(LOG)}, {}, [([], 0, ["INFO=2", "WARN=1", "ERROR=1"], "")] * 2, None),
        "malformed": ({"events.log": lines(LOG + b"BROKEN|retry\n")}, {}, [([], 2, [], "syntax")], None),
        "extra separator": ({"events.log": lines(LOG.replace(b"task_failed", b"task|failed"))}, {},
                            [([], 2, [], "syntax")], None),
        "uppercase event": ({"events.log": lines(LOG.replace(b"task_failed", b"tasK_failed"))}, {},
                            [([], 2, [], "syntax")], None),
        "blank line": ({"events.log": lines(LOG + b"\n")}, {}, [([], 2, [], "syntax")], None),
        "no final newline": ({"events.log": lines(LOG)[:-len(EOL)]}, {}, [([], 2, [], "syntax")], None),
        "empty": ({"events.log": b""}, {}, [([], 2, [], "syntax")], None),
        "wrong count": ({"events.log": lines(LOG.replace(b"INFO|task_finished", b"WARN|task_finished"))}, {},
                        [([], 2, [], "semantic")], None),
        "blank LF lines": ({"events.log": lines(LOG) + b"\n\n"}, {}, [([], 2, [], "syntax")], None),
        "blank first line": ({"events.log": lines(b"\n" + LOG)}, {}, [([], 2, [], "syntax")], None),
        "blank middle line": ({"events.log": lines(LOG.replace(b"WARN", b"\nWARN"))}, {}, [([], 2, [], "syntax")], None),
        "blank lines only": ({"events.log": lines(b"\n\n")}, {}, [([], 2, [], "syntax")], None),
        "missing": ({}, {}, [([], 2, [], "input")], None),
    },
    "backup-restore-utility": {
        "restore and repeat": (pair("source"), {}, [([], 0, ["restored"], ""), ([], 0, ["already-verified"], "")],
                               {**pair("source"), **pair("backup"), **pair("restored")}),
        "valid backup": ({**pair("source"), **pair("backup")}, {}, [([], 0, ["restored"], "")],
                         {**pair("source"), **pair("backup"), **pair("restored")}),
        "corrupt backup": ({**pair("source"), **pair("backup", b"ABD")}, {}, [([], 2, [], "backup")], None),
        "occupied restored": ({**pair("source"), "restored": b"KEEP"}, {}, [([], 2, [], "restored")], None),
        "restored without backup": ({**pair("source"), **pair("restored")}, {}, [([], 2, [], "backup-missing")], None),
        "wrong source": (pair("source", b"ABD"), {}, [([], 2, [], "source")], None),
        "command in backup": ({**pair("source"), **pair("backup", b'"&b')}, {}, [([], 2, [], "backup")], None),
        "extra in source": (dict(pair("source"), **{"source/x": b""}), {}, [([], 2, [], "source")], None),
    },
    "cross-platform-health-check": {
        "report and repeat": ({"health.txt": b"READY"}, {}, [([], 0, ["os=*", "shell=*", "tool=OK", "read=OK"], "")] * 2, None),
        "missing": ({}, {}, [([], 2, [], "read")], None),
        "wrong bytes": ({"health.txt": b"READX"}, {}, [([], 2, [], "read")], None),
        "command in the file": ({"health.txt": b'"&ver'}, {}, [([], 2, [], "read")], None),
        "extra newline": ({"health.txt": b"READY\n"}, {}, [([], 2, [], "read")], None),
    },
    "resilient-automation-pipeline": {
        "publish and repeat": ({"orders.txt": lines(ORDERS)}, {},
                               [([], 0, ["published"], ""), (["normal"], 0, ["unchanged"], "")], PUBLISHED),
        "injected, no result": ({"orders.txt": lines(ORDERS)}, {}, [(["inject"], 7, [], "injected")], None),
        "injected, prior result": ({"orders.txt": lines(ORDERS)}, {},
                                   [([], 0, ["published"], ""), (["inject"], 7, [], "injected")], PUBLISHED),
        "malformed": ({"orders.txt": lines(b"A|2\nB|x\n")}, {}, [([], 2, [], "input")], None),
        "duplicate": ({"orders.txt": lines(b"A|2\nA|3\n")}, {}, [([], 2, [], "input")], None),
        "third record": ({"orders.txt": lines(ORDERS + b"A|0\n")}, {}, [([], 2, [], "input")], None),
        "blank record": ({"orders.txt": lines(ORDERS + b"\n")}, {}, [([], 2, [], "input")], None),
        "same size, blank records": ({"orders.txt": ORDERS + b"\n\n"}, {}, [([], 2, [], "input")], None),
        "same size, no newline": ({"orders.txt": b"A|2\r\nB|3\r\r"}, {}, [([], 2, [], "input")], None),
        "same size, mixed newlines": ({"orders.txt": b"A|2\r\r\nB|3\n"}, {}, [([], 2, [], "input")], None),
        "no final newline": ({"orders.txt": lines(ORDERS)[:-len(EOL)]}, {}, [([], 2, [], "input")], None),
        "wrong total": ({"orders.txt": lines(b"A|2\nB|4\n")}, {}, [([], 2, [], "total")], None),
        "conflicting result": ({"orders.txt": lines(ORDERS), "result.txt": b"KEEP"}, {},
                               [([], 2, [], "result-conflict")], None),
        "same size, second line": ({"orders.txt": lines(ORDERS), "result.txt": b"total=5\nX"}, {},
                                   [([], 2, [], "result-conflict")], None),
        "same size, other ending": ({"orders.txt": lines(ORDERS), "result.txt": b"total=5\r\r"}, {},
                                    [([], 2, [], "result-conflict")], None),
        "result is a directory": ({"orders.txt": lines(ORDERS), "result.txt": None}, {},
                                  [([], 2, [], "result-conflict")], None),
        "command in result": ({"orders.txt": lines(ORDERS), "result.txt": b'"&ver&rem'}, {},
                              [([], 2, [], "result-conflict")], None),
        "foreign stage": ({"orders.txt": lines(ORDERS), "stage.txt": b"KEEP"}, {}, [([], 2, [], "stage-exists")], None),
        "unknown mode": ({"orders.txt": lines(ORDERS)}, {}, [(["other"], 2, [], "mode")], None),
    },
}


def shells():
    """Name, script and command prefix of every shell on this machine."""
    system = Path(os.environ.get("SystemRoot", "C:/Windows")) / "System32"
    options = ["-NoProfile", "-NonInteractive", "-File"]
    if WINDOWS:
        found = [("cmd", "solution.cmd", [str(system / "cmd.exe"), "/d", "/c"]),
                 ("powershell", "solution.ps1",
                  [str(system / "WindowsPowerShell/v1.0/powershell.exe"), *options])]
    else:
        found = [("bash", "solution.sh", [shutil.which("bash") or "/bin/bash", "--noprofile", "--norc"])]
        if shutil.which("zsh"):
            found.append(("zsh", "solution.sh", [shutil.which("zsh"), "-f"]))
    if shutil.which("pwsh"):
        found.append(("pwsh", "solution.ps1", [shutil.which("pwsh"), *options]))
    return found


def snapshot(root):
    """Bytes and modification time of every entry, root excluded."""
    result = {}
    for path in sorted(root.rglob("*")):
        data = None if path.is_dir() else path.read_bytes()
        result[path.relative_to(root).as_posix()] = (data, path.stat().st_mtime_ns)
    return result


def contents(state):
    return {name: value[0] for name, value in state.items()}


def documents(project):
    return [ROOT / "projects" / project / "solution" / name for name in LOCALES]


class ProjectSolutionTests(unittest.TestCase):
    maxDiff = None

    def run_case(self, shell, project, case):
        name, script, prefix = shell
        tree, extra, steps, final = CASES[project][case]
        env = {key: value for key, value in os.environ.items() if not key.upper().startswith("M07_")}
        env.update(extra)
        with tempfile.TemporaryDirectory() as folder:
            base = Path(folder)
            shutil.copyfile(ROOT / "projects" / project / "solution" / script, base / script)
            (base / "sentinel.txt").write_bytes(SENTINEL)
            root = base / "work space"
            root.mkdir()
            for path in sorted(tree):
                if tree[path] is None:
                    (root / path).mkdir()
                else:
                    (root / path).write_bytes(tree[path])
            relative = "..\\" + script if WINDOWS else "../" + script
            before = snapshot(root)
            for number, (arguments, status, stdout, error) in enumerate(steps):
                result = subprocess.run([*prefix, relative, *arguments], cwd=root, env=env, timeout=60,
                                        stdin=subprocess.DEVNULL, capture_output=True)
                out, err = result.stdout.decode(), result.stderr.decode()
                self.assertEqual(result.returncode, status, out + err)
                shown = out.splitlines()
                if project == "cross-platform-health-check" and status == 0:
                    self.check_health(name, shown)
                    shown[:2] = ["os=*", "shell=*"]
                self.assertEqual(shown, stdout)
                self.assertEqual(err.split(), ["error=" + error] if error else [])
                self.assertNotIn("PRIVATE", out + err)
                self.assertNotIn("DO-NOT-REPORT", out + err)
                after = snapshot(root)
                if number or final is None:
                    # A repeat or a rejection writes nothing, not even the same bytes.
                    self.assertEqual(after, before)
                before = after
            if final is not None:
                expected = {key: self.native_total(name) if value is TOTAL else value
                            for key, value in final.items()}
                self.assertEqual(contents(before), expected)
            self.assertEqual((base / "sentinel.txt").read_bytes(), SENTINEL)
            self.assertEqual({path.name for path in base.iterdir()}, {script, "sentinel.txt", root.name})

    @staticmethod
    def native_total(name):
        return b"total=5\r\n" if name == "cmd" else b"total=5\n"

    def check_health(self, name, shown):
        system = "windows" if WINDOWS else {"Darwin": "macos"}.get(os.uname().sysname, "linux")
        self.assertEqual(shown[0], "os=" + system)
        family = "powershell" if name == "pwsh" else name
        self.assertRegex(shown[1], r"^shell=" + family + r" [0-9]+\.[0-9]+[^ /\\]*$")

    def check_other_system(self, prefix):
        """The PowerShell health check is for Windows and says so elsewhere."""
        script = ROOT / "projects/cross-platform-health-check/solution/solution.ps1"
        result = subprocess.run([*prefix, str(script)], stdin=subprocess.DEVNULL, capture_output=True, timeout=60)
        self.assertEqual((result.returncode, result.stdout, result.stderr.split()), (2, b"", [b"error=os"]))

    def test_every_case_in_every_shell(self):
        count = 0
        for shell in shells():
            for project, cases in CASES.items():
                if not WINDOWS and shell[0] == "pwsh" and project == "cross-platform-health-check":
                    with self.subTest(shell="pwsh", project=project, case="other system"):
                        self.check_other_system(shell[2])
                    continue
                for case in cases:
                    with self.subTest(shell=shell[0], project=project, case=case):
                        self.run_case(shell, project, case)
                        count += 1
        print("project solutions:", ", ".join(shell[0] for shell in shells()), "-", count, "cases passed")

    def test_environment_commands_shown_on_every_page(self):
        """The learner commands that start the child produce the report shown."""
        blocks = {"solution.sh": "bash", "solution.cmd": "bat", "solution.ps1": "powershell"}
        pages = documents("environment-inspector")
        for language in blocks.values():
            shown = {re.search("```" + language + "\n(.*?)```", page.read_text(encoding="utf-8"), re.S)[1]
                     for page in pages}
            self.assertEqual(len(shown), 1)
        text = pages[0].read_text(encoding="utf-8")
        env = {key: value for key, value in os.environ.items() if not key.upper().startswith("M07_")}
        env["M07_REGION"] = "outer"
        for name, script, prefix in shells():
            with self.subTest(shell=name), tempfile.TemporaryDirectory() as folder:
                base = Path(folder)
                root = base / "root"
                root.mkdir()
                shutil.copyfile(pages[0].parent / script, base / script)
                block = re.search("```" + blocks[script] + "\n(.*?)```", text, re.S)[1]
                run = "run" + Path(script).suffix
                (base / run).write_bytes(block.replace("\n", "\r\n").encode() if name == "cmd" else block.encode())
                relative = "..\\" + run if WINDOWS else "../" + run
                result = subprocess.run([*prefix, relative], cwd=root, env=env, timeout=60,
                                        stdin=subprocess.DEVNULL, capture_output=True)
                self.assertEqual((result.returncode, result.stdout.decode().splitlines(), result.stderr),
                                 (0, ["M07_MODE=demo", "M07_REGION=ABSENT"], b""))

    def test_pages_link_the_files_and_the_project(self):
        self.assertEqual(len(CASES), 7)
        for project in CASES:
            for page in documents(project):
                with self.subTest(project=project, page=page.name):
                    text = page.read_text(encoding="utf-8")
                    for name in FILES:
                        self.assertTrue((page.parent / name).is_file())
                        self.assertIn("](" + name + ")", text)
                    self.assertIn("](../" + page.name + ")", text)
                    project_page = (page.parents[1] / page.name).read_text(encoding="utf-8")
                    self.assertIn("](solution/" + page.name + ")", project_page)

    def test_pages_show_checked_results(self):
        for project, cases in CASES.items():
            errors = {error for case in cases.values() for *_, error in case[2] if error}
            words = {line for case in cases.values() for _, _, out, _ in case[2] for line in out if "*" not in line}
            for page in documents(project):
                with self.subTest(project=project, page=page.name):
                    text = page.read_text(encoding="utf-8")
                    self.assertEqual(set(re.findall(r"`error=([a-z-]+)`", text)), errors)
                    for word in words:
                        self.assertIn(word, text)


if __name__ == "__main__":
    unittest.main()
