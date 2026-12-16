# Flujo de diagnóstico

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Usar una secuencia reproducible de hipótesis, evidencia y verificación

## Prerrequisitos

[Diagnóstico de errores](../error-diagnostics/README.es.md)

## Conceptos

Diagnóstico es secuencia controlada: identificar síntoma, proponer hipótesis, reproducir en laboratorio acotado, recoger evidencia, aplicar corrección mínima, verificar resultado y registrar límites. Cambie un factor a la vez. Alternativa sin resultado verificado no prueba corrección.

## Ejemplos

Preparación de cada actividad real: siga las lecciones de [espacio seguro](../../m00/safe-workspace/README.es.md) y [entorno desechable](../../m03/environment/README.es.md) en directorio nuevo, vacío, regular y comprobado y cuenta/sesión dedicada de entrenamiento sin elevación ni secretos reales. Compruebe ubicación absoluta y cada componente de ruta, use solo ejecutables de sistema confiables resueltos a rutas absolutas verificadas y pare si un comando falla inesperadamente. No reutilice laboratorio anterior ni cargue perfiles personales. Sin estas condiciones, haga solo la actividad ficticia. Son ejemplos didácticos, no evidencia M04 probada. Casos fijos representativos y separados en Linux Bash, macOS Bash/Zsh, Windows CMD y PowerShell 5.1/7 se verificaron en el CI de Sprint 06 (106 de 108 slots nativos; los dos slots de job de PowerShell 5.1 siguen siendo solo ilustrativos), según registra la [especificación M04](../../../docs/specs/processes-permissions/README.es.md); Git Bash, WSL, emuladores y job control interactivo no están certificados.

Escenario: lector ficticio espera note.txt con ready, pero archivo ausente. En directorio nuevo vacío verificado, compruebe síntoma sin abrir ruta desconocida.

Linux Bash/macOS Bash o Zsh: `test -f note.txt` después inmediatamente `printf '%s\n' "$?"`. CMD: `if exist note.txt (echo present) else (echo missing)`. PowerShell 5.1/7: `Test-Path -LiteralPath 'note.txt' -PathType Leaf`. Hipótesis: fixture ausente, no acceso denegado. Confirme independientemente ruta ausente y padres seguros. Si archivo o enlace existe inesperadamente, pare e inicie otro laboratorio nuevo; no sobrescriba.

Corrección mínima: con editor cree solo note.txt ausente con texto ficticio ready seguido de newline normal único. Compruebe archivo regular enlace único, identidad, ubicación y contenido esperado. Repita misma prueba presencia, después lea solo fixture: POSIX `cat note.txt`, CMD `type note.txt`, PowerShell `Get-Content -LiteralPath 'note.txt'`. Compruebe estado inmediatamente según lección anterior y texto exacto ready (terminadores dependen plataforma; no normalice contenido arbitrario).

Contraste ficticio independiente: hypothesis=permission-denied; evidence=command-not-found; action=revise-hypothesis; correction=verify-known-tool-path; result=not-yet-verified. Segundo caso exige nueva evidencia, no elevación. Sin cambios PATH en primer ejercicio.

## Resultados esperados

Ausencia inicial conocida produce POSIX no cero, CMD missing, PowerShell False. Tras corrección mismas pruebas producen POSIX cero, CMD present, PowerShell True; fixture conocido lee ready. Establece diagnóstico controlado de archivo ausente, no diagnóstico universal de todo error. Contraste ficticio sigue no resuelto hasta verificar.

## Errores comunes

No cambie varias variables, sobrescriba archivos, cambie PATH o permisos globales ni interprete comando exitoso como prueba hipótesis original sin contraste previo/posterior. No oculte fallos inesperados.

## Seguridad

Use solo raíz desechable nueva verificada y fixture ausente conocido. No toque archivos personales, cambie sistema, eleve, acceda red externa ni recoja logs con secretos. Si guardas fallan, no corrija. Deje laboratorio intacto si limpieza segura no confirmable; nunca elimine ampliamente.

## Actividad guiada

Escriba informe cinco campos: hypothesis=missing fixture; evidence=absence; cause=controlled missing file; correction=create only verified absent fixture; verification=presence plus ready. Añada shell/plataforma observados, estado y límite sin rutas privadas. Para contraste ficticio, escriba hipótesis revisada y próxima comprobación solo lectura, no falso éxito.

## Resumen

Pruebe causa por contraste mínimo controlado, luego verifique corrección exacta e informe incertidumbre restante.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Diagnóstico de errores](../error-diagnostics/README.es.md)
