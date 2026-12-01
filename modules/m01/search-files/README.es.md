# Búsqueda de archivos

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Encontrar archivos por nombres y atributos sin asumir globbing equivalente

## Prerrequisitos

[Eliminación segura](../delete-safely/README.es.md)

## Conceptos

La búsqueda recorre un árbol previsto sin modificarlo. CMD dir /s recorre descendientes y /a-d excluye directorios; la coincidencia de comodines es específica de Windows. Filter de PowerShell delega coincidencias al proveedor de archivos, devuelve objetos y File selecciona archivos. Find de Unix prueba entradas y recibe un patrón entre comillas; sin comillas el shell puede expandirlo antes de find. Mayúsculas, ocultos y comodines varían.

## Ejemplos

Monta un workspace normal nuevo con note.txt, nested/report.txt e image.bin mediante el gestor, todos ficticios. Inspecciona primero el árbol para detectar enlaces y busca solo workspace. Los comandos listan resultados sin eliminar.

CMD: `dir /b /s /a-d workspace\*.txt`.

Windows PowerShell 5.1 / PowerShell 7: `Get-ChildItem -LiteralPath workspace -Filter '*.txt' -File -Recurse`.

Bash / Zsh: `find workspace -type f -name '*.txt'`.

Usa solo un laboratorio M00 nuevo, verificado y desechable con archivos ficticios. Comprueba la ubicación absoluta antes de cada modificación; sin elevación. Los ejemplos son didácticos; solo los casos fijos del [alcance de evidencias M01](../../../docs/specs/filesystem-navigation/README.es.md) se prueban en CI. Git Bash, WSL y emuladores de terminal no están certificados.

## Resultados esperados

Los resultados previstos incluyen note.txt y nested/report.txt, no image.bin. La salida puede ser rutas absolutas, objetos o rutas relativas. Compara pertenencia en lugar de orden o formato.

## Errores comunes

Los patrones sin comillas pueden expandirse antes; los comandos recursivos pueden recorrer árboles inesperados. El tratamiento de ocultos varía. Un resultado de búsqueda no da permiso para modificar archivos.

## Seguridad

Usa un laboratorio pequeño conocido, sin enlaces/uniones, búsquedas en raíces, opciones de seguir enlaces ni acciones que eliminen o ejecuten algo.

## Actividad guiada

Crea otro archivo ficticio con nombre .txt libre en el árbol conocido y busca de nuevo. Compara nombres y explica por qué la sintaxis no es intercambiable.

## Resumen

Busca por intención, pon patrones entre comillas según el shell y trata resultados como evidencia de solo lectura.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Eliminación segura](../delete-safely/README.es.md) · [Siguiente: Metadatos y enlaces](../metadata-links/README.es.md)
