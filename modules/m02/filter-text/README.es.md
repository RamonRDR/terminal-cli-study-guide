# Filtrado de texto

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Seleccionar líneas u objetos con patrones adecuados

## Prerrequisitos

[Lectura de texto](../read-text/README.es.md)

## Conceptos

Coincidencia literal y regex difieren; línea completa excluye registros más largos. Mayúsculas y dialectos varían. Select-String emite MatchInfo; Where-Object filtra por predicado.

## Ejemplos

Usa laboratorio M00 nuevo, comprobado y desechable, sin enlaces/uniones ni salidas existentes. Crea records.txt con beta, alpha, beta, gamma, una palabra por línea, salto final, UTF-8 sin BOM y finales de línea nativos. Ejemplos didácticos; solo casos fijos del [alcance de evidencias M02](../../../docs/specs/pipelines-redirection-text/README.es.md) se prueban en CI. Sin certificación de Git Bash, WSL ni emuladores.

POSIX: `grep -Fx beta records.txt`; `grep -Fx absent records.txt`. CMD: `findstr /x /l /c:"beta" records.txt`; repite con absent. PowerShell: `Get-Content -LiteralPath records.txt | Where-Object { $_ -ceq 'beta' }`; repite con absent. Opcional `Select-String -LiteralPath records.txt -SimpleMatch -Pattern 'beta' | ForEach-Object { $_.Line }`.

## Resultados esperados

Dos líneas beta; absent no emite nada. grep/findstr devuelven 1 en esos casos sin coincidencia; el predicado PowerShell tiene éxito sin objetos.

## Errores comunes

Subcadena no es línea completa; Select-String ignora mayúsculas por defecto.

## Seguridad

Comprueba ubicación absoluta, archivos normales y destinos ausentes antes de crear. Nunca redirijas a entrada, sistema o archivos personales; sin elevación. Conserva origen y centinela separado.

## Actividad guiada

Predice el número de coincidencias y explica el estado sin coincidencia.

## Resumen

Elige semántica deliberadamente; conserva duplicados.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Lectura de texto](../read-text/README.es.md) · [Siguiente: Ordenación y transformación](../transform-text/README.es.md)
