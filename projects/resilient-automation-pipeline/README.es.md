# Pipeline de automatización resiliente

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Diseñar un flujo local repetible con gestión de fallos y verificación

## Prerrequisitos

[Automatización portable](../../modules/m05/portable-automation/README.es.md) · [Prácticas profesionales de CLI](../../modules/m06/professional-practice/README.es.md)

## Contexto del proyecto

Lote local pequeño debe validar entrada, preparar resultado y publicar solo artefacto verificado. Modela fallo e idempotencia, no orquestación de producción.

P08 · senior · advanced.

## Requisitos

Entrada orders.txt contiene dos filas lógicas A|2 y B|3, ASCII con salto final. Valida dos IDs distintos exactos y cantidades de un dígito; deriva total=5 de entrada real, prepara fila de resultado, compara valor esperado independiente antes de publicar result.txt. Si existe resultado válido exacto, repite sin reescribir. Rechaza resultado previo conflictivo.

Slots nativos verificados con casos fijos representativos en el CI de Sprint 09: Linux Bash, macOS Bash/Zsh, CMD, PowerShell 5.1/7.

Los ejemplos del estudiante siguen siendo manuales: el CI de Sprint 09 verificó casos fijos representativos y separados para los slots nativos anteriores, no estos fragmentos exactos. Git Bash, WSL y emuladores no están certificados por ejemplos. Python o Git no son necesarios para práctica shell.

## Espacio seguro y datos ficticios

Sigue prerrequisito Safe workspace: crea raíz desechable única bajo directorio temporal confiable, registra identidad y confirma directorio actual. Usa solo rutas fijas propias y archivos ficticios; inspecciona cada destino y ancestros por tipo, enlaces, junctions/reparse points y entradas inesperadas. Detente ante duda; nunca eleves, instales, accedas a red ni modifiques datos de usuario/sistema. Mantén centinela ficticia separada fuera de raíz; nunca la escribas ni elimines. Trabaja como escritor único, sin garantía frente a cambios concurrentes hostiles. Resuelve ejecutables confiables antes de comandos fijos; usa ejecución y salida acotadas (10 segundos por invocación del estudiante, máximo 64 KiB de salida capturada). Sin credenciales reales, entradas arbitrarias ni ejecución de Markdown.

Usa entrada siguiente. Stage y result.txt inicialmente ausentes, raíces privadas separadas de contraste con entrada malformada o fallo fijo inyectado tras staging y antes de publicar; un contraste empieza con result.txt total=5 verificado. Centinela externa intacta.

```text
A|2
B|3
```

## Pasos de implementación

1. Haz preflight origen, stage y resultado, exige escritor único privado. Valida cada registro por gramática anclada, IDs distintos y recuento; rechaza entrada malformada o inesperada. Bash/Zsh usa awk con campos estrictos y suma, CMD usa FINDSTR patrones exactos de dos IDs fijos y dígitos validados, FOR /F con delimitador pipe y set /a solo sobre dígitos validados (cuenta registros físicos independientemente); PowerShell usa -cmatch, split y conversión entera tras validar. En la ruta de repetición normal, verifica entrada, total calculado independientemente y resultado válido previo antes de retornar 0; no crees stage.

2. Escribe total calculado en stage nuevo con ausencia/creación exclusiva comprobada. Relee contenido preparado real y compara independientemente con total=5. Para fallo fijo inyectado, retorna 7 tras staging y antes de publicar, elimina solo stage propio; con resultado válido existente prueba fallo antes de decisión de éxito por repetición.

3. Sin fallo y resultado ausente, publica en misma raíz privada por rename/move comprobado (mv, move, Move-Item -LiteralPath) solo tras comprobar ausencia de destino; resultado exacto existente es éxito sin escritura, resultado conflictivo es rechazo. Compara bytes/líneas lógicas finales y entrada intacta, elimina solo stage conocido si sigue propio. Sin afirmar atomicidad frente a concurrencia hostil.

## Entregables

Entrega pipeline, inventario fijo de entrada, result.txt final con línea lógica total=5 y salto final, estado/evidencia separados de primera, repetición, entrada inválida y fallo inyectado con/sin resultado previo.

```text
total=5
```

## Validación y gestión de fallos

- Evidencia positiva: Estado 0 solo tras suma real, verificación staging y final; compara 5 independiente y registro exacto, entrada intacta, staging ausente tras concluir.
- Evidencia negativa: Entrada malformada o total incorrecto estado 2; fallo intermedio fijo estado 7, sin resultado si ausente y bytes/metadatos de previo válido intactos si presente. Stage limpio; resultado conflictivo no sobreescrito.
- Evidencia de repetición: Segunda ejecución buena estado 0 con mismos bytes y metadatos de modificación del resultado verificado, sin reescribir, entrada intacta y sin residuo staging.

Registra estado real, stdout/stderr según corresponda, valores esperados frente a reales e inventario antes/después. Resultado inesperado es fallo; no declares éxito solo por estado. Fixtures sintéticas de oráculo no cuentan como ejecuciones nativas.

Después de tu intento, compáralo con la [solución de referencia](solution/README.es.md).

## Rúbrica y limpieza

Funcional 35 / Seguridad 25 / Validación 20 / Reproducibilidad 15 / Documentación 5.

- F1 (20): suma real validada y registro staging.
- F2 (15): publicación verificada y registro final exacto.
- S1 (15): rutas privadas protegidas y propiedad.
- S2 (10): resultado previo/entrada/centinela protegidos.
- V1 (10): oráculo independiente staging/final.
- V2 (10): contraste malformado/fallo intermedio.
- R1 (10): resultado repetido intacto y sin stage.
- R2 (5): registrar estados fases y límites.
- D1 (5): flujo y evidencia de recuperación claros.

Puntuación: 80–100 aprobado, 60–79 revisión, 0–59 insuficiente. Cada elemento numerado recibe puntos indicados solo con evidencia de comprobación, si no cero; sumas por categoría dan crédito parcial concreto. Infracción crítica de seguridad (escritura fuera de raíz, divulgación, borrado/sobrescritura no autorizados o proceso persistente) descalifica independientemente de nota. Rúbrica evalúa estudiante, no gates del repositorio.

Limpieza: registra y comprueba propiedad e identidad otra vez; cierra hijo propio, elimina solo archivos regulares conocidos individualmente que creaste, luego directorios vacíos conocidos desde más profundo hasta raíz. Nunca uses borrado recursivo, wildcard ni borres sustitución inesperada. Si identidad o inventario cambia, detente e informa HOLD; comprueba centinela externa intacta. Excluye atime/cachés runtime de comparaciones. Hijo directo acotado no es sandbox de código hostil.

## Navegación

[Guía](../../docs/localized/README.es.md) · [Comprobación de salud multiplataforma](../cross-platform-health-check/README.es.md)
