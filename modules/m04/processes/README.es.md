# Inspección de procesos

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Identificar procesos y sus identificadores

## Prerrequisitos

[Metadatos y enlaces](../../m01/metadata-links/README.es.md) · [Diagnóstico del entorno](../../m03/environment-diagnostics/README.es.md)

## Conceptos

Un proceso del SO es un programa en ejecución con PID, vida, padre y estado. Un job del shell no es necesariamente un proceso. Un PID puede reutilizarse tras salir; nombre, PID o usuario coincidente por sí solos no prueban propiedad. Inspección no autoriza finalización.

## Ejemplos

Preparación de cada actividad real: siga las lecciones de [espacio seguro](../../m00/safe-workspace/README.es.md) y [entorno desechable](../../m03/environment/README.es.md) en directorio nuevo, vacío, regular y comprobado y cuenta/sesión dedicada de entrenamiento sin elevación ni secretos reales. Compruebe ubicación absoluta y cada componente de ruta, use solo ejecutables de sistema confiables resueltos a rutas absolutas verificadas y pare si un comando falla inesperadamente. No reutilice laboratorio anterior ni cargue perfiles personales. Sin estas condiciones, haga solo la actividad ficticia. Son ejemplos didácticos, no evidencia M04 probada. Casos fijos representativos y separados en Linux Bash, macOS Bash/Zsh, Windows CMD y PowerShell 5.1/7 se verificaron en el CI de Sprint 06 (106 de 108 slots nativos; los dos slots de job de PowerShell 5.1 siguen siendo solo ilustrativos), según registra la [especificación M04](../../../docs/specs/processes-permissions/README.es.md); Git Bash, WSL, emuladores y job control interactivo no están certificados.

En Bash Linux o Bash/Zsh macOS, en sesión hija dedicada ejecute `sleep 10 &`, inmediatamente `m04_pid=$!`, después `ps -p "$m04_pid" -o pid=,ppid=` y `wait "$m04_pid"`. Ejecute en orden antes de que termine el worker finito; si ya terminó, regístrelo y no reintente con PID antiguo. Convenciones GNU y BSD ps difieren; compare PID numérico y padre, no espacios. Worker expira solo; espere solo ese hijo.

Windows PowerShell 5.1/7: `Get-Process -Id $PID` inspecciona el proceso de la sesión dedicada actual, no objetivo a finalizar. Objeto de proceso e identidad de creación son evidencia más fuerte que nombre. CMD tasklist filtra PID, pero CMD start no devuelve handle confiable de proceso propio. Solo ilustración, no ejecute: `tasklist /fi "PID eq OWNED_PID" /fo csv /nh`; OWNED_PID es marcador no numérico, nunca objetivo real. Para inspección real de hijo use supervisor verificado que lo posee; si no, interprete registro ficticio abajo.

Registros ficticios: PID padre 4100, PID worker 4101, PPID 4100, estado en ejecución; luego worker sale. Números son datos, nunca argumentos de comandos.

## Resultados esperados

wait POSIX debe devolver estado real del hijo (normalmente cero para sleep); PID puede desaparecer antes de inspección. PowerShell informa identidad de sesión dedicada. Relación padre-hijo ficticia es demostrable; proceso ausente o PID repetido no establece identidad.

## Errores comunes

No confunda PID del shell con hijo, hijo terminado con proceso vivo ni nombre con prueba de propiedad. Evite listar todos los argumentos de procesos o tratar snapshot como identidad duradera.

## Seguridad

Inspeccione solo su shell de entrenamiento o hijo finito propio; nunca inspeccione argumentos de procesos personales ni publique PIDs, usuarios, líneas de comando o rutas crudas. No envíe señal. Registre solo coincidencia sanitizada y resultado de salida. Si propiedad o vida inciertas, use registros ficticios.

## Actividad guiada

Dibuje relación padre-hijo 4100 y 4101. Compare registro ficticio antes y después de salir; explique por qué reutilización PID hace insuficiente número coincidente posterior. Si práctica real segura, compare PID capturado en privado, espere conclusión e informe solo coincidencia y completado.

## Resumen

Identifique proceso por ciclo de vida y vínculo, no solo PID; separe inspección de finalización.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Siguiente: Tareas en primer y segundo plano](../jobs/README.es.md)
