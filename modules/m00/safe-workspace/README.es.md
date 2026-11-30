# Entorno seguro de práctica

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Preparar un entorno desechable y verificar sus límites

## Prerrequisitos

[Estado de salida](../exit-status/README.es.md)

## Conceptos

Un espacio desechable separa ejercicios de archivos personales y de producción. Elige una carpeta nueva y vacía dentro de tu directorio personal con el gestor de archivos, con nombre único como cli-study-sandbox-01 (elige otro si existe). Usa solo datos ficticios. Comprueba ruta completa, confirma que está vacía y permanece dentro. No sigas enlaces simbólicos ni junctions hacia otras carpetas.

## Ejemplos

Abre la carpeta nueva en tu shell usando una ruta absoluta entre comillas que hayas verificado. CMD: `cd /d "C:\path\to\cli-study-sandbox-01"`, luego `cd` y `dir /a`. PowerShell: `Set-Location -LiteralPath 'C:\path\to\cli-study-sandbox-01'`, `Get-Location`, `Get-ChildItem -Force`. Bash/Zsh: `cd '/path/to/cli-study-sandbox-01'`, `pwd -P`, `ls -a`. Sustituye rutas ilustrativas por tu ruta exacta.

Los ejemplos son expectativas didácticas, no afirmaciones generales de compatibilidad. Consulta el [alcance de evidencia](../../../docs/specs/getting-started/README.es.md); solo se prueban casos fijos de los runners.

## Resultados esperados

La ubicación debe resolver a la carpeta nueva. El listado no debe mostrar archivos personales; Bash/Zsh pueden mostrar entradas punto. Si falla o la ruta difiere, detente. No es necesario borrar nada.

## Errores comunes

Rutas relativas, archivos ocultos o enlaces pueden ocultar el destino real. Un cd fallido puede dejar activo el directorio anterior. Comprueba ubicación después de cambiar.

## Seguridad

Nunca uses root/administrador, credenciales reales, carpetas de producción, borrado recursivo ni limpieza con comodines. Cierra la terminal y deja el espacio para después; si quieres limpiar, inspecciona y elimina solo la carpeta vacía con el gestor.

## Actividad guiada

Crea la carpeta con el gestor; navega y verifica ubicación absoluta y contenido vacío. Crea una nota ficticia con el editor, confirma que está dentro del espacio y cierra la terminal.

## Resumen

Verifica límites antes de modificar archivos. Prefiere datos desechables y mínimo privilegio; un fallo de navegación indica detenerse.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Estado de salida](../exit-status/README.es.md)
