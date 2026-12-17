"""Strict M09 contract checker; supports only the pinned schema's keyword subset."""
import hashlib
import json
import math
import re
from collections import Counter

from scripts.validate import ROOT, tracked_regular_files
from scripts.reference_tooling.render_assessments import render_page, LOCALES, PARENTS

SCHEMA = "schemas/assessment-catalog.schema.json"
CATALOG = "curriculum/assessment-catalog.json"
MANIFEST = "curriculum/manifest.json"
SCHEMA_BLOB = "de14afdbc3c5eb752d4b42e0f02eb13d9536dd7f"
CATALOG_BLOB = "dd0fa28f163cc37835fbe02d7fd406f4755a614a"
MANIFEST_BLOB = "e5ba030c8e336e15eef7ea983d91111404f13fb8"
ENVIRONMENTS = ("ubuntu-bash", "macos-bash", "macos-zsh", "windows-cmd",
                "windows-powershell-5.1", "windows-powershell-7")
NATIVE = {"CJ01", "CM01", "CS01"}
LEVELS = ("junior", "mid-level", "senior")
IDS = tuple(f"{kind}{level}{i:02}" for kind, n in (("Q", 12), ("C", 4))
            for level in "JMS" for i in range(1, n + 1))
KEYWORDS = {"$schema", "title", "$defs", "$ref", "type", "required",
            "properties", "additionalProperties", "const", "enum", "items",
            "prefixItems", "minItems", "maxItems", "uniqueItems", "minLength",
            "pattern", "minimum", "maximum", "allOf"}


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def strict_json(data):
    def unique(pairs):
        result = {}
        for key, value in pairs:
            require(key not in result, "duplicate JSON key")
            result[key] = value
        return result

    def finite(token):
        value = float(token)
        require(math.isfinite(value), "nonfinite JSON number")
        return value

    def invalid(_):
        raise ValueError("nonfinite JSON constant")

    return json.loads(data.decode("utf-8", errors="strict"),
                      object_pairs_hook=unique, parse_constant=invalid,
                      parse_float=finite)


def git_blob(data):
    return hashlib.sha1(b"blob " + str(len(data)).encode("ascii") + b"\0" + data).hexdigest()


def same(a, b):
    return json.dumps(a, sort_keys=True, allow_nan=False) == json.dumps(b, sort_keys=True, allow_nan=False)


def check_node(value, node, defs, path="$"):
    """Fail closed on unsupported schema nodes; no general schema engine claim."""
    require(type(node) is dict and not set(node) - KEYWORDS, path + ": unsupported schema")
    if "$ref" in node:
        require(set(node) == {"$ref"}, path + ": ref siblings")
        ref = node["$ref"]
        require(ref.startswith("#/$defs/") and ref[8:] in defs, path + ": unknown ref")
        check_node(value, defs[ref[8:]], defs, path)
        return
    for sub in node.get("allOf", []):
        check_node(value, sub, defs, path)
    if "type" in node:
        kinds = {"object": dict, "array": list, "integer": int, "boolean": bool, "string": str}
        require(node["type"] in kinds and type(value) is kinds[node["type"]], path + ": type")
    if "const" in node:
        require(same(value, node["const"]), path + ": const")
    if "enum" in node:
        require(any(same(value, x) for x in node["enum"]), path + ": enum")
    if type(value) is dict:
        properties = node.get("properties", {})
        require(set(node.get("required", [])) <= set(value), path + ": missing field")
        if node.get("additionalProperties") is False:
            require(set(value) <= set(properties), path + ": extra field")
        for key in value.keys() & properties.keys():
            check_node(value[key], properties[key], defs, path + "." + key)
    if type(value) is list:
        require(node.get("minItems", 0) <= len(value) <= node.get("maxItems", len(value)),
                path + ": item count")
        if node.get("uniqueItems"):
            require(len({json.dumps(v, sort_keys=True) for v in value}) == len(value),
                    path + ": duplicate items")
        prefix = node.get("prefixItems", [])
        for i, item in enumerate(value):
            sub = prefix[i] if i < len(prefix) else node.get("items")
            require(sub is not False, path + ": extra item")
            if sub is not None:
                check_node(item, sub, defs, f"{path}[{i}]")
    if type(value) is str:
        require(len(value) >= node.get("minLength", 0), path + ": string length")
        if "pattern" in node:
            require(re.search(node["pattern"], value) is not None, path + ": pattern")
    if type(value) is int:
        require(node.get("minimum", value) <= value <= node.get("maximum", value),
                path + ": integer range")


