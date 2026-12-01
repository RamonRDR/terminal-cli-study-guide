# PATH y resolución

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Explicar descubrimiento de ejecutables y precedencia de PATH

## Prerrequisitos

[Variables de entorno](../environment/README.es.md)

## Conceptos

PATH lista directorios de búsqueda, no identidades de ejecutables. POSIX usa dos puntos y Windows punto y coma; internos, funciones, alias, directorio actual, extensiones y cachés pueden afectar la resolución. Una ruta completa selecciona un archivo específico.

## Ejemplos

Usa dos directorios desechables comprobados first y second con ejecutable m03-probe en POSIX o m03-probe.cmd en Windows, que imprimen first y second. Solo en un shell hijo, define PATH con los dos directorios absolutos en ese orden; invierte en un hijo nuevo. Inspecciona resolución antes de ejecutar. where.exe es herramienta del sistema; usa ruta absoluta comprobada si está fuera del PATH restringido.

POSIX: `command -v m03-probe`; CMD: `where.exe m03-probe.cmd`; PowerShell: `Get-Command m03-probe.cmd -CommandType Application`.

POSIX: `m03-probe`; CMD: `m03-probe.cmd`; PowerShell: `& 'm03-probe.cmd'`.

[Alcance fijo de evidencias](../../../docs/specs/environment-configuration/README.es.md).

## Resultados esperados

El ejecutable ficticio imprime first y después second al invertir el orden. La búsqueda depende de la ruta del laboratorio; CI prueba ejecución efectiva, no presentación absoluta específica.

## Errores comunes

Nunca añadas directorio no confiable al PATH persistente ni supongas que una búsqueda exitosa eligió el ejecutable previsto.

## Seguridad

Usa solo entorno hijo desechable nuevo y comprobado; nunca inspecciones secretos reales, archivos personales de perfil/historial ni persistas ajustes. Cierra el hijo para descartar cambios del proceso. Sin elevación. Casos fijos de CI separados de ejemplos didácticos; sin certificación Git Bash, WSL, emuladores o historial interactivo.

## Actividad guiada

Predice ambas resoluciones, inspecciona la ruta elegida y compara ejecución por ruta completa y por nombre.

## Resumen

La precedencia importa; comprueba el ejecutable realmente seleccionado.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Variables de entorno](../environment/README.es.md) · [Variables y alcance](../variable-scope/README.es.md)
