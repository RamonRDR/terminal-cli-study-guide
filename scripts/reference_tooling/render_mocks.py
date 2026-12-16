"""Read-only deterministic mock projections; no learner execution or grading.

Use a trusted tracked checkout: python -m scripts.render_mocks.
Full contract validation and regressions belong to Sprint 13C.
"""
import posixpath

from scripts.reference_tooling.render_assessments import LOCALES, GUIDES
from scripts.validate import ROOT, tracked_regular_files
from scripts.reference_tooling.validate_assessments import strict_json, require

CATALOG = "curriculum/mock-catalog.json"
MANIFEST = "curriculum/manifest.json"
ENTRIES = ("m09.mock-junior", "m09.mock-mid", "m09.mock-senior")
LABELS = {
    "instructions": {
        "en": "Instructions",
        "pt-BR": "Instruções",
        "es": "Instrucciones"
    },
    "scenario": {
        "en": "Scenario",
        "pt-BR": "Cenário",
        "es": "Escenario"
    },
    "agenda": {
        "en": "Agenda",
        "pt-BR": "Agenda",
        "es": "Agenda"
    },
    "rounds": {
        "en": "Technical Rounds",
        "pt-BR": "Rodadas Técnicas",
        "es": "Rondas Técnicas"
    },
    "follow": {
        "en": "Follow-ups",
        "pt-BR": "Aprofundamentos",
        "es": "Profundizaciones"
    },
    "answers": {
        "en": "Model Responses",
        "pt-BR": "Respostas-modelo",
        "es": "Respuestas Modelo"
    },
    "errors": {
        "en": "Common Mistakes",
        "pt-BR": "Erros Comuns",
        "es": "Errores Comunes"
    },
    "rubric": {
        "en": "Human Evaluation",
        "pt-BR": "Avaliação Humana",
        "es": "Evaluación Humana"
    },
    "feedback": {
        "en": "Feedback",
        "pt-BR": "Feedback",
        "es": "Feedback"
    },
    "refs": {
        "en": "References & Navigation",
        "pt-BR": "Referências e Navegação",
        "es": "Referencias y Navegación"
    },
    "objective": {
        "en": "Objective",
        "pt-BR": "Objetivo",
        "es": "Objetivo"
    },
    "prerequisites": {
        "en": "Prerequisites",
        "pt-BR": "Pré-requisitos",
        "es": "Prerrequisitos"
    },
    "opening": {
        "en": "Opening",
        "pt-BR": "Abertura",
        "es": "Apertura"
    },
    "closing": {
        "en": "Closing",
        "pt-BR": "Encerramento",
        "es": "Cierre"
    },
    "expected": {
        "en": "Expected follow-up response",
        "pt-BR": "Resposta esperada do aprofundamento",
        "es": "Respuesta esperada de profundización"
    },
    "guide": {
        "en": "Guide",
        "pt-BR": "Guia",
        "es": "Guía"
    },
    "previous": {
        "en": "Previous",
        "pt-BR": "Anterior",
        "es": "Anterior"
    },
    "next": {
        "en": "Next",
        "pt-BR": "Próximo",
        "es": "Siguiente"
    },
    "level": {
        "en": "Recommended seniority",
        "pt-BR": "Senioridade recomendada",
        "es": "Senioridad recomendada"
    },
    "difficulty": {
        "en": "Difficulty",
        "pt-BR": "Dificuldade",
        "es": "Dificultad"
    },
    "foundational": {
        "en": "Foundational",
        "pt-BR": "Fundamental",
        "es": "Fundamental"
    },
    "intermediate": {
        "en": "Intermediate",
        "pt-BR": "Intermediária",
        "es": "Intermedia"
    },
    "advanced": {
        "en": "Advanced",
        "pt-BR": "Avançada",
        "es": "Avanzada"
    },
    "limits": {
        "en": "Documentary/manual; local_only; zero native credit. All traces are fictional, not native executions. Historical evidence applies only within its documented scope.",
        "pt-BR": "Documental/manual; local_only; zero crédito nativo. Todos os rastros são fictícios, não execuções nativas. Evidência histórica vale só no escopo documentado.",
        "es": "Documental/manual; local_only; cero crédito nativo. Todas las trazas son ficticias, no ejecuciones nativas. Evidencia histórica válida solo en ámbito documentado."
    }
}


