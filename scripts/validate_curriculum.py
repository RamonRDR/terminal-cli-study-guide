"""Stdlib-only curriculum and localized lesson validation (not a runtime consumer)."""
import html
import json
import re
import sys
import posixpath

from scripts.validate import ROOT, tracked_regular_files
from scripts.validate_catalog import (CATALOG, CATALOG_SCHEMA, reference_inventory_errors,
                                      reference_page_errors, validate_catalog,
                                      EVIDENCE_MAP, validate_gap_adjudication)

MANIFEST = "curriculum/manifest.json"
SCHEMA = "schemas/curriculum-manifest.schema.json"
COUNTS = (8, 8, 7, 7, 9, 10, 9, 8, 14, 8)
LOCALES = ("en", "pt-BR", "es")
LEVELS = ("junior", "mid-level", "senior")
INVENTORY = {
    "quizzes": [12, 12, 12], "challenges": [4, 4, 4],
    "technicalQuestions": [8, 8, 8], "projects": [3, 3, 2],
    "mocks": [1, 1, 1], "mockMinutes": [30, 45, 60],
    "seniorityOrder": list(LEVELS), "assessmentRecords": 75,
    "referenceOperations": 120, "referenceCategories": 14,
}
PROJECTS = ("workspace-builder", "file-inventory-reporter", "environment-inspector",
            "log-analyzer", "backup-restore-utility", "local-application-runner",
            "cross-platform-health-check", "resilient-automation-pipeline")
ASSESSMENTS = ("quiz-junior", "quiz-mid", "quiz-senior", "challenges",
               "technical-questions", "mock-junior", "mock-mid", "mock-senior")
# This is a deliberately restricted JSON Schema evaluator, not a general
# implementation of the 2020-12 standard. Unknown keywords fail closed.
KEYWORDS = {"$schema", "$id", "title", "type", "properties", "required",
            "additionalProperties", "items", "minItems", "maxItems",
            "uniqueItems", "const", "enum", "minimum", "minLength", "pattern"}


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate JSON key: " + key)
        result[key] = value
    return result


def reject_constant(value):
    raise ValueError("invalid JSON constant: " + value)


def parse_json(text):
    return json.loads(text, object_pairs_hook=unique_object,
                      parse_constant=reject_constant)


def same_json(a, b):
    # Python bool == int; JSON types must not be conflated.
    return json.dumps(a, sort_keys=True) == json.dumps(b, sort_keys=True)


def schema_errors(value, schema, path="$"):
    if not isinstance(schema, dict) or set(schema) - KEYWORDS:
        return [path + ": unsupported schema keyword or node"]
    errors = []
    kind = schema.get("type")
    types = {"object": dict, "array": list, "string": str, "integer": int}
    if kind is not None:
        if kind not in types or type(value) is not types[kind]:
            return [path + ": invalid type"]
    if "const" in schema and not same_json(value, schema["const"]):
        errors.append(path + ": const mismatch")
    if "enum" in schema and not any(same_json(value, v) for v in schema["enum"]):
        errors.append(path + ": enum mismatch")
    if isinstance(value, dict):
        properties = schema.get("properties", {})
        for key in schema.get("required", []):
            if key not in value:
                errors.append(path + ": missing " + key)
        if schema.get("additionalProperties") is False:
            for key in sorted(value.keys() - properties.keys()):
                errors.append(path + ": unexpected " + key)
        for key in sorted(value.keys() & properties.keys()):
            errors.extend(schema_errors(value[key], properties[key], path + "." + key))
    if isinstance(value, list):
        if len(value) < schema.get("minItems", 0) or len(value) > schema.get("maxItems", len(value)):
            errors.append(path + ": invalid array length")
        if schema.get("uniqueItems") and len({json.dumps(v, sort_keys=True) for v in value}) != len(value):
            errors.append(path + ": duplicate array item")
        if "items" in schema:
            for index, item in enumerate(value):
                errors.extend(schema_errors(item, schema["items"], f"{path}[{index}]"))
    if isinstance(value, str):
        if len(value) < schema.get("minLength", 0):
            errors.append(path + ": string too short")
        if "pattern" in schema and not re.fullmatch(schema["pattern"], value):
            errors.append(path + ": invalid pattern")
    if type(value) is int and value < schema.get("minimum", value):
        errors.append(path + ": below minimum")
    return errors


