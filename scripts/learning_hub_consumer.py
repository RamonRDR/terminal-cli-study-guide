"""Offline reference consumer. Run only from independently approved tooling.

The repository object database and Git installation are trusted local inputs;
the pinned content is data, never a Python import root or checkout.
"""
import argparse
from collections import Counter
import hashlib
from html import unescape
from html.parser import HTMLParser
from io import StringIO
import os
from pathlib import Path
import re
import shutil
import stat
import subprocess
import sys
import tempfile
import threading
import time
import unicodedata
from urllib.parse import unquote, urlsplit

from scripts import validate as bootstrap
from scripts import validate_curriculum as curriculum
# The pinned reference snapshot is judged by frozen tooling, not by the
# current validators, so later curriculum corrections cannot change it.
from scripts.reference_tooling import validate_catalog as commands
from scripts.reference_tooling import validate_assessments as assessments
from scripts.reference_tooling import validate_interviews as interviews
from scripts.reference_tooling import validate_mocks as mocks

ROOT = Path(__file__).resolve().parents[1]
LOCK_SCHEMA = "schemas/revision-lock.schema.json"
REFERENCE = "tests/fixtures/learning-hub/reference-lock.json"
PAIRS = {
    "manifest": ("curriculum/manifest.json", "schemas/curriculum-manifest.schema.json"),
    "commands": ("curriculum/command-catalog.json", "schemas/command-catalog.schema.json"),
    "assessments": ("curriculum/assessment-catalog.json", "schemas/assessment-catalog.schema.json"),
    "interviews": ("curriculum/interview-catalog.json", "schemas/interview-catalog.schema.json"),
    "mocks": ("curriculum/mock-catalog.json", "schemas/mock-catalog.schema.json"),
}
VERSIONS = dict.fromkeys(PAIRS, "1.0.0")
VERSIONS["manifest"] = "0.2.0"
EVIDENCE = "docs/specs/command-reference/evidence-map.json"
PIN_PATHS = {p for pair in PAIRS.values() for p in pair} | {EVIDENCE}
OID = re.compile(r"[0-9a-f]{40}")
COMPONENT = re.compile(r"[A-Za-z0-9_.-]{1,120}")
RESERVED = re.compile(r"(?:con|prn|aux|nul|com[0-9]|lpt[0-9])(?:\..*)?", re.I)
MAX_FILES = 1024
MAX_DIRS = 1024
MAX_BLOB = 4 * 1024 * 1024
MAX_TOTAL = 32 * 1024 * 1024
MAX_LOCK = 32 * 1024
MAX_GIT_SECONDS = 60
TOTAL_SECONDS = 240
MAX_DEPTH = 32
# Bounded guide-side reference grammar; not a Markdown renderer.
FENCE = re.compile(r"^[ ]{0,3}(\x60{3,}|~{3,})(.*)$")
BACKTICKS = re.compile(r"\x60+")
HTML_START = re.compile(r"</?[A-Za-z][A-Za-z0-9-]*(?=[\s/>]|$)")
LABEL = r"(?:[^\[\]\n]|\[[^\[\]\n]*\])*"
DEST = r"(?:<[^<>\n]+>|(?:[^\s()<>\n]|\([^()\n]*\))+)"
TITLE = r"""(?:[ \t]+(?:"[^"\n]*"|'[^'\n]*'|\([^()\n]*\)))?"""
LINK_TAIL = r"\]\([ \t]*(" + DEST + r")" + TITLE + r"[ \t]*\)"
INLINE_LINK = re.compile(r"!?\[(" + LABEL + r")" + LINK_TAIL)
INLINE_SUFFIX = re.compile(LINK_TAIL)
LINK_LABEL = re.compile(LABEL)
DEFINITION = re.compile(r"^[ ]{0,3}\[([^\]\n]+)\]:[ \t]*(" + DEST + r")" + TITLE + r"[ \t]*$")
DEFINITION_START = re.compile(r"^[ ]{0,3}\[[^\]\n]+\]:")
REFERENCE_LINK = re.compile(r"!?\[(" + LABEL + r")\]\[([^\]\n]*)\]")
SHORT_REFERENCE = re.compile(r"!?\[(" + LABEL + r")\]")
HTML_TAG = re.compile(r"""</?[A-Za-z][A-Za-z0-9-]*(?=[\s/>])(?:[^<>"']|"[^"]*"|'[^']*')*>""")
HEADING_PREFIX = re.compile(r"^[ ]{0,3}#{1,6}[ \t]+")
SETEXT = re.compile(r"^[ ]{0,3}(?:=+|-+)[ \t]*$")
ACTIVE_ATTRIBUTES = {"href", "src", "srcset", "poster", "action", "formaction",
                     "data", "xlink:href", "background", "cite", "longdesc", "ping"}
