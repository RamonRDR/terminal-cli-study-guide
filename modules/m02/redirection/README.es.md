# Redirección

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Redirigir salida y distinguir anexar de sobrescribir

## Prerrequisitos

[Flujos de entrada y salida](../streams/README.es.md)

## Conceptos

La redirección crea un destino o conecta flujos. `>` trunca; `>>` agrega. En CMD y POSIX, `2>` redirige stderr y `2>&1` lo une al destino actual de stdout; el orden importa. PowerShell redirige sus propios flujos y codifica según la versión; no admite redirección stdin al estilo POSIX.

## Ejemplos

Usa laboratorio M00 nuevo, comprobado y desechable, sin enlaces/uniones ni salidas existentes. Crea records.txt con beta, alpha, beta, gamma, una palabra por línea, salto final, UTF-8 sin BOM y finales de línea nativos. Ejemplos didácticos; solo casos fijos del [alcance de evidencias M02](../../../docs/specs/pipelines-redirection-text/README.es.md) se prueban en CI. Sin certificación de Git Bash, WSL ni emuladores.

Comprueba que out.txt no existe. POSIX: `printf 'alpha\n' > out.txt`, luego `printf 'beta\n' >> out.txt`. CMD: `echo alpha>out.txt`, luego `echo beta>>out.txt`. PowerShell: `Write-Output 'alpha' > out.txt`, luego `Write-Output 'beta' >> out.txt`. Repite el primero solo en la salida desechable. Diagnóstico POSIX: `{ printf 'err\n' >&2; } 2> err.txt`; CMD `echo err>&2` demuestra stderr; PowerShell `Write-Error 'example' 2> err.txt` redirige su flujo de error (didáctico).

## Resultados esperados

Tras agregar, alpha y beta; tras sobrescribir, solo alpha. POSIX LF, CMD CRLF; PowerShell 5.1 normalmente escribe UTF-16LE BOM y 7 UTF-8 sin BOM.

## Errores comunes

No redirijas a la entrada. Espacios antes del operador CMD pueden ser parte de la salida; agregar a otro archivo puede mezclar codificaciones.

## Seguridad

Comprueba ubicación absoluta, archivos normales y destinos ausentes antes de crear. Nunca redirijas a entrada, sistema o archivos personales; sin elevación. Conserva origen y centinela separado.

Antes de la primera escritura, comprueba ruta absoluta del laboratorio y ausencia de out.txt y err.txt (incluidas entradas ocultas y enlaces colgantes). Antes de agregar o repetir sobrescritura, vuelve a inspeccionar: el destino debe ser archivo regular esperado dentro del laboratorio, no enlace simbólico, unión ni enlace físico. En GNU/Linux comprueba el número de enlaces con `stat -c %h -- out.txt`; en macOS usa `stat -f %l out.txt`. Exige 1. En Windows inspecciona atributos reparse/tipo de enlace (CMD `dir /a:l`, PowerShell `Get-Item -LiteralPath out.txt -Force`); esto solo no descarta enlaces físicos. Donde sea compatible y permitido, `fsutil hardlink list out.txt` debe listar exactamente el nombre previsto del laboratorio. Repite las comprobaciones para err.txt si existe. No eleves privilegios ni continúes si no puedes establecer identidad/tipo/número de enlaces. Bytes iguales no prueban identidad. Comprueba origen y centinela separado tras cada etapa. Verificación secuencial en laboratorio desechable, sin garantía frente a sustitución concurrente.

## Actividad guiada

Predice e inspecciona los tres estados de out.txt; comprueba los bytes originales.

## Resumen

Agregar y sobrescribir difieren; comprueba destino y codificación.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Flujos de entrada y salida](../streams/README.es.md) · [Siguiente: Pipelines y objetos](../pipelines/README.es.md)