def locale_fields(value):
    if type(value) is dict:
        if set(value) & set(LOCALES):
            require(tuple(value) == LOCALES, "locale order or missing locale")
            for v in value.values():
                require(type(v) is str and v.strip() and "\r" not in v and "\n" not in v
                        and not any(ord(c) < 32 for c in v), "localized text shape")
                outside = re.sub(r"\x60[^\x60]*\x60", "", v)
                require(not re.search(r"<[/!a-zA-Z?]|(?:\]\(|!\[)", outside),
                        "localized markup injection")
            # Code spans are preserved exactly between the three locales.
            tokens = [re.findall(r"\x60([^\x60]+)\x60", value[l]) for l in LOCALES]
            require(tokens[0] == tokens[1] == tokens[2], "localized code token drift")
        else:
            for v in value.values():
                locale_fields(v)
    elif type(value) is list:
        for v in value:
            locale_fields(v)


def inventory_from_spec(text):
    rows = []
    for line in text.splitlines():
        if re.match(r"^\| [QC][JMS]\d{2} \|", line):
            cells = [part.strip() for part in line.split("|")[1:-1]]
            refs = re.findall(r"\x60([^\x60]+)\x60", cells[1])
            rows.append((cells[0], refs, cells[2:]))
    require(tuple(row[0] for row in rows) == IDS, "spec inventory")
    return rows


def grade(record, answer):
    expected = record["answer"]
    kind = record["format"]
    if kind == "choice":
        return int(type(answer) is str and answer == expected["optionId"])
    if kind == "boolean":
        return int(type(answer) is bool and answer is expected["value"])
    if kind == "text":
        return int(type(answer) is str and answer in expected["accepted"])
    raise ValueError("not a quiz")


def rubric_score(record, evidenced, critical):
    require(type(critical) is bool and type(evidenced) is dict, "rubric evidence types")
    criteria = record["rubric"]["criteria"]
    require(set(evidenced) == {c["id"] for c in criteria}
            and all(type(v) is bool for v in evidenced.values()), "rubric evidence fields")
    score = sum(c["points"] for c in criteria if evidenced[c["id"]])
    return score, ("disqualified" if critical else
                   "pass" if score >= 80 else "revision" if score >= 60 else "insufficient")