MAX_REFERENCES = 20000
MAX_REFERENCE_LINE = 16384
MAX_REFERENCE_LINES = 32768
MAX_REFERENCE_TOTAL_LINES = 131072
MAX_REFERENCE_LINE_WORK = 1048576
MAX_REFERENCE_WORK = 64 * 1024 * 1024
HTML_TOKEN = re.compile(r"\0H[0-9]+\0")


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def remaining(deadline):
    seconds = deadline - time.monotonic()
    require(seconds > 0, "total deadline exceeded")
    return seconds


def object_hash(kind, data):
    return hashlib.sha1(kind.encode("ascii") + b" " + str(len(data)).encode("ascii")
                        + b"\0" + data).hexdigest()


def oid(value):
    return type(value) is str and OID.fullmatch(value) is not None


def plain(info, directory=False):
    kind = stat.S_ISDIR if directory else stat.S_ISREG
    return (kind(info.st_mode) and not getattr(info, "st_file_attributes", 0) & 0x400
            and (directory or info.st_nlink == 1))


def bounded_file(path, ceiling):
    info = path.lstat()
    require(plain(info) and info.st_size <= ceiling, "unsafe file type or size")
    with path.open("rb") as stream:
        data = stream.read(ceiling + 1)
    require(len(data) == info.st_size and len(data) <= ceiling, "file changed or oversized")
    return data


def strict_lock(path):
    lock = assessments.strict_json(bounded_file(path, MAX_LOCK))
    schema = assessments.strict_json(bounded_file(ROOT / LOCK_SCHEMA, MAX_LOCK))
    assessments.check_node(lock, schema, {})
    require(set(lock) == {"lockVersion", "guideId", "revision", "tree", "versions", "blobs"}
            and lock["lockVersion"] == "1.0.0"
            and lock["guideId"] == "terminal-cli-study-guide"
            and lock["versions"] == VERSIONS and set(lock["blobs"]) == PIN_PATHS
            and all(oid(x) for x in [lock["revision"], lock["tree"], *lock["blobs"].values()]),
            "invalid lock contract")
    reference = assessments.strict_json(bounded_file(ROOT / REFERENCE, MAX_LOCK))
    if lock["revision"] == reference["revision"]:
        require(lock == reference, "mixed reference lock")
    return lock


