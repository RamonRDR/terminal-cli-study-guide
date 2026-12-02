# Variables y alcance

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Distinguir variables locales del shell y heredadas

## Prerrequisitos

[PATH y resolución](../path-variable/README.es.md)

## Conceptos

Las variables locales no necesariamente se heredan. Las exportadas POSIX y valores Env: PowerShell llegan a hijos; set de CMD cambia el entorno del proceso y setlocal/endlocal delimita cambios en scripts batch. Un hijo no cambia el entorno del padre por asignación normal.

## Ejemplos

Inicia un hijo desechable con la preparación comprobada de la [lección de entorno](../environment/README.es.md). Limpia solo los marcadores nombrados antes de asignar; nunca muestres valores anteriores. Una variable POSIX previamente exportada sigue exportada tras reasignación ordinaria; elimínala primero. Detente si falla la limpieza.

POSIX: `set +a`; `unset M03_LOCAL M03_SHARED`; CMD: `set "M03_LOCAL="`, después `set "M03_SHARED="`; PowerShell: `if (Test-Path Env:M03_LOCAL) { Remove-Item Env:M03_LOCAL -ErrorAction Stop }`, `if (Test-Path Env:M03_SHARED) { Remove-Item Env:M03_SHARED -ErrorAction Stop }`, `if (Test-Path Variable:M03_LOCAL) { Remove-Variable M03_LOCAL -ErrorAction Stop }`.

Define las variables ficticias abajo en el hijo, que será el padre del paso siguiente. Usa de nuevo el comando de inicio de hijo correspondiente de la lección de entorno (en el mismo entorno comprobado). Ese hijo anidado hereda M03_SHARED; léelo con el segundo ejemplo. POSIX: `test "${M03_LOCAL+x}" != x` (estado 0 si ausente); PowerShell: `Test-Path Env:M03_LOCAL` (False). CMD no tiene variable local no exportada equivalente. Cierra el hijo anidado y después el padre del ejercicio. Desde la sesión desechable confiable original inicia un hijo separado, repite la limpieza y comprueba ausencia antes de leer; no lo inicies desde el padre que contiene child. Comprueba M03_SHARED ausente sin leer el valor: POSIX `test "${M03_SHARED+x}" != x` (estado 0); CMD `if defined M03_SHARED (echo STOP) else echo ready`; PowerShell `Test-Path Env:M03_SHARED` (False). Detente si no. Compara ambos resultados.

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
