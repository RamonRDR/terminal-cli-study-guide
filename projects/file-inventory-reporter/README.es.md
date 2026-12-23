# Informe de inventario de archivos

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Producir un inventario reproducible de archivos ficticios

## Prerrequisitos

[Listado de directorios](../../modules/m01/listing/README.es.md) · [Búsqueda de archivos](../../modules/m01/search-files/README.es.md)

## Contexto del proyecto

Un revisor necesita inventario pequeño comparable entre equipos sin exponer rutas absolutas del usuario.

P02 · junior · foundational.

## Requisitos

Enumera solo archivos regulares en data; salida de rutas relativas estilo POSIX y tamaños en bytes ordenados ordinalmente por ruta, luego recuento. Rechaza archivo ausente, extra o tamaño incorrecto frente al conjunto esperado independiente.

Slots nativos verificados con casos fijos representativos en el CI de Sprint 09: Linux Bash, macOS Zsh, CMD y PowerShell 7. macOS Bash y PowerShell 5.1 solo documentales, no verificados, sin crédito nativo.

Los ejemplos del estudiante siguen siendo manuales: el CI de Sprint 09 verificó casos fijos representativos y separados para los slots nativos anteriores, no estos fragmentos exactos. Git Bash, WSL y emuladores no están certificados por ejemplos. Python o Git no son necesarios para práctica shell.

## Espacio seguro y datos ficticios

Sigue prerrequisito Safe workspace: crea raíz desechable única bajo directorio temporal confiable, registra identidad y confirma directorio actual. Usa solo rutas fijas propias y archivos ficticios; inspecciona cada destino y ancestros por tipo, enlaces, junctions/reparse points y entradas inesperadas. Detente ante duda; nunca eleves, instales, accedas a red ni modifiques datos de usuario/sistema. Mantén centinela ficticia separada fuera de raíz; nunca la escribas ni elimines. Trabaja como escritor único, sin garantía frente a cambios concurrentes hostiles. Resuelve ejecutables confiables antes de comandos fijos; usa ejecución y salida acotadas (10 segundos por invocación del estudiante, máximo 64 KiB de salida capturada). Sin credenciales reales, entradas arbitrarias ni ejecución de Markdown.

Prepara dos archivos regulares ASCII sin salto final en data: a.txt contiene A y demo report.txt contiene XYZ. Informe fuera de data pero dentro de raíz, o stdout. Otra raíz de contraste añade extra.txt con Q; prueba también entrada ausente o tamaño erróneo por separado.

```text
data/a.txt = A
data/demo report.txt = XYZ
```

## Pasos de implementación

1. Haz preflight de data y cada elemento enumerado; rechaza directorios o enlaces dentro de fixture plana. Nunca dividas nombre por espacios.

2. Bash/Zsh enumera glob con variables entre comillas, inspecciona con test y wc -c sobre entrada redirigida, ordena con LC_ALL=C; CMD usa dir /b /a-d /on y for /f con delims= en conjunto ASCII plano fijo, con modificador de tamaño de variable for; PowerShell Get-ChildItem -LiteralPath, examina FileInfo Length, ordena rutas ASCII fijas ordinalmente.

3. Genera fila ruta|tamaño por archivo observado y recuento. Comprueba cada fila frente a registros esperados separados antes de aceptar. Elemento ausente o extra es error, no filtro para ocultarlo.

## Entregables

Entrega el informador y reporte ordenado siguiente (líneas lógicas, transporte LF o CRLF), estado, contraste e inventario data antes/después.

```text
data/a.txt|1
data/demo report.txt|3
count=2
```

## Validación y gestión de fallos

- Evidencia positiva: Estado 0 solo para dos filas exactas y recuento 2. Inspecciona tamaños reales independientemente; no construyas reporte desde filas esperadas.
- Evidencia negativa: extra.txt inesperado, archivo ausente o tamaño alterado retorna 2, sin informe aceptado, entrada intacta.
- Evidencia de repetición: Dos ejecuciones válidas producen líneas lógicas ordenadas idénticas y conservan bytes y metadatos de modificación de data.

Registra estado real, stdout/stderr según corresponda, valores esperados frente a reales e inventario antes/después. Resultado inesperado es fallo; no declares éxito solo por estado. Fixtures sintéticas de oráculo no cuentan como ejecuciones nativas.

Después de tu intento, compáralo con la [solución de referencia](solution/README.es.md).

## Rúbrica y limpieza

Funcional 35 / Seguridad 25 / Validación 20 / Reproducibilidad 15 / Documentación 5.

- F1 (20): dos filas observadas de ruta y tamaño.
- F2 (15): recuento y orden determinista.
- S1 (15): preflight archivos regulares.
- S2 (10): entrada y centinela externa conservadas.
- V1 (10): comparación independiente.
- V2 (10): ausente/extra/tamaño erróneo rechazados.
- R1 (10): informe repetido idéntico.
- R2 (5): registrar shell y convención de bytes.
- D1 (5): informe y evidencia claros.

Puntuación: 80–100 aprobado, 60–79 revisión, 0–59 insuficiente. Cada elemento numerado recibe puntos indicados solo con evidencia de comprobación, si no cero; sumas por categoría dan crédito parcial concreto. Infracción crítica de seguridad (escritura fuera de raíz, divulgación, borrado/sobrescritura no autorizados o proceso persistente) descalifica independientemente de nota. Rúbrica evalúa estudiante, no gates del repositorio.

Limpieza: registra y comprueba propiedad e identidad otra vez; cierra hijo propio, elimina solo archivos regulares conocidos individualmente que creaste, luego directorios vacíos conocidos desde más profundo hasta raíz. Nunca uses borrado recursivo, wildcard ni borres sustitución inesperada. Si identidad o inventario cambia, detente e informa HOLD; comprueba centinela externa intacta. Excluye atime/cachés runtime de comparaciones. Hijo directo acotado no es sandbox de código hostil.

## Navegación

[Guía](../../docs/localized/README.es.md) · [Constructor de espacio de trabajo](../workspace-builder/README.es.md) · [Inspector de entorno](../environment-inspector/README.es.md)
