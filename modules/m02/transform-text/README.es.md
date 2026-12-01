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

POSIX: `LC_ALL=C sort records.txt`, `grep -c -Fx beta records.txt`, `LC_ALL=C sort records.txt | uniq`. CMD: `sort records.txt`, `find /c "beta" < records.txt` (recuento de líneas que contienen la subcadena). PowerShell: `Get-Content -LiteralPath records.txt | Sort-Object`; `(Get-Content -LiteralPath records.txt | Where-Object { $_ -ceq 'beta' } | Measure-Object).Count`.

Crea fields.txt con estas tres líneas (incluida cabecera), UTF-8 sin BOM y finales de línea nativos:

```text
name,value
a,1
b,2
```

POSIX: `cut -d, -f1 fields.txt`. CMD: `for /f "tokens=1 delims=," %I in (fields.txt) do @echo %I`. PowerShell: `Import-Csv -LiteralPath fields.txt | ForEach-Object { $_.name }`.

Reutiliza contrast.txt de Filtrado de texto. Compara recuentos de líneas coincidentes:

POSIX: `grep -c -Fx beta contrast.txt`. CMD: `find /c "beta" < contrast.txt`. PowerShell: `(Get-Content -LiteralPath contrast.txt | Where-Object { $_ -ceq 'beta' } | Measure-Object).Count`.

## Resultados esperados

Ordenado: alpha, beta, beta, gamma; recuento beta 2; únicos tras ordenar: alpha, beta, gamma. Proyección textual (cut y FOR /F) devuelve name, a, b en orden, incluida la cabecera; Import-Csv usa la cabecera como nombres de propiedades y devuelve a, b. En contrast.txt los recuentos de línea completa son 2 en POSIX y PowerShell, mientras FIND /C devuelve 5 líneas que contienen beta (betabeta cuenta como una línea, no dos ocurrencias).

## Errores comunes

No confundas ordenación con deduplicación ni delimitador simple con parser CSV. Recuento CMD por subcadena no equivale a línea completa.

## Seguridad

Comprueba ubicación absoluta, archivos normales y destinos ausentes antes de crear. Nunca redirijas a entrada, sistema o archivos personales; sin elevación. Conserva origen y centinela separado.

## Actividad guiada

Predice registros ordenados, recuento y únicos; compara la proyección textual con cabecera con la proyección de propiedades del CSV estructurado y explica los dos recuentos de contrast.txt. Comprueba los bytes originales.

## Resumen

Valida orden, multiplicidad, recuento y campos por separado.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Filtrado de texto](../filter-text/README.es.md) · [Siguiente: Codificación y finales de línea](../encoding/README.es.md)
