# Ayuda y descubrimiento

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Encontrar ayuda nativa e identificar comandos disponibles

## Prerrequisitos

[Anatomía de comandos](../command-anatomy/README.es.md)

## Conceptos

La ayuda nativa es más fiable que adivinar opciones. CMD tiene ayuda interna; PowerShell inspecciona tipos de comando y parámetros; Bash y Zsh ofrecen descubrimiento y manuales. Buscar en PATH difiere de la resolución del shell (alias, funciones e internos pueden tener prioridad). `where.exe` localiza archivos en Windows, no todos los internos. Herramientas GNU y BSD pueden tener opciones distintas.

## Ejemplos

CMD: `help echo`, `where cmd.exe`. PowerShell: `Get-Command Write-Output`, `Get-Help Write-Output`. Bash: `command -v printf`, `type printf`, `help printf`. Zsh: `command -v printf`, `type printf`; `man zshbuiltins` si está instalado. `man` puede abrir un paginador; pulsa q para salir.

Los ejemplos son expectativas didácticas, no afirmaciones generales de compatibilidad. Consulta el [alcance de evidencia](../../../docs/specs/getting-started/README.es.md); solo se prueban casos fijos de los runners.

## Resultados esperados

Texto de ayuda, idioma y rutas varían. El descubrimiento puede devolver un nombre interno en vez de ruta absoluta; Get-Command informa del tipo. Los manuales pueden faltar.

## Errores comunes

`where echo` no tiene por qué encontrar el echo interno de CMD; `help` de Bash no es ayuda general de Zsh. La ayuda local de PowerShell puede estar incompleta.

## Seguridad

Usa ayuda de solo lectura; sin descargas obligatorias ni ejecución de ejemplos copiados de Internet.

## Actividad guiada

Elige un comando de salida en tu shell. Descubre su tipo y ayuda; anota un argumento admitido y cómo lo confirmaste.

## Resumen

Descubre la resolución del comando antes de elegir sintaxis; la ayuda depende del entorno.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Anatomía de comandos](../command-anatomy/README.es.md) · [Siguiente: Comillas y escape](../quoting-escaping/README.es.md)
