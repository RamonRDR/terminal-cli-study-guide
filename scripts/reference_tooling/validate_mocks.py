"""Strict documentary mock contract; never grade or execute learner answers."""
from collections import Counter
import posixpath
import re

from scripts.reference_tooling.validate_assessments import check_node, locale_fields, strict_json, require, git_blob
from scripts.reference_tooling.render_assessments import LOCALES, GUIDES
from scripts.reference_tooling.render_mocks import CATALOG, ENTRIES, LABELS, render_page

SCHEMA = "schemas/mock-catalog.schema.json"
RENDERER = "scripts/render_mocks.py"
SPEC = "docs/specs/mock-interviews/README"
SUFFIXES = ("", ".pt-BR", ".es")
IDS = ("MI-J01", "MI-M01", "MI-S01")
LEVELS = ("junior", "mid-level", "senior")
DIFFICULTIES = ("foundational", "intermediate", "advanced")
FOLDERS = ("junior", "mid", "senior")
ANCHORS = ("C", "J", "V", "S")
PINS = {
    CATALOG: "c256c80eadd4b4d7d8bafdef2e41ae8ce6148d71",
    SCHEMA: "bbd6bf543e1a1cbc852a30aa3bac30c9434ea620",
    RENDERER: "493e77b18a5f9f1b26557945d9d846d2e9538ad5",
    SPEC + ".md": "f9cdfe2bb80c1d0332827d40322e84fb3d9b63f1",
    SPEC + ".pt-BR.md": "aa96838d71f186bac1438da0cdc555e60390021e",
    SPEC + ".es.md": "44164733b94a90b58ac4320ab340941c1e2e93c9",
}
FIELDS = {
    "en": ("Scenario", "Sources", "Prompt", "Planned model response", "Common mistake",
           "Follow-up and expected decision"),
    "pt-BR": ("Cenário", "Fontes", "Enunciado", "Resposta-modelo planejada", "Erro comum",
              "Aprofundamento e decisão esperada"),
    "es": ("Escenario", "Fuentes", "Enunciado", "Respuesta modelo prevista", "Error común",
           "Profundización y decisión esperada"),
}
POLICY = {
    "dimensions": list(ANCHORS), "scores": [0, 1, 2], "roundMaximum": 8, "sessionMaximum": 24,
    "bands": [{"min": 0, "max": 14, "result": "insufficient"},
              {"min": 15, "max": 20, "result": "revise"},
              {"min": 21, "max": 24, "result": "satisfactory"}],
    "criticalVeto": True, "assessment": "manual",
}


def single(lines, prefix):
    matches = [line[len(prefix):] for line in lines if line.startswith(prefix)]
    require(len(matches) == 1 and matches[0].strip(), "mock spec field: " + prefix)
    return matches[0]


def inventory_from_spec(text, locale):
    scenario, sources, prompt, answer, error, follow = FIELDS[locale]
    sessions = []
    for block in re.split(r"^### ", text, flags=re.M)[1:]:
        lines = block.splitlines()
        heading = re.fullmatch(r"(MI-[JMS]01) · (\d+) min", lines[0])
        require(heading is not None, "mock spec session heading")
        rid, duration = heading[1], int(heading[2])
        agenda = [line for line in lines if rid + "-R1" in line and " min;" in line]
        require(len(agenda) == 1, "mock spec agenda")
        times = [int(v) for v in re.findall(r"(\d+) min", agenda[0])]
        rounds = []
        for section in re.split(r"^#### ", block, flags=re.M)[1:]:
            # The final round is followed by top-level contract sections.
            body = re.split(r"^## ", section, maxsplit=1, flags=re.M)[0].splitlines()
            h = re.fullmatch(r"(MI-[JMS]01-R[123]) · (.+) · (\d+) min", body[0])
            require(h is not None, "mock spec round heading")
            combined = single(body, follow + ": ")
            parts = re.split(r"(\? |, )(?:Expect |expect |Esperar |esperar )", combined, maxsplit=1)
            require(len(parts) == 3 and parts[2], "mock spec follow-up split")
            question = parts[0] + ("?" if parts[1] == "? " else "")
            rounds.append({
                "id": h[1], "title": h[2], "minutes": int(h[3]),
                "sourceIds": re.findall(r"\x60([^\x60]+)\x60", single(body, sources + ": ")),
                "prompt": single(body, prompt + ": "),
                "modelAnswer": single(body, answer + ": "),
                "commonError": single(body, error + ": "),
                "followPrefix": question, "expectedFollowUp": parts[2],
                "anchors": {a: single(body, "- " + a + ": ") for a in ANCHORS},
            })
        require(len(times) == 5 and len(rounds) == 3 and sum(times) == duration
                and times[1:4] == [r["minutes"] for r in rounds], "mock spec agenda sum")
        require([r["id"] for r in rounds] == [rid + "-R" + str(i) for i in range(1, 4)],
                "mock spec round inventory")
        sessions.append((rid, duration, times, single(lines, scenario + ": "), rounds))
    require(tuple(s[0] for s in sessions) == IDS, "mock spec session inventory")
    return sessions


