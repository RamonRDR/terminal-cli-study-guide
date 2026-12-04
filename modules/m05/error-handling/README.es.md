# Gestión de errores

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Gestionar fallos sin ocultar el estado de salida

## Prerrequisitos

[Funciones y reutilización](../functions/README.es.md)

## Conceptos

Gestión de fallos conserva evidencia de operación fallida. POSIX `$?` y CMD `%ERRORLEVEL%` deben capturarse inmediatamente; PowerShell `$?` describe éxito de última operación y `$LASTEXITCODE` último programa nativo o salida explícita de script, no cada cmdlet. Registro posterior exitoso no debe borrar fallo previo.

## Ejemplos

Use un espacio de entrenamiento nuevo, vacío y privado y un shell dedicado sin elevación. Compruebe ruta absoluta, todos los padres e intérprete confiable. Guarde solo el ejemplo fijo como script nuevo regular de enlace único (ASCII, LF para POSIX, CRLF para CMD). Ejecute en el intérprete correspondiente verificado, en proceso separado no interactivo sin perfiles personales ni AutoRun, espere y compruebe el estado inmediatamente. No cambie la política de ejecución; si falla una precondición, solo lea. Ejemplos didácticos, no evidencia nativa M05. Consulte [especificación M05](../../../docs/specs/shell-scripting-automation/README.es.md). [Espacio seguro](../../m00/safe-workspace/README.es.md) · [Entorno desechable](../../m03/environment/README.es.md)

Simule fallo benigno intencional, no recurso real ausente. Función POSIX y subrutina CMD devuelven 7; PowerShell captura error sintético terminante y lo mapea a salida explícita 7. Categoría de error fija, no texto bruto de excepción.

Bash / Zsh:

```bash
simulate() { return 7; }
simulate
rc=$?
if [ "$rc" -ne 0 ]; then
  printf '%s\n' 'event=failed category=demo' >&2
fi
exit "$rc"
```

CMD:

```batch
@echo off
setlocal DisableDelayedExpansion
set "ERRORLEVEL="
call :simulate
set "rc=%ERRORLEVEL%"
if not "%rc%"=="0" >&2 echo event=failed category=demo
exit /b %rc%
:simulate
exit /b 7
```

PowerShell 5.1 / 7:

```powershell
try {
    throw 'demo failure'
} catch {
    [Console]::Error.WriteLine('event=failed category=demo')
    exit 7
}
exit 0
```

## Resultados esperados

Sin stdout, diagnóstico fijo en stderr, salida de proceso 7. Escritura exitosa del diagnóstico no equivale a conclusión exitosa. Estado PowerShell es mapeo explícito, no código nativo de cmdlet.

## Errores comunes

No lea estado tras otra operación, dependa de errexit POSIX como estrategia completa, use variable CMD obsoleta dentro de bloque ni suponga que catch captura todo error PowerShell no terminante sin `-ErrorAction Stop` cuando corresponda.

## Seguridad

Nunca ejecute scripts no confiables, interpole datos como comandos, use secretos, eleve ni altere configuración del sistema. Deténgase ante estados o rutas inesperados; limpie solo artefactos propios verificados. Las comprobaciones manuales no son atómicas frente a sustitución hostil.

## Actividad guiada

Compare fallo controlado con script de estado cero de primera lección. Explique cómo llamador distingue éxito y fallo aunque ambos emitan mensaje.

## Resumen

Capture o mapee fallo inmediatamente, emita diagnóstico acotado y preserve estado no cero.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Funciones y reutilización](../functions/README.es.md) · [Siguiente: Registros y observabilidad](../logging/README.es.md)