def expected_folder(module, slug):
    if module == "M07":
        return "projects/" + slug
    if module == "M08":
        return "command-reference/" + slug
    if module == "M09":
        if slug.startswith("quiz-"):
            return "quizzes/" + slug[5:]
        if slug.startswith("mock-"):
            return "interviews/mocks/" + slug[5:]
        return {"challenges": "challenges", "technical-questions": "interviews/questions"}.get(slug)
    return "modules/" + module.lower() + "/" + slug


WINDOWS_DEVICE_NAMES = frozenset(
    {"con", "prn", "aux", "nul", "conin$", "conout$"} |
    {prefix + digit for prefix in ("com", "lpt") for digit in "123456789¹²³"}
)


def windows_reserved_component(path):
    # The stem before the first dot is reserved even with an extension.
    # The manifest's ASCII path pattern already excludes trailing spaces,
    # trailing dots and other forbidden Windows characters.
    return next((part for part in path.split("/")
                 if part.split(".", 1)[0].rstrip(" ").casefold() in WINDOWS_DEVICE_NAMES), None)


def ancestors(path):
    parts = path.split("/")
    return {"/".join(parts[:i]) for i in range(1, len(parts))}


def path_prefixes(paths):
    return {parent for path in paths for parent in ancestors(path)}


LESSON_SECTIONS = {
    "en": ("Objective", "Prerequisites", "Concepts", "Examples", "Expected results",
           "Common errors", "Safety", "Guided activity", "Summary", "Navigation"),
    "pt-BR": ("Objetivo", "Pré-requisitos", "Conceitos", "Exemplos", "Resultados esperados",
              "Erros comuns", "Segurança", "Atividade guiada", "Resumo", "Navegação"),
    "es": ("Objetivo", "Prerrequisitos", "Conceptos", "Ejemplos", "Resultados esperados",
           "Errores comunes", "Seguridad", "Actividad guiada", "Resumen", "Navegación"),
}

PROJECT_SECTIONS = {
    "en": ("Objective", "Prerequisites", "Project context", "Requirements",
           "Safe workspace and fixtures", "Implementation steps", "Deliverables",
           "Validation and failure handling", "Rubric and cleanup", "Navigation"),
    "pt-BR": ("Objetivo", "Pré-requisitos", "Contexto do projeto", "Requisitos",
              "Ambiente seguro e dados fictícios", "Etapas de implementação", "Entregáveis",
              "Validação e tratamento de falhas", "Rubrica e limpeza", "Navegação"),
    "es": ("Objetivo", "Prerrequisitos", "Contexto del proyecto", "Requisitos",
           "Espacio seguro y datos ficticios", "Pasos de implementación", "Entregables",
           "Validación y gestión de fallos", "Rúbrica y limpieza", "Navegación"),
}
PROJECT_EVIDENCE = {
    "en": ("Positive evidence", "Negative evidence", "Repeat evidence"),
    "pt-BR": ("Evidência positiva", "Evidência negativa", "Evidência de repetição"),
    "es": ("Evidencia positiva", "Evidencia negativa", "Evidencia de repetición"),
}
PROJECT_RUBRIC = (("F1", 20), ("F2", 15), ("S1", 15), ("S2", 10),
                  ("V1", 10), ("V2", 10), ("R1", 10), ("R2", 5), ("D1", 5))
PROJECT_SCORE = {
    "en": "Score: 80–100 pass, 60–79 revision, 0–59 insufficient.",
    "pt-BR": "Pontuação: 80–100 aprovado, 60–79 revisão, 0–59 insuficiente.",
    "es": "Puntuación: 80–100 aprobado, 60–79 revisión, 0–59 insuficiente.",
}
PROJECT_CLEANUP = {"en": "Cleanup: ", "pt-BR": "Limpeza: ", "es": "Limpieza: "}
PROJECT_RUBRIC_ROW = re.compile(r"^- ([FSVRD][0-9]+) \(([0-9]+)\): (.+)$")
PROJECT_LOCAL_LINK = re.compile(r"(?:[A-Za-z0-9._-]+/)*[A-Za-z0-9._-]+\.md")

GUIDE_READMES = {"en": "README.md", "pt-BR": "docs/localized/README.pt-BR.md",
                 "es": "docs/localized/README.es.md"}


# A controlled lesson template, not a general Markdown renderer. Keep
# navigation in standalone, plain link rows. No raw HTML, block quotes,
# indented blocks or reference definitions outside fenced code examples.
PLAIN_LINK = re.compile(r"\[([^\[\]<>\\\x60\r\n]+)\]\(([^()\s<>\\\x60]+)\)")
FENCE = re.compile(r"^(\x60{3,}|~{3,})(.*)$")
INLINE = re.compile(r"(?<!\x60)(\x60+)(?!\x60)(.*?)(?<!\x60)\1(?!\x60)")