def check_paths(manifest, tracked):
    all_entries = [e for m in manifest["modules"] for e in m["entries"]]
    entries = {e["id"]: e for e in all_entries}
    require(len(manifest["modules"]) == 10 and len(all_entries) == len(entries) == 88
            and manifest["schemaVersion"] == "0.2.0" and manifest["profile"] == "Standard"
            and manifest["status"] == "published"
            and Counter(e["status"] for e in all_entries) == {"published": 88}, "mock publication inventory")
    seen = set()
    for entry in all_entries:
        paths = entry["localizedPaths"]
        require(tuple(paths) == LOCALES, "mock path locale order")
        for locale, suffix in zip(LOCALES, SUFFIXES):
            path = paths[locale]
            require(type(path) is str and re.fullmatch(r"[A-Za-z0-9_.-]+(?:/[A-Za-z0-9_.-]+)*", path)
                    and not set(path.split("/")) & {".", ".."}, "unsafe mock path")
            require(paths["en"].endswith(".md") and path == paths["en"][:-3] + suffix + ".md",
                    "mock localized path mismatch")
            require(path.casefold() not in seen and path in tracked, "mock tracked path or collision")
            seen.add(path.casefold())
    require(len(seen) == 264 and all(p in tracked for p in GUIDES.values()), "mock tracked inventory")
    for eid, folder, level, difficulty in zip(ENTRIES, FOLDERS, LEVELS, DIFFICULTIES):
        entry = entries[eid]
        require(entry["localizedPaths"] == {l: "interviews/mocks/" + folder + "/README" + s + ".md"
                                           for l, s in zip(LOCALES, SUFFIXES)}
                and entry["type"] == "assessment" and entry["recommendedSeniority"] == level
                and entry["difficulty"] == difficulty
                and entry["prerequisites"] == ["m09.quiz-" + folder], "mock reserved entry contract")
    return entries


def check_catalog(catalog, schema, manifest, specs, tracked):
    check_node(catalog, schema, schema["$defs"])
    locale_fields(catalog)
    entries = check_paths(manifest, tracked)
    records = catalog["records"]
    require(tuple(r["id"] for r in records) == IDS
            and tuple(r["parentEntryId"] for r in records) == ENTRIES
            and tuple(r["order"] for r in records) == (1, 2, 3)
            and tuple(r["recommendedSeniority"] for r in records) == LEVELS
            and tuple(r["difficulty"] for r in records) == DIFFICULTIES, "mock canonical inventory")
    sources = {s for r in records for rd in r["rounds"] for s in rd["sourceIds"]}
    require(len(sources) == 35 and sources <= entries.keys()
            and all(entries[s]["status"] == "published" for s in sources)
            and len({p for s in sources for p in entries[s]["localizedPaths"].values()}) == 105,
            "mock published source inventory")
    require(all(catalog["rubric"][k] == value for k, value in POLICY.items()), "mock rubric policy")
    for locale in LOCALES:
        spec = specs[locale]
        require(catalog["rubric"]["description"][locale] ==
                "C = " + single(spec.splitlines(), "C = "), "mock rubric description drift")
        for record, session in zip(records, inventory_from_spec(spec, locale)):
            rid, duration, times, scenario, rounds = session
            entry = entries[record["parentEntryId"]]
            require(record["id"] == rid and record["durationMinutes"] == duration
                    and [record["openingMinutes"], *[r["minutes"] for r in record["rounds"]],
                         record["closingMinutes"]] == times
                    and record["scenario"][locale] == scenario, "mock spec session drift")
            require(record["title"][locale] == entry["titles"][locale]
                    and entry["objectives"][locale] == [record["objective"][locale]],
                    "mock title/objective drift")
            require(record["execution"] == "local_only" and record["assessment"] == "manual"
                    and record["evidence"] == "documentary" and record["verified"] is False
                    and record["nativeCredit"] is False, "mock documentary credit")
            for i, (round_, expected) in enumerate(zip(record["rounds"], rounds), 1):
                require(round_["order"] == i and all(round_[k] == expected[k]
                        for k in ("id", "minutes", "sourceIds")), "mock spec round drift")
                require(all(round_[k][locale] == expected[k]
                            for k in ("title", "prompt", "commonError")), "mock spec text drift")
                model = round_["modelAnswer"][locale]
                require(model == expected["modelAnswer"] or model.startswith(expected["modelAnswer"] + " "),
                        "mock model answer drift")
                q = round_["followUp"][locale]
                a = round_["expectedFollowUp"][locale]
                prefix = expected["followPrefix"]
                require((q == prefix if prefix.endswith("?") else q.startswith(prefix + ","))
                        and q.endswith("?") and a.casefold() == expected["expectedFollowUp"].casefold()
                        and a.casefold() not in q.casefold(), "mock follow-up separation/drift")
                require(tuple(round_["evaluationAnchors"]) == ANCHORS
                        and all(round_["evaluationAnchors"][a][locale] == expected["anchors"][a]
                                for a in ANCHORS)
                        and len({round_["evaluationAnchors"][a][locale] for a in ANCHORS}) == 4,
                        "mock spec anchor drift")


