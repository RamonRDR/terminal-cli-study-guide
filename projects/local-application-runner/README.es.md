# Ejecutor de aplicación local

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Reproducir ejecución local con alternativa independiente de Python

## Prerrequisitos

[Ciclo de aplicación local](../../modules/m06/local-app/README.es.md) · [Gestión de errores](../../modules/m05/error-handling/README.es.md)

## Contexto del proyecto

Reproduce ejecución finita de aplicación local, incluyendo invocación fallida. Ejercicio de punto de entrada CLI, no servidor ni API HTTP.

P06 · mid-level · intermediate.

## Requisitos

Implementa ruta solo shell con entrada fija demo y contraste bad; emite result=DEMO en stdout con estado 0, o error=invalid-input en stderr con estado 7 y sin salida de éxito. Ruta opcional Python stdlib ofrece evidencia equivalente Junior Python Backend, nunca dependencia de ruta shell.

Slots nativos verificados con casos fijos representativos en el CI de Sprint 09: Linux Bash, macOS Bash/Zsh, CMD, PowerShell 5.1/7.

Los ejemplos del estudiante siguen siendo manuales: el CI de Sprint 09 verificó casos fijos representativos y separados para los slots nativos anteriores, no estos fragmentos exactos. Git Bash, WSL y emuladores no están certificados por ejemplos. Python o Git no son necesarios para práctica shell.

## Espacio seguro y datos ficticios

Sigue prerrequisito Safe workspace: crea raíz desechable única bajo directorio temporal confiable, registra identidad y confirma directorio actual. Usa solo rutas fijas propias y archivos ficticios; inspecciona cada destino y ancestros por tipo, enlaces, junctions/reparse points y entradas inesperadas. Detente ante duda; nunca eleves, instales, accedas a red ni modifiques datos de usuario/sistema. Mantén centinela ficticia separada fuera de raíz; nunca la escribas ni elimines. Trabaja como escritor único, sin garantía frente a cambios concurrentes hostiles. Resuelve ejecutables confiables antes de comandos fijos; usa ejecución y salida acotadas (10 segundos por invocación del estudiante, máximo 64 KiB de salida capturada). Sin credenciales reales, entradas arbitrarias ni ejecución de Markdown.

Guarda solo script correspondiente como archivo regular nuevo en raíz privada (app.sh, app.cmd o app.ps1); app.py opcional separado. Solo argumentos ASCII fijos, sin entrada externa, red ni puertos. Resuelve y confía en intérprete antes de usar; no cambies política de ejecución de máquina.

```text
good input: demo
contrast input: bad
stdout good: result=DEMO
stderr contrast: error=invalid-input
```

## Pasos de implementación

1. Guarda script correspondiente, ejecuta en hijo separado en primer plano con cada argumento fijo; sin servicio en segundo plano. Bash/Zsh usa ejecutable shell verificado con app.sh demo, luego app.sh bad; registra $? inmediatamente tras cada uno.

2. CMD inicia hijo cmd /d /c app.cmd demo o bad en raíz privada, registra ERRORLEVEL inmediatamente. Variante CMD limitada a dos argumentos fijos; nunca pases texto arbitrario de usuario al parser batch. PowerShell inicia powershell.exe o pwsh verificado con -NoProfile -File app.ps1 demo o bad; registra LASTEXITCODE inmediatamente. Si política local bloquea archivo, informa limitación sin cambiarla. En CMD, antes del comando observado, ejecuta `set "ERRORLEVEL="` para que ninguna variable de entorno heredada llamada ERRORLEVEL oculte el valor dinámico; `%ERRORLEVEL%` se expande al último código de salida solo mientras las command extensions estén habilitadas (predeterminado; no inicies CMD con `/e:off`).

3. Opcionalmente ejecuta Python 3 verificado con app.py demo y app.py bad; compara stdout, stderr y estado con ruta shell. Registra versión de intérprete, comando exacto, salida y duración, nunca afirmes prueba de servicio API/backend. El CI de Sprint 09 ejecutó un grupo Python positivo/negativo suplementario y separado por SO, no esta ejecución exacta del estudiante.