# Match semicolon-terminated character references in the controlled subset.
# Decode once, after stripping structural markup, as rendered text rather
# than re-interpreting decoded characters as Markdown syntax.
ENTITY = re.compile(r"&(?:#[0-9]{1,7}|#[xX][0-9a-fA-F]{1,6}|[A-Za-z][A-Za-z0-9]{1,31});")
EMPTY_LIST_PREFIX = re.compile(r"^(?:(?:[0-9]{1,9}[.)]|[-+*])(?:[ \t]+|$))+")
TASK_PREFIX = re.compile(r"^\[[ xX]\](?:[ \t]+|$)")
UNSUPPORTED_LINE = re.compile(r"[\x00-\x08\x0b-\x1f\x7f-\x9f\u2028\u2029]")
# These Unicode letters are blank Hangul filler glyphs, not readable labels.
BLANK_LETTERS = frozenset("\u115f\u1160\u3164\uffa0")


def readable_text(text):
    decoded = ENTITY.sub(lambda match: html.unescape(match[0]), text)
    return any(c.isalnum() and c not in BLANK_LETTERS for c in decoded)


def plain_link_row(line, expected):
    parts = line.split(" · ")
    matches = [PLAIN_LINK.fullmatch(part) for part in parts]
    return (all(match and readable_text(match[1]) for match in matches)
            and [match[2] for match in matches] == expected)


def visible_prose(line):
    # Inline code is supplementary, not a substitute for required prose.
    return INLINE.sub("", line)


def meaningful_prose(line):
    text = visible_prose(line)
    # Image markup and link destinations are not prose; link labels are.
    text = re.sub(r"!\[[^\]\n]*\]\([^)]+\)", "", text)
    text = re.sub(r"\[([^\]\n]*)\]\([^)]+\)", r"\1", text)
    # An empty list/task marker is structural syntax, not visible prose.
    # Strip markers before decoding entities to avoid treating an encoded
    # literal number as a list marker.
    if EMPTY_LIST_PREFIX.match(text):
        text = EMPTY_LIST_PREFIX.sub("", text, count=1)
        text = TASK_PREFIX.sub("", text, count=1)
    return readable_text(text)


def structured_errors(entry, locale, content, neighbors, expected, kind):
    path = entry["localizedPaths"][locale]
    if not isinstance(content, str) or not content.strip():
        return [path + ": empty or unreadable " + kind], {}
    errors = []
    # Preserve physical Markdown lines. Python splitlines() also treats
    # Unicode separators and several control characters as line breaks.
    content = content.replace("\r\n", "\n")
    if UNSUPPORTED_LINE.search(content):
        return [path + ": unsupported " + kind + " line separator or control"], {}
    lines = content.split("\n")
    if lines[0] != "# " + entry["titles"][locale]:
        errors.append(path + ": " + kind + " title mismatch")
    folder = posixpath.dirname(path)
    locale_targets = [posixpath.relpath(entry["localizedPaths"][loc], folder)
                      for loc in LOCALES]
    nav_targets = [posixpath.relpath(GUIDE_READMES[locale], folder)]
    nav_targets.extend(posixpath.relpath(e["localizedPaths"][locale], folder)
                       for e in neighbors)
    # Require an isolated, exact locale row immediately after the title.
    if (len(lines) < 5 or lines[1] or lines[3]
            or not plain_link_row(lines[2], locale_targets)):
        errors.append(path + ": missing " + kind + " locale navigation")
    sections = []
    bodies = {}
    current = None
    fence = None
    for index, line in enumerate(lines[4:], 4):
        marker = FENCE.fullmatch(line)
        if fence:
            if re.fullmatch(re.escape(fence[0]) + "{" + str(len(fence)) + ",} *", line):
                fence = None
            continue
        if marker:
            opening, info = marker.groups()
            if (index == 0 or lines[index - 1].strip() or
                    (opening[0] == "\x60" and "\x60" in info)):
                errors.append(path + ": invalid " + kind + " code fence")
            fence = opening
            # Do not count code as an objective, a heading, or prose.
            continue
        if not line.strip():
            continue
        visible = visible_prose(line)
        if (line[0].isspace() or line.startswith(">") or
                "<" in visible or "\x60" in visible or "\\" in visible or
                re.match(r"^\[[^\]]+\]:", line)):
            errors.append(path + ": unsupported " + kind + " markup")
            continue
        if line.startswith("## "):
            if lines[index - 1].strip() or index + 1 >= len(lines) or lines[index + 1].strip():
                errors.append(path + ": " + kind + " heading must be isolated")
            current = line[3:]
            sections.append(current)
            bodies[current] = []
        elif line.startswith("#") or current is None:
            errors.append(path + ": unexpected " + kind + " heading or preamble")
        else:
            bodies[current].append(line)
    if fence or tuple(sections) != expected or any(
            not any(meaningful_prose(line) for line in bodies.get(heading, []))
            for heading in expected):
        errors.append(path + ": " + kind + " sections missing, empty or out of order")
    objective = bodies.get(expected[0], [])
    if objective != entry["objectives"][locale] or any(visible_prose(line) != line for line in objective):
        errors.append(path + ": " + kind + " objective mismatch")
    nav = bodies.get(expected[-1], [])
    if len(nav) != 1 or not plain_link_row(nav[0], nav_targets):
        errors.append(path + ": missing " + kind + " navigation")
    return errors, bodies


