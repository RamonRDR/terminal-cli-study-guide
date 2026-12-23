# Comprobación de salud multiplataforma

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Comparar evidencias de salud de solo lectura entre entornos soportados

## Prerrequisitos

[Información del sistema y recursos](../../modules/m04/system-info/README.es.md) · [Automatización portable](../../modules/m05/portable-automation/README.es.md)

## Contexto del proyecto

Produce diagnóstico pequeño de solo lectura para laboratorio conocido; compara significado entre plataformas sin afirmar salud general de equipo.

P07 · senior · advanced.

## Requisitos

Informa familia SO, shell/versión real, disponibilidad de herramienta confiable resuelta y lectura relativa verificada. Normaliza familia SO a linux, macos o windows y dos comprobaciones a OK; conserva significado de versión, no cadenas iguales. Sin inventario hardware, credenciales, hostnames, usuarios ni red.

Slots nativos verificados con casos fijos representativos en el CI de Sprint 09: Linux Bash, macOS Zsh, CMD y PowerShell 7. macOS Bash y PowerShell 5.1 solo documentales, no verificados, sin crédito nativo.

Los ejemplos del estudiante siguen siendo manuales: el CI de Sprint 09 verificó casos fijos representativos y separados para los slots nativos anteriores, no estos fragmentos exactos. Git Bash, WSL y emuladores no están certificados por ejemplos. Python o Git no son necesarios para práctica shell.

## Espacio seguro y datos ficticios

Sigue prerrequisito Safe workspace: crea raíz desechable única bajo directorio temporal confiable, registra identidad y confirma directorio actual. Usa solo rutas fijas propias y archivos ficticios; inspecciona cada destino y ancestros por tipo, enlaces, junctions/reparse points y entradas inesperadas. Detente ante duda; nunca eleves, instales, accedas a red ni modifiques datos de usuario/sistema. Mantén centinela ficticia separada fuera de raíz; nunca la escribas ni elimines. Trabaja como escritor único, sin garantía frente a cambios concurrentes hostiles. Resuelve ejecutables confiables antes de comandos fijos; usa ejecución y salida acotadas (10 segundos por invocación del estudiante, máximo 64 KiB de salida capturada). Sin credenciales reales, entradas arbitrarias ni ejecución de Markdown.

Raíz privada contiene health.txt con ASCII READY (cinco bytes, sin salto final). Raíz separada de contraste omite health.txt. Usa sh conocido en POSIX o cmd.exe en Windows; no ejecutes resultado de búsqueda desconocido.

```text
health.txt = READY
```

## Pasos de implementación

1. Identifica shell/versión real: variables de versión Bash/Zsh y uname -s, CMD ver (build Windows), PowerShell PSVersionTable.PSVersion y familia Windows. Evita uname -a y volcados amplios. Registra solo campos normalizados aprobados.

2. Resuelve herramienta conocida con command -v sh en POSIX, where $PATH:cmd.exe en CMD o Get-Command cmd.exe -CommandType Application en PowerShell. Compara resolución canónica única real con ejecutable de sistema confiable conocido independientemente; ambigüedad/ausencia es fallo. No imprimas rutas personales absolutas en informe entregado.

3. Lee health.txt con cat, type o Get-Content -LiteralPath -Raw tras comprobar archivo regular. Verifica bytes READY reales e identidad de espacio. Retorna informe solo tras comprobaciones obligatorias; si no, fallo no cero saneado.

## Entregables

Entrega diagnóstico y cuatro campos lógicos ordenados: os=familia normalizada real, shell=shell/versión real, tool=OK, read=OK; incluye estado y contraste. Compara informes de plataformas disponibles sin fabricar resultados de SO inaccesible.

## Validación y gestión de fallos

- Evidencia positiva: Estado 0 solo con hechos SO/versión observados correspondientes, herramienta conocida resuelta y lectura READY exacta; identidad plataforma y bytes esperados independientes, no mensaje saludable fijo.
- Evidencia negativa: health.txt ausente o evidencia obligatoria herramienta/versión inválida retorna 2 sin informe saludable aceptado; sin modificación del sistema.
- Evidencia de repetición: Mismos campos normalizados en mismo runner y archivos lab intactos; comparación multiplataforma mantiene diferencias de versión.

Registra estado real, stdout/stderr según corresponda, valores esperados frente a reales e inventario antes/después. Resultado inesperado es fallo; no declares éxito solo por estado. Fixtures sintéticas de oráculo no cuentan como ejecuciones nativas.

Después de tu intento, compáralo con la [solución de referencia](solution/README.es.md).

## Rúbrica y limpieza

Funcional 35 / Seguridad 25 / Validación 20 / Reproducibilidad 15 / Documentación 5.

- F1 (20): hechos reales SO y shell.
- F2 (15): herramienta confiable y lectura fija.
- S1 (15): selección acotada solo lectura.
- S2 (10): sin datos personales ni cambios externos.
- V1 (10): verificación independiente identidad/bytes.
- V2 (10): evidencia ausente/inválida rechazada.
- R1 (10): campos normalizados estables.
- R2 (5): registrar diferencias plataforma.
- D1 (5): limitación e informe claros.

Puntuación: 80–100 aprobado, 60–79 revisión, 0–59 insuficiente. Cada elemento numerado recibe puntos indicados solo con evidencia de comprobación, si no cero; sumas por categoría dan crédito parcial concreto. Infracción crítica de seguridad (escritura fuera de raíz, divulgación, borrado/sobrescritura no autorizados o proceso persistente) descalifica independientemente de nota. Rúbrica evalúa estudiante, no gates del repositorio.

Limpieza: registra y comprueba propiedad e identidad otra vez; cierra hijo propio, elimina solo archivos regulares conocidos individualmente que creaste, luego directorios vacíos conocidos desde más profundo hasta raíz. Nunca uses borrado recursivo, wildcard ni borres sustitución inesperada. Si identidad o inventario cambia, detente e informa HOLD; comprueba centinela externa intacta. Excluye atime/cachés runtime de comparaciones. Hijo directo acotado no es sandbox de código hostil.

## Navegación

[Guía](../../docs/localized/README.es.md) · [Ejecutor de aplicación local](../local-application-runner/README.es.md) · [Pipeline de automatización resiliente](../resilient-automation-pipeline/README.es.md)
