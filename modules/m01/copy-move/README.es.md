# Copia y movimiento

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Copiar, mover y renombrar archivos desechables con verificación

## Prerrequisitos

[Creación de archivos y directorios](../create-files/README.es.md)

## Conceptos

Copiar duplica datos conservando el origen; mover cambia ubicación o nombre. Un destino existente puede cambiar el efecto, incluso sobrescribir o colocar un archivo dentro de un directorio. Copiar entre sistemas de archivos puede no conservar todos los metadatos; mover entre sistemas puede copiar y eliminar en vez de renombrar atómicamente.

## Ejemplos

Prepara un laboratorio nuevo con carpeta normal workspace que contenga note.txt ficticio. Comprueba que copy.txt y renamed.txt no existen y ningún elemento es un enlace. Copia, inspecciona ambos archivos y compara contenido, luego mueve solo la copia. Detente si falla o pide sobrescribir.

CMD: `copy /-y workspace\note.txt workspace\copy.txt`; `move /-y workspace\copy.txt workspace\renamed.txt`; `dir /b workspace`.

Windows PowerShell 5.1 / PowerShell 7: `Copy-Item -LiteralPath workspace/note.txt -Destination workspace/copy.txt -ErrorAction Stop`; `Move-Item -LiteralPath workspace/copy.txt -Destination workspace/renamed.txt -ErrorAction Stop`; `Get-ChildItem -LiteralPath workspace`.

Bash / Zsh: `cp -i workspace/note.txt workspace/copy.txt`; `mv -i workspace/copy.txt workspace/renamed.txt`; `ls workspace`.

Usa solo un laboratorio M00 nuevo, verificado y desechable con archivos ficticios. Comprueba la ubicación absoluta antes de cada modificación; sin elevación. Los ejemplos son didácticos; solo los casos fijos del [alcance de evidencias M01](../../../docs/specs/filesystem-navigation/README.es.md) se prueban en CI. Git Bash, WSL y emuladores de terminal no están certificados.

## Resultados esperados

note.txt permanece igual; copy.txt existe después de copiar y desaparece al mover; renamed.txt contiene el mismo texto ficticio. Comprueba nombres y contenidos con el gestor o editor.

## Errores comunes

Las colisiones de destino y un separador final de directorio pueden cambiar el comportamiento. Las confirmaciones de sobrescritura varían por shell; PowerShell sin Force no garantiza ausencia de sobrescritura en todos los casos.

## Seguridad

Nunca apruebes sobrescrituras en esta actividad. No uses copia recursiva, comodines ni enlaces; mantén el original y los destinos nuevos dentro del laboratorio.

## Actividad guiada

Tras comprobar que el original permanece, haz una segunda copia con nombre libre y renómbrala. Explica la diferencia entre duplicación y reubicación.

## Resumen

Copiar y mover son operaciones diferentes; verifica origen, destino, contenido y nombres finales.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Creación de archivos y directorios](../create-files/README.es.md) · [Siguiente: Eliminación segura](../delete-safely/README.es.md)
