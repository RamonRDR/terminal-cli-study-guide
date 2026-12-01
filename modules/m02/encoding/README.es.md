# Codificación y finales de línea

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Reconocer diferencias de codificación y finales de línea

## Prerrequisitos

[Ordenación y transformación](../transform-text/README.es.md)

## Conceptos

La codificación asigna caracteres a bytes. ASCII es subconjunto de UTF-8; café contiene carácter multibyte. BOM UTF-8 es EF BB BF, LF 0A, CRLF 0D 0A. Valores de archivo PowerShell 5.1 y 7 difieren; la pantalla no prueba bytes.

## Ejemplos

Usa laboratorio M00 nuevo, comprobado y desechable, sin enlaces/uniones ni salidas existentes. Crea records.txt con beta, alpha, beta, gamma, una palabra por línea, salto final, UTF-8 sin BOM y finales de línea nativos. Ejemplos didácticos; solo casos fijos del [alcance de evidencias M02](../../../docs/specs/pipelines-redirection-text/README.es.md) se prueban en CI. Sin certificación de Git Bash, WSL ni emuladores.

Usa editor con selección explícita de codificación/finales: crea utf8.txt con café y LF, utf8-copy.txt idéntico, bom.txt con BOM UTF-8 y LF, crlf.txt sin BOM y CRLF. POSIX `od -An -tx1 -v utf8.txt`; `cmp -s utf8.txt utf8-copy.txt`; compara bom.txt y crlf.txt por separado. CMD `fc /b utf8.txt utf8-copy.txt`; compara variantes. PowerShell `[BitConverter]::ToString([IO.File]::ReadAllBytes((Get-Item -LiteralPath utf8.txt).FullName))`; repite para variantes; `Get-Content -Encoding UTF8 -LiteralPath utf8.txt`.

## Resultados esperados

UTF-8 LF es 63 61 66 C3 A9 0A; BOM agrega EF BB BF; CRLF cambia 0A final por 0D 0A. Copias iguales coinciden; variantes difieren. cmp y fc devuelven 1 en esas diferencias.

## Errores comunes

Nunca elimines CR/LF ni decodifiques a ciegas antes de comparar bytes. No dependas de echo para fixtures Unicode.

## Seguridad

Comprueba ubicación absoluta, archivos normales y destinos ausentes antes de crear. Nunca redirijas a entrada, sistema o archivos personales; sin elevación. Conserva origen y centinela separado.

## Actividad guiada

Compara las tres variantes y explica por qué igualdad visual no es igualdad binaria.

## Resumen

Elige codificación explícitamente y compara bytes aparte del texto decodificado.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Ordenación y transformación](../transform-text/README.es.md)
