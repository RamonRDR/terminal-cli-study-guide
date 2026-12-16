# Alias y funciones

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Distinguir alias, funciones y ejecutables nativos

## Prerrequisitos

[Perfiles e inicio](../profiles/README.es.md)

## Conceptos

Los alias expanden o redirigen nombres, funciones contienen código del shell y ejecutables son archivos separados. Expansión POSIX depende del modo; alias PowerShell nombran comando, no cadena arbitraria de argumentos. Macros DOSKEY son interactivas, no equivalentes a funciones.

## Ejemplos

Usa la preparación comprobada de hijo desechable de la [lección de entorno](../environment/README.es.md). Para CMD completa primero el [laboratorio PATH](../path-variable/README.es.md) con first seleccionado; detente ante resolución o macro inesperada. Ejecuta el nombre del fixture en CMD no interactivo comprobado como se describe allí. No inspecciones alias personales ni historial DOSKEY.

Usa nombres ficticios únicos en shell aislado. Inspecciona alias y ejecuta función fija por separado. CMD demuestra comando interno y ejecutable ficticio de PATH; comportamiento DOSKEY es solo didáctico.

Bash/Zsh: `alias m03alias='printf alias-marker'`; `alias m03alias`; `m03func() { printf '%s\n' function-marker; }`; `m03func`.

PowerShell: `Set-Alias -Name m03alias -Value Write-Output -Scope Local`; `(Get-Command m03alias).CommandType`; `function m03func { 'function-marker' }`; `m03func`. CMD (en el CMD no interactivo comprobado del laboratorio PATH, nunca en una consola DOSKEY interactiva): `echo internal-marker`; `m03-probe.cmd`.

[Alcance fijo de evidencias](../../../docs/specs/environment-configuration/README.es.md).

## Resultados esperados

La inspección identifica alias; funciones imprimen function-marker. CMD echo imprime internal-marker y ejecutable controlado imprime first. CI prueba existencia/clasificación del alias y ejecución de función, no DOSKEY interactivo ni expansión Bash.

## Errores comunes

No ocultes comandos comunes ni supongas que alias aceptan parámetros como funciones.

## Seguridad

Usa solo entorno hijo desechable nuevo y comprobado; nunca inspecciones secretos reales, archivos personales de perfil/historial ni persistas ajustes. Cierra el hijo para descartar cambios del proceso. Sin elevación. Casos fijos de CI separados de ejemplos didácticos; sin certificación Git Bash, WSL, emuladores o historial interactivo.

## Actividad guiada

Clasifica cada operación como alias, función, interno o ejecutable; explica diferencia CMD.

## Resumen

Resuelve tipo de comando antes de tratar nombres como intercambiables.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Perfiles e inicio](../profiles/README.es.md) · [Historial y privacidad](../shell-history/README.es.md)
