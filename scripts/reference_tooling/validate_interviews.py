"""Strict documentary interview contract; never score or execute answers."""
from collections import Counter
import re

from scripts.reference_tooling.validate_assessments import (
    check_node, locale_fields, strict_json, require, git_blob,
)
from scripts.reference_tooling.render_interviews import (
    CATALOG, ENTRY, LEVELS, LOCALES, LABELS, render_page,
)
from scripts.reference_tooling.render_assessments import GUIDES

SCHEMA = "schemas/interview-catalog.schema.json"
RENDERER = "scripts/render_interviews.py"
PINS = {
    CATALOG: "8b6bcb64a60b3c94bc5b1f38eb51f5bc2245df2a",
    SCHEMA: "dfbd93140eb8ec5905a2fe0ad3e252bd2e833d8a",
    RENDERER: "0061bc44d8c510417cd3d3d07a808b72f910af6f",
}
IDS = tuple(f"T{level}{number:02}" for level in "JMS" for number in range(1, 9))
SUFFIXES = ("", ".pt-BR", ".es")
ANCHORS = ("C", "J", "V", "S")
SPEC = "docs/specs/technical-interviews/README"

# Documentary policy markers, not a scoring implementation. The exact approved
# renderer is also pinned so changing prose while retaining markers cannot pass.
POLICY = {
    "en": ("Human assessment only:", "0 absent/wrong, 1 partially correct, or 2 complete",
           "0–8: 7–8 satisfactory, 5–6 revise, 0–4 insufficient",
           "Critical unsafe recommendation, secret disclosure, arbitrary execution or fabricated native evidence",
           "overrides the result to insufficient regardless of score", "Maximum 64 per level",
           "without additional mandatory points", "Not an automatic grader"),
    "pt-BR": ("Avaliação apenas humana:", "0 ausente/incorreto, 1 parcialmente correto ou 2 completo",
              "0–8: 7–8 satisfatório, 5–6 revisar, 0–4 insuficiente",
              "Recomendação criticamente insegura, exposição de segredo, execução arbitrária ou fabricação de evidência nativa",
              "torna resultado insuficiente independentemente da pontuação", "Máximo 64 por nível",
              "sem pontos adicionais obrigatórios", "Não é grader automático"),
    "es": ("Evaluación solo humana:", "0 ausente/incorrecto, 1 parcialmente correcto o 2 completo",
           "0–8: 7–8 satisfactorio, 5–6 revisar, 0–4 insuficiente",
           "Recomendación críticamente insegura, exposición de secreto, ejecución arbitraria o fabricación de evidencia nativa",
           "hace resultado insuficiente independientemente de puntuación", "Máximo 64 por nivel",
           "sin puntos adicionales obligatorios", "No es evaluador automático"),
}


def inventory_from_spec(text):
    rows = []
    for line in text.splitlines():
        if re.match(r"^\| T[JMS]\d{2} \|", line):
            cells = [part.strip() for part in line.split("|")[1:-1]]
            require(len(cells) == 7 and all(cells), "interview spec row")
            refs = re.findall(r"\x60([^\x60]+)\x60", cells[2])
            rows.append((cells[0], cells[1], refs, *cells[3:]))
    require(tuple(row[0] for row in rows) == IDS, "interview spec inventory")
    return rows


def check_policy(labels):
    for locale, markers in POLICY.items():
        require(all(marker in labels["rubric"][locale] for marker in markers),
                "interview human rubric policy: " + locale)


