# Estructura de scripts

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Reconocer puntos de entrada y requisitos del intérprete

## Prerrequisitos

[Codificación y finales de línea](../../m02/encoding/README.es.md) · [Diagnóstico del entorno](../../m03/environment-diagnostics/README.es.md) · [Flujo de diagnóstico](../../m04/troubleshooting/README.es.md)

## Conceptos

Un script es una secuencia guardada ejecutada por un intérprete. Bash/Zsh usan sintaxis de shell; los archivos batch CMD usan etiquetas y expansión porcentual; PowerShell usa cmdlets y objetos. Extensión o shebang no demuestra qué intérprete ejecutó. La invocación explícita separa el archivo del shell interactivo actual.

## Ejemplos

Use un espacio de entrenamiento nuevo, vacío y privado y un shell dedicado sin elevación. Siga las lecciones de espacio seguro y entorno desechable; compruebe ruta absoluta, todos los padres e intérprete confiable. Guarde solo el script fijo como archivo nuevo regular de enlace único, texto ASCII, LF para POSIX y CRLF para CMD; PowerShell puede usar ASCII con CRLF. Invóquelo con el intérprete confiable correspondiente en proceso separado no interactivo sin perfiles personales ni AutoRun, espere la conclusión y compruebe el estado inmediatamente. No cambie la política de ejecución; si la política o las precondiciones impiden ejecutar, solo lea. Son ejemplos didácticos, no evidencia nativa M05. Las futuras pruebas representativas están en [especificación M05](../../../docs/specs/shell-scripting-automation/README.es.md). [Espacio seguro](../../m00/safe-workspace/README.es.md) · [Entorno desechable](../../m03/environment/README.es.md)

Guarde el ejemplo correspondiente como `hello.sh`, `hello.cmd` o `hello.ps1`. Use Bash o Zsh absoluto verificado con opciones de inicio sin perfil, CMD verificado con `/d /v:off /c` o PowerShell verificado con `-NoProfile -NonInteractive -File` y ruta verificada del script entre comillas. No cargue el script en la sesión actual. En POSIX la invocación explícita del intérprete no requiere permiso de ejecución en el script.

Bash / Zsh:

```bash
printf '%s\n' 'ready'
exit 0
```

CMD:

```batch
@echo off
setlocal DisableDelayedExpansion
echo ready
exit /b 0
```

PowerShell 5.1 / 7:

```powershell
Write-Output 'ready'
exit 0
```

## Resultados esperados

Una línea `ready`, estado cero. LF o CRLF depende del entorno; texto de éxito por sí solo no prueba éxito.

## Errores comunes

No ejecute sintaxis batch en Bash, suponga que sh significa Bash ni invoque solo por extensión. BOM o salto incorrecto puede afectar el análisis. No eluda política PowerShell bloqueada.

## Seguridad

Nunca ejecute scripts no confiables, interpole datos como comandos, use secretos reales, eleve ni cambie la configuración del sistema. Deténgase ante salida, estado, tipo o ruta inesperados; limpie solo archivos propios verificados, no entradas desconocidas. Las comprobaciones manuales no son atómicas frente a sustitución concurrente hostil.

## Actividad guiada

Identifique intérprete, ruta del script, línea esperada y estado antes de ejecutar una vez. Registre solo resultados lógicos, no rutas de la máquina. Si no puede ejecutar, prediga en papel.

## Resumen

Un script tiene intérprete explícito, punto de entrada controlado y estado observable.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Siguiente: Argumentos y entrada](../script-arguments/README.es.md)
