"""Bootstrap checks only; no execution of learner content."""
from pathlib import Path
import re
import sys
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
ROOT_DOCS = ("README", "AGENTS", "AUTHORS", "CHANGELOG", "CODE_OF_CONDUCT",
             "CONTRIBUTING", "SECURITY", "SUPPORT")
SPEC_DOCS = ("constitution", "specification", "implementation-plan",
             "tasks", "acceptance-criteria", "audit")
LOCALES = (".pt-BR", ".es")
ADR_SLUGS = (
    "independent-guide", "localization", "shell-compatibility",
    "safe-execution", "command-catalog", "assessment-model",
    "integration-contract", "runtime-boundaries", "repository-governance",
)
LINK = re.compile(r"(?<!!)\[[^\]\n]+\]\(([^)\s]+)\)")
# Narrow heuristics, not an exhaustive secret scanner.
SECRET = re.compile(
    r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"
    r"|(?:ghp_|github_pat_)[A-Za-z0-9_]{30,}"
    r"|AKIA[A-Z0-9]{16}"
)
PRIVATE_DRIVE = re.compile(r"https://(?:drive|docs)\.google\.com/")

def required_groups():
    for name in ROOT_DOCS:
        yield [name + ".md"] + ["docs/localized/" + name + s + ".md" for s in LOCALES]
    for base in ["docs/roadmap", "docs/adr/README"] + [
        "docs/specs/project-foundation/" + n for n in SPEC_DOCS
    ] + ["docs/adr/" + str(i).zfill(4) + "-" + n
         for i, n in enumerate(ADR_SLUGS, 1)]:
        yield [base + ".md"] + [base + s + ".md" for s in LOCALES]

def safe_target(root, source, target):
    parsed = urlsplit(target)
    if parsed.scheme in ("https", "http", "mailto"):
        return True  # external availability not checked
    if parsed.scheme or parsed.netloc:
        return False
    path = unquote(parsed.path)
    if not path:
        return True  # anchors not checked at bootstrap
    if path.startswith("/") or "\\" in path:
        return False
    candidate = (source.parent / path).resolve()
    return candidate.is_relative_to(root.resolve()) and candidate.is_file()

def validate(root=ROOT):
    errors = []
    for group in required_groups():
        for relative in group:
            path = root / relative
            if not path.is_file():
                errors.append("missing locale: " + relative)
                continue
            try:
                content = path.read_text(encoding="utf-8")
            except UnicodeError:
                errors.append("invalid UTF-8: " + relative)
                continue
            if not content.startswith("# ") or not content.strip():
                errors.append("missing heading: " + relative)
            # Require actual relative links to all three language documents.
            destinations = { (path.parent / unquote(urlsplit(x).path)).resolve()
                             for x in LINK.findall(content)
                             if not urlsplit(x).scheme and urlsplit(x).path }
            for sibling in group:
                if (root / sibling).resolve() not in destinations:
                    errors.append("missing locale link: " + relative + " -> " + sibling)
    for relative in ("LICENSE", ".gitignore", ".gitattributes", ".editorconfig",
                     ".github/workflows/quality.yml"):
        if not (root / relative).is_file():
            errors.append("missing file: " + relative)
    license_path = root / "LICENSE"
    if license_path.is_file() and not license_path.read_text(encoding="utf-8").startswith("MIT License"):
        errors.append("expected MIT license")
    markdown = sorted(p for p in root.rglob("*.md")
                      if not any(x in {".git", ".venv", ".scratch", ".local", "__pycache__"}
                                 for x in p.relative_to(root).parts))
    for path in markdown:
        if path.is_symlink():
            errors.append("symlink: " + str(path.relative_to(root)))
            continue
        content = path.read_text(encoding="utf-8")
        for target in LINK.findall(content):
            if not safe_target(root, path, target):
                errors.append("invalid local link: " + str(path.relative_to(root)) + " -> " + target)
        if PRIVATE_DRIVE.search(content):
            errors.append("private Drive link: " + str(path.relative_to(root)))
    # Scan text files tracked by Git; exclude Git metadata and ignored files.
    import subprocess
    tracked = subprocess.run(["git", "ls-files", "-z"], cwd=root,
                             check=True, capture_output=True).stdout.split(b"\0")
    for raw in filter(None, tracked):
        path = root / raw.decode("utf-8")
        if path.is_symlink():
            errors.append("tracked symlink: " + str(path.relative_to(root)))
            continue
        if not path.is_file():
            errors.append("tracked file missing: " + str(path.relative_to(root)))
            continue
        try:
            content = path.read_text(encoding="utf-8")
        except UnicodeError:
            continue  # binary content not examined
        if SECRET.search(content):
            errors.append("possible secret: " + str(path.relative_to(root)))
    return errors, len(markdown)

if __name__ == "__main__":
    problems, count = validate()
    for problem in problems:
        print(problem, file=sys.stderr)
    print(f"Bootstrap: {count} Markdown files checked; {len(problems)} errors.")
    raise SystemExit(bool(problems))
