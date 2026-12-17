"""Read-only, deterministic M09 Markdown projection (maintainer tooling).

Run python -m scripts.render_assessments from a trusted tracked checkout.
This checks exact UTF-8 bytes; it never executes assessment content or writes files.
Full adversarial schema/semantic validation and native evidence belong to 11C.
"""
import posixpath
import sys

from scripts.validate import ROOT, tracked_regular_files
from scripts.validate_curriculum import parse_json

CATALOG = "curriculum/assessment-catalog.json"
MANIFEST = "curriculum/manifest.json"
LOCALES = ("en", "pt-BR", "es")
PARENTS = ("m09.quiz-junior", "m09.quiz-mid", "m09.quiz-senior", "m09.challenges")
NEXT_GROUP = "m09.technical-questions"
GUIDES = {"en": "README.md", "pt-BR": "docs/localized/README.pt-BR.md",
          "es": "docs/localized/README.es.md"}


def render_page(catalog, manifest, entry_id, locale):
    """Project one reserved, localized assessment page from canonical records."""
    if entry_id not in PARENTS or locale not in LOCALES:
        raise ValueError("unknown assessment page or locale")
    entries = {e["id"]: e for m in manifest["modules"] for e in m["entries"]}
    entry = entries[entry_id]
    path = entry["localizedPaths"][locale]
    labels = catalog["labels"]
    records = [x for x in catalog["records"] if x["entryId"] == entry_id]

    def label(key):
        return labels[key][locale]

    def link(text, target):
        return f"[{text}]({posixpath.relpath(target, posixpath.dirname(path))})"

    def entry_link(source_id):
        target = entries[source_id]
        return link(target["titles"][locale], target["localizedPaths"][locale])

    challenge = entry_id == PARENTS[3]
    lines = [
        "# " + entry["titles"][locale], "",
        " · ".join(link(name, entry["localizedPaths"][loc])
                   for loc, name in zip(LOCALES, ("English", "Português", "Español"))),
        "", "## " + label("objective"), "", *entry["objectives"][locale], "",
        "## " + label("prerequisites"), "",
        " · ".join(entry_link(x) for x in entry["prerequisites"]), "",
        "## " + label("instructions"), "",
        label("challengeIntro" if challenge else "quizIntro"), "",
        "## " + label("challenges" if challenge else "questions"), "",
    ]
    for item in records:
        lines.extend([
            f"### {item['id']} · {item['title'][locale]}", "",
            f"{label('difficulty')}: {label(item['difficulty'])} · "
            f"{label('seniority')}: {label(item['recommendedSeniority'])} · "
            f"{label('format')}: {label(item['format'])}.", "",
            label("sources") + ": " + " · ".join(entry_link(x) for x in item["sourceIds"]), "",
        ])
        if item["kind"] == "quiz":
            lines.extend([item["prompt"][locale], ""])
            if item["format"] == "choice":
                lines.extend(f"- {o['id']}. {o['text'][locale]}" for o in item["options"])
                lines.append("")
            else:
                lines.extend([label("trueFalse" if item["format"] == "boolean" else "exactText"), ""])
        else:
            coverage = "native" if item["evidence"][0]["status"] == "planned-native" else "documentary"
            lines.extend([f"**{label('coverage')}:** {label(coverage)}", ""])
            for key in ("fixture", "task", "safety", "solution", "positive",
                        "negative", "repeat", "deliverables"):
                lines.extend([f"**{label(key)}:** {item[key][locale]}", ""])
            lines.extend([f"**{label('rubric')} (100):**", ""])
            lines.extend(
                f"- {c['id']} ({c['points']}): {c['description'][locale]} ({label(c['evidenceField'])})."
                for c in item["rubric"]["criteria"]
            )
            lines.extend(["", label("score"), ""])
    if not challenge:
        lines.extend(["## " + label("answers"), ""])
        for item in records:
            answer = item["answer"]
            if item["format"] == "choice":
                value = answer["optionId"]
            elif item["format"] == "boolean":
                value = "true" if answer["value"] is True else "false"
            else:
                value = ", ".join(chr(96) + s + chr(96) for s in answer["accepted"])
            lines.extend([f"**{item['id']} · {label('answer')}:** {value}.", "",
                          item["explanation"][locale], ""])
    index = PARENTS.index(entry_id)
    nav = [link(label("guide"), GUIDES[locale])]
    for key, neighbor in (("previous", index - 1), ("next", index + 1)):
        if 0 <= neighbor < len(PARENTS):
            target = entries[PARENTS[neighbor]]
            nav.append(link(label(key) + ": " + target["titles"][locale],
                            target["localizedPaths"][locale]))
    if entry_id == PARENTS[-1]:
        # QA15-032: continue to the next published M09 group in manifest order.
        target = entries[NEXT_GROUP]
        nav.append(link(label("next") + ": " + target["titles"][locale],
                        target["localizedPaths"][locale]))
    lines.extend(["## " + label("navigation"), "", " · ".join(nav), ""])
    return "\n".join(lines)


def check_repository():
    """Only compare tracked regular files, without writing or invoking learner code."""
    paths, errors = tracked_regular_files(ROOT)
    if errors:
        return errors
    try:
        catalog = parse_json(paths[CATALOG].read_bytes().decode("utf-8"))
        manifest = parse_json(paths[MANIFEST].read_bytes().decode("utf-8"))
        if catalog["schemaVersion"] != "1.0.0" or manifest["schemaVersion"] != "0.2.0":
            return ["unsupported catalog or manifest version"]
        if catalog["locales"] != list(LOCALES):
            return ["locale order mismatch"]
        entries = {e["id"]: e for m in manifest["modules"] for e in m["entries"]}
        for entry_id in PARENTS:
            for locale in LOCALES:
                path = entries[entry_id]["localizedPaths"][locale]
                expected = render_page(catalog, manifest, entry_id, locale).encode("utf-8")
                if path not in paths or paths[path].read_bytes() != expected:
                    errors.append("assessment projection mismatch: " + path)
    except (KeyError, ValueError, TypeError, OSError, IndexError) as exc:
        errors.append("assessment projection could not be checked: " + type(exc).__name__)
    return errors


if __name__ == "__main__":
    problems = check_repository()
    for problem in problems:
        print(problem, file=sys.stderr)
    if not problems:
        print("M09 projection: 12/12 exact localized pages")
    raise SystemExit(bool(problems))
