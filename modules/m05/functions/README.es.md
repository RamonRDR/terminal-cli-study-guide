# Funciones y reutilización

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Organizar lógica reutilizable con entradas y resultados explícitos

## Prerrequisitos

[Bucles e iteración](../loops/README.es.md)

## Conceptos

Una unidad reutilizable debe tener propósito nombrado, entradas explícitas, salida observable y contrato de estado. Funciones POSIX comparten shell; etiquetas y subrutinas CALL de CMD no son funciones de primera clase; funciones PowerShell emiten objetos en flujo de éxito. Devolver datos difiere de devolver estado.

## Ejemplos

Use un espacio de entrenamiento nuevo, vacío y privado y un shell dedicado sin elevación. Compruebe ruta absoluta, todos los padres e intérprete confiable. Guarde solo el ejemplo fijo como script nuevo regular de enlace único (ASCII, LF para POSIX, CRLF para CMD). Ejecute en el intérprete correspondiente verificado, en proceso separado no interactivo sin perfiles personales ni AutoRun, espere y compruebe el estado inmediatamente. No cambie la política de ejecución; si falla una precondición, solo lea. Ejemplos didácticos, no evidencia nativa M05. Consulte [especificación M05](../../../docs/specs/shell-scripting-automation/README.es.md). [Espacio seguro](../../m00/safe-workspace/README.es.md) · [Entorno desechable](../../m03/environment/README.es.md)

Procese dos entradas fijas reutilizando la misma unidad nombrada. La llamada CMD usa solo argumentos literales confiables porque CALL vuelve a interpretar texto de comando. La función PowerShell emite evento, luego script fija explícitamente código de salida. No trate return como salida de proceso.

Bash / Zsh:

```bash
report() {
  if [ "$1" = ready ]; then printf '%s\n' process
  else printf '%s\n' skip; fi
}
report ready || exit 2
report pending || exit 2
exit 0
```

CMD:

```batch
@echo off
setlocal DisableDelayedExpansion
call :report ready
if errorlevel 1 exit /b 2
call :report pending
if errorlevel 1 exit /b 2
exit /b 0
:report
if "%~1"=="ready" (echo process) else (echo skip)
exit /b 0
```

PowerShell 5.1 / 7:

```powershell
$ErrorActionPreference = 'Stop'
function Write-Report($State) {
    if ($State -ceq 'ready') { Write-Output 'process' }
    else { Write-Output 'skip' }
}
Write-Report 'ready'
Write-Report 'pending'
exit 0
```

## Resultados esperados

Dos líneas en orden: `process`, luego `skip`. Ambas llamadas retornan normalmente y script sale cero. No cambia estado externo.

## Errores comunes

No confunda estado return POSIX con stdout, deje que CMD caiga dentro de subrutina ni suponga que números return PowerShell son códigos de proceso. No use CALL ni nombres de función de entrada no confiable.

## Seguridad

Nunca ejecute scripts no confiables, interpole datos como comandos, use secretos, eleve ni altere configuración del sistema. Deténgase ante estados o rutas inesperados; limpie solo artefactos propios verificados. Las comprobaciones manuales no son atómicas frente a sustitución hostil.

## Actividad guiada

Escriba contrato entrada/salida en tabla. Trace llamadas e identifique punto de éxito del script. Describa cómo trataría entrada inválida separada antes de llamar.

## Resumen

Reutilice lógica con entradas, resultado y estado explícitos; mecanismos de shell difieren.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Bucles e iteración](../loops/README.es.md) · [Siguiente: Gestión de errores](../error-handling/README.es.md)
