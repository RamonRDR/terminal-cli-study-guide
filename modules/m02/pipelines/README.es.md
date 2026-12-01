# Pipelines y objetos

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Comparar pipelines de texto y objetos de PowerShell

## Prerrequisitos

[Redirección](../redirection/README.es.md)

## Conceptos

Una tubería nativa conecta stdout a stdin. Cmdlets PowerShell pasan objetos con propiedades; la presentación no es el objeto. Los programas nativos aún pueden intercambiar texto/bytes. El estado de la última etapa no demuestra éxito anterior.

## Ejemplos

Usa laboratorio M00 nuevo, comprobado y desechable, sin enlaces/uniones ni salidas existentes. Crea records.txt con beta, alpha, beta, gamma, una palabra por línea, salto final, UTF-8 sin BOM y finales de línea nativos. Ejemplos didácticos; solo casos fijos del [alcance de evidencias M02](../../../docs/specs/pipelines-redirection-text/README.es.md) se prueban en CI. Sin certificación de Git Bash, WSL ni emuladores.

POSIX: `cat records.txt | grep -Fx beta`. CMD: `type records.txt | findstr /x /c:"beta"`. PowerShell: `Get-ChildItem -LiteralPath . -File | Where-Object { $_.Name -eq 'records.txt' } | ForEach-Object { $_.Name }`. Sustituye beta o records.txt por absent en el filtro para otra prueba.

## Resultados esperados

Texto devuelve beta dos veces; objetos devuelven records.txt una vez. Estado nativo sin coincidencia es 1; resultado de objetos vacío puede ser éxito.

## Errores comunes

No insertes Format-Table antes del filtro ni deduzcas éxito de todas las etapas por el último estado.

## Seguridad

Comprueba ubicación absoluta, archivos normales y destinos ausentes antes de crear. Nunca redirijas a entrada, sistema o archivos personales; sin elevación. Conserva origen y centinela separado.

## Actividad guiada

Identifica productor, consumidor, tipo de entrada y salida; interpreta resultado vacío.

## Resumen

Las tuberías conectan etapas; elige operaciones según tipo de datos.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Redirección](../redirection/README.es.md) · [Siguiente: Lectura de texto](../read-text/README.es.md)