def check_catalog(catalog, schema, manifest, specs):
    check_node(catalog, schema, schema["$defs"])
    locale_fields(catalog)
    records = catalog["records"]
    require(tuple(r["id"] for r in records) == IDS, "canonical order")
    entries = {e["id"]: e for m in manifest["modules"] for e in m["entries"]}
    require(len(manifest["modules"]) == 10 and len(entries) == 88 and
            sum(len(e["localizedPaths"]) for e in entries.values()) == 264 and
            manifest["schemaVersion"] == "0.2.0" and manifest["profile"] == "Standard",
            "manifest contract")
    published = {k for k, e in entries.items() if e["status"] == "published"}
    require(len(published) == 88 and set(PARENTS) <= published and manifest["status"] == "published", "publication inventory")
    paths = [p for e in entries.values() for p in e["localizedPaths"].values()]
    require(len(set(p.casefold() for p in paths)) == 264, "path collision")
    for parent, folder in zip(PARENTS, ("quizzes/junior", "quizzes/mid", "quizzes/senior", "challenges")):
        require(entries[parent]["localizedPaths"] ==
                {l: folder + "/README" + s + ".md" for l, s in zip(LOCALES, ("", ".pt-BR", ".es"))},
                "reserved path drift")
    visited, active = set(), set()
    def visit(key):
        require(key not in active, "prerequisite cycle")
        if key in visited:
            return
        active.add(key)
        for dependency in entries[key]["prerequisites"]:
            require(dependency in published, "unpublished prerequisite")
            visit(dependency)
        active.remove(key)
        visited.add(key)
    for key in published:
        visit(key)
    # Publication and acyclicity do not imply curricular order.
    earlier = set()
    for module in manifest["modules"]:
        for entry in module["entries"]:
            require(set(entry["prerequisites"]) <= earlier,
                    "forward prerequisite: " + entry["id"])
            earlier.add(entry["id"])
    for locale in LOCALES:
        for record, row in zip(records, inventory_from_spec(specs[locale])):
            rid, refs, columns = row
            require(record["id"] == rid and record["sourceIds"] == refs
                    and set(refs) <= published, "source ID drift")
            quiz = rid[0] == "Q"
            fmt, difficulty = columns[:2] if quiz else ("manual", columns[0])
            require(record["format"] == fmt and record["difficulty"] == difficulty
                    and record["recommendedSeniority"] == LEVELS["JMS".index(rid[1])],
                    "format/difficulty/seniority")
            require(record["title"][locale] == columns[2]
                    and record["objective"][locale] == columns[2 if quiz else 3],
                    "spec title/objective drift")
            if quiz and fmt == "text":
                require(all("\r" not in a and "\n" not in a for a in record["answer"]["accepted"]),
                        "single-line exact answer")
            if quiz and fmt == "choice":
                require(len({o["text"][locale] for o in record["options"]}) == 4,
                        "duplicate option text")
            if not quiz:
                expected = "planned-native" if columns[1] == "N" else "documentary"
                require(all(e["status"] == expected and e["verified"] is False
                            and e["nativeCredit"] is False for e in record["evidence"]),
                        "evidence classification")
    for level in LEVELS:
        require(Counter(r["format"] for r in records if r["recommendedSeniority"] == level)
                == {"choice": 8, "boolean": 2, "text": 2, "manual": 4}, "level distribution")
    cells = [c for r in records for c in r["evidence"]]
    require(Counter(c["status"] for c in cells) == {"planned-native": 18, "documentary": 54},
            "native matrix")
    for r in records:
        if r["kind"] == "challenge":
            require(sum(c["points"] for c in r["rubric"]["criteria"]) == 100
                    and r["rubric"]["criticalSafetyDisqualifies"] is True, "rubric total/veto")


def check_projection(catalog, manifest, read):
    entries = {e["id"]: e for m in manifest["modules"] for e in m["entries"]}
    for parent in PARENTS:
        for locale in LOCALES:
            path = entries[parent]["localizedPaths"][locale]
            require(read(path) == render_page(catalog, manifest, parent, locale).encode("utf-8"),
                    "projection mismatch: " + path)


def check_repository(root=ROOT):
    paths, errors = tracked_regular_files(root)
    require(not errors, "unsafe tracked paths")
    def read(path):
        require(path in paths, "missing tracked path")
        return paths[path].read_bytes()
    for p, expected in ((SCHEMA, SCHEMA_BLOB), (CATALOG, CATALOG_BLOB), (MANIFEST, MANIFEST_BLOB)):
        require(git_blob(read(p)) == expected, "approved blob drift: " + p)
    catalog, schema, manifest = (strict_json(read(p)) for p in (CATALOG, SCHEMA, MANIFEST))
    specs = {l: read("docs/specs/quizzes-challenges/README" + s + ".md").decode("utf-8")
             for l, s in zip(LOCALES, ("", ".pt-BR", ".es"))}
    check_catalog(catalog, schema, manifest, specs)
    entries = {e["id"]: e for m in manifest["modules"] for e in m["entries"]}
    for entry in entries.values():
        for path in entry["localizedPaths"].values():
            require((path in paths) == (entry["status"] == "published"), "publication path status")
    check_projection(catalog, manifest, read)
    from scripts.reference_tooling.validate_interviews import check_repository as check_interviews
    check_interviews(manifest, paths, read)
    from scripts.reference_tooling.validate_mocks import check_repository as check_mocks
    check_mocks(manifest, paths, read)
    print("M09 contract: 48 records; 12 exact pages; 18 planned-native; 54 documentary; zero catalog credit",
          flush=True)


if __name__ == "__main__":
    check_repository()
