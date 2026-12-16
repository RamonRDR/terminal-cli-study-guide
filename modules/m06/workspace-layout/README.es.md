# Organización del workspace

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Organizar un espacio de trabajo local reproducible

## Prerrequisitos

[Descubrimiento de herramientas](../tool-discovery/README.es.md)

## Conceptos

Un espacio reproducible tiene raíz conocida, rutas relativas previsibles y separación de código, datos, documentación y salida temporal. Directorio de trabajo pertenece a un proceso, no al nombre del proyecto. Inventario pequeño evidencia cambios involuntarios.

## Ejemplos

Prepare directorio nuevo vacío privado según lección de espacio seguro. En editor local manual, cree solo archivo ASCII regular de enlace único llamado demo report.txt con una línea ready y salto final; mantenga missing.txt ausente. Verifique componentes de ruta, propiedad, inventario y herramientas de lectura confiables; entre a raíz en shell dedicado y ejecute ejemplo correspondiente solo lectura. Bash/Zsh: verifique cat; PowerShell: use cmdlets internos confiables.

[Especificación M06](../../../docs/specs/developer-tools-professional-cli/README.es.md) · [Espacio seguro](../../m00/safe-workspace/README.es.md) · [Entorno desechable](../../m03/environment/README.es.md)

```bash
pwd -P
cat './demo report.txt'
printf 'read=%s\n' "$?"
cat './missing.txt'
printf 'missing=%s\n' "$?"
```

En CMD, antes del comando observado, ejecuta `set "ERRORLEVEL="` para que ninguna variable de entorno heredada llamada ERRORLEVEL oculte el valor dinámico; `%ERRORLEVEL%` se expande al último código de salida solo mientras las command extensions estén habilitadas (predeterminado; no inicies CMD con `/e:off`).

```batch
set "ERRORLEVEL="
cd
type "demo report.txt"
echo read=%ERRORLEVEL%
type "missing.txt"
echo missing=%ERRORLEVEL%
```

```powershell
Get-Location
Get-Content -LiteralPath './demo report.txt' -ErrorAction Stop
try { Get-Content -LiteralPath './missing.txt' -ErrorAction Stop }
catch { 'missing' }
```

## Resultados esperados

Observe raíz privada y una línea ready. Lectura ausente falla (no cero en Bash/Zsh y CMD; error terminante capturado y marcador explícito missing en PowerShell). Ningún archivo se crea ni altera. Visualización de ruta y error difieren; no comparta rutas brutas. S2 comparará identidad, contenido exacto e inventario controlados.

## Errores comunes

Rutas relativas no son relativas a pestaña del editor. Ausencia de comillas divide nombres con espacios; mostrar directorio correctamente no prueba identidad de archivo. Errores PowerShell pueden no terminar sin tratamiento explícito.

## Seguridad

Use solo fixtures regulares propios en directorio privado verificado; rechace enlaces simbólicos, junctions/reparse points, entradas inesperadas y sustituciones. Nunca redirija salida a objetivo existente ni limpie directorio desconocido. Detenga ante identidad incierta; limpie solo artefactos propios verificados.

## Actividad guiada

Esboce src, data, docs y tmp como diseño propuesto en papel; no cree archivos innecesarios. Ejecute lectura fija y caso ausente solo con precondiciones satisfechas. Compare inventario antes/después y explique qué ruta relativa depende de cwd.

## Resumen

Explicite cwd, entradas y efectos; reproducibilidad comienza con espacio conocido.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Descubrimiento de herramientas](../tool-discovery/README.es.md) · [Siguiente: Terminal integrado al editor](../editor-terminal/README.es.md)
