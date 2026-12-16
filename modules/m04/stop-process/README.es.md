# Finalización de procesos desechables

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Finalizar solo un proceso creado para practicar y comprobar su terminación

## Prerrequisitos

[Tareas en primer y segundo plano](../jobs/README.es.md)

## Conceptos

Salida cooperativa permite concluir o reconocer cancelación; petición de terminación puede fallar o ser asíncrona. TERM es petición POSIX, no garantía universal de terminación gradual. Terminación Windows no sigue mismo modelo de señales. Salida, wait/reap y limpieza verificada son eventos separados. Identidad debe seguir vinculada al objetivo propio durante acción.

## Ejemplos

Preparación de cada actividad real: siga las lecciones de [espacio seguro](../../m00/safe-workspace/README.es.md) y [entorno desechable](../../m03/environment/README.es.md) en directorio nuevo, vacío, regular y comprobado y cuenta/sesión dedicada de entrenamiento sin elevación ni secretos reales. Compruebe ubicación absoluta y cada componente de ruta, use solo ejecutables de sistema confiables resueltos a rutas absolutas verificadas y pare si un comando falla inesperadamente. No reutilice laboratorio anterior ni cargue perfiles personales. Sin estas condiciones, haga solo la actividad ficticia. Son ejemplos didácticos, no evidencia M04 probada. Casos fijos representativos y separados en Linux Bash, macOS Bash/Zsh, Windows CMD y PowerShell 5.1/7 se verificaron en el CI de Sprint 06 (106 de 108 slots nativos; los dos slots de job de PowerShell 5.1 siguen siendo solo ilustrativos), según registra la [especificación M04](../../../docs/specs/processes-permissions/README.es.md); Git Bash, WSL, emuladores y job control interactivo no están certificados.

POSIX Bash/Zsh: repita sleep finito y wait de lección anterior; contraste seguro de conclusión cooperativa. Sintaxis `kill -TERM "$verified_owned_pid"` es solo ilustrativa, no comando para ejecutar con PID guardado del shell: shell puede recoger hijo y PID reutilizarse. Supervisor manteniendo vínculo de hijo directo no recogido o handle estable debe probar propiedad en efecto. Si no disponible, no señalice.

Contraste cooperativo CMD: repita `start "" /wait "%SystemRoot%\System32\cmd.exe" /d /c exit 0` e inmediatamente `echo %ERRORLEVEL%` de la lección anterior, en sesión dedicada de entrenamiento verificada. Ese hijo fijo termina solo; /wait devuelve tras concluir. No infiera propiedad de proceso ajeno de ese comando. En CMD, antes del comando observado, ejecute `set "ERRORLEVEL="` para que ninguna variable de entorno heredada llamada ERRORLEVEL oculte el valor dinámico; `%ERRORLEVEL%` se expande al último código de salida solo mientras las command extensions estén habilitadas (predeterminado; no inicie CMD con `/e:off`).

CMD `taskkill /pid OWNED_PID` y PowerShell `Stop-Process -Id OWNED_PID` son ilustraciones de sintaxis, no ejemplos ejecutables. OWNED_PID es marcador intencionalmente no numérico; no sustituya manualmente por PID. CMD start solo no establece propiedad; supervisor necesita identidad estable/información de creación y vida en acción. Sin fuerza ni terminación de árbol.

**Limitación de cobertura:** el ejemplo de parada controlada de job de Windows PowerShell 5.1 es solo ilustración heredada, sin verificación nativa; léalo sin ejecutarlo en 5.1. Use PowerShell 7 para la actividad práctica de job propio, bajo todas las precondiciones de seguridad. Esto no afirma que CI ejecutó los fragmentos exactos de la lección.

Práctica job propio PowerShell 7 (en 5.1, solo lectura como la ilustración heredada anterior): `$m04_job = Start-Job -ScriptBlock { Start-Sleep -Seconds 5; "done" }`; retenga objeto exacto en misma sesión. `Wait-Job -Job $m04_job -Timeout 20`; si State Completed, `Receive-Job -Job $m04_job -ErrorAction Stop`. Si aún Running, solo tras confirmar mismo objeto job recién creado en esa sesión, `Stop-Job -Job $m04_job -ErrorAction Stop`, después espere nuevamente con misma espera acotada. Compruebe estado terminal Completed, Stopped o Failed; fallo no es aceptación. Solo tras confirmar estado terminal, `Remove-Job -Job $m04_job -ErrorAction Stop`. En excepción, inspeccione solo objeto retenido en limpieza estilo finally; no reinicie ni elimine otros jobs. Pare si objeto o estado incierto. Job completado no necesita parada. No use método para afirmar terminación nativa por PID verificada.

Traza ficticia supervisor: owned=true, identity=match, request=TERM, exit=observed, reaped=true. Negativa: owned=true, identity=mismatch, request=not-issued. Compare sin ejecutar terminación.

## Resultados esperados

Conclusión normal debe terminar con salida observada y limpieza. Job parado no es cómputo exitoso; informe estado terminal real. Petición sin salida confirmada incompleta. Identidad ficticia divergente no produce petición de parada.

## Errores comunes

Nunca envíe terminación a PID copiado de listado ajeno, variable reutilizada, proceso del sistema, grupo arbitrario o nombre. Petición exitosa no prueba salida. No confunda Stop-Job con Stop-Process.

## Seguridad

Nunca fuerce terminación, seleccione árbol o wildcard/nombre. Si propiedad cambia o hijo no puede confirmarse con seguridad, pare en vez de repetir. Vida finita worker; espera y limpieza verificadas, sin fallback amplio. Sin admin. No publique identificadores reales. Pruebas nativas por PID requieren harness supervisado futuro, no verificadas aquí.

## Actividad guiada

Clasifique trazas ficticias: owned/match/exit observed; owned/mismatch; owned/match/request accepted pero exit unknown. Identifique conclusión, rechazo y observación acotada. Practique solo rama cooperativa o job exacto propio arriba.

## Resumen

Finalice solo objetivo desechable propio con identidad vinculada; confirme salida real y limpieza, no solo resultado del comando.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Tareas en primer y segundo plano](../jobs/README.es.md) · [Siguiente: Permisos y acceso](../permissions/README.es.md)
