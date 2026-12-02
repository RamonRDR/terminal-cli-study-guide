# Variables de entorno

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Leer variables de entorno sin exponer secretos

## Prerrequisitos

[Entorno seguro de práctica](../../m00/safe-workspace/README.es.md)

## Conceptos

Las variables de entorno son pares nombre/valor del proceso heredados por hijos. Los nombres distinguen mayúsculas en POSIX; en Windows generalmente no. La ausencia difiere de un valor vacío donde el shell admite esa distinción.

## Ejemplos

Usa el entorno comprobado de M00. Un hijo nuevo hereda el entorno del padre; las opciones de inicio limpio no son sandbox. Trabaja solo desde una sesión/cuenta de entrenamiento confiable y desechable, sin secretos reales ni perfil/historial personal. Si no puedes establecer esa condición, detente y usa la actividad textual ficticia de la lección de perfiles. No inicies PowerShell o CMD interactivo desde una cuenta personal para este laboratorio.

Crea con el gestor de archivos un directorio home ordinario dentro del entorno comprobado, o comprueba el ya preparado. Debe estar vacío antes del primer hijo; los hijos anidados posteriores solo pueden reutilizarlo si contiene exclusivamente datos ficticios de este laboratorio. En el entorno inicia un hijo desechable usando solo el shell correspondiente; comprueba estos ejecutables del sistema antes de invocarlos. En POSIX, home/historial temporales y eliminación de BASH_ENV/ENV se aplican solo al hijo; código de inicio del sistema aún puede ejecutarse. En Windows se requiere la cuenta de entrenamiento desechable, porque opciones limpias no aíslan la cuenta del SO ni historial del host.

Bash: `/usr/bin/env -u BASH_ENV -u ENV HOME="$PWD/home" ZDOTDIR="$PWD/home" HISTFILE="$PWD/home/history" /bin/bash --noprofile --norc`; Zsh en macOS: `/usr/bin/env -u BASH_ENV -u ENV HOME="$PWD/home" ZDOTDIR="$PWD/home" HISTFILE="$PWD/home/history" /bin/zsh -f`. CMD: `"%SystemRoot%\System32\cmd.exe" /d /v:off`. Desde el motor PowerShell correspondiente: Windows PowerShell `& "$PSHOME\powershell.exe" -NoProfile`; PowerShell 7 `& "$PSHOME\pwsh.exe" -NoProfile`.

Dentro del hijo elimina solo el marcador del ejercicio antes de leer; no muestres el valor anterior. Detente si falla el reset. POSIX: `unset M03_VALUE`; CMD: `set "M03_VALUE="`; PowerShell: `if (Test-Path Env:M03_VALUE) { Remove-Item Env:M03_VALUE -ErrorAction Stop }`. Comprueba ausencia sin mostrar valor: POSIX `test "${M03_VALUE+x}" != x` (estado 0); CMD `if defined M03_VALUE (echo STOP) else echo ready`; PowerShell `Test-Path Env:M03_VALUE` (False). Continúa solo si está ausente. Después usa los ejemplos de lectura y asignación; repite la lectura tras definir el marcador ficticio.

POSIX: `printf '%s\n' "${M03_VALUE-unset}"`; CMD: `if defined M03_VALUE (echo %M03_VALUE%) else echo unset`; PowerShell: `if (Test-Path Env:M03_VALUE) { $env:M03_VALUE } else { 'unset' }`.

POSIX: `M03_VALUE=fictional; export M03_VALUE`; CMD: `set M03_VALUE=fictional`; PowerShell: `$env:M03_VALUE = 'fictional'`.

[Alcance fijo de evidencias](../../../docs/specs/environment-configuration/README.es.md).

## Resultados esperados

Antes de definir, el ejemplo aislado imprime unset; después fictional. CMD elimina una variable con valor vacío; PowerShell 5.1 y versiones nuevas difieren en asignaciones vacías.

## Errores comunes

No confundas variable local con exportada ni supongas que todos los shells conservan valores vacíos.

## Seguridad

Usa solo entorno hijo desechable nuevo y comprobado; nunca inspecciones secretos reales, archivos personales de perfil/historial ni persistas ajustes. Cierra el hijo para descartar cambios del proceso. Sin elevación. Casos fijos de CI separados de ejemplos didácticos; sin certificación Git Bash, WSL, emuladores o historial interactivo.

## Actividad guiada

Compara ausencia y definición; explica qué recibe el hijo.

## Resumen

Inspecciona un nombre conocido por vez y mantén valores ficticios.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [PATH y resolución](../path-variable/README.es.md)
