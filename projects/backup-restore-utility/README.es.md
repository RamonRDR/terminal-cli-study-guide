# Utilidad de copia y restauración

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Copiar y restaurar datos ficticios con comprobaciones de integridad

## Prerrequisitos

[Copia y movimiento](../../modules/m01/copy-move/README.es.md) · [Idempotencia y simulación](../../modules/m05/idempotency/README.es.md)

## Contexto del proyecto

Practica comprobación de restauración sin tocar copia, archivo o directorio real del usuario.

P05 · mid-level · intermediate.

## Requisitos

Usa directorios separados source, backup y restored. Copia solo dos archivos regulares conocidos tras comprobar inventario completo de origen. Verifica copia antes de restaurar; rechaza destino ocupado o tipo incorrecto; compara inventario y bytes en cada etapa.

Slots nativos verificados con casos fijos representativos en el CI de Sprint 09: Linux Bash, macOS Zsh, CMD y PowerShell 7. macOS Bash y PowerShell 5.1 solo documentales, no verificados, sin crédito nativo.

Los ejemplos del estudiante siguen siendo manuales: el CI de Sprint 09 verificó casos fijos representativos y separados para los slots nativos anteriores, no estos fragmentos exactos. Git Bash, WSL y emuladores no están certificados por ejemplos. Python o Git no son necesarios para práctica shell.

## Espacio seguro y datos ficticios

Sigue prerrequisito Safe workspace: crea raíz desechable única bajo directorio temporal confiable, registra identidad y confirma directorio actual. Usa solo rutas fijas propias y archivos ficticios; inspecciona cada destino y ancestros por tipo, enlaces, junctions/reparse points y entradas inesperadas. Detente ante duda; nunca eleves, instales, accedas a red ni modifiques datos de usuario/sistema. Mantén centinela ficticia separada fuera de raíz; nunca la escribas ni elimines. Trabaja como escritor único, sin garantía frente a cambios concurrentes hostiles. Resuelve ejecutables confiables antes de comandos fijos; usa ejecución y salida acotadas (10 segundos por invocación del estudiante, máximo 64 KiB de salida capturada). Sin credenciales reales, entradas arbitrarias ni ejecución de Markdown.

Source contiene a.txt con ABC (3 bytes) y demo report.txt con READY (5 bytes), ASCII sin salto final. Backup y restored inicialmente ausentes. Contraste uno usa copia separada con a.txt cambiado a ABD (mismo tamaño); contraste dos tiene restored ocupado con KEEP.

```text
source/a.txt = ABC
source/demo report.txt = READY
```

## Pasos de implementación

1. Haz preflight de destinos y nombres/tipos de origen antes de crear algo. Usa raíces privadas separadas para positivo y contrastes. Establece bytes esperados de fixture independientemente.

2. Bash/Zsh usa mkdir y cp en cada archivo entre comillas, luego cmp para igualdad binaria; CMD usa md, copy /b con nombres exactos entre comillas y fc /b, comprobando estado; PowerShell New-Item y Copy-Item -LiteralPath con destino comprobado, luego compara arrays de bytes o SHA-256 con Get-FileHash. Nunca copia recursiva con wildcard ni restauración en source.

3. Verifica inventario y bytes de backup antes de crear restored; copia dos archivos verificados y compara restored con origen y fixture esperada. Repite solo verificación, no sobreescritura destructiva; si invocación repetida encuentra artefactos válidos exactos, informa ya verificado.

## Entregables

Entrega utilidad, inventarios de tres raíces, evidencia de comparación binaria y estados positivo/negativo; cada directorio esperado tiene exactamente a.txt y demo report.txt con bytes originales.

## Validación y gestión de fallos

- Evidencia positiva: Estado 0 cuando inventarios source, backup y restored coinciden con nombres y bytes fijos esperados. Compara bytes reales de origen, backup y restored independientemente, no solo tamaños iguales.
- Evidencia negativa: Corrupción ABD del mismo tamaño retorna 2 antes de crear restored; restored ocupado retorna 2 y KEEP permanece intacto. Nunca sobreescribas origen ni destino ocupado.
- Evidencia de repetición: Reverifica backup y restored exactos existentes sin copiar otra vez; origen y artefactos válidos mantienen bytes y metadatos de modificación.

Registra estado real, stdout/stderr según corresponda, valores esperados frente a reales e inventario antes/después. Resultado inesperado es fallo; no declares éxito solo por estado. Fixtures sintéticas de oráculo no cuentan como ejecuciones nativas.

Después de tu intento, compáralo con la [solución de referencia](solution/README.es.md).

## Rúbrica y limpieza

Funcional 35 / Seguridad 25 / Validación 20 / Reproducibilidad 15 / Documentación 5.

- F1 (20): backup bytes/inventario exactos.
- F2 (15): restored bytes/inventario exactos.
- S1 (15): rutas separadas verificadas.
- S2 (10): origen/conflicto/centinela conservados.
- V1 (10): oráculo binario real.
- V2 (10): corrupción mismo tamaño y destino ocupado rechazados.
- R1 (10): repetición intacta.
- R2 (5): registrar comparaciones y shell.
- D1 (5): instrucciones de recuperación claras.

Puntuación: 80–100 aprobado, 60–79 revisión, 0–59 insuficiente. Cada elemento numerado recibe puntos indicados solo con evidencia de comprobación, si no cero; sumas por categoría dan crédito parcial concreto. Infracción crítica de seguridad (escritura fuera de raíz, divulgación, borrado/sobrescritura no autorizados o proceso persistente) descalifica independientemente de nota. Rúbrica evalúa estudiante, no gates del repositorio.

Limpieza: registra y comprueba propiedad e identidad otra vez; cierra hijo propio, elimina solo archivos regulares conocidos individualmente que creaste, luego directorios vacíos conocidos desde más profundo hasta raíz. Nunca uses borrado recursivo, wildcard ni borres sustitución inesperada. Si identidad o inventario cambia, detente e informa HOLD; comprueba centinela externa intacta. Excluye atime/cachés runtime de comparaciones. Hijo directo acotado no es sandbox de código hostil.

## Navegación

[Guía](../../docs/localized/README.es.md) · [Analizador de registros](../log-analyzer/README.es.md) · [Ejecutor de aplicación local](../local-application-runner/README.es.md)
