# Perfiles e inicio

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Identificar archivos de inicio y cambios temporales seguros

## Prerrequisitos

[Variables y alcance](../variable-scope/README.es.md)

## Conceptos

El inicio Bash login e interactivo difiere (.bash_profile, .profile, .bashrc); Bash no interactivo puede usar BASH_ENV. Zsh usa .zshenv y .zshrc interactivo, con archivos del sistema posibles incluso bajo -f. Perfiles PowerShell dependen del host/usuario; CMD /d desactiva AutoRun. Las opciones limpias no son sandbox de seguridad.

## Ejemplos

Crea profile.txt en entorno desechable nuevo y comprobado con la única línea ficticia M03_PROFILE=loaded usando editor de texto. Inspecciona como texto, nunca ejecutes. Los comandos de inicio ilustran opciones, no una receta segura autónoma. No los ejecutes directamente desde sesión personal. Para practicar inicio usa solo la preparación comprobada de hijo desechable de la [lección de entorno](../environment/README.es.md), incluyendo home/historial POSIX temporales y cuenta de entrenamiento desechable Windows. Si no está disponible, haz solo la actividad textual en sesión existente confiable, sin abrir nuevo shell interactivo.

Antes de probar ausencia del marcador, elimina solo M03_PROFILE en el hijo desechable sin mostrar el valor anterior. POSIX: `unset M03_PROFILE`; CMD: `set "M03_PROFILE="`; PowerShell: `if (Test-Path Env:M03_PROFILE) { Remove-Item Env:M03_PROFILE -ErrorAction Stop }`. Comprueba ausencia: POSIX `test "${M03_PROFILE+x}" != x` (estado 0); CMD `if defined M03_PROFILE (echo STOP) else echo ready`; PowerShell `Test-Path Env:M03_PROFILE` (False). Detente si falla o hay presencia inesperada. Opciones limpias no eliminan variables heredadas; CI usa opciones no interactivas y entorno explícito.

Bash: `bash --noprofile --norc`; Zsh: `zsh -f`; CMD: `cmd.exe /d`; Windows PowerShell: `powershell.exe -NoProfile`; PowerShell 7: `pwsh -NoProfile`.

POSIX: `cat profile.txt`; CMD: `type profile.txt`; PowerShell: `Get-Content -LiteralPath profile.txt`.

[Alcance fijo de evidencias](../../../docs/specs/environment-configuration/README.es.md).

## Resultados esperados

La inspección imprime M03_PROFILE=loaded. El proceso limpio aislado no tiene marcador M03_PROFILE. No se certifica configuración de inicio del sistema.

## Errores comunes

No edites perfil personal, AutoRun del registro ni ejecutes código de inicio descargado. NoProfile no implica entorno vacío.

## Seguridad

Usa solo entorno hijo desechable nuevo y comprobado; nunca inspecciones secretos reales, archivos personales de perfil/historial ni persistas ajustes. Cierra el hijo para descartar cambios del proceso. Sin elevación. Casos fijos de CI separados de ejemplos didácticos; sin certificación Git Bash, WSL, emuladores o historial interactivo.

## Actividad guiada

Compara finalidad de archivos de inicio y opciones limpias sin leer perfiles reales.

## Resumen

Trata configuración de inicio como código ejecutable; inspecciona texto ficticio aislado.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Variables y alcance](../variable-scope/README.es.md) · [Alias y funciones](../aliases/README.es.md)