def lesson_errors(entry, locale, content, neighbors):
    errors, _ = structured_errors(entry, locale, content, neighbors,
                                  LESSON_SECTIONS[locale], "lesson")
    return errors


def project_errors(entry, locale, content, neighbors, entries_by_id, tracked_paths):
    """Controlled project Markdown, not a semantic grader or code executor."""
    expected = PROJECT_SECTIONS[locale]
    errors, bodies = structured_errors(entry, locale, content, neighbors,
                                       expected, "project")
    path = entry["localizedPaths"][locale]
    folder = posixpath.dirname(path)
    prerequisites = [entries_by_id.get(key) for key in entry["prerequisites"]]
    rows = bodies.get(expected[1], [])
    if (any(item is None for item in prerequisites) or len(rows) != 1
            or not plain_link_row(rows[0], [
                posixpath.relpath(item["localizedPaths"][locale], folder)
                for item in prerequisites if item is not None])):
        errors.append(path + ": project prerequisite links mismatch")

    # Only visible prose rows are inspected; fenced/inline code is not a link
    # or proof of a rubric or evidence. Canonical local Markdown targets
    # must resolve to exact tracked paths (no URL, traversal outside root,
    # percent encoding, images or ambiguous link markup).
    targets = tracked_paths
    for row in [line for body in bodies.values() for line in body]:
        visible = visible_prose(row)
        remainder = PLAIN_LINK.sub("", visible)
        if "![" in visible or "[" in remainder or "]" in remainder:
            errors.append(path + ": unsupported project link markup")
        for match in PLAIN_LINK.finditer(visible):
            target = match[2]
            resolved = posixpath.normpath(posixpath.join(folder, target))
            if (not readable_text(match[1]) or not PROJECT_LOCAL_LINK.fullmatch(target)
                    or resolved not in targets
                    or posixpath.relpath(resolved, folder) != target):
                errors.append(path + ": invalid project local link: " + target)
    # Exact locale targets are enforced by structured_errors; also require
    # the three targets to be tracked (the caller checks regular file modes).
    if any(target not in targets for target in entry["localizedPaths"].values()):
        errors.append(path + ": missing project locale target")

    evidence = bodies.get(expected[7], [])
    observed = []
    for line in evidence:
        for label in PROJECT_EVIDENCE[locale]:
            prefix = "- " + label + ": "
            if line.startswith(prefix):
                observed.append(label)
                if not meaningful_prose(line[len(prefix):]):
                    errors.append(path + ": empty project evidence")
    if tuple(observed) != PROJECT_EVIDENCE[locale]:
        errors.append(path + ": project evidence missing, duplicate or out of order")

    rubric = bodies.get(expected[8], [])
    observed_scores = []
    for line in rubric:
        match = PROJECT_RUBRIC_ROW.fullmatch(line)
        if match:
            observed_scores.append((match[1], int(match[2])))
            if not meaningful_prose(match[3]):
                errors.append(path + ": empty project rubric anchor")
    if tuple(observed_scores) != PROJECT_RUBRIC:
        errors.append(path + ": project rubric missing, duplicate or wrong points")
    if sum(line.startswith(PROJECT_SCORE[locale]) for line in rubric) != 1:
        errors.append(path + ": project rubric score bands missing")
    prefix = PROJECT_CLEANUP[locale]
    if sum(line.startswith(prefix) and meaningful_prose(line[len(prefix):])
           for line in rubric) != 1:
        errors.append(path + ": project cleanup missing")
    return errors