def check_paths(manifest, tracked):
    entries = {e["id"]: e for m in manifest["modules"] for e in m["entries"]}
    require(len(entries) == 88 and sum(len(m["entries"]) for m in manifest["modules"]) == 88,
            "interview manifest inventory")
    require(Counter(e["status"] for e in entries.values()) == {"published": 88},
            "interview publication count")
    require(manifest["status"] == "published" and all(entries[k]["status"] == "published"
            for k in ("m09.mock-junior", "m09.mock-mid", "m09.mock-senior")), "interview reserved status")
    require(entries[ENTRY]["localizedPaths"] ==
            {l: "interviews/questions/README" + s + ".md" for l, s in zip(LOCALES, SUFFIXES)},
            "interview reserved paths")
    seen = set()
    for e in entries.values():
        paths = e["localizedPaths"]
        require(tuple(paths) == LOCALES, "interview path locale order")
        for locale, suffix in zip(LOCALES, SUFFIXES):
            path = paths[locale]
            require(type(path) is str and re.fullmatch(r"[A-Za-z0-9_.-]+(?:/[A-Za-z0-9_.-]+)*", path)
                    and not set(path.split("/")) & {".", ".."},
                    "unsafe interview path")
            require(paths["en"].endswith(".md") and path == paths["en"][:-3] + suffix + ".md",
                    "interview path locale mismatch")
            require(path.casefold() not in seen, "interview path collision")
            seen.add(path.casefold())
            require((path in tracked) == (e["status"] == "published"),
                    "interview tracked publication status")
    require(len(seen) == 264, "interview path count")
    require(all(path in tracked for path in GUIDES.values()), "missing interview guide")
    return entries


def check_catalog(catalog, schema, manifest, specs, tracked):
    check_node(catalog, schema, schema["$defs"])
    locale_fields(catalog)
    entries = check_paths(manifest, tracked)
    records = catalog["records"]
    require(tuple(r["id"] for r in records) == IDS, "interview canonical IDs")
    require(tuple(r["order"] for r in records) == tuple(range(1, 25)), "interview order")
    require(Counter(r["recommendedSeniority"] for r in records) ==
            dict.fromkeys(LEVELS, 8), "interview seniority distribution")
    require(len({source for r in records for source in r["sourceIds"]}) == 52,
            "interview distinct sources")
    for locale in LOCALES:
        for record, row in zip(records, inventory_from_spec(specs[locale])):
            rid, difficulty, sources, target, correct, error, follow = row
            require(record["id"] == rid and record["sourceIds"] == sources,
                    "interview spec source drift")
            require(record["difficulty"] == difficulty and
                    record["recommendedSeniority"] == LEVELS["JMS".index(rid[1])],
                    "interview difficulty/seniority")
            require(all(s in entries and entries[s]["status"] == "published" for s in sources),
                    "interview source publication")
            require(record["title"][locale] == record["objective"][locale] == target,
                    "interview spec target drift")
            require(tuple(record["evaluationAnchors"]) == ANCHORS,
                    "interview anchor order")
            require(record["evaluationAnchors"]["C"][locale] == correct and
                    record["commonErrors"][0][locale] == error, "interview spec anchor/error drift")
            actual = record["followUp"][locale]
            require(actual == follow or actual.startswith(follow + " "),
                    "interview spec follow-up drift")
            require(len({record["evaluationAnchors"][key][locale] for key in ANCHORS}) == 4,
                    "interview duplicate evaluation anchor")
            require(record["execution"] == "local_only" and record["assessment"] == "manual"
                    and record["evidence"] == "documentary" and record["verified"] is False
                    and record["nativeCredit"] is False, "interview evidence credit")


def check_projection(catalog, manifest, read):
    entry = next(e for m in manifest["modules"] for e in m["entries"] if e["id"] == ENTRY)
    for locale in LOCALES:
        path = entry["localizedPaths"][locale]
        require(read(path) == render_page(catalog, manifest, locale).encode("utf-8"),
                "interview projection mismatch: " + path)


def check_pins(read):
    for path, expected in PINS.items():
        require(git_blob(read(path)) == expected, "approved interview blob drift: " + path)


def check_repository(manifest, tracked, read):
    """Called by the existing M09 contract after its historical checks."""
    check_pins(read)
    catalog, schema = (strict_json(read(path)) for path in (CATALOG, SCHEMA))
    specs = {l: read(SPEC + s + ".md").decode("utf-8", errors="strict")
             for l, s in zip(LOCALES, SUFFIXES)}
    check_catalog(catalog, schema, manifest, specs, tracked)
    check_policy(LABELS)
    check_projection(catalog, manifest, read)
    print("Interview contract: 24 open records; 8/8/8; 52 sources; 3 exact pages; "
          "24 documentary/manual; zero native slots/credit; human rubric only", flush=True)
