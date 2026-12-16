# Diagnóstico de errores

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Clasificar errores de comando ausente, acceso y ruta

## Prerrequisitos

[Diagnóstico básico de red](../network-diagnostics/README.es.md)

## Conceptos

Ejecutable ausente, ruta ausente y acceso denegado son clases distintas. Código salida, stderr y tipo estructurado se complementan; texto puede localizarse. Lookup fallido no prueba programa falló al ejecutar. PowerShell distingue errores no terminantes, terminantes y exit codes de procesos nativos.

## Ejemplos

Preparación de cada actividad real: siga las lecciones de [espacio seguro](../../m00/safe-workspace/README.es.md) y [entorno desechable](../../m03/environment/README.es.md) en directorio nuevo, vacío, regular y comprobado y cuenta/sesión dedicada de entrenamiento sin elevación ni secretos reales. Compruebe ubicación absoluta y cada componente de ruta, use solo ejecutables de sistema confiables resueltos a rutas absolutas verificadas y pare si un comando falla inesperadamente. No reutilice laboratorio anterior ni cargue perfiles personales. Sin estas condiciones, haga solo la actividad ficticia. Son ejemplos didácticos, no evidencia M04 probada. Casos fijos representativos y separados en Linux Bash, macOS Bash/Zsh, Windows CMD y PowerShell 5.1/7 se verificaron en el CI de Sprint 06 (106 de 108 slots nativos; los dos slots de job de PowerShell 5.1 siguen siendo solo ilustrativos), según registra la [especificación M04](../../../docs/specs/processes-permissions/README.es.md); Git Bash, WSL, emuladores y job control interactivo no están certificados.

En espacio nuevo verificado confirme missing.txt ausente y use solo lookup, nunca ejecute comando ficticio. Linux Bash/macOS Bash o Zsh: `command -v m04-absent-command` e inmediatamente `printf '%s\n' "$?"`; `test -e missing.txt` e inmediatamente `printf '%s\n' "$?"`. Compare con `command -v printf` y archivo ficticio existente verificado. Si comando ficticio encontrado, pare; no ejecute.

CMD: use where.exe absoluto de sistema verificado para lookup ilustrado `where.exe m04-absent-command`, después inmediatamente `echo %ERRORLEVEL%` en línea separada (no bloque batch entre paréntesis con expansión prematura). `if exist missing.txt (echo present) else (echo missing)` es prueba presencia con texto explícito, no prueba permiso ni estado no cero conocido. Compare con archivo existente verificado independientemente; si lookup ausente encuentra comando, pare. En CMD, antes del comando observado, ejecute `set "ERRORLEVEL="` para que ninguna variable de entorno heredada llamada ERRORLEVEL oculte el valor dinámico; `%ERRORLEVEL%` se expande al último código de salida solo mientras las command extensions estén habilitadas (predeterminado; no inicie CMD con `/e:off`).

PowerShell 5.1/7: `Get-Command 'm04-absent-command' -ErrorAction Stop` en try/catch local, inspeccione solo tipo error, nunca ejecute comando descubierto. `Test-Path -LiteralPath 'missing.txt'` debe devolver False para ruta ausente conocida; compare con archivo existente verificado. `$?` describe éxito última operación, `$LASTEXITCODE` código salida proceso nativo, que puede estar obsoleto tras cmdlet. Inspeccione estado inmediatamente, no infiera exit code nativo de error cmdlet.

Error ficticio acceso: category=access-denied, target=owned-fixture, status=nonzero, bytes=unchanged. Compare categorías missing-path y command-not-found. No provoque denegación cambiando ACL, elevando o usando ruta real protegida. Si denegación nativa no reproducible con seguridad sin elevación, mantenga ficticia.

## Resultados esperados

Lookup ausente es no éxito en comando pertinente, ruta ausente false o no cero según shell, y contraste positivo distingue fallo esperado. Registro ficticio acceso denegado ilustra clase distinta; no prueba denegación nativa observada. Cadenas localizadas de error pueden diferir.

## Errores comunes

No trate todo no cero como permiso denegado, inspeccione estado antiguo, dependa de fragmentos en inglés ni suponga Test-Path False establece motivo. No ejecute comando solo porque lookup encontró.

## Seguridad

Use solo nombres ficticios fijos y rutas ausentes dentro laboratorio verificado. No ejecute programa desconocido, cambie permisos reales, exponga stderr con rutas/secretos ni use admin. Error inesperado es parada; registre categoría y estado, no salida cruda.

## Actividad guiada

Ante tres informes ficticios (lookup falló; archivo ausente conocido; acceso a fixture propio denegado), clasifique y proponga contraste positivo solo lectura. Explique evidencia observada y ficticia. Si práctica real segura, haga solo lookup/pruebas presencia fijos.

## Resumen

Clasifique fallos por evidencia discriminante y estado inmediato, no solo texto traducido.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Diagnóstico básico de red](../network-diagnostics/README.es.md) · [Siguiente: Flujo de diagnóstico](../troubleshooting/README.es.md)
