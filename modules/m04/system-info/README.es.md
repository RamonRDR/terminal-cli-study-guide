# Información del sistema y recursos

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Inspeccionar SO, disco y recursos en modo de solo lectura

## Prerrequisitos

[Identidad y mínimo privilegio](../identity/README.es.md)

## Conceptos

Familia SO, arquitectura CPU, capacidad disco, espacio libre y tamaño asignado describen propiedades distintas. Bytes aparentes pueden diferir de bloques asignados. Valores cambian; resultado válido tiene unidades y relaciones significativas, no número universal.

## Ejemplos

Preparación de cada actividad real: siga las lecciones de [espacio seguro](../../m00/safe-workspace/README.es.md) y [entorno desechable](../../m03/environment/README.es.md) en directorio nuevo, vacío, regular y comprobado y cuenta/sesión dedicada de entrenamiento sin elevación ni secretos reales. Compruebe ubicación absoluta y cada componente de ruta, use solo ejecutables de sistema confiables resueltos a rutas absolutas verificadas y pare si un comando falla inesperadamente. No reutilice laboratorio anterior ni cargue perfiles personales. Sin estas condiciones, haga solo la actividad ficticia. Son ejemplos didácticos, no evidencia M04 probada. Casos fijos representativos y separados en Linux Bash, macOS Bash/Zsh, Windows CMD y PowerShell 5.1/7 se verificaron en el CI de Sprint 06 (106 de 108 slots nativos; los dos slots de job de PowerShell 5.1 siguen siendo solo ilustrativos), según registra la [especificación M04](../../../docs/specs/processes-permissions/README.es.md); Git Bash, WSL, emuladores y job control interactivo no están certificados.

Cree note.txt ausente regular enlace único con bytes ASCII ficticios exactos abc (sin newline) en espacio verificado con editor que guarde sin BOM ni newline; si no registre recuento real bytes incluyendo newline. No escriba en sistema.

Linux Bash/macOS Bash o Zsh: `uname -s` y `uname -m` inspeccionan familia kernel y arquitectura; `df -k .` muestra capacidad filesystem en ubicación actual y `du -k note.txt` bloques asignados fixture; `wc -c < note.txt` mide bytes. Formatos GNU/BSD y contabilidad bloques pueden diferir.

CMD: `ver` informa versión Windows; `dir /-c note.txt` informa tamaño fixture nombrado y volumen. `systeminfo` puede revelar host e instalación; solo ilustrativo, no ejecute como parte ejercicio. PowerShell 5.1/7: `[System.Environment]::OSVersion.Platform` para plataforma; `Get-Item -LiteralPath 'note.txt' | Select-Object Length` para longitud bytes; `Get-PSDrive -PSProvider FileSystem` ilustra capacidad unidades filesystem, pero evite volcado de todas en informe e inspeccione solo unidad de espacio actual verificado en privado. Sin volcado inventario SO.

Registros ficticios: capacidad 1000 KiB, disponible 400 KiB, longitud note 3 bytes, asignado 4 KiB.

## Resultados esperados

Longitud 3 solo si bytes exactamente abc. Bloques asignados pueden diferir. Capacidad y disponible deben tener unidades coherentes no negativas; disponible no mayor a capacidad. Nombres kernel y arquitectura varían. Registre relación esperada, no totales exactos de máquina.

## Errores comunes

No compare KiB con bytes, espacio libre con memoria, tamaño asignado con longitud contenido. No suponga formatos GNU/BSD o cadenas versión SO iguales. VM puede informar recursos virtuales.

## Seguridad

Lea solo indicadores necesarios y archivo ficticio. No comparta nombre máquina, números serie, software instalado, lista completa unidades ni rutas. Sin cambios sistema ni limpieza externa. Si salida contiene datos sensibles, mantenga local e informe solo comprobaciones semánticas.

## Actividad guiada

Calcule fracción disponible ficticia 400/1000 y distinga 3 bytes de 4 KiB asignado. Compruebe tamaño fixture ficticio si seguro e informe solo matches-expected y unidades, no capacidad real.

## Resumen

Use hechos solo lectura acotados con unidades correctas y compare relaciones semánticas.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Identidad y mínimo privilegio](../identity/README.es.md) · [Siguiente: Diagnóstico básico de red](../network-diagnostics/README.es.md)
