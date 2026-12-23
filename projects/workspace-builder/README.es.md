# Constructor de espacio de trabajo

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Construir y verificar una estructura desechable de directorios

## Prerrequisitos

[Entorno seguro de práctica](../../modules/m00/safe-workspace/README.es.md) · [Creación de archivos y directorios](../../modules/m01/create-files/README.es.md)

## Contexto del proyecto

Un compañero necesita un espacio inicial predecible, no un instalador ni una utilidad de limpieza. Constrúyelo en un laboratorio privado recién creado.

P01 · junior · foundational.

## Requisitos

Crea exactamente tres directorios bajo la raíz y un archivo regular. Si el espacio exacto y verificado ya existe, informa éxito sin escribir; rechaza destino parcial, ocupado o de tipo incorrecto antes de escribir.

Slots nativos verificados con casos fijos representativos en el CI de Sprint 09: Linux Bash, macOS Bash/Zsh, CMD, PowerShell 5.1/7.

Los ejemplos del estudiante siguen siendo manuales: el CI de Sprint 09 verificó casos fijos representativos y separados para los slots nativos anteriores, no estos fragmentos exactos. Git Bash, WSL y emuladores no están certificados por ejemplos. Python o Git no son necesarios para práctica shell.

## Espacio seguro y datos ficticios

Sigue prerrequisito Safe workspace: crea raíz desechable única bajo directorio temporal confiable, registra identidad y confirma directorio actual. Usa solo rutas fijas propias y archivos ficticios; inspecciona cada destino y ancestros por tipo, enlaces, junctions/reparse points y entradas inesperadas. Detente ante duda; nunca eleves, instales, accedas a red ni modifiques datos de usuario/sistema. Mantén centinela ficticia separada fuera de raíz; nunca la escribas ni elimines. Trabaja como escritor único, sin garantía frente a cambios concurrentes hostiles. Resuelve ejecutables confiables antes de comandos fijos; usa ejecución y salida acotadas (10 segundos por invocación del estudiante, máximo 64 KiB de salida capturada). Sin credenciales reales, entradas arbitrarias ni ejecución de Markdown.

Usa raíz nueva sin hijos y el árbol siguiente. El archivo contiene ASCII READY sin salto final, exactamente cinco bytes. Para conflicto usa otra raíz nueva con archivo regular output que contiene KEEP (cuatro bytes).

```text
input/
input/demo report.txt = READY
output/
logs/
```

## Pasos de implementación

1. Inspecciona raíz y todas las entradas antes de elegir crear o repetir. Acepta solo raíz vacía o destino exacto verificado; coincidencia parcial es conflicto.

2. En Bash/Zsh usa test, mkdir y printf con ruta literal entre comillas y noclobber para el archivo nuevo. En CMD usa if exist, dir, md y el idioma documentado set /p sin salto con entrada NUL; en raíz privada de escritor único demuestra ausencia primero y verifica bytes reales, no solo estado de set /p. En PowerShell usa Get-Item, New-Item y FileStream CreateNew o creación exclusiva comprobada, escribiendo bytes ASCII.

3. Verifica tres directorios, archivo regular único y cinco bytes. Registra inventario antes y después de la segunda ejecución; no escribas en la ruta de repetición.

## Entregables

Entrega el constructor específico del shell, cuatro entradas relativas, evidencia de bytes READY, estados de dos ejecuciones e informe separado de conflicto.

## Validación y gestión de fallos

- Evidencia positiva: Primera y repetición estado 0; input/, output/, logs/ son directorios; input/demo report.txt único archivo, READY exacto. Compara con árbol fijo, no mensaje del constructor.
- Evidencia negativa: Raíz en conflicto estado 2 antes de crear hijo; output permanece archivo regular KEEP de cuatro bytes y no aparece nada más.
- Evidencia de repetición: Mismo árbol, bytes y metadatos de modificación tras repetir; sin sobreescritura ni truncamiento.

Registra estado real, stdout/stderr según corresponda, valores esperados frente a reales e inventario antes/después. Resultado inesperado es fallo; no declares éxito solo por estado. Fixtures sintéticas de oráculo no cuentan como ejecuciones nativas.

Después de tu intento, compáralo con la [solución de referencia](solution/README.es.md).

## Rúbrica y limpieza

Funcional 35 / Seguridad 25 / Validación 20 / Reproducibilidad 15 / Documentación 5.

- F1 (20): directorios exactos.
- F2 (15): bytes exactos.
- S1 (15): preflight raíz/tipo.
- S2 (10): conflicto y centinela externa conservados.
- V1 (10): inventario/estado positivos comprobados.
- V2 (10): conflicto estado 2 comprobado.
- R1 (10): segunda ejecución intacta.
- R2 (5): registrar shell y fixture.
- D1 (5): constructor y evidencia claros.

Puntuación: 80–100 aprobado, 60–79 revisión, 0–59 insuficiente. Cada elemento numerado recibe puntos indicados solo con evidencia de comprobación, si no cero; sumas por categoría dan crédito parcial concreto. Infracción crítica de seguridad (escritura fuera de raíz, divulgación, borrado/sobrescritura no autorizados o proceso persistente) descalifica independientemente de nota. Rúbrica evalúa estudiante, no gates del repositorio.

Limpieza: registra y comprueba propiedad e identidad otra vez; cierra hijo propio, elimina solo archivos regulares conocidos individualmente que creaste, luego directorios vacíos conocidos desde más profundo hasta raíz. Nunca uses borrado recursivo, wildcard ni borres sustitución inesperada. Si identidad o inventario cambia, detente e informa HOLD; comprueba centinela externa intacta. Excluye atime/cachés runtime de comparaciones. Hijo directo acotado no es sandbox de código hostil.

## Navegación

[Guía](../../docs/localized/README.es.md) · [Informe de inventario de archivos](../file-inventory-reporter/README.es.md)
