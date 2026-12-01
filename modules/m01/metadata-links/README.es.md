# Metadatos y enlaces

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Inspeccionar metadatos y distinguir enlaces de archivos regulares

## Prerrequisitos

[Búsqueda de archivos](../search-files/README.es.md)

## Conceptos

Los metadatos incluyen tamaño, tipo, fechas y atributos. Los permisos Unix y los atributos/ACL de Windows no son equivalentes. Un enlace simbólico guarda una referencia a otra ruta y puede apuntar fuera del laboratorio o estar roto; los enlaces duros son nombres del mismo archivo subyacente, no punteros simbólicos. Las uniones Windows son otra forma de reparse point. Los formatos/opciones de stat GNU y BSD difieren; usa la salida predeterminada para inspeccionar.

## Ejemplos

Crea workspace normal y note.txt ficticio en un laboratorio nuevo. Inspecciona el archivo sin editar. CMD dir /al lista entradas reparse point y puede informar ausencia; las propiedades PowerShell varían por versión; ls -ld inspecciona la entrada nombrada. Demostración opcional solo Unix: tras verificar que link.txt está ausente, crea un enlace simbólico relativo con `ln -s note.txt workspace/link.txt` e inspecciona el propio enlace con `ls -ld workspace/link.txt`. No lo abras ni lo sigas. Crear enlaces en Windows no es obligatorio.

CMD: `dir /a workspace\note.txt`; `dir /al workspace`.

Windows PowerShell 5.1 / PowerShell 7: `Get-Item -LiteralPath workspace/note.txt | Select-Object Name,Length,Attributes,LinkType,Target`.

Bash / Zsh: `stat workspace/note.txt`; `ls -ld workspace/note.txt`.

Usa solo un laboratorio M00 nuevo, verificado y desechable con archivos ficticios. Comprueba la ubicación absoluta antes de cada modificación; sin elevación. Los ejemplos son didácticos; solo los casos fijos del [alcance de evidencias M01](../../../docs/specs/filesystem-navigation/README.es.md) se prueban en CI. Git Bash, WSL y emuladores de terminal no están certificados.

## Resultados esperados

El archivo normal tiene nombre, tamaño y metadatos; el enlace simbólico opcional es una entrada distinta que apunta a note.txt. Enlace y destino no son equivalentes. No se presupone fecha, cadena de permisos ni formato fijos.

## Errores comunes

El tamaño se mide en bytes, no caracteres. Un enlace puede parecer una ruta normal; algunos comandos siguen enlaces por defecto o mediante opciones. LinkType vacío no demuestra que todos los padres sean seguros.

## Seguridad

No cambies permisos, eleves privilegios, crees uniones Windows, sigas enlaces ni elimines el destino. Deja el enlace opcional en el laboratorio y no reutilices ese árbol en las búsquedas recursivas anteriores.

## Actividad guiada

Compara metadatos de dos archivos normales ficticios de tamaños diferentes. Si usas la demostración Unix opcional, identifica el enlace y su destino relativo sin atravesarlo.

## Resumen

Inspecciona metadatos y distingue entradas de destinos; no supongas formatos o semánticas de enlaces idénticos entre plataformas.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Búsqueda de archivos](../search-files/README.es.md)
