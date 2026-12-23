# Analizador de registros

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Resumir registros sintéticos y validar resultados esperados

## Prerrequisitos

[Filtrado de texto](../../modules/m02/filter-text/README.es.md) · [Ordenación y transformación](../../modules/m02/transform-text/README.es.md) · [Registros y observabilidad](../../modules/m05/logging/README.es.md)

## Contexto del proyecto

Un equipo operativo necesita totales por severidad de registro sintético pequeño, no análisis de registros reales.

P04 · mid-level · intermediate.

## Requisitos

Acepta solo registros con gramática LEVEL|event, LEVEL INFO/WARN/ERROR, event una o más letras ASCII minúsculas o guiones bajos. Sin vacíos, separadores extra ni espacios arbitrarios. Cuenta nivel exacto, orden INFO/WARN/ERROR y rechaza registro malformado antes de aceptar informe.

Slots nativos verificados con casos fijos representativos en el CI de Sprint 09: Linux Bash, macOS Zsh, CMD y PowerShell 7. macOS Bash y PowerShell 5.1 solo documentales, no verificados, sin crédito nativo.

Los ejemplos del estudiante siguen siendo manuales: el CI de Sprint 09 verificó casos fijos representativos y separados para los slots nativos anteriores, no estos fragmentos exactos. Git Bash, WSL y emuladores no están certificados por ejemplos. Python o Git no son necesarios para práctica shell.

## Espacio seguro y datos ficticios

Sigue prerrequisito Safe workspace: crea raíz desechable única bajo directorio temporal confiable, registra identidad y confirma directorio actual. Usa solo rutas fijas propias y archivos ficticios; inspecciona cada destino y ancestros por tipo, enlaces, junctions/reparse points y entradas inesperadas. Detente ante duda; nunca eleves, instales, accedas a red ni modifiques datos de usuario/sistema. Mantén centinela ficticia separada fuera de raíz; nunca la escribas ni elimines. Trabaja como escritor único, sin garantía frente a cambios concurrentes hostiles. Resuelve ejecutables confiables antes de comandos fijos; usa ejecución y salida acotadas (10 segundos por invocación del estudiante, máximo 64 KiB de salida capturada). Sin credenciales reales, entradas arbitrarias ni ejecución de Markdown.

Prepara events.log con cuatro registros lógicos y salto final. Usa LF en POSIX y CRLF en CMD si hace falta. Contraste añade BROKEN|retry o sustituye registro por separador extra; prueba también recuento válido pero erróneo.

```text
INFO|task_started
WARN|retry_requested
ERROR|task_failed
INFO|task_finished
```

## Pasos de implementación

1. Lee todas las líneas lógicas sin descartar vacías, valida gramática y cuenta solo después de validar. Bash/Zsh usa awk con regex anclada y primer campo exacto, LC_ALL=C; PowerShell Get-Content -LiteralPath con -cmatch y división exacta.

2. En CMD usa findstr /r /x /v con tres patrones para líneas no coincidentes inválidas, detecta además líneas físicas vacías y compara recuento (for /f solo omite vacías). Usa patrones exactos de línea por nivel y cuenta coincidencias; comprueba estados FINDSTR, incluso sin coincidencias frente a error. No pases entrada como sintaxis batch ejecutable; fixture ASCII fija no es parser general de registros hostiles.

3. Emite tres contadores en orden indicado solo tras validar toda entrada. Compara con contadores fijos independientes. Conserva bytes de origen y registro de estado.

## Entregables

Entrega analizador, tres recuentos ordenados siguientes, estado, resultados de contrastes malformado y semántico y evidencia de origen intacto.

```text
INFO=2
WARN=1
ERROR=1
```

## Validación y gestión de fallos

- Evidencia positiva: Estado 0 solo tras gramática exacta y recuentos 2/1/1; compara informe independientemente con fixture de cuatro registros.
- Evidencia negativa: Entrada malformada o recuento gramaticalmente válido pero divergente retorna 2, sin resumen aceptado; origen intacto.
- Evidencia de repetición: Mismo resumen y bytes de origen intactos en dos ejecuciones válidas; sin salida dependiente de timestamp.

Registra estado real, stdout/stderr según corresponda, valores esperados frente a reales e inventario antes/después. Resultado inesperado es fallo; no declares éxito solo por estado. Fixtures sintéticas de oráculo no cuentan como ejecuciones nativas.

Después de tu intento, compáralo con la [solución de referencia](solution/README.es.md).

## Rúbrica y limpieza

Funcional 35 / Seguridad 25 / Validación 20 / Reproducibilidad 15 / Documentación 5.

- F1 (20): gramática estricta de cada registro.
- F2 (15): tres recuentos observados exactos.
- S1 (15): entrada fija segura.
- S2 (10): origen y centinela conservados.
- V1 (10): recuento esperado independiente.
- V2 (10): contrastes malformado y semántico rechazados.
- R1 (10): resumen repetido idéntico.
- R2 (5): registrar diferencias salto/comandos.
- D1 (5): analizador y evidencia claros.

Puntuación: 80–100 aprobado, 60–79 revisión, 0–59 insuficiente. Cada elemento numerado recibe puntos indicados solo con evidencia de comprobación, si no cero; sumas por categoría dan crédito parcial concreto. Infracción crítica de seguridad (escritura fuera de raíz, divulgación, borrado/sobrescritura no autorizados o proceso persistente) descalifica independientemente de nota. Rúbrica evalúa estudiante, no gates del repositorio.

Limpieza: registra y comprueba propiedad e identidad otra vez; cierra hijo propio, elimina solo archivos regulares conocidos individualmente que creaste, luego directorios vacíos conocidos desde más profundo hasta raíz. Nunca uses borrado recursivo, wildcard ni borres sustitución inesperada. Si identidad o inventario cambia, detente e informa HOLD; comprueba centinela externa intacta. Excluye atime/cachés runtime de comparaciones. Hijo directo acotado no es sandbox de código hostil.

## Navegación

[Guía](../../docs/localized/README.es.md) · [Inspector de entorno](../environment-inspector/README.es.md) · [Utilidad de copia y restauración](../backup-restore-utility/README.es.md)
