# Inspector de entorno

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Informar datos seleccionados del entorno sin secretos

## Prerrequisitos

[Variables de entorno](../../modules/m03/environment/README.es.md) · [Diagnóstico del entorno](../../modules/m03/environment-diagnostics/README.es.md)

## Contexto del proyecto

Un informe de soporte debe mostrar solo ajustes ficticios aprobados, nunca volcado del entorno real.

P03 · junior · foundational.

## Requisitos

Usa solo M07_MODE y M07_REGION, distingue presente y ausente e informa exactamente dos registros. Define centinela ficticia M07_PRIVATE en hijo aislado, pero nunca imprimas nombre ni valor en informe/logs. Conserva ajustes padre.

Slots nativos verificados con casos fijos representativos en el CI de Sprint 09: Linux Bash, macOS Bash/Zsh, CMD, PowerShell 5.1/7.

Los ejemplos del estudiante siguen siendo manuales: el CI de Sprint 09 verificó casos fijos representativos y separados para los slots nativos anteriores, no estos fragmentos exactos. Git Bash, WSL y emuladores no están certificados por ejemplos. Python o Git no son necesarios para práctica shell.

## Espacio seguro y datos ficticios

Sigue prerrequisito Safe workspace: crea raíz desechable única bajo directorio temporal confiable, registra identidad y confirma directorio actual. Usa solo rutas fijas propias y archivos ficticios; inspecciona cada destino y ancestros por tipo, enlaces, junctions/reparse points y entradas inesperadas. Detente ante duda; nunca eleves, instales, accedas a red ni modifiques datos de usuario/sistema. Mantén centinela ficticia separada fuera de raíz; nunca la escribas ni elimines. Trabaja como escritor único, sin garantía frente a cambios concurrentes hostiles. Resuelve ejecutables confiables antes de comandos fijos; usa ejecución y salida acotadas (10 segundos por invocación del estudiante, máximo 64 KiB de salida capturada). Sin credenciales reales, entradas arbitrarias ni ejecución de Markdown.

Usa hijo con M07_MODE=demo, M07_REGION ausente, M07_PRIVATE=DO-NOT-REPORT. Valores ficticios fijos, no secreto. Contraste usa M07_MODE ausente; modo obligatorio falla. Comprueba estado padre antes/después sin mostrar valores.

```text
M07_MODE=demo
M07_REGION: absent
M07_PRIVATE=DO-NOT-REPORT
```

## Pasos de implementación

1. Inicia hijo desechable, no edición global/de usuario. Bash/Zsh usa subshell, export valor fijo y unset del otro nombre; lee solo dos nombres con expansión y distingue ausente de vacío.

2. CMD usa batch hijo con setlocal, set de nombres fijos y limpieza con set NAME=; CMD no representa valor vacío distinto en este ejercicio. Usa if defined para cada nombre permitido; nunca set sin argumentos. PowerShell ejecuta script hijo, define entradas Env elegidas y elimina solo nombre ficticio opcional exacto con LiteralPath; usa Test-Path y lecturas explícitas.

3. Emite solo registros permitidos en orden. Valida modo obligatorio, compara con registros esperados independientes y comprueba ausencia de centinela prohibida en stdout/stderr/informe; cierra hijo.

## Entregables

Entrega inspector e informe siguiente, prueba de salida del hijo y conservación del padre, y rechazo saneado.

```text
M07_MODE=demo
M07_REGION=ABSENT
```

## Validación y gestión de fallos

- Evidencia positiva: Estado 0 con exactamente dos registros lógicos. Comprueba stdout/stderr independientemente para nombre y valor prohibidos y compara snapshot padre sin exponer valores.
- Evidencia negativa: Modo obligatorio ausente retorna 2 con error saneado; rechaza informe candidato con nombre o valor prohibido aunque parezca correcto.
- Evidencia de repetición: Informe idéntico en segundo hijo, ajustes padre intactos y sin cambios persistentes.

Registra estado real, stdout/stderr según corresponda, valores esperados frente a reales e inventario antes/después. Resultado inesperado es fallo; no declares éxito solo por estado. Fixtures sintéticas de oráculo no cuentan como ejecuciones nativas.

Después de tu intento, compáralo con la [solución de referencia](solution/README.es.md).

## Rúbrica y limpieza

Funcional 35 / Seguridad 25 / Validación 20 / Reproducibilidad 15 / Documentación 5.

- F1 (20): modo del hijo real.
- F2 (15): región ausente y dos filas exactas.
- S1 (15): alcance hijo y lista permitida.
- S2 (10): sin fuga, padre conservado.
- V1 (10): informe/estado positivos verificados.
- V2 (10): modo ausente y fuga rechazados.
- R1 (10): segundo hijo idéntico.
- R2 (5): registrar convención ausencia.
- D1 (5): evidencia saneada.

Puntuación: 80–100 aprobado, 60–79 revisión, 0–59 insuficiente. Cada elemento numerado recibe puntos indicados solo con evidencia de comprobación, si no cero; sumas por categoría dan crédito parcial concreto. Infracción crítica de seguridad (escritura fuera de raíz, divulgación, borrado/sobrescritura no autorizados o proceso persistente) descalifica independientemente de nota. Rúbrica evalúa estudiante, no gates del repositorio.

Limpieza: registra y comprueba propiedad e identidad otra vez; cierra hijo propio, elimina solo archivos regulares conocidos individualmente que creaste, luego directorios vacíos conocidos desde más profundo hasta raíz. Nunca uses borrado recursivo, wildcard ni borres sustitución inesperada. Si identidad o inventario cambia, detente e informa HOLD; comprueba centinela externa intacta. Excluye atime/cachés runtime de comparaciones. Hijo directo acotado no es sandbox de código hostil.

## Navegación

[Guía](../../docs/localized/README.es.md) · [Informe de inventario de archivos](../file-inventory-reporter/README.es.md) · [Analizador de registros](../log-analyzer/README.es.md)
