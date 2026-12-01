# Variables y alcance

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Distinguir variables locales del shell y heredadas

## Prerrequisitos

[PATH y resolución](../path-variable/README.es.md)

## Conceptos

Las variables locales no necesariamente se heredan. Las exportadas POSIX y valores Env: PowerShell llegan a hijos; set de CMD cambia el entorno del proceso y setlocal/endlocal delimita cambios en scripts batch. Un hijo no cambia el entorno del padre por asignación normal.

## Ejemplos

En shell desechable define las variables ficticias, abre un hijo de ese shell y lee M03_SHARED. En otro shell limpio independiente repite lectura. En POSIX y PowerShell comprueba también si M03_LOCAL no exportada llegó al hijo.

POSIX: `M03_LOCAL=local; export M03_SHARED=child`; CMD: `set M03_SHARED=child`; PowerShell: `$M03_LOCAL = 'local'; $env:M03_SHARED = 'child'`.

POSIX: `printf '%s\n' "${M03_SHARED-unset}"`; CMD: `if defined M03_SHARED (echo %M03_SHARED%) else echo unset`; PowerShell: `if (Test-Path Env:M03_SHARED) { $env:M03_SHARED } else { 'unset' }`.

[Alcance fijo de evidencias](../../../docs/specs/environment-configuration/README.es.md).

## Resultados esperados

El hijo ve child; local no se hereda en POSIX/PowerShell. Shell limpio aislado ve unset. CMD no tiene mecanismo idéntico de variable no exportada.

## Errores comunes

No supongas que cerrar un hijo cambia al padre ni que setlocal CMD equivale a variable local POSIX.

## Seguridad

Usa solo entorno hijo desechable nuevo y comprobado; nunca inspecciones secretos reales, archivos personales de perfil/historial ni persistas ajustes. Cierra el hijo para descartar cambios del proceso. Sin elevación. Casos fijos de CI separados de ejemplos didácticos; sin certificación Git Bash, WSL, emuladores o historial interactivo.

## Actividad guiada

Dibuja el límite padre/hijo y explica por qué una sesión independiente no tiene marcador.

## Resumen

Separa alcance local, entorno heredado del proceso y configuración persistente.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [PATH y resolución](../path-variable/README.es.md) · [Perfiles e inicio](../profiles/README.es.md)