```bash
# app.sh (also Zsh)
if [ "$#" -eq 1 ] && [ "$1" = demo ]; then
    printf '%s\n' 'result=DEMO'
    exit 0
fi
printf '%s\n' 'error=invalid-input' >&2
exit 7
```

```bat
@echo off
setlocal
if "%~1"=="demo" if "%~2"=="" (
    echo result=DEMO
    exit /b 0
)
>&2 echo error=invalid-input
exit /b 7
```

```powershell
param([string]$Mode)
if ($args.Count -eq 0 -and $Mode -ceq 'demo') {
    [Console]::Out.WriteLine('result=DEMO')
    exit 0
}
[Console]::Error.WriteLine('error=invalid-input')
exit 7
```

```python
import sys

if sys.argv[1:] == ["demo"]:
    print("result=DEMO")
    raise SystemExit(0)
print("error=invalid-input", file=sys.stderr)
raise SystemExit(7)
```

## Entregables

Entrega script shell y transcripción de ambas invocaciones con stdout, stderr, estado y terminación efectiva separados; opcionalmente variante Python y transcripción equivalente para Junior Python Backend.

## Validación y gestión de fallos

- Evidencia positiva: Hijo termina efectivamente con 0, stdout exactamente una línea lógica result=DEMO, stderr vacío; compara valores esperados independientes. Comprueba terminación dentro de límite local de 10 segundos.
- Evidencia negativa: Argumento fijo bad termina con 7, stdout vacío, stderr exactamente error=invalid-input. Timeout, estado inesperado o stream divergente es fallo, no PASS; termina solo hijo propio retenido si hace falta.
- Evidencia de repetición: Repite demo y comprueba misma salida lógica/estado y bytes de script intactos; sin hijo o servicio residual. Resultados Python suplementarios no suman crédito de slot shell.

Registra estado real, stdout/stderr según corresponda, valores esperados frente a reales e inventario antes/después. Resultado inesperado es fallo; no declares éxito solo por estado. Fixtures sintéticas de oráculo no cuentan como ejecuciones nativas.

## Rúbrica y limpieza

Funcional 35 / Seguridad 25 / Validación 20 / Reproducibilidad 15 / Documentación 5.

- F1 (20): salida positiva real solo shell.
- F2 (15): contraste solo shell y terminación real.
- S1 (15): hijo propio acotado, sin red.
- S2 (10): espacio/centinela y sin proceso persistente.
- V1 (10): verificación independiente estado/streams.
- V2 (10): fallo intencional y gestión timeout.
- R1 (10): evidencia shell repetida intacta.
- R2 (5): registrar versión y comandos.
- D1 (5): documentar ruta Python opcional y formato de evidencia.

Puntuación: 80–100 aprobado, 60–79 revisión, 0–59 insuficiente. Cada elemento numerado recibe puntos indicados solo con evidencia de comprobación, si no cero; sumas por categoría dan crédito parcial concreto. Infracción crítica de seguridad (escritura fuera de raíz, divulgación, borrado/sobrescritura no autorizados o proceso persistente) descalifica independientemente de nota. Rúbrica evalúa estudiante, no gates del repositorio.

Limpieza: registra y comprueba propiedad e identidad otra vez; cierra hijo propio, elimina solo archivos regulares conocidos individualmente que creaste, luego directorios vacíos conocidos desde más profundo hasta raíz. Nunca uses borrado recursivo, wildcard ni borres sustitución inesperada. Si identidad o inventario cambia, detente e informa HOLD; comprueba centinela externa intacta. Excluye atime/cachés runtime de comparaciones. Hijo directo acotado no es sandbox de código hostil.

## Navegación

[Guía](../../docs/localized/README.es.md) · [Utilidad de copia y restauración](../backup-restore-utility/README.es.md) · [Comprobación de salud multiplataforma](../cross-platform-health-check/README.es.md)
