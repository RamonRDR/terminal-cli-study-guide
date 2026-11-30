# Listado de directorios

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Inspeccionar entradas visibles y ocultas con opciones por plataforma

## Prerrequisitos

[Navegación en directorios](../navigation/README.es.md)

## Conceptos

Listar es inspeccionar, no modificar. CMD dir /b muestra nombres simples y /a incluye todos los atributos; Get-ChildItem en PowerShell devuelve objetos y Force incluye elementos ocultos sin conceder acceso; ls imprime texto. En sistemas tipo Unix, un punto inicial oculta nombres en ls normal. Los atributos de oculto de Windows son diferentes; un punto inicial no oculta necesariamente el nombre.

## Ejemplos

En un laboratorio nuevo, crea mediante el gestor workspace con note.txt y .hidden.txt, ambos ficticios. Si el gestor lo permite, inspecciona por separado el atributo Oculto de Windows. Compara listados normal y ampliado.

CMD: `dir /b workspace`; `dir /b /a workspace`.

Windows PowerShell 5.1 / PowerShell 7: `Get-ChildItem -LiteralPath workspace`; `Get-ChildItem -LiteralPath workspace -Force`.

Bash / Zsh: `ls workspace`; `ls -a workspace`.

Usa solo un laboratorio M00 nuevo, verificado y desechable con archivos ficticios. Comprueba la ubicación absoluta antes de cada modificación; sin elevación. Los ejemplos son didácticos; solo los casos fijos del [alcance de evidencias M01](../../../docs/specs/filesystem-navigation/README.es.md) se prueban en CI. Git Bash, WSL y emuladores de terminal no están certificados.

## Resultados esperados

El listado ampliado debe incluir ambos nombres; en Bash/Zsh ls -a también puede incluir punto y dos puntos. El orden, las columnas y las horas pueden variar. Un atributo oculto no equivale a un punto inicial.

## Errores comunes

No confundas formato con contenido, supongas opciones iguales entre shells ni que Force eluda permisos. Un listado de nombres no indica el tipo de archivo.

## Seguridad

Inspecciona la carpeta antes de modificar nada. No cambies atributos de oculto en archivos personales o del sistema.

## Actividad guiada

Registra los dos listados y explica por qué un nombre puede aparecer en ambos en Windows, pero solo en el ampliado en sistemas tipo Unix.

## Resumen

Las opciones de listado dependen del shell; distingue nombres, atributos y salida de objetos.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Navegación en directorios](../navigation/README.es.md) · [Siguiente: Creación de archivos y directorios](../create-files/README.es.md)