def render_page(catalog, manifest, entry_id, locale):
    """Project one reserved localized page; no writes or execution."""
    require(entry_id in ENTRIES and locale in LOCALES, "unknown mock page")
    entries = {e["id"]: e for m in manifest["modules"] for e in m["entries"]}
    entry = entries[entry_id]
    record = next(r for r in catalog["records"] if r["parentEntryId"] == entry_id)
    path = entry["localizedPaths"][locale]
    rounds = record["rounds"]

    def label(key):
        return LABELS[key][locale]

    def link(text, target):
        return f"[{text}]({posixpath.relpath(target, posixpath.dirname(path))})"

    def entry_link(source):
        target = entries[source]
        return link(target["titles"][locale], target["localizedPaths"][locale])

    def heading(key):
        return ["## " + label(key), ""]

    lines = [
        "# " + record["title"][locale], "",
        " · ".join(link(name, entry["localizedPaths"][loc])
                   for loc, name in zip(LOCALES, ("English", "Português", "Español"))), "",
        *heading("instructions"),
        label("objective") + ": " + record["objective"][locale], "",
        label("prerequisites") + ": " + " · ".join(entry_link(p) for p in entry["prerequisites"]), "",
        record["instructions"][locale], "", label("limits"), "",
        *heading("scenario"), record["scenario"][locale], "",
        label("level") + ": " + ("Junior", "Mid-level", "Senior")[record["order"] - 1]
        + " · " + label("difficulty") + ": " + label(record["difficulty"]) + ".", "",
        *heading("agenda"),
        f"- {label('opening')} · {record['openingMinutes']} min",
        *(f"- {r['id']} · {r['minutes']} min" for r in rounds),
        f"- {label('closing')} · {record['closingMinutes']} min", "",
        f"{record['durationMinutes']} min", "",
        *heading("rounds"),
    ]
    for r in rounds:
        lines.extend([f"### {r['id']} · {r['title'][locale]}", "", r["prompt"][locale], ""])
    lines.extend(heading("follow"))
    for r in rounds:
        lines.extend([f"**{r['id']}** {r['followUp'][locale]}", ""])
    lines.extend(heading("answers"))
    for r in rounds:
        lines.extend([f"**{r['id']}** {r['modelAnswer'][locale]}", "",
                      f"**{label('expected')}:** {r['expectedFollowUp'][locale]}", ""])
    lines.extend(heading("errors"))
    lines.extend(f"- {r['id']}: {r['commonError'][locale]}" for r in rounds)
    lines.extend(["", *heading("rubric"), catalog["rubric"]["description"][locale], ""])
    for r in rounds:
        lines.extend([f"**{r['id']}**", "",
                      *(f"- {a}: {r['evaluationAnchors'][a][locale]}" for a in ("C", "J", "V", "S")), ""])
    lines.extend([*heading("feedback"), record["feedback"][locale], "", *heading("refs")])
    for r in rounds:
        lines.extend([r["id"] + ": " + " · ".join(entry_link(s) for s in r["sourceIds"]), ""])
    index = ENTRIES.index(entry_id)
    previous = entries["m09.technical-questions" if index == 0 else ENTRIES[index - 1]]
    nav = [link(label("guide"), GUIDES[locale]),
           link(label("previous") + ": " + previous["titles"][locale],
                previous["localizedPaths"][locale])]
    if index + 1 < len(ENTRIES):
        target = entries[ENTRIES[index + 1]]
        nav.append(link(label("next") + ": " + target["titles"][locale], target["localizedPaths"][locale]))
    lines.extend([" · ".join(nav), ""])
    return "\n".join(lines)


def check_repository(root=ROOT):
    paths, errors = tracked_regular_files(root)
    require(not errors, "unsafe tracked paths")
    require(CATALOG in paths and MANIFEST in paths, "missing tracked mock input")
    catalog = strict_json(paths[CATALOG].read_bytes())
    manifest = strict_json(paths[MANIFEST].read_bytes())
    require(catalog["schemaVersion"] == "1.0.0" and manifest["schemaVersion"] == "0.2.0",
            "unsupported version")
    require(catalog["locales"] == list(LOCALES), "locale order")
    entries = {e["id"]: e for m in manifest["modules"] for e in m["entries"]}
    for entry_id in ENTRIES:
        for locale in LOCALES:
            path = entries[entry_id]["localizedPaths"][locale]
            require(path in paths and paths[path].read_bytes() ==
                    render_page(catalog, manifest, entry_id, locale).encode("utf-8"),
                    "mock projection mismatch: " + path)
    print("Mock projection: 9/9 exact localized pages", flush=True)


if __name__ == "__main__":
    check_repository()
