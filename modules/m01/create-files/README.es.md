# Creación de archivos y directorios

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Crear archivos ficticios y árboles de directorios localmente

## Prerrequisitos

[Listado de directorios](../listing/README.es.md)

## Conceptos

Un directorio agrupa entradas; un archivo guarda contenido y metadatos. mkdir crea un directorio, touch crea un archivo ausente pero actualiza fechas si ya existe, y New-Item crea el tipo solicitado. Echo de CMD con redirección crea o trunca un archivo; aquí solo crea un nuevo texto ficticio.

## Ejemplos

Comienza en un laboratorio nuevo, vacío y verificado. Comprueba que draft no existe, créalo, verifica que sea un directorio normal y no un enlace, y luego crea new.txt ausente. Ejecuta un comando a la vez y detente si falla.

CMD: `mkdir draft`; `echo sample>draft\new.txt`; `dir /b draft`.

Windows PowerShell 5.1 / PowerShell 7: `New-Item -ItemType Directory -Path draft`; `New-Item -ItemType File -Path draft/new.txt`; `Get-ChildItem -LiteralPath draft`.

Bash / Zsh: `mkdir draft`; `touch draft/new.txt`; `ls draft`.

Usa solo un laboratorio M00 nuevo, verificado y desechable con archivos ficticios. Comprueba la ubicación absoluta antes de cada modificación; sin elevación. Los ejemplos son didácticos; solo los casos fijos del [alcance de evidencias M01](../../../docs/specs/filesystem-navigation/README.es.md) se prueban en CI. Git Bash, WSL y emuladores de terminal no están certificados.

## Resultados esperados

Un directorio draft nuevo contiene new.txt. CMD escribe sample más un salto de línea, mientras los comandos PowerShell y Unix ilustrados crean un archivo vacío. Lista para verificar; son efectos de contenido distintos.

## Errores comunes

Los nombres existentes, permisos o ubicación incorrecta pueden causar fallos. La redirección puede truncar un archivo existente; touch no garantiza que un archivo se haya creado desde cero.

## Seguridad

No sobrescribas datos existentes. Si algún nombre existe, detente y usa un laboratorio nuevo; nunca añadas opciones de fuerza para hacer funcionar el ejemplo.

## Actividad guiada

Repite en otro laboratorio nuevo con un directorio notes y un archivo de texto ficticio ausente. Explica por qué los contenidos difieren entre comandos.

## Resumen

Crea, verifica tipo y ubicación y solo entonces crea el archivo ausente previsto.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Listado de directorios](../listing/README.es.md) · [Siguiente: Copia y movimiento](../copy-move/README.es.md)
