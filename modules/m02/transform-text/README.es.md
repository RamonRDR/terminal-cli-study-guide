# Ordenación y transformación

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Ordenar, contar y transformar registros de ejemplo

## Prerrequisitos

[Filtrado de texto](../filter-text/README.es.md)

## Conceptos

Ordenar cambia orden, no pertenencia. Contar y deduplicar son distintos; uniq colapsa duplicados adyacentes. Configuración regional afecta orden; campos de texto difieren de propiedades.

## Ejemplos

Usa laboratorio M00 nuevo, comprobado y desechable, sin enlaces/uniones ni salidas existentes. Crea records.txt con beta, alpha, beta, gamma, una palabra por línea, salto final, UTF-8 sin BOM y finales de línea nativos. Ejemplos didácticos; solo casos fijos del [alcance de evidencias M02](../../../docs/specs/pipelines-redirection-text/README.es.md) se prueban en CI. Sin certificación de Git Bash, WSL ni emuladores.

POSIX: `LC_ALL=C sort records.txt`, `grep -c -Fx beta records.txt`, `LC_ALL=C sort records.txt | uniq`. CMD: `sort records.txt`, `find /c "beta" < records.txt` (recuento de subcadena en este fixture). PowerShell: `Get-Content -LiteralPath records.txt | Sort-Object`; `(Get-Content -LiteralPath records.txt | Where-Object { $_ -ceq 'beta' } | Measure-Object).Count`. Opcional fields.txt con a,1 y b,2 en líneas separadas: `cut -d, -f1 fields.txt` en POSIX; `Get-ChildItem -LiteralPath . -File | Select-Object Name` proyecta propiedades en PowerShell.

## Resultados esperados

Ordenado: alpha, beta, beta, gamma; recuento beta 2; únicos tras ordenar: alpha, beta, gamma. Campos devuelven a y b.

## Errores comunes

No confundas ordenación con deduplicación ni delimitador simple con parser CSV. Recuento CMD por subcadena no equivale a línea completa.

## Seguridad

Comprueba ubicación absoluta, archivos normales y destinos ausentes antes de crear. Nunca redirijas a entrada, sistema o archivos personales; sin elevación. Conserva origen y centinela separado.

## Actividad guiada

Predice registros ordenados, recuento y únicos; comprueba bytes originales.

## Resumen

Valida orden, multiplicidad, recuento y campos por separado.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Filtrado de texto](../filter-text/README.es.md) · [Siguiente: Codificación y finales de línea](../encoding/README.es.md)
