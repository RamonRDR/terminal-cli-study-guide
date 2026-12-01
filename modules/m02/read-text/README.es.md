# Lectura de texto

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Inspeccionar archivos de texto y fragmentos con seguridad

## Prerrequisitos

[Pipelines y objetos](../pipelines/README.es.md)

## Conceptos

Los lectores muestran todos los registros o parte; los paginadores son interactivos. Decodificación y tokenización pueden cambiar la presentación sin modificar el origen.

## Ejemplos

Usa laboratorio M00 nuevo, comprobado y desechable, sin enlaces/uniones ni salidas existentes. Crea records.txt con beta, alpha, beta, gamma, una palabra por línea, salto final, UTF-8 sin BOM y finales de línea nativos. Ejemplos didácticos; solo casos fijos del [alcance de evidencias M02](../../../docs/specs/pipelines-redirection-text/README.es.md) se prueban en CI. Sin certificación de Git Bash, WSL ni emuladores.

POSIX: `cat records.txt`, `head -n 2 records.txt`, `tail -n 2 records.txt`. CMD: `type records.txt`; `for /f "usebackq skip=1 tokens=*" %I in ("records.txt") do @echo %I` (CMD interactivo; en batch duplica porcentaje). PowerShell: `Get-Content -LiteralPath records.txt`, `Get-Content -LiteralPath records.txt -TotalCount 2`, `Get-Content -LiteralPath records.txt -Tail 2`. less/more opcionales requieren salida manual.

## Resultados esperados

Lectura completa: cuatro líneas; primeras dos beta y alpha; últimas beta y gamma. CMD omite la primera y devuelve alpha, beta, gamma.

## Errores comunes

FOR /F omite líneas vacías y tokeniza; Get-Content devuelve líneas por defecto. No muestres binarios como texto.

## Seguridad

Comprueba ubicación absoluta, archivos normales y destinos ausentes antes de crear. Nunca redirijas a entrada, sistema o archivos personales; sin elevación. Conserva origen y centinela separado.

## Actividad guiada

Compara salida completa y parcial; comprueba origen intacto.

## Resumen

Lee solo lo necesario; distingue texto de bytes.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Pipelines y objetos](../pipelines/README.es.md) · [Siguiente: Filtrado de texto](../filter-text/README.es.md)