class Git:
    """Bound both input and output; kill and reap on timeout or overflow."""

    def __init__(self, repository, deadline):
        self.repository = repository
        self.deadline = deadline
        binary = shutil.which("git")
        require(binary is not None, "trusted Git unavailable")
        self.binary = str(Path(binary).resolve(strict=True))
        self.env = {k: os.environ[k] for k in ("SYSTEMROOT", "WINDIR", "PATH", "TEMP", "TMP")
                    if k in os.environ}
        self.env.update(GIT_CONFIG_NOSYSTEM="1", GIT_CONFIG_GLOBAL=os.devnull,
                        GIT_CONFIG_SYSTEM=os.devnull, GIT_NO_REPLACE_OBJECTS="1",
                        GIT_NO_LAZY_FETCH="1", GIT_ALLOW_PROTOCOL="",
                        GIT_PROTOCOL_FROM_USER="0", GIT_TERMINAL_PROMPT="0",
                        GIT_OPTIONAL_LOCKS="0", LC_ALL="C")
        config = self.run(["config", "--local", "--no-includes", "--null", "--list"],
                          cap=MAX_LOCK)
        for item in config.split(b"\0"):
            key = item.split(b"\n", 1)[0].lower()
            require(not (key.startswith((b"include.", b"includeif."))
                         or key in (b"extensions.partialclone", b"extensions.worktreeconfig")
                         or key.endswith((b".promisor", b".partialclonefilter"))),
                    "partial/promisor or indirect Git configuration")
        common = self.run(["rev-parse", "--path-format=absolute", "--git-common-dir"],
                          cap=8192).decode("utf-8").strip()
        require(Path(common).is_absolute(), "invalid Git common directory")
        self.common = Path(common).resolve(strict=True)
        git_dir = self.run(["rev-parse", "--absolute-git-dir"], cap=8192).decode("utf-8").strip()
        require(Path(git_dir).is_absolute(), "invalid Git directory")
        self.git_dir = Path(git_dir).resolve(strict=True)
        pack = self.common / "objects" / "pack"
        if pack.exists():
            require(not any(pack.glob("*.promisor")), "promisor pack")
        require(self.run(["rev-parse", "--show-object-format"], cap=128).strip() == b"sha1",
                "unsupported object format")

    def run(self, args, data=b"", cap=MAX_TOTAL):
        timeout = min(MAX_GIT_SECONDS, remaining(self.deadline))
        end = time.monotonic() + timeout
        require(len(data) <= 128 * 1024, "Git input bound")
        proc = subprocess.Popen([self.binary, "--no-replace-objects", "--no-optional-locks",
                                 "-C", str(self.repository), *args],
                                env=self.env, shell=False, stdin=subprocess.PIPE,
                                stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
        result = bytearray()
        failures = []

        def writer():
            try:
                with proc.stdin:
                    proc.stdin.write(data)
            except (OSError, ValueError):
                failures.append("Git input failed")

        def reader():
            try:
                with proc.stdout:
                    while True:
                        block = proc.stdout.read(min(65536, cap + 1 - len(result)))
                        if not block:
                            return
                        result.extend(block)
                        if len(result) > cap:
                            failures.append("Git output bound exceeded")
                            proc.kill()
                            return
            except (OSError, ValueError):
                failures.append("Git output failed")

        threads = [threading.Thread(target=writer, daemon=True),
                   threading.Thread(target=reader, daemon=True)]
        try:
            for worker in threads:
                worker.start()
            proc.wait(timeout=max(0, end - time.monotonic()))
            for worker in threads:
                worker.join(max(0, end - time.monotonic()))
            require(not any(worker.is_alive() for worker in threads), "Git pipe deadline")
            require(not failures and proc.returncode == 0, "Git operation failed or exceeded bound")
            return bytes(result)
        finally:
            if proc.poll() is None:
                proc.kill()
            proc.wait(timeout=5)
            for worker in threads:
                if worker.ident is not None:
                    worker.join(5)

    def objects(self, ids, kind, budget, limit=MAX_BLOB):
        multiplicity = Counter(ids)
        ids = sorted(multiplicity)
        require(len(ids) <= MAX_FILES + MAX_DIRS and all(map(oid, ids)), "object request bound")
        if not ids:
            return {}
        request = ("\n".join(ids) + "\n").encode("ascii")
        headers = self.run(["cat-file", "--batch-check"], request, cap=len(ids) * 128)
        rows = headers.splitlines()
        require(len(rows) == len(ids), "missing object metadata")
        sizes = {}
        for expected, row in zip(ids, rows):
            fields = row.decode("ascii").split()
            require(len(fields) == 3 and fields[:2] == [expected, kind]
                    and re.fullmatch(r"[0-9]{1,9}", fields[2]), "object type or ID mismatch")
            size = int(fields[2])
            require(size <= limit, "object size bound")
            sizes[expected] = size
        total = sum(sizes.values())
        require(total <= budget and sum(sizes[k] * multiplicity[k] for k in ids) <= budget,
                "expanded object batch budget")
        raw = self.run(["cat-file", "--batch"], request, cap=total + len(ids) * 128)
        offset = 0
        objects = {}
        for expected in ids:
            size = sizes[expected]
            header = f"{expected} {kind} {size}\n".encode("ascii")
            require(raw.startswith(header, offset), "object batch header mismatch")
            offset += len(header)
            value = raw[offset:offset + size]
            offset += size
            require(raw[offset:offset + 1] == b"\n" and len(value) == size
                    and object_hash(kind, value) == expected, "object hash or length mismatch")
            offset += 1
            objects[expected] = value
        require(offset == len(raw), "extra object bytes")
        return objects


def component(raw):
    name = raw.decode("ascii", errors="strict")
    require(COMPONENT.fullmatch(name) and name not in (".", "..")
            and not name.endswith(".") and name.casefold() != ".git"
            and not RESERVED.fullmatch(name), "unsafe tree component")
    return name


def tree_entries(data):
    offset = 0
    while offset < len(data):
        space = data.find(b" ", offset)
        zero = data.find(b"\0", space + 1)
        require(offset < space < zero and zero + 21 <= len(data), "malformed tree object")
        mode = data[offset:space]
        require(mode in (b"40000", b"100644"), "unsupported tree mode")
        name = component(data[space + 1:zero])
        yield mode, name, data[zero + 1:zero + 21].hex()
        offset = zero + 21


def snapshot(git, lock):
    commit = git.objects([lock["revision"]], "commit", MAX_BLOB)[lock["revision"]]
    header = commit.split(b"\n\n", 1)[0].splitlines()
    expected = b"tree " + lock["tree"].encode("ascii")
    require(header and header[0] == expected
            and sum(line.startswith(b"tree ") for line in header) == 1, "commit/tree mismatch")
    pending = [("", lock["tree"])]
    dirs = set()
    files = {}
    folded = set()
    tree_budget = MAX_TOTAL
    for _ in range(MAX_DEPTH + 1):
        if not pending:
            break
        remaining(git.deadline)
        batch = git.objects([x[1] for x in pending], "tree", tree_budget)
        tree_budget -= sum(map(len, batch.values()))
        next_level = []
        for parent, tree in pending:
            for mode, name, child in tree_entries(batch[tree]):
                path = parent + "/" + name if parent else name
                require(len(path) <= 240 and path.casefold() not in folded,
                        "tree path or case/prefix collision")
                folded.add(path.casefold())
                if mode == b"40000":
                    dirs.add(path)
                    require(len(dirs) <= MAX_DIRS, "directory count bound")
                    next_level.append((path, child))
                else:
                    files[path] = child
                    require(len(files) <= MAX_FILES, "file count bound")
        pending = next_level
    require(not pending, "tree depth bound")
    require(all(files.get(p) == v for p, v in lock["blobs"].items()), "lock blob mismatch")
    data = git.objects(list(files.values()), "blob", MAX_TOTAL)
    total = sum(len(data[v]) for v in files.values())
    require(total <= MAX_TOTAL, "expanded file budget")
    reference = assessments.strict_json(bounded_file(ROOT / REFERENCE, MAX_LOCK))
    if lock["revision"] == reference["revision"]:
        require((len(files), len(dirs), total) == (535, 140, 18503519), "reference inventory drift")
    return files, dirs, data


def stage(root, files, dirs, data, deadline):
    for relative in sorted(dirs, key=lambda p: (p.count("/"), p)):
        remaining(deadline)
        (root / relative).mkdir()
    for relative, digest in files.items():
        remaining(deadline)
        with (root / relative).open("xb") as stream:
            stream.write(data[digest])


def verify_stage(root, files, dirs, deadline):
    require(plain(root.lstat(), directory=True), "unsafe stage root")
    found_files, found_dirs = set(), set()
    pending = [root]
    total = 0
    while pending:
        remaining(deadline)
        directory = pending.pop()
        with os.scandir(directory) as listing:
            for item in listing:
                remaining(deadline)
                path = Path(item.path)
                relative = path.relative_to(root).as_posix()
                info = path.lstat()
                if relative in dirs:
                    require(plain(info, directory=True), "unsafe staged directory")
                    found_dirs.add(relative)
                    pending.append(path)
                else:
                    require(relative in files and plain(info), "unexpected or unsafe staged file")
                    raw = bounded_file(path, min(MAX_BLOB, MAX_TOTAL - total))
                    total += len(raw)
                    require(object_hash("blob", raw) == files[relative], "staged blob mismatch")
                    found_files.add(relative)
    require(found_files == set(files) and found_dirs == dirs, "incomplete staged inventory")


class ReferenceBudget:
    """Deterministic bounds on line size and candidate scans, shared by all documents."""

    def __init__(self, deadline):
        self.deadline = deadline
        self.work = 0
        self.lines = 0

    def charge(self, line):
        remaining(self.deadline)
        require(len(line) <= MAX_REFERENCE_LINE, "reference line size bound")
        self.lines += 1
        require(self.lines <= MAX_REFERENCE_TOTAL_LINES, "reference total line bound")
        # Each bounded regex pass can scan a line at each possible opener.
        # Count every opener, including malformed ones, before any such pass.
        cost = max(1, len(line)) * (1 + sum(line.count(c) for c in "[<\x60")
                                    + line.count("]("))
        require(cost <= MAX_REFERENCE_LINE_WORK, "reference line work bound")
        self.work += cost
        require(self.work <= MAX_REFERENCE_WORK, "reference total work bound")


def closed_link_label(prefix):
    """Recognize a closing label by a bounded backward scan of masked text."""
    depth = 1
    for i in range(len(prefix) - 1, -1, -1):
        char = prefix[i]
        if char == "]":
            depth += 1
            if depth > 2:
                return False
        elif char == "[":
            depth -= 1
            if depth == 0:
                return LINK_LABEL.fullmatch(prefix[i + 1:]) is not None
    return False


def contextual_line(line, comment, budget):
    """Recognize comments, code spans and complete HTML tags in source order.

    Return a masked reference line and a visible-heading line. HTML attributes
    are opaque to Markdown backtick/comment recognition. Code spans are
    single-line in the supported guide grammar.
    """
    # A supported definition has no active inline code, HTML or comments in
    # its destination/title. Reject malformed definitions before masking.
    if not comment and DEFINITION_START.match(line):
        require(DEFINITION.fullmatch(line) is not None,
                "unsupported Markdown reference definition")
        return line, line, {}, {}, {}, False
    runs = list(BACKTICKS.finditer(line))
    following = {}
    next_run = {}
    for run in reversed(runs):
        length = run.end() - run.start()
        following[run.start()] = next_run.get(length)
        next_run[length] = run.start()
    masked, visible, literals, html, suffixes = [], [], {}, {}, {}
    i = 0
    while i < len(line):
        remaining(budget.deadline)
        if comment:
            close = line.find("-->", i)
            if close < 0:
                return "".join(masked), "".join(visible), literals, html, suffixes, True
            i = close + 3
            comment = False
            masked.append(" ")
            visible.append(" ")
            continue
        # The label has already been scanned contextually (including inline
        # code and HTML). Its complete destination/title suffix is opaque.
        # In particular, a delimiter in a title cannot consume the next link.
        if line.startswith("](", i) and closed_link_label("".join(masked)):
            suffix = INLINE_SUFFIX.match(line, i)
            require(suffix is not None, "unsupported active Markdown reference")
            # Keep the recognized closing bracket as structure, but make
            # the destination AND title opaque to enclosing label scans and
            # subsequent extraction. Only this line's token table owns the
            # original destination; raw source cannot contain NUL tokens.
            token = "\0S" + str(len(suffixes)) + "\0"
            suffixes[token] = destination(suffix[1])
            representation = "](" + token + ")"
            masked.append(representation)
            visible.append(representation)
            i = suffix.end()
            continue
        if line.startswith("<!--", i):
            comment = True
            i += 4
            continue
        if line[i] == "<" and HTML_START.match(line, i):
            tag = HTML_TAG.match(line, i)
            require(tag is not None, "unsupported active HTML tag syntax")
            token = "\0H" + str(len(html)) + "\0"
            html[token] = tag[0]
            masked.append(token)
            visible.append(token)
            i = tag.end()
            continue
        if line[i] == "\x60":
            j = i + 1
            while j < len(line) and line[j] == "\x60":
                j += 1
            close = following.get(i)
            if close is not None:
                stop = close + j - i
                literal = line[j:close]
                token = "\0" + str(len(literals)) + "\0"
                literals[token] = literal
                masked.append(" " * (stop - i))
                visible.append(token)
                i = stop
                continue
            masked.append(line[i:j])
            visible.append(line[i:j])
            i = j
            continue
        masked.append(line[i])
        visible.append(line[i])
        i += 1
    return "".join(masked), "".join(visible), literals, html, suffixes, comment


def reference_lines(text, budget):
    """Remove inert blocks; retain line-level context for heading labels."""
    require("\0" not in text, "invalid reference text")
    fence = None
    comment = False
    list_context = False
    blank = True
    for number, raw_line in enumerate(StringIO(text, newline=None), 1):
        require(number <= MAX_REFERENCE_LINES, "reference document line bound")
        line = raw_line.rstrip("\n")
        budget.charge(line)
        line = re.sub(r"^(?:[ ]{0,3}>[ \t]?)+", "", line)
        list_item = re.match(r"^[ ]{0,3}(?:[-+*]|\d{1,9}[.)])[ \t]+", line)
        if list_item and fence is None and not comment:
            list_context = True
        elif line.strip() and not line.startswith((" ", "\t")) and blank and fence is None and not comment:
            list_context = False
        match = FENCE.match(line) if not comment else None
        if fence:
            if match and match[1][0] == fence[0] and len(match[1]) >= len(fence) and not match[2].strip():
                fence = None
            yield "", "", {}, {}, {}
        elif match:
            fence = match[1]
            yield "", "", {}, {}, {}
        else:
            if not comment and line.startswith(("    ", "\t")):
                if not list_context:
                    yield "", "", {}, {}, {}
                    blank = not line.strip()
                    continue
                require(not FENCE.match(line.lstrip()), "unsupported nested code fence")
                line = line.lstrip()
            elif list_item and not comment:
                line = line[list_item.end():]
            masked, visible, literals, html, suffixes, comment = contextual_line(line, comment, budget)
            yield masked, visible, literals, html, suffixes
        blank = not line.strip()
    require(fence is None, "unclosed code fence")
    require(not comment, "unclosed HTML comment")


def heading_text(line):
    """Linear prefix recognition and closing marker removal."""
    match = HEADING_PREFIX.match(line)
    if not match:
        return None
    body = line[match.end():].rstrip()
    trimmed = body.rstrip("#")
    if trimmed != body and (not trimmed or trimmed[-1] in " \t"):
        body = trimmed.rstrip()
    return body


def reference_key(label):
    return " ".join(label.split()).casefold()


def destination(raw):
    """Normalize raw Markdown destinations once, before shared URL validation."""
    raw = raw[1:-1] if raw.startswith("<") and raw.endswith(">") else raw
    require(not any(ord(c) < 32 or ord(c) == 127 for c in raw),
            "invalid local reference")
    return unescape(raw)


class ReferenceHTML(HTMLParser):
    """Extract only supported static reference attributes and explicit anchors."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.targets = []
        self.anchors = []

    def handle_starttag(self, tag, attrs):
        names = [name for name, _ in attrs]
        require(len(names) == len(set(names)), "ambiguous HTML attributes")
        for name, value in attrs:
            if name == "id" or (tag == "a" and name == "name"):
                require(bool(value) and not any(c.isspace() for c in value), "invalid HTML anchor")
                self.anchors.append(value)
            if name in ACTIVE_ATTRIBUTES:
                require((tag, name) in {("a", "href"), ("img", "src")} and bool(value),
                        "unsupported active HTML reference")
                # HTMLParser has already decoded attribute entities once.
                self.targets.append(value)
            require(not name.startswith("on") and name != "style", "unsupported active HTML attribute")
        require(tag not in {"script", "iframe", "object", "embed", "base", "link", "meta",
                            "style", "form", "svg", "video", "audio", "source"},
                "unsupported active HTML tag")

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)


def heading_slug(value, definitions, literals):
    # Only visible labels contribute to the bounded heading-ID grammar.
    for _ in range(2):
        value = INLINE_LINK.sub(lambda m: m[1], value)
    value = HTML_TOKEN.sub("", value)

    def visible_reference(match):
        key = reference_key(match[2] or match[1])
        require(key in definitions, "undefined Markdown reference")
        return match[1]

    value = REFERENCE_LINK.sub(visible_reference, value)
    value = SHORT_REFERENCE.sub(lambda m: m[1] if reference_key(m[1]) in definitions else m[0], value)
    # Normalize ordinary text only; code tokens retain their literal text.
    value = unescape(value)
    value = re.sub(r"\0[0-9]+\0", lambda m: literals[m[0]], value)
    value = value.strip().lower()
    return "".join("-" if c == " " else c for c in value
                   if c in " -_" or unicodedata.category(c)[0] in "LMN")


def document_references(text, budget):
    lines = list(reference_lines(text, budget))
    definitions = {}
    targets = []
    anchors = set()
    heading_ids = set()
    heading_counts = Counter()

    # Definitions can occur after the heading or link that uses them.
    active = []
    for masked, visible, literals, html, suffixes in lines:
        remaining(budget.deadline)
        definition = DEFINITION.fullmatch(masked)
        if definition:
            # A definition recognized only after masking must not discard
            # any already-recognized inline destination tokens.
            require(not suffixes, "unsupported active Markdown reference")
            key = reference_key(definition[1])
            require(key and key not in definitions, "ambiguous Markdown reference definition")
            definitions[key] = destination(HTML_TOKEN.sub(lambda m: html[m[0]], definition[2]))
            targets.append(definitions[key])
            active.append(("", "", {}, {}, {}))
        else:
            require(not DEFINITION_START.match(masked),
                    "unsupported Markdown reference definition")
            active.append((masked, visible, literals, html, suffixes))

    def add_heading(value, literals):
        slug = heading_slug(value, definitions, literals)
        if not slug:
            return
        index = heading_counts[slug]
        candidate = slug if index == 0 else f"{slug}-{index}"
        while candidate in heading_ids:
            remaining(budget.deadline)
            index += 1
            candidate = f"{slug}-{index}"
        heading_counts[slug] = index + 1
        heading_ids.add(candidate)

    previous, previous_literals = "", {}
    for masked, visible, literals, _, _ in active:
        remaining(budget.deadline)
        heading = heading_text(visible)
        if heading is not None:
            add_heading(heading, literals)
        elif SETEXT.fullmatch(masked) and previous.strip() and not previous.lstrip().startswith(("#", "|", "-", "*", ">")):
            add_heading(previous, previous_literals)
        previous, previous_literals = visible, literals

    parser = ReferenceHTML()

    def collect_inline(match):
        require(match[2] in suffixes, "unsupported active Markdown reference")
        require(match[2] not in consumed_suffixes, "ambiguous Markdown reference")
        consumed_suffixes.add(match[2])
        targets.append(suffixes[match[2]])
        # Preserve live HTML within a visible label and nested image syntax;
        # tokens in the consumed destination/title are not active HTML tags.
        return match[1] if "![" in match[1] else "".join(HTML_TOKEN.findall(match[1]))

    def collect_reference(match):
        key = reference_key(match[2] or match[1])
        require(key in definitions, "undefined Markdown reference")
        targets.append(definitions[key])
        return "".join(HTML_TOKEN.findall(match[1]))

    for masked, _, _, html, suffixes in active:
        remaining(budget.deadline)
        consumed_suffixes = set()
        for _ in range(2):
            masked = INLINE_LINK.sub(collect_inline, masked)
        # Every recognized destination must be consumed exactly once, even
        # if a later substitution would otherwise erase its owner.
        require(consumed_suffixes == suffixes.keys()
                and not re.search(r"\0S[0-9]+\0", masked),
                "unsupported active Markdown reference")
        masked = REFERENCE_LINK.sub(collect_reference, masked)
        # Remaining complete HTML tokens are active; their attributes
        # never pass through the Markdown regexes.
        for tag in HTML_TOKEN.finditer(masked):
            remaining(budget.deadline)
            parser.feed(html[tag[0]])
        masked = HTML_TOKEN.sub("", masked)
        for match in SHORT_REFERENCE.finditer(masked):
            key = reference_key(match[1])
            if key in definitions:
                targets.append(definitions[key])
            elif match[0].startswith("!["):
                raise ValueError("undefined Markdown image reference")
        require(not re.search(r"\]\(|!\[", SHORT_REFERENCE.sub(
            lambda m: "" if reference_key(m[1]) in definitions else m[0], masked)),
            "unsupported active Markdown reference")
        require(len(targets) <= MAX_REFERENCES, "reference count bound")
    parser.close()
    targets.extend(parser.targets)
    for anchor in parser.anchors:
        require(anchor not in anchors and anchor not in heading_ids, "duplicate HTML anchor")
        anchors.add(anchor)
    require(len(targets) <= MAX_REFERENCES, "reference count bound")
    return targets, anchors | heading_ids


def validate_references(root, contents, files, deadline):
    documents = {}
    total = 0
    budget = ReferenceBudget(deadline)
    for path, text in contents.items():
        remaining(deadline)
        targets, anchors = document_references(text, budget)
        total += len(targets)
        require(total <= MAX_REFERENCES, "reference count bound")
        documents[path] = targets, anchors
    directories = {"/".join(parts[:i]) for path in files
                   for parts in [path.split("/")] for i in range(1, len(parts))}
    for source, (targets, _) in documents.items():
        for target in targets:
            remaining(deadline)
            # Both Markdown destinations and HTML attributes are already
            # entity-normalized. Do not decode entities again here.
            require(target == target.strip() and not any(ord(c) < 32 or ord(c) == 127 for c in target),
                    "invalid local reference")
            parsed = urlsplit(target)
            if parsed.scheme in ("https", "http", "mailto"):
                continue
            require(not parsed.scheme and not parsed.netloc and not parsed.query
                    and not re.search(r"%(?![0-9A-Fa-f]{2})", parsed.path + parsed.fragment),
                    "invalid local reference")
            path = unquote(parsed.path, errors="strict")
            require(not path.startswith("/") and "\\" not in path and ":" not in path
                    and not any(ord(c) < 32 or ord(c) == 127 for c in path),
                    "invalid local reference")
            parts = source.split("/")[:-1]
            if path:
                require(not path.endswith(("/", "/.", "/..")), "invalid local reference")
                for part in path.split("/"):
                    if part in ("", "."):
                        continue
                    if part == "..":
                        require(bool(parts) and "/".join(parts) in directories,
                                "invalid local reference")
                        parts.pop()
                    else:
                        require(not parts or "/".join(parts) in directories,
                                "invalid local reference")
                        parts.append(part)
                resolved = "/".join(parts)
            else:
                resolved = source
            require(resolved in files and bootstrap.safe_target(root, root / source, target),
                    "invalid local reference")
            if parsed.fragment:
                fragment = unquote(parsed.fragment, errors="strict")
                require(resolved in documents and fragment in documents[resolved][1],
                        "invalid local reference anchor")


def validate_content(root, files, data, deadline):
    def read(path):
        remaining(deadline)
        require(path in files, "missing required content path")
        return data[files[path]]

    parsed = {}
    for key, (catalog_path, schema_path) in PAIRS.items():
        require(read(schema_path) == bounded_file(ROOT / schema_path, MAX_BLOB),
                "unsupported schema bytes")
        catalog = assessments.strict_json(read(catalog_path))
        require(catalog["schemaVersion"] == VERSIONS[key], "unsupported catalog version")
        parsed[key] = (catalog, assessments.strict_json(read(schema_path)))
    manifest, manifest_schema = parsed["manifest"]
    entries = [e for m in manifest["modules"] for e in m["entries"]]
    require(manifest["guideId"] == "terminal-cli-study-guide" and manifest["profile"] == "Standard"
            and manifest["status"] == "published" and len(entries) == 88
            and all(e["status"] == "published" for e in entries)
            and Counter(e["type"] for e in entries) ==
            {"lesson": 58, "project": 8, "reference-category": 14, "assessment": 8},
            "published Standard inventory")
    contents = {p: read(p).decode("utf-8") for p in files if p.endswith(".md")}
    require(not curriculum.validate_manifest(manifest, manifest_schema, files, contents),
            "manifest validation failed")
    catalog, schema = parsed["commands"]
    require(not commands.validate_catalog(catalog, schema, manifest, files, contents,
                                          curriculum.schema_errors, curriculum.meaningful_prose),
            "command catalog validation failed")
    require(not commands.validate_gap_adjudication(catalog, assessments.strict_json(read(EVIDENCE)),
                                                   read(PAIRS["commands"][0])),
            "evidence map validation failed")
    for entry in manifest["modules"][8]["entries"]:
        for locale, path in entry["localizedPaths"].items():
            require(read(path) == commands.render_reference(catalog, manifest, entry, locale).encode("utf-8"),
                    "command projection bytes mismatch")
    catalog, schema = parsed["assessments"]
    specs = {locale: read("docs/specs/quizzes-challenges/README" + suffix + ".md").decode("utf-8")
             for locale, suffix in zip(("en", "pt-BR", "es"), ("", ".pt-BR", ".es"))}
    assessments.check_catalog(catalog, schema, manifest, specs)
    assessments.check_projection(catalog, manifest, read)
    interviews.check_repository(manifest, files, read)
    mocks.check_repository(manifest, files, read)
    require(sum(len(parsed[k][0]["records"]) for k in ("assessments", "interviews", "mocks")) == 75,
            "assessment record inventory")
    for group in bootstrap.required_groups():
        for path in group:
            require(path in contents and contents[path].startswith("# "), "missing required localized document")
    validate_references(root, contents, files, deadline)
    remaining(deadline)


def consume(repository, lock_path):
    """Caller must independently approve the full external lock and tooling revision."""
    deadline = time.monotonic() + TOTAL_SECONDS
    repository = Path(repository).resolve(strict=True)
    lock_path = Path(lock_path).absolute()
    require(repository.is_dir(), "repository must be a local directory")
    lock = strict_lock(lock_path)
    git = Git(repository, deadline)
    original = snapshot(git, lock)
    files, dirs, data = original
    parent = Path(tempfile.gettempdir()).resolve(strict=True)
    protected_paths = (repository, git.common, git.git_dir, ROOT, lock_path.resolve(strict=True))
    for protected in protected_paths:
        require(not parent.is_relative_to(protected), "temporary parent overlaps protected input")
    with tempfile.TemporaryDirectory(prefix="terminal-learning-hub-", dir=parent) as temporary:
        root = Path(temporary)
        require(all(not protected.is_relative_to(root) and not root.is_relative_to(protected)
                    for protected in protected_paths),
                "stage overlaps protected input")
        stage(root, files, dirs, data, deadline)
        verify_stage(root, files, dirs, deadline)
        validate_content(root, files, data, deadline)
        verify_stage(root, files, dirs, deadline)
        require(snapshot(git, lock) == original and strict_lock(lock_path) == lock,
                "source inventory or lock changed")
    remaining(deadline)
    return len(files), len(dirs), sum(len(data[v]) for v in files.values())


class ConsumerArgumentParser(argparse.ArgumentParser):
    def error(self, message):
        # argparse's default error includes raw argv and the invocation path.
        # Do not print the supplied message or usage on invalid input.
        self.exit(2, "Learning Hub consumer: HOLD: invalid command syntax\n")


def main(argv=None):
    parser = ConsumerArgumentParser(description=__doc__)
    parser.add_argument("--repository", required=True)
    parser.add_argument("--lock", required=True)
    args = parser.parse_args(argv)
    try:
        counts = consume(args.repository, args.lock)
    except (ValueError, OSError, RuntimeError, KeyError, TypeError, IndexError,
            AttributeError, subprocess.SubprocessError) as exc:
        # Never include arbitrary exception text, paths, argv or captured streams.
        if isinstance(exc, subprocess.TimeoutExpired):
            category = "operation deadline exceeded"
        elif isinstance(exc, OSError):
            category = "local input or cleanup unavailable"
        elif isinstance(exc, subprocess.SubprocessError):
            category = "Git operation unavailable"
        else:
            category = "invalid or incompatible input"
        print("Learning Hub consumer: HOLD: " + category, file=sys.stderr)
        return 1
    print("Learning Hub consumer: PASS; %d files; %d directories; %d bytes; offline only" % counts)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