def validate_manifest(manifest, schema, tracked_paths=(), contents=None):
    errors = schema_errors(manifest, schema)
    if errors:
        return errors
    # The schema is an additional structural contract; invariants below
    # independently enforce the approved inventory and graph.
    if not same_json(manifest["inventory"], INVENTORY):
        errors.append("Standard inventory mismatch")
    modules = manifest["modules"]
    if [m["id"] for m in modules] != [f"M{i:02}" for i in range(10)]:
        errors.append("module IDs or order mismatch")
    if [len(m["entries"]) for m in modules] != list(COUNTS):
        errors.append("module entry counts mismatch")
    if [m["order"] for m in modules] != list(range(1, 11)):
        errors.append("module order mismatch")
    entries = [e for m in modules for e in m["entries"]]
    ids = [e["id"] for e in entries]
    if len(entries) != 88 or len(set(ids)) != len(ids):
        errors.append("entry count or duplicate ID")
    published = [e for e in entries if e["status"] == "published"]
    expected_status = "planned" if not published else "published" if len(published) == len(entries) else "in-progress"
    if manifest["status"] != expected_status:
        errors.append("guide status mismatch")
    published_ids = {e["id"] for e in published}
    entries_by_id = {e["id"]: e for e in entries}
    contents = {} if contents is None else contents
    seen_modules = set()
    seen_entries = set()
    paths = set()
    tracked_names = set(tracked_paths)
    tracked_by_fold = {}
    for name in tracked_names:
        tracked_by_fold.setdefault(name.casefold(), set()).add(name)
    tracked = set(tracked_by_fold)
    tracked_directories = path_prefixes(tracked)
    planned_directories = set()
    reference_total = 0
    for i, module in enumerate(modules):
        mid = module["id"]
        if any(not module["titles"][locale].strip() for locale in LOCALES):
            errors.append(mid + ": empty localized module title")
        if not set(module["prerequisites"]) <= seen_modules:
            errors.append(mid + ": unknown, self or forward module dependency")
        seen_modules.add(mid)
        expected_type = "lesson" if i < 7 else ("project", "reference-category", "assessment")[i - 7]
        if [e["order"] for e in module["entries"]] != list(range(1, len(module["entries"]) + 1)):
            errors.append(mid + ": entry order mismatch")
        if i == 7 and tuple(e["id"].split(".", 1)[-1] for e in module["entries"]) != PROJECTS:
            errors.append("project inventory mismatch")
        if i == 9 and tuple(e["id"].split(".", 1)[-1] for e in module["entries"]) != ASSESSMENTS:
            errors.append("assessment navigation mismatch")
        for j, entry in enumerate(module["entries"]):
            eid = entry["id"]
            slug = eid.split(".", 1)[-1]
            if entry["moduleId"] != mid or not eid.startswith(mid.lower() + ".") or entry["type"] != expected_type:
                errors.append(eid + ": module or type mismatch")
            if not set(entry["prerequisites"]) <= seen_entries:
                errors.append(eid + ": unknown, self or forward entry dependency (cycle forbidden)")
            seen_entries.add(eid)
            if entry["status"] == "published" and not set(entry["prerequisites"]) <= published_ids:
                errors.append(eid + ": unpublished prerequisite")
            if any(not entry["titles"][loc].strip() or
                   any(not objective.strip() for objective in entry["objectives"][loc])
                   for loc in LOCALES):
                errors.append(eid + ": empty localized text")
            if len({len(entry["objectives"][locale]) for locale in LOCALES}) != 1:
                errors.append(eid + ": localized objective count mismatch")
            if i == 7:
                expected_level = LEVELS[0 if j < 3 else 1 if j < 6 else 2]
                if entry["recommendedSeniority"] != expected_level:
                    errors.append(eid + ": project seniority mismatch")
            if i == 9:
                expected_level = ("junior", "mid-level", "senior", "all", "all",
                                  "junior", "mid-level", "senior")[j] if j < 8 else None
                if entry["recommendedSeniority"] != expected_level:
                    errors.append(eid + ": assessment seniority mismatch")
            if i == 8:
                if "targetOperations" not in entry:
                    errors.append(eid + ": missing operation target")
                else:
                    reference_total += entry["targetOperations"]
            elif "targetOperations" in entry:
                errors.append(eid + ": operation target on non-reference entry")
            folder = expected_folder(mid, slug)
            for locale, suffix in zip(LOCALES, ("", ".pt-BR", ".es")):
                path = entry["localizedPaths"][locale]
                if not folder or path != folder + "/README" + suffix + ".md":
                    errors.append(eid + ": noncanonical localized path")
                if windows_reserved_component(path) is not None:
                    errors.append(eid + ": Windows reserved path component: " + path)
                folded = path.casefold()
                parents = ancestors(folded)
                if folded in paths:
                    errors.append(eid + ": duplicate localized path")
                if parents & paths or folded in planned_directories:
                    errors.append(eid + ": planned file/directory conflict: " + path)
                if entry["status"] == "planned":
                    if folded in tracked:
                        errors.append(eid + ": planned path already tracked (case-insensitive): " + path)
                else:
                    if path not in tracked_names:
                        errors.append(eid + ": published path missing or wrong case: " + path)
                    elif tracked_by_fold[folded] != {path}:
                        errors.append(eid + ": published path case collision: " + path)
                    elif entry["type"] == "lesson":
                        neighbors = [e for e in module["entries"][max(0, j-1):j+2]
                                     if e is not entry and e["status"] == "published"]
                        errors.extend(lesson_errors(entry, locale, contents.get(path), neighbors))
                    elif entry["type"] == "project":
                        neighbors = [e for e in module["entries"][max(0, j-1):j+2]
                                     if e is not entry and e["status"] == "published"]
                        errors.extend(project_errors(entry, locale, contents.get(path), neighbors,
                                                     entries_by_id, tracked_names))
                    elif entry["type"] == "reference-category":
                        neighbors = [e for e in module["entries"][max(0, j-1):j+2]
                                     if e is not entry and e["status"] == "published"]
                        errors.extend(reference_page_errors(entry, locale, contents.get(path), neighbors))
                    elif not isinstance(contents.get(path), str) or not contents[path].strip():
                        errors.append(eid + ": empty published file: " + path)
                if parents & tracked or folded in tracked_directories:
                    errors.append(eid + ": tracked file/directory conflict: " + path)
                paths.add(folded)
                planned_directories.update(parents)
    if reference_total != INVENTORY["referenceOperations"]:
        errors.append("reference operation target mismatch")
    errors.extend(reference_inventory_errors(manifest))
    return errors


