# Anatomía de comandos

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Distinguir nombres de comandos, argumentos y opciones

## Prerrequisitos

[Configuración del terminal](../terminal-setup/README.es.md)

## Conceptos

Un comando tiene nombre y cero o más argumentos. Las opciones cambian el comportamiento; un parámetro puede recibir un valor. La sintaxis depende del programa: herramientas POSIX suelen usar opciones con guion, cmdlets PowerShell usan parámetros con nombre y comandos internos CMD suelen usar opciones con barra. El shell interpreta la línea antes de que el programa procese argumentos. Alias y comandos internos pueden diferir de ejecutables con nombres parecidos.

## Ejemplos

CMD: `echo hello world` (interno, texto). PowerShell: `Write-Output -InputObject 'hello world'` (parámetro con nombre y una cadena). Bash/Zsh: `printf '%s\n' 'hello world'` (argumento de formato y uno de datos). `dir /b` ejemplifica opción CMD; `ls -a` es un ejemplo POSIX, no un listado equivalente.

Los ejemplos son expectativas didácticas, no afirmaciones generales de compatibilidad. Consulta el [alcance de evidencia](../../../docs/specs/getting-started/README.es.md); solo se prueban casos fijos de los runners.

## Resultados esperados

Los tres ejemplos de salida deben mostrar hello world. Un listado depende del directorio y las opciones. PowerShell puede transmitir objetos en pipelines, no texto.

## Errores comunes

Confundir argumentos y opciones o suponer que `ls` en PowerShell es el ls de Unix puede cambiar el comportamiento. Un espacio sin comillas puede dividir un argumento.

## Seguridad

Lee la ayuda nativa antes de usar opciones que modifican archivos. Prefiere inspecciones inocuas en este módulo.

## Actividad guiada

Identifica nombre, opción/parámetro y datos en cada ejemplo. Cambia solo el saludo por `hello student` y predice el resultado.

## Resumen

Interpreta comandos por intención, análisis del shell y reglas de argumentos del programa, no por nombres parecidos.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Configuración del terminal](../terminal-setup/README.es.md) · [Siguiente: Ayuda y descubrimiento](../help-discovery/README.es.md)
