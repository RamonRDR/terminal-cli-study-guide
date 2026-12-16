# PATH y resolución

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Explicar descubrimiento de ejecutables y precedencia de PATH

## Prerrequisitos

[Variables de entorno](../environment/README.es.md)

## Conceptos

PATH lista directorios de búsqueda, no identidades de ejecutables. POSIX usa dos puntos y Windows punto y coma; internos, funciones, alias, directorio actual, extensiones y cachés pueden afectar la resolución. Una ruta completa selecciona un archivo específico.

## Ejemplos

Prepara laboratorio nuevo, vacío y comprobado de M00 con directorios ordinarios work, first, second y home mediante gestor de archivos. Sin enlaces simbólicos, uniones ni alias de otros archivos; elige ruta absoluta sencilla sin metacaracteres de shell ni separadores PATH (excepto dos puntos de unidad Windows). Comprueba cada directorio y ancestro antes de escribir. Usa solo preparación desechable de la [lección de entorno](../environment/README.es.md). No cambies PATH del padre confiable. Detente si falla una precondición.

Con editor de texto crea exactamente first/m03-probe y second/m03-probe en POSIX (ASCII simple, LF, sin extensión). Primer archivo tiene dos líneas: `#!/bin/sh` y `echo first`. Segundo: `#!/bin/sh` y `echo second`. Comprueba contenido e intérprete confiable /bin/sh. Aún en raíz y antes de restringir PATH ejecuta `chmod u+x first/m03-probe second/m03-probe`; comprueba con `ls -l first/m03-probe second/m03-probe`. En Windows crea exactamente `first\m03-probe.cmd` y `second\m03-probe.cmd` (ASCII simple, CRLF, sin extensión .txt extra). Primero: `@echo off` y `echo first`; segundo: `@echo off` y `echo second`. Comprueba nombres, tipos de archivo regular y contenido; no uses ejecutables existentes.

Inicia hijo desechable correspondiente desde raíz comprobada. Guarda raíz real y entra a work. Comprueba work vacío (incluidos ocultos), después restringe PATH. Ejecuta por separado los pasos de tu shell; detente ante fallo o salida inesperada.

POSIX: `M03_LAB=$(pwd -P)`; `cd "$M03_LAB/work"`; `pwd -P`; `ls -a`; `export PATH="$M03_LAB/first:$M03_LAB/second"`. Comprueba selección con `command -v m03-probe` y `test "$(command -v m03-probe)" = "$M03_LAB/first/m03-probe"` (estado 0 obligatorio). Solo entonces ejecuta `m03-probe`. Alias/función, caché antiguo o ruta inesperada: detente. Comparación directa: `"$M03_LAB/second/m03-probe"` imprime second.

CMD: `set "M03_LAB=%CD%"`; `cd /d "%M03_LAB%\work"`; `cd`; `dir /a`; `set "PATH=%M03_LAB%\first;%M03_LAB%\second"`. Comprueba ruta absoluta de where.exe del sistema antes de usar: `"%SystemRoot%\System32\where.exe" m03-probe.cmd`. Puede listar varios archivos: exige exactamente rutas de fixtures first y second en ese orden, sin candidato del directorio actual u otro. Si no, detente. Ejecuta por nombre mediante CMD no interactivo comprobado para evitar expansión DOSKEY interactiva: `"%SystemRoot%\System32\cmd.exe" /d /v:off /c m03-probe.cmd`. Comparación directa: `"%SystemRoot%\System32\cmd.exe" /d /v:off /s /c ""%M03_LAB%\second\m03-probe.cmd""` imprime second; usa solo consola desechable confiable sin macros inesperadas.

PowerShell: `$M03_LAB = (Get-Location).ProviderPath`; `Set-Location -LiteralPath "$M03_LAB\work"`; `Get-Location`; `Get-ChildItem -Force`; `$env:Path = "$M03_LAB\first;$M03_LAB\second;$env:SystemRoot\System32"`. Comprueba resolución real sin filtrar ocultación: `$c = Get-Command m03-probe.cmd -ErrorAction Stop`; `$c.CommandType -eq 'Application' -and $c.Path -eq "$M03_LAB\first\m03-probe.cmd"` (True obligatorio). Inspecciona candidatos de aplicación con `Get-Command m03-probe.cmd -CommandType Application`; no invoques si primera comprobación es False. Solo entonces ejecuta `& 'm03-probe.cmd'`. Comparación directa: `& "$M03_LAB\second\m03-probe.cmd"` imprime second.

Cierra el hijo. Desde sesión confiable original en raíz inicia otro hijo separado y repite comprobaciones de raíz/work, después usa asignación invertida. POSIX: `export PATH="$M03_LAB/second:$M03_LAB/first"`; CMD: `set "PATH=%M03_LAB%\second;%M03_LAB%\first"`; PowerShell: `$env:Path = "$M03_LAB\second;$M03_LAB\first;$env:SystemRoot\System32"`. Comprueba selección invertida: POSIX `test "$(command -v m03-probe)" = "$M03_LAB/second/m03-probe"` (estado 0); CMD repite where.exe absoluto y exige second después first, exactamente; PowerShell repite asignación Get-Command y exige `$c.CommandType -eq 'Application' -and $c.Path -eq "$M03_LAB\second\m03-probe.cmd"` (True). Detente ante divergencia antes de invocar. Salida por nombre debe ser second. Cierra el hijo para descartar cambios PATH. CI fijo verifica ejecución efectiva de fixtures y dos órdenes nativos de consulta por entorno probado; pasos manuales de editor y rutas mostradas en otros entornos siguen siendo didácticos, no afirmaciones de compatibilidad universal.

[Alcance fijo de evidencias](../../../docs/specs/environment-configuration/README.es.md).

## Resultados esperados

El ejecutable ficticio imprime first y después second al invertir el orden. La búsqueda depende de la ruta del laboratorio; CI fijo prueba ejecución efectiva y selección exacta de sus fixtures, no una ruta absoluta universal.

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