def check_projection(catalog, manifest, tracked, read):
    entries = {e["id"]: e for m in manifest["modules"] for e in m["entries"]}
    counts = Counter()
    for record in catalog["records"]:
        eid = record["parentEntryId"]
        entry = entries[eid]
        for locale in LOCALES:
            path = entry["localizedPaths"][locale]
            raw = read(path)
            require(raw == render_page(catalog, manifest, eid, locale).encode("utf-8"),
                    "mock projection mismatch: " + path)
            page = raw.decode("utf-8", errors="strict")
            require(len(re.findall(r"^### MI-[JMS]01-R[123] · ", page, re.M)) == 3
                    and len(re.findall(r"^- [CJVS]: ", page, re.M)) == 12, "mock page round/anchor count")
            counts["rounds"] += 3
            counts["anchors"] += 12
            counts["pages"] += 1
            for r in record["rounds"]:
                positions = [page.index(r[k][locale]) for k in
                             ("prompt", "followUp", "modelAnswer", "expectedFollowUp")]
                require(positions == sorted(set(positions)), "mock answer ordering")
            expected = [entry["localizedPaths"][l] for l in LOCALES]
            expected += [entries[s]["localizedPaths"][locale] for s in entry["prerequisites"]]
            expected += [entries[s]["localizedPaths"][locale] for r in record["rounds"] for s in r["sourceIds"]]
            idx = ENTRIES.index(eid)
            previous = "m09.technical-questions" if idx == 0 else ENTRIES[idx - 1]
            expected += [GUIDES[locale], entries[previous]["localizedPaths"][locale]]
            if idx + 1 < len(ENTRIES):
                expected.append(entries[ENTRIES[idx + 1]]["localizedPaths"][locale])
            actual = []
            for target in re.findall(r"\]\(([^)]+)\)", page):
                require(re.fullmatch(r"[A-Za-z0-9_.-]+(?:/[A-Za-z0-9_.-]+)*", target)
                        and "\\" not in target, "unsafe mock link")
                resolved = posixpath.normpath(posixpath.join(posixpath.dirname(path), target))
                require(not resolved.startswith("../") and resolved in tracked
                        and posixpath.relpath(resolved, posixpath.dirname(path)) == target,
                        "unconfined or untracked mock link")
                actual.append(resolved)
            require(actual == expected, "mock localized links drift")
            counts["links"] += len(actual)
    require(counts == {"pages": 9, "rounds": 27, "anchors": 108, "links": 189},
            "mock projection inventory")


def check_pins(read):
    for path, expected in PINS.items():
        require(git_blob(read(path)) == expected, "approved mock blob drift: " + path)


def check_repository(manifest, tracked, read):
    check_pins(read)
    catalog, schema = (strict_json(read(p)) for p in (CATALOG, SCHEMA))
    specs = {l: read(SPEC + s + ".md").decode("utf-8", errors="strict")
             for l, s in zip(LOCALES, SUFFIXES)}
    check_catalog(catalog, schema, manifest, specs, tracked)
    check_projection(catalog, manifest, tracked, read)
    print("Mock contract: 3 records; 1/1/1; 9 rounds; 30/45/60 min; 35 sources; "
          "105 localized source paths; 9 exact pages; 27 localized rounds; 108 anchors; "
          "189 confined links; 3 documentary/manual; zero native slots/credit; human rubric only",
          flush=True)
