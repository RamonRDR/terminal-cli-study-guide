# Flujos de entrada y salida

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Distinguir entrada, salida y error estándar

## Prerrequisitos

[Metadatos y enlaces](../../m01/metadata-links/README.es.md)

## Conceptos

Los programas nativos suelen usar stdin, stdout y stderr; los descriptores POSIX 0, 1 y 2 los identifican. CMD redirige flujos nativos. PowerShell tiene flujo de objetos de éxito y flujos de error, aviso, verbose, debug e información; la entrada de objetos no es stdin nativo. El código de salida es independiente.

## Ejemplos

Usa laboratorio M00 nuevo, comprobado y desechable, sin enlaces/uniones ni salidas existentes. Crea records.txt con beta, alpha, beta, gamma, una palabra por línea, salto final, UTF-8 sin BOM y finales de línea nativos. Ejemplos didácticos; solo casos fijos del [alcance de evidencias M02](../../../docs/specs/pipelines-redirection-text/README.es.md) se prueban en CI. Sin certificación de Git Bash, WSL ni emuladores.

POSIX: `cat < records.txt`; `printf 'out\n'; printf 'err\n' >&2`. CMD: `findstr /x /c:"alpha" < records.txt`; `echo out&echo err>&2`. PowerShell: `Get-Content -LiteralPath records.txt | Select-Object -First 1`; `Write-Output 'out'; [Console]::Error.WriteLine('err')`. Console.Error es stderr nativo, no un registro de error.

## Resultados esperados

Los ejemplos de entrada devuelven cuatro registros, alpha y beta respectivamente. Los flujos emiten out en stdout y err en stderr; no se garantiza el orden de presentación.

## Errores comunes

Un diagnóstico no equivale a estado distinto de cero. La entrada de objetos no es stdin.

## Seguridad

Comprueba ubicación absoluta, archivos normales y destinos ausentes antes de crear. Nunca redirijas a entrada, sistema o archivos personales; sin elevación. Conserva origen y centinela separado.

## Actividad guiada

Identifica entrada, salida y diagnóstico; explica cómo un comando exitoso puede emitir stderr.

## Resumen

Los flujos transportan datos y diagnósticos por separado; el estado indica éxito o fallo.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Siguiente: Redirección](../redirection/README.es.md)
