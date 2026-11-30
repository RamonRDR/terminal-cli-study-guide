# Comillas y escape

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Predecir argumentos literales y expandidos entre shells

## Prerrequisitos

[Ayuda y descubrimiento](../help-discovery/README.es.md)

## Conceptos

Las comillas protegen espacios y controlan expansión. En Bash/Zsh, las simples son literales y las dobles permiten expansión de parámetros; la barra invertida puede escapar un carácter. En PowerShell, las cadenas con comillas simples son literales (duplica una comilla simple interna), las dobles expanden variables y el acento grave escapa. CMD no agrupa con comillas simples; dobles y circunflejo dependen del contexto, variables de porcentaje se expanden incluso entre dobles. Programas nativos pueden interpretar argumentos otra vez. Evita entrada no confiable en comandos.

## Ejemplos

CMD (líneas separadas): `set "name=student"`, luego `echo %name%`, luego `echo ^&`. PowerShell: `$name = 'student'`; `Write-Output '$name'`; `Write-Output "$name"`. Bash/Zsh: `name=student`; `printf '%s\n' '$name' "$name"`. Usa solo ejemplos de tu shell.

Los ejemplos son expectativas didácticas, no afirmaciones generales de compatibilidad. Consulta el [alcance de evidencia](../../../docs/specs/getting-started/README.es.md); solo se prueban casos fijos de los runners.

## Resultados esperados

CMD imprime student y un ampersand; PowerShell y Bash/Zsh muestran $name literal y student expandido en líneas separadas. Echo en CMD tiene sintaxis propia y puede conservar comillas dobles.

## Errores comunes

Las comillas simples en CMD son caracteres ordinarios. Expansión sin comillas puede dividir o aplicar glob en Bash; reglas de argumentos nativos PowerShell varían por versión. Comillas abiertas pueden causar prompt de continuación.

## Seguridad

Usa datos fijos inocuos. No construyas comandos a partir de texto no confiable ni uses eval/Invoke-Expression. Cancela una continuación accidental con Ctrl+C en lugar de agregar texto desconocido.

## Actividad guiada

Predice salida literal o expandida antes de ejecutar el ejemplo adecuado. Cambia student por un valor con espacio y consérvalo como un argumento cuando corresponda.

## Resumen

Las comillas son reglas de análisis específicas del shell, no escape universal de texto.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Ayuda y descubrimiento](../help-discovery/README.es.md) · [Siguiente: Estado de salida](../exit-status/README.es.md)
