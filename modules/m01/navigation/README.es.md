# Navegación en directorios

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Navegar y confirmar el directorio actual

## Prerrequisitos

[Rutas y ubicaciones](../paths/README.es.md)

## Conceptos

Cambiar la ubicación modifica el significado de las rutas relativas posteriores. CMD usa `cd /d` cuando un destino absoluto verificado también cambia de unidad; Set-Location en PowerShell admite LiteralPath, evitando interpretar comodines. Bash y Zsh usan cd para directorios; pwd físico resuelve el directorio actual. Un cambio fallido puede dejarte en el directorio anterior.

## Ejemplos

Crea una carpeta hija workspace en un laboratorio nuevo mediante el gestor de archivos. Desde el laboratorio verificado, entra en ella y comprueba la ubicación en pasos separados. Detente si falla el primer comando.

CMD: `cd workspace`; `cd`.

Windows PowerShell 5.1 / PowerShell 7: `Set-Location -LiteralPath workspace`; `Get-Location`.

Bash / Zsh: `cd workspace`; `pwd -P`.

Usa solo un laboratorio M00 nuevo, verificado y desechable con archivos ficticios. Comprueba la ubicación absoluta antes de cada modificación; sin elevación. Los ejemplos son didácticos; solo los casos fijos del [alcance de evidencias M01](../../../docs/specs/filesystem-navigation/README.es.md) se prueban en CI. Git Bash, WSL y emuladores de terminal no están certificados.

## Resultados esperados

La ubicación debe ser la carpeta workspace dentro del laboratorio. Vuelve mediante la ruta absoluta exacta verificada e inspecciona de nuevo.

## Errores comunes

Una carpeta mal escrita, otra unidad, espacios sin comillas o falta de acceso pueden impedir la navegación. Un prompt sin cambios no demuestra éxito.

## Seguridad

No ejecutes comandos de modificación hasta confirmar el destino completo. No uses la navegación al padre para salir del laboratorio ni sigas enlaces.

## Actividad guiada

Crea otra carpeta hija llamada study folder con el gestor. Navega hasta ella mediante una ruta relativa entre comillas desde el laboratorio; compara la ubicación antes y después y vuelve por la ruta absoluta verificada.

## Resumen

Navega primero, comprueba después y modifica solo tras confirmar los límites.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Rutas y ubicaciones](../paths/README.es.md) · [Siguiente: Listado de directorios](../listing/README.es.md)
