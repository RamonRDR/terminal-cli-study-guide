# Tareas en primer y segundo plano

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Distinguir tareas del shell de procesos del SO

## Prerrequisitos

[Inspección de procesos](../processes/README.es.md)

## Conceptos

Primer plano significa que shell espera comando; segundo plano permite continuar. Jobs POSIX son grupos locales al shell, no todos los procesos del SO. CMD start inicia otro proceso o ventana; no implementa jobs POSIX. Jobs PowerShell son objetos con estado y salida, distintos de objetos de proceso.

## Ejemplos

Preparación de cada actividad real: siga las lecciones de [espacio seguro](../../m00/safe-workspace/README.es.md) y [entorno desechable](../../m03/environment/README.es.md) en directorio nuevo, vacío, regular y comprobado y cuenta/sesión dedicada de entrenamiento sin elevación ni secretos reales. Compruebe ubicación absoluta y cada componente de ruta, use solo ejecutables de sistema confiables resueltos a rutas absolutas verificadas y pare si un comando falla inesperadamente. No reutilice laboratorio anterior ni cargue perfiles personales. Sin estas condiciones, haga solo la actividad ficticia. Son ejemplos didácticos, no evidencia M04 probada. Casos fijos representativos y separados en Linux Bash, macOS Bash/Zsh, Windows CMD y PowerShell 5.1/7 se verificaron en el CI de Sprint 06 (106 de 108 slots nativos; los dos slots de job de PowerShell 5.1 siguen siendo solo ilustrativos), según registra la [especificación M04](../../../docs/specs/processes-permissions/README.es.md); Git Bash, WSL, emuladores y job control interactivo no están certificados.

Linux Bash/macOS Bash o Zsh: compare `sleep 2` con `sleep 2 &`, inmediatamente `m04_pid=$!`, después `wait "$m04_pid"`. En shell interactivo jobs lista sus jobs; fg y bg requieren job control y son solo ilustrativos aquí. Sleep finito termina aunque deje de interactuar.

CMD: `start "" /wait "%SystemRoot%\System32\cmd.exe" /d /c exit 0` después inmediatamente `echo %ERRORLEVEL%`. Título vacío entre comillas es intencional. Sin /wait start puede devolver antes de salir hijo; contraste conceptual, no PID confiable ni tabla de jobs. No abra hijo de segundo plano ilimitado. En CMD, antes del comando observado, ejecute `set "ERRORLEVEL="` para que ninguna variable de entorno heredada llamada ERRORLEVEL oculte el valor dinámico; `%ERRORLEVEL%` se expande al último código de salida solo mientras las command extensions estén habilitadas (predeterminado; no inicie CMD con `/e:off`).

**Limitación de cobertura:** el ejemplo de job en segundo plano de Windows PowerShell 5.1 es solo ilustración heredada, sin verificación nativa; léalo sin ejecutarlo en 5.1. Use PowerShell 7 para la actividad práctica de job propio, bajo todas las precondiciones de seguridad. Esto no afirma que CI ejecutó los fragmentos exactos de la lección.

PowerShell 7 (en 5.1, solo lectura como la ilustración heredada anterior): asigne job devuelto con `$m04_job = Start-Job -ScriptBlock { Start-Sleep -Seconds 2; "done" }`. Ejecute `Wait-Job -Job $m04_job -Timeout 15`, compruebe privadamente State Completed, después `Receive-Job -Job $m04_job` y `Remove-Job -Job $m04_job`. Si no completado, siga limpieza de job propio en próxima lección; no elimine jobs ajenos. No repita inicio mientras original permanece.

## Resultados esperados

Primer plano devuelve tras conclusión, segundo puede devolver antes y wait establece resultado del hijo. CMD /wait espera hijo fijo; estado inspeccionado inmediatamente. Job PowerShell produce done una vez, tras Completed; Receive-Job consume salida disponible salvo retención solicitada. Metadatos del job varían.

## Errores comunes

No use espera fija como prueba de disponibilidad o conclusión. No trate start como retorno PID ni suponga jobs PowerShell y POSIX del mismo alcance. Timeout no es conclusión exitosa.

## Seguridad

Use solo workers finitos, retenga referencia exacta de hijo o job y espere. No use limpieza wildcard, parada o eliminación de todos los jobs ni deje tareas ilimitadas. Mantenga metadatos privados locales; pare ante fallo de limpieza.

## Actividad guiada

Escriba línea temporal de retorno shell y conclusión worker para ejemplos en primer y segundo plano. Para job ficticio Running y luego Completed, identifique cuándo recoger salida. Si práctica real, complete limpieza y registre solo orden y resultado.

## Resumen

Segundo plano no es conclusión; espere referencia propia, recoja salida y limpie.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Inspección de procesos](../processes/README.es.md) · [Siguiente: Finalización de procesos desechables](../stop-process/README.es.md)
