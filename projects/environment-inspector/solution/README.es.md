# Environment Inspector: solución de referencia

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Cómo usar esta página

Termina primero tu versión. Esta es una respuesta completa, no la única: compara qué comprueba y qué deja intacto, no las palabras. El script solo lee; los comandos de abajo crean el proceso hijo desechable.

## La solución

| Shell | Archivo | Comando, desde la raíz |
| --- | --- | --- |
| Bash | [solution.sh](solution.sh) | `bash ../solution.sh` |
| Zsh | [solution.sh](solution.sh) | `zsh ../solution.sh` |
| CMD | [solution.cmd](solution.cmd) | `cmd /d /c ..\solution.cmd` |
| Windows PowerShell 5.1 | [solution.ps1](solution.ps1) | `powershell -NoProfile -File ..\solution.ps1` |
| PowerShell 7 | [solution.ps1](solution.ps1) | `pwsh -NoProfile -File ..\solution.ps1` |

Guarda el script una carpeta por encima de la raíz privada, para que nunca aparezca en el inventario. Si copias a mano el texto de CMD, guárdalo con fin de línea CRLF. No cambies la política de ejecución: si bloquea el script, solo lee el ejemplo.

Las pruebas unitarias ejecutan exactamente estos archivos. La CI cubre Bash en Linux, y CMD, PowerShell 5.1 y PowerShell 7 en Windows. Zsh se probó solo en Linux, fuera de la CI. macOS no se verifica.

## Resultados esperados

Inicia el hijo con los valores ficticios. En Bash (en Zsh, usa zsh):

```bash
(
    export M07_MODE=demo M07_PRIVATE=DO-NOT-REPORT
    unset M07_REGION
    bash ../solution.sh
)
```

En CMD, guarda estas líneas como run.cmd, junto a solution.cmd, y ejecútalo desde la raíz con cmd /d /c ..\run.cmd:

```bat
@echo off
setlocal
set "M07_MODE=demo"
set "M07_REGION="
set "M07_PRIVATE=DO-NOT-REPORT"
call "%~dp0solution.cmd"
```

En PowerShell, guarda estas líneas como run.ps1, junto a solution.ps1, y ejecútalo desde la raíz con pwsh -NoProfile -File ..\run.ps1 (o powershell):

```powershell
$env:M07_MODE = 'demo'
$env:M07_PRIVATE = 'DO-NOT-REPORT'
if (Test-Path -LiteralPath Env:M07_REGION) { Remove-Item -LiteralPath Env:M07_REGION }
& (Join-Path $PSScriptRoot 'solution.ps1')
exit $LASTEXITCODE
```

Cada ejecución devuelve estado 0 y este informe:

```text
M07_MODE=demo
M07_REGION=ABSENT
```

Sin M07_MODE, o con otro valor en él, el estado es 2, no hay informe y stderr tiene solo `error=mode-missing-or-invalid`. Si M07_REGION existe, la segunda línea es M07_REGION=PRESENT.

## Por qué funciona

- Es una lista de permitidos: el script pide dos nombres. Una lista de todo con las partes privadas eliminadas filtraría el primer nombre en el que nadie pensó.
- Ningún valor inesperado aparece. El único modo que puede imprimirse es demo, y la región solo está presente o ausente. Si alguien pone el valor privado en el nombre equivocado, sigue sin aparecer.
- Bash y Zsh distinguen ausente de vacío con ${NAME+x}. CMD no guarda un valor vacío, así que no hay nada que distinguir.
- En CMD, %NAME% se pega en la línea antes de interpretarla, así que una comilla y un & en el valor podrían ejecutar un comando. !NAME! se lee después, como texto simple.
- Los valores existen solo en el hijo, así que el padre no necesita restaurarse.

## Evidencia que entregar

- Shell y versión, comando exacto, estado, stdout y stderr de cada ejecución.
- Una búsqueda de M07_PRIVATE y de DO-NOT-REPORT en el stdout y el stderr guardados, sin resultados. Después la misma búsqueda en un informe falso que contiene el valor, para probar que encuentra una filtración.
- Para el padre, solo la respuesta presente o ausente para los tres nombres, igual antes y después.
- El informe de un segundo hijo, idéntico al primero.

## Otras respuestas buenas

- Definir la fixture dentro del propio script, si se ejecuta en su propio hijo.
- No basta: env, set sin argumentos o Get-ChildItem Env: con un filtro al final. El volcado completo ya salió del entorno.

## Navegación

[Volver al proyecto](../README.es.md)
