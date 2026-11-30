# Eliminación segura

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Identificar efectos destructivos y comprobar la selección de destinos

## Prerrequisitos

[Copia y movimiento](../copy-move/README.es.md)

## Conceptos

La eliminación por terminal suele omitir la papelera. Inspecciona un único archivo normal exacto antes de decidir si eliminarlo. WhatIf en PowerShell describe una acción propuesta sin ejecutarla; del /p en CMD y rm -i en Unix solicitan confirmación, pero no son simulaciones. Eliminar un enlace no equivale a eliminar su destino.

## Ejemplos

Crea un laboratorio nuevo con workspace normal, disposable.txt y keep.txt, todos ficticios. Verifica rutas completas y tipos; inspecciona disposable.txt primero. Solo si eliges eliminar exactamente ese archivo, ejecuta el comando de confirmación y aprueba únicamente el destino esperado. Una vista previa de solo lectura basta para practicar sin eliminar.

CMD: `dir /b workspace\disposable.txt`; `del /p workspace\disposable.txt`; `dir /b workspace`.

Windows PowerShell 5.1 / PowerShell 7: `Get-Item -LiteralPath workspace/disposable.txt`; `Remove-Item -LiteralPath workspace/disposable.txt -WhatIf`; `Remove-Item -LiteralPath workspace/disposable.txt -Confirm`; `Get-ChildItem -LiteralPath workspace`.

Bash / Zsh: `ls -l workspace/disposable.txt`; `rm -i workspace/disposable.txt`; `ls workspace`.

Usa solo un laboratorio M00 nuevo, verificado y desechable con archivos ficticios. Comprueba la ubicación absoluta antes de cada modificación; sin elevación. Los ejemplos son didácticos; solo los casos fijos del [alcance de evidencias M01](../../../docs/specs/filesystem-navigation/README.es.md) se prueban en CI. Git Bash, WSL y emuladores de terminal no están certificados.

## Resultados esperados

Antes de eliminar existen ambos. Tras la eliminación confirmada solo queda keep.txt; si rechazas o solo previsualizas, permanecen ambos. Comprueba con el listado final; no es obligatorio eliminar en la actividad.

## Errores comunes

Los comodines pueden seleccionar más de lo previsto y un cd fallido puede dejar el directorio anterior. WhatIf no es una copia de seguridad. La ausencia de confirmación no demuestra seguridad.

## Seguridad

Nunca uses eliminación recursiva, forzada o con comodines, raíces, datos personales, directorios, enlaces ni acceso administrador. Si algo resulta inesperado, detente; deja el laboratorio para inspección posterior.

## Actividad guiada

Haz primero solo la vista previa e identifica qué archivo debe permanecer. Opcionalmente confirma la eliminación del archivo desechable exacto y compara los listados antes y después.

## Resumen

Inspecciona, decide, confirma un único destino desechable exacto y comprueba lo que queda.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Copia y movimiento](../copy-move/README.es.md) · [Siguiente: Búsqueda de archivos](../search-files/README.es.md)
