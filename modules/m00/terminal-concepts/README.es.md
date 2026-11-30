# Terminal, shell y CLI

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Distinguir SO, shell, CLI, consola y emulador

## Prerrequisitos

Ninguno; basta una terminal disponible.

## Conceptos

La terminal es la interfaz textual de interacción; un emulador como Windows Terminal o una aplicación de terminal Linux ofrece esa interfaz en una ventana. La consola es una interfaz del sistema (históricamente física); el shell interpreta comandos. Una CLI es la interfaz de comandos de un programa. El sistema operativo gestiona procesos y archivos. Una terminal puede alojar varios shells; Git es una CLI, no un shell. El prompt lo muestra el shell y no forma parte del comando.

## Ejemplos

Observa el prompt; usa `echo hello` en CMD, `Write-Output 'hello'` en PowerShell o `printf '%s\n' hello` en Bash/Zsh. No escribas los caracteres del prompt.

Los ejemplos son expectativas didácticas, no afirmaciones generales de compatibilidad. Consulta el [alcance de evidencia](../../../docs/specs/getting-started/README.es.md); solo se prueban casos fijos de los runners.

## Resultados esperados

Cada ejemplo debe imprimir hello en una línea. La apariencia del prompt depende de la configuración y no identifica el SO con fiabilidad.

## Errores comunes

Escribir el prompt como parte del comando causa un error. La ventana de terminal no identifica por sí sola el shell activo.

## Seguridad

Usa una cuenta normal. Los ejemplos solo imprimen texto; no pegues comandos desconocidos.

## Actividad guiada

Abre una terminal, identifica aplicación, shell, SO y una CLI. Imprime hello y explica qué componente interpretó la instrucción.

## Resumen

La terminal aloja la interacción, el shell interpreta comandos, la CLI expone operaciones y el SO proporciona los recursos.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Siguiente: Elección del shell](../shell-selection/README.es.md)