def validate_repository(root=ROOT):
    paths, errors = tracked_regular_files(root.resolve(strict=True))
    if errors:
        return errors
    if MANIFEST not in paths or SCHEMA not in paths:
        return ["missing tracked curriculum manifest or schema"]
    try:
        manifest = parse_json(paths[MANIFEST].read_text(encoding="utf-8"))
        schema = parse_json(paths[SCHEMA].read_text(encoding="utf-8"))
        contents = {name: path.read_bytes().decode("utf-8") for name, path in paths.items()
                    if name.endswith(".md")}
        errors = validate_manifest(manifest, schema, paths, contents)
        if errors:
            return errors
        reference_published = any(e["status"] == "published" for e in manifest["modules"][8]["entries"])
        if reference_published:
            if CATALOG not in paths or CATALOG_SCHEMA not in paths:
                return ["missing tracked command catalog or schema"]
            catalog_bytes = paths[CATALOG].read_bytes()
            catalog = parse_json(catalog_bytes.decode("utf-8"))
            catalog_schema = parse_json(paths[CATALOG_SCHEMA].read_bytes().decode("utf-8"))
            errors = validate_catalog(catalog, catalog_schema, manifest, paths, contents,
                                      schema_errors, meaningful_prose)
            if errors:
                return errors
            if EVIDENCE_MAP not in paths:
                return ["missing tracked M08 evidence map"]
            evidence_map = parse_json(paths[EVIDENCE_MAP].read_bytes().decode("utf-8"))
            return validate_gap_adjudication(catalog, evidence_map, catalog_bytes)
        if CATALOG in paths or CATALOG_SCHEMA in paths:
            return ["command catalog tracked before reference publication"]
        return []
    except (ValueError, OSError, KeyError, TypeError, IndexError, re.error) as exc:
        return ["curriculum contract error: " + str(exc)]


if __name__ == "__main__":
    errors = validate_repository()
    for error in errors:
        print(error, file=sys.stderr)
    print(f"Curriculum: {0 if errors else 10} modules; {0 if errors else 88} entries; {len(errors)} errors.")
    raise SystemExit(bool(errors))
