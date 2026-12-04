# Condicionales

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Expresar decisiones con condiciones explícitas y comprobaciones de estado

## Prerrequisitos

[Argumentos y entrada](../script-arguments/README.es.md)

## Conceptos

Una condición elige una rama. Las pruebas POSIX devuelven estado; CMD compara valores o prueba errorlevel; expresiones PowerShell evalúan booleanos. Estado no cero no es número impreso, y CMD `if errorlevel 2` significa al menos 2.

## Ejemplos

Use un espacio de entrenamiento nuevo, vacío y privado y un shell dedicado sin elevación. Siga las lecciones de espacio seguro y entorno desechable; compruebe ruta absoluta, todos los padres e intérprete confiable. Guarde solo el script fijo como archivo nuevo regular de enlace único, texto ASCII, LF para POSIX y CRLF para CMD; PowerShell puede usar ASCII con CRLF. Invóquelo con el intérprete confiable correspondiente en proceso separado no interactivo sin perfiles personales ni AutoRun, espere la conclusión y compruebe el estado inmediatamente. No cambie la política de ejecución; si la política o las precondiciones impiden ejecutar, solo lea. Son ejemplos didácticos, no evidencia nativa M05. Las futuras pruebas representativas están en [especificación M05](../../../docs/specs/shell-scripting-automation/README.es.md). [Espacio seguro](../../m00/safe-workspace/README.es.md) · [Entorno desechable](../../m03/environment/README.es.md)

Use valor fijo `ready` en el script, luego cree copia nueva separada cambiando solo el literal a `pending`. Ambas ramas son decisiones normales, no fallos de ejecución.

Bash / Zsh:

```bash
state=ready
if [ "$state" = ready ]; then
  printf '%s\n' 'process'
else
  printf '%s\n' 'skip'
fi
exit 0
```

CMD:

```batch
@echo off
setlocal DisableDelayedExpansion
set "state=ready"
if "%state%"=="ready" (echo process) else (echo skip)
exit /b 0
```

PowerShell 5.1 / 7:

```powershell
$state = 'ready'
if ($state -ceq 'ready') { Write-Output 'process' }
else { Write-Output 'skip' }
exit 0
```

## Resultados esperados

Ready imprime `process`; pending imprime `skip`; ambos estado cero. Decisión negativa exitosa difiere de comando fallido.

## Errores comunes

No compare texto true con estado del shell. En CMD evite expansión porcentual desactualizada dentro de bloques; PowerShell `$?` y `$LASTEXITCODE` tienen significados distintos. Use comparaciones explícitas, no veracidad de cadenas no vacías.

## Seguridad

Nunca ejecute scripts no confiables, interpole datos como comandos, use secretos reales, eleve ni cambie la configuración del sistema. Deténgase ante salida, estado, tipo o ruta inesperados; limpie solo archivos propios verificados, no entradas desconocidas. Las comprobaciones manuales no son atómicas frente a sustitución concurrente hostil.

## Actividad guiada

Prediga cada rama y explique por qué estado cero es válido en ambas. Describa fallo de entrada separado estado 2 sin convertir ejemplo en error.

## Resumen

Las condiciones describen decisiones; el estado describe éxito o fallo de ejecución.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Argumentos y entrada](../script-arguments/README.es.md) · [Siguiente: Bucles e iteración](../loops/README.es.md)
