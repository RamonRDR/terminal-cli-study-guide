# Diagnóstico del entorno

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Comparar configuraciones aisladas e identificar diferencias de entorno

## Prerrequisitos

[Historial y privacidad](../shell-history/README.es.md)

## Conceptos

Diagnostica diferencias aislando un factor: shell/versión, directorio actual, marcador de entorno o resolución de ejecutables. Compara valores conocidos, no volcados completos; redactar después de recopilar es más débil que no recopilar secretos.

## Ejemplos

Usa la preparación comprobada de hijo desechable de la [lección de entorno](../environment/README.es.md). Antes de leer M03_SETTING sobrescribe con valor ficticio fijo, nunca inspecciones valor heredado. POSIX: `export M03_SETTING=alpha`; CMD: `set "M03_SETTING=alpha"`; PowerShell: `$env:M03_SETTING = 'alpha'`. En hijo separado repite con beta en lugar de alpha. Para búsqueda usa el [laboratorio PATH](../path-variable/README.es.md) completo, incluida comprobación de colisión y ruta seleccionada antes de ejecutar.

En dos entornos desechables independientes define solo M03_SETTING como alpha y beta. Lee marcador abajo. Para investigar resolución usa fixture comprobado de lección PATH; búsqueda es didáctica y debe usar ruta del sistema comprobada para where.exe si es necesario.

POSIX: `printf '%s\n' "${M03_SETTING-unset}"`; CMD: `if defined M03_SETTING (echo %M03_SETTING%) else echo unset`; PowerShell: `if (Test-Path Env:M03_SETTING) { $env:M03_SETTING } else { 'unset' }`.

POSIX: `command -v m03-probe`; CMD: `where.exe m03-probe.cmd`; PowerShell: `Get-Command m03-probe.cmd -CommandType Application`.

[Alcance fijo de evidencias](../../../docs/specs/environment-configuration/README.es.md).

## Resultados esperados

Marcadores aislados son alpha y beta. Resultado diferente identifica diferencia controlada, no defecto general de máquina. Inspección de resolución identifica ruta candidata, no prueba procedencia.

## Errores comunes

No vuelques entorno, perfil ni historial para diagnosticar; no cambies configuración persistente para forzar igualdad.

## Seguridad

Usa solo entorno hijo desechable nuevo y comprobado; nunca inspecciones secretos reales, archivos personales de perfil/historial ni persistas ajustes. Cierra el hijo para descartar cambios del proceso. Sin elevación. Casos fijos de CI separados de ejemplos didácticos; sin certificación Git Bash, WSL, emuladores o historial interactivo.

## Actividad guiada

Compara marcadores y describe informe mínimo reproducible sin rutas personales ni credenciales.

## Resumen

Cambia un factor, compara evidencia fija y preserva privacidad.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Historial y privacidad](../shell-history/README.es.md)
