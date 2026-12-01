# Variables de entorno

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Leer variables de entorno sin exponer secretos

## Prerrequisitos

[Entorno seguro de práctica](../../m00/safe-workspace/README.es.md)

## Conceptos

Las variables de entorno son pares nombre/valor del proceso heredados por hijos. Los nombres distinguen mayúsculas en POSIX; en Windows generalmente no. La ausencia difiere de un valor vacío donde el shell admite esa distinción.

## Ejemplos

Usa un shell nuevo desechable. Los dos ejemplos leen solo M03_VALUE y asignan un marcador ficticio. Repite la lectura después de asignar.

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
