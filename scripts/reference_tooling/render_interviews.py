"""Read-only deterministic interview projection; no learner execution or grading.

Use a trusted tracked checkout: python -m scripts.render_interviews.
Full contract validation and discriminating regressions belong to Sprint 12C.
"""
import posixpath

from scripts.reference_tooling.render_assessments import LOCALES, GUIDES
from scripts.validate import ROOT, tracked_regular_files
from scripts.reference_tooling.validate_assessments import strict_json, require

CATALOG = "curriculum/interview-catalog.json"
MANIFEST = "curriculum/manifest.json"
ENTRY = "m09.technical-questions"
LEVELS = ("junior", "mid-level", "senior")
GROUPS = ("Junior", "Mid-level", "Senior")
LABELS = {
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
    "instructions": {
        "en": "Instructions and human rubric",
        "pt-BR": "Instruções e rubrica humana",
        "es": "Instrucciones y rúbrica humana"
    },
    "difficulty": {
        "en": "Difficulty",
        "pt-BR": "Dificuldade",
        "es": "Dificultad"
    },
    "seniority": {
        "en": "Recommended seniority",
        "pt-BR": "Senioridade recomendada",
        "es": "Senioridad recomendada"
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
    "prompt": {
        "en": "Question",
        "pt-BR": "Pergunta",
        "es": "Pregunta"
    },
    "answer": {
        "en": "Model answer",
        "pt-BR": "Resposta-modelo",
        "es": "Respuesta modelo"
    },
    "criteria": {
        "en": "Evaluation anchors (2 points each)",
        "pt-BR": "Âncoras de avaliação (2 pontos cada)",
        "es": "Anclas de evaluación (2 puntos cada)"
    },
    "errors": {
        "en": "Common errors",
        "pt-BR": "Erros comuns",
        "es": "Errores comunes"
    },
    "follow": {
        "en": "Follow-up",
        "pt-BR": "Aprofundamento",
        "es": "Profundización"
    },
    "sources": {
        "en": "Curriculum references",
        "pt-BR": "Referências curriculares",
        "es": "Referencias curriculares"
    },
    "evidence": {
        "en": "Evidence limits",
        "pt-BR": "Limites de evidência",
        "es": "Límites de evidencia"
    },
    "navigation": {
        "en": "Navigation",
        "pt-BR": "Navegação",
        "es": "Navegación"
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
    "intro": {
        "en": "Answer each question before reading the public model answer. Accept technically equivalent reasoning. All cases and traces are fictional and may be answered offline; no execution is required.",
        "pt-BR": "Responda antes de ler a resposta-modelo pública. Aceite raciocínio tecnicamente equivalente. Todos os casos e rastros são fictícios e podem ser respondidos offline; nenhuma execução é exigida.",
        "es": "Responde antes de leer la respuesta modelo pública. Acepta razonamiento técnicamente equivalente. Todos los casos y trazas son ficticios y pueden responderse offline; no se exige ejecución."
    },
    "rubric": {
        "en": "Human assessment only: C technical correctness; J justification and trade-offs; V verification and limitations; S safety and communication. For each dimension assign 0 absent/wrong, 1 partially correct, or 2 complete and supported according to the item-specific anchor. Sum 0–8: 7–8 satisfactory, 5–6 revise, 0–4 insufficient. Critical unsafe recommendation, secret disclosure, arbitrary execution or fabricated native evidence overrides the result to insufficient regardless of score. Maximum 64 per level; follow-up probes depth without additional mandatory points. Not an automatic grader, certification or hiring promise.",
        "pt-BR": "Avaliação apenas humana: C correção técnica; J justificativa e trade-offs; V verificação e limites; S segurança e comunicação. Em cada dimensão atribua 0 ausente/incorreto, 1 parcialmente correto ou 2 completo sustentado conforme âncora específica. Soma 0–8: 7–8 satisfatório, 5–6 revisar, 0–4 insuficiente. Recomendação criticamente insegura, exposição de segredo, execução arbitrária ou fabricação de evidência nativa torna resultado insuficiente independentemente da pontuação. Máximo 64 por nível; aprofundamento mede profundidade sem pontos adicionais obrigatórios. Não é grader automático, certificação ou promessa de contratação.",
        "es": "Evaluación solo humana: C corrección técnica; J justificación y trade-offs; V verificación y límites; S seguridad y comunicación. En cada dimensión asigna 0 ausente/incorrecto, 1 parcialmente correcto o 2 completo respaldado según ancla específica. Suma 0–8: 7–8 satisfactorio, 5–6 revisar, 0–4 insuficiente. Recomendación críticamente insegura, exposición de secreto, ejecución arbitraria o fabricación de evidencia nativa hace resultado insuficiente independientemente de puntuación. Máximo 64 por nivel; profundización mide profundidad sin puntos adicionales obligatorios. No es evaluador automático, certificación ni promesa de contratación."
    },
    "limit": {
        "en": "Documentary/manual; local_only; zero native credit. References describe concepts and exact historical evidence only in their own scope. Do not execute learner answers or arbitrary commands, contact networks, install tools, elevate privileges, expose secrets, or create persistent jobs. Private trusted single-writer workspace is not a hostile-code sandbox.",
        "pt-BR": "Documental/manual; local_only; zero crédito nativo. Referências descrevem conceitos e evidência histórica exata apenas no próprio escopo. Não execute respostas de alunos ou comandos arbitrários, contate redes, instale ferramentas, eleve privilégios, exponha segredos ou crie jobs persistentes. Workspace privado confiável de escritor único não é sandbox de código hostil.",
        "es": "Documental/manual; local_only; cero crédito nativo. Referencias describen conceptos y evidencia histórica exacta solo en su propio alcance. No ejecutes respuestas de alumnos ni comandos arbitrarios, contactes redes, instales herramientas, eleves privilegios, expongas secretos ni crees jobs persistentes. Espacio privado confiable de escritor único no es sandbox de código hostil."
    }
}


def render_page(catalog, manifest, locale):
    """Project the single reserved interview entry for one locale."""
    if locale not in LOCALES:
        raise ValueError("unknown locale")
    entries = {e["id"]: e for module in manifest["modules"] for e in module["entries"]}
    entry = entries[ENTRY]
    path = entry["localizedPaths"][locale]

    def label(key):
        return LABELS[key][locale]

    def link(text, target):
        return f"[{text}]({posixpath.relpath(target, posixpath.dirname(path))})"

    def entry_link(source):
        target = entries[source]
        return link(target["titles"][locale], target["localizedPaths"][locale])

    lines = [
        "# " + entry["titles"][locale], "",
        " · ".join(link(name, entry["localizedPaths"][loc])
                   for loc, name in zip(LOCALES, ("English", "Português", "Español"))),
        "", "## " + label("objective"), "", *entry["objectives"][locale], "",
        "## " + label("prerequisites"), "",
        " · ".join(entry_link(source) for source in entry["prerequisites"]), "",
        "## " + label("instructions"), "", label("intro"), "", label("rubric"), "",
    ]
    for level, group in zip(LEVELS, GROUPS):
        lines.extend(["## " + group, ""])
        for item in catalog["records"]:
            if item["recommendedSeniority"] != level:
                continue
            lines.extend([
                f"### {item['id']} · {item['title'][locale]}", "",
                f"{label('difficulty')}: {label(item['difficulty'])} · "
                f"{label('seniority')}: {group}.", "",
                f"**{label('prompt')}:** {item['prompt'][locale]}", "",
                f"**{label('answer')}:** {item['modelAnswer'][locale]}", "",
                f"**{label('criteria')}**", "",
                *(f"- {key}: {item['evaluationAnchors'][key][locale]}"
                  for key in ("C", "J", "V", "S")), "",
                f"**{label('errors')}**", "",
                *("- " + error[locale] for error in item["commonErrors"]), "",
                f"**{label('follow')}:** {item['followUp'][locale]}", "",
                label("sources") + ": " + " · ".join(entry_link(s) for s in item["sourceIds"]), "",
            ])
    previous = entries["m09.challenges"]
    nav = [link(label("guide"), GUIDES[locale]),
           link(label("previous") + ": " + previous["titles"][locale],
                previous["localizedPaths"][locale])]
    following = entries["m09.mock-junior"]
    nav.append(link(label("next") + ": " + following["titles"][locale],
                    following["localizedPaths"][locale]))
    lines.extend(["## " + label("evidence"), "", label("limit"), "",
                  "## " + label("navigation"), "", " · ".join(nav), ""])
    return "\n".join(lines)


def check_repository(root=ROOT):
    paths, errors = tracked_regular_files(root)
    require(not errors, "unsafe tracked paths")
    require(CATALOG in paths and MANIFEST in paths, "missing tracked interview input")
    catalog = strict_json(paths[CATALOG].read_bytes())
    manifest = strict_json(paths[MANIFEST].read_bytes())
    require(catalog["schemaVersion"] == "1.0.0" and manifest["schemaVersion"] == "0.2.0",
            "unsupported version")
    require(catalog["locales"] == list(LOCALES), "locale order")
    entry = next(e for m in manifest["modules"] for e in m["entries"] if e["id"] == ENTRY)
    for locale in LOCALES:
        path = entry["localizedPaths"][locale]
        require(path in paths and paths[path].read_bytes() ==
                render_page(catalog, manifest, locale).encode("utf-8"),
                "interview projection mismatch: " + path)
    print("Interview projection: 3/3 exact localized pages", flush=True)


if __name__ == "__main__":
    check_repository()
