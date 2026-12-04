# Contexto de la CLI de Git

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Reconocer comandos opcionales de Git y referenciar la guía Git independiente

## Prerrequisitos

[Terminal integrado al editor](../editor-terminal/README.es.md)

## Conceptos

Git es CLI opcional de control de versiones. Shell aporta argumentos y cwd; Git interpreta contexto del repositorio, working tree, índice e historial local. Guía terminal enseña invocación e inspección, Git Study Guide independiente enseña Git.

## Ejemplos

Referencia documental, no práctica obligatoria: comandos ilustran versión, raíz del repositorio, estado y diff local limitado a demo.txt. No ejecute contra esta guía ni repositorio arbitrario. Si Git instalado y ya hay repositorio desechable confiable verificado con datos ficticios y configuración confiable, consulte guía independiente para práctica manual. Si no lea ejemplo. Primera opción suprime locks opcionales en status; diff desactiva diff externo/conversión de texto y pager. No son garantías universales de ausencia de escritura.

[Especificación M06](../../../docs/specs/developer-tools-professional-cli/README.es.md) · [Espacio seguro](../../m00/safe-workspace/README.es.md) · [Entorno desechable](../../m03/environment/README.es.md) · [Git Study Guide](https://github.com/RamonRDR/git-study-guide)

```text
git --version
git rev-parse --show-toplevel
git --no-optional-locks status --short
git --no-pager diff --no-ext-diff --no-textconv -- demo.txt
```

## Resultados esperados

Versión depende de instalación; rev-parse identifica raíz solo en repositorio. Estado corto limpio o diff vacío puede ser válido; fuera de repositorio consulta de contexto falla. Git opcional es documental aquí, sin gate Git nativo M06 ni crédito de ejecución.

## Errores comunes

No confunda cwd del shell y raíz de repositorio, diff vacío y comando fallido, estado local y remoto. Status/diff no enseñan staging ni publicación. No suponga alias o configuración Git seguros en repositorios desconocidos.

## Seguridad

Sin clone, fetch, push, acceso remoto, credenciales, cambios de configuración, hooks, staging, commit, reset ni clean en lección. Use ejecutable/configuración confiables o solo lea; no comparta rutas ni diffs privados.

## Actividad guiada

En papel identifique comando que observa versión, raíz, estado y cambio. Explique identificar contexto erróneo antes de modificar. Si Git ausente complete misma actividad sin instalación. Continúe estudio Git específico en guía independiente.

## Resumen

Git es herramienta especializada opcional; identifique contexto antes de invocar y mantenga estudio terminal independiente.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Terminal integrado al editor](../editor-terminal/README.es.md) · [Siguiente: Contexto de CLI de runtimes](../runtime-cli/README.es.md)
