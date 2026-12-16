# Descubrimiento de herramientas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Identificar versiones instaladas y requisitos de ejecución

## Prerrequisitos

[Automatización portable](../../m05/portable-automation/README.es.md)

## Conceptos

El descubrimiento separa nombre de comando, alias/función del shell, ruta del ejecutable y versión. El orden de PATH y la búsqueda en directorio actual pueden cambiar la resolución. Una versión sola no demuestra identidad ni compatibilidad; compare la aplicación resuelta con la instalación confiable antes de invocar. Una herramienta ausente es diagnóstico esperado, no motivo para instalar automáticamente.

## Ejemplos

Descubrimiento solo manual: use shell dedicado sin elevación en espacio privado verificado con PATH restringido confiable. Bash/Zsh usan command -v; CMD usa where.exe confiable del sistema con búsqueda solo en PATH; PowerShell usa Get-Command limitado a aplicaciones. Los nombres conocidos y ficticios ausentes son fijos; no ejecute resultados de búsqueda. Inspeccione la ubicación confiable en privado antes de invocar. Si raíz del sistema o herramienta de búsqueda no se verifica, solo lea.

[Especificación M06](../../../docs/specs/developer-tools-professional-cli/README.es.md) · [Espacio seguro](../../m00/safe-workspace/README.es.md) · [Entorno desechable](../../m03/environment/README.es.md)

```bash
command -v sh
printf 'lookup=%s\n' "$?"
command -v m06_demo_missing_4821
printf 'missing=%s\n' "$?"
```

En CMD, antes del comando observado, ejecuta `set "ERRORLEVEL="` para que ninguna variable de entorno heredada llamada ERRORLEVEL oculte el valor dinámico; `%ERRORLEVEL%` se expande al último código de salida solo mientras las command extensions estén habilitadas (predeterminado; no inicies CMD con `/e:off`).

```batch
set "ERRORLEVEL="
"%SystemRoot%\System32\where.exe" $PATH:cmd.exe
echo lookup=%ERRORLEVEL%
"%SystemRoot%\System32\where.exe" $PATH:m06_demo_missing_4821.exe
echo missing=%ERRORLEVEL%
```

```powershell
$tool = Get-Command -Name cmd.exe -CommandType Application -ErrorAction SilentlyContinue
if ($tool) { $tool.Source } else { 'missing' }
$missing = Get-Command -Name m06_demo_missing_4821.exe -CommandType Application -ErrorAction SilentlyContinue
if ($missing) { 'unexpected' } else { 'missing' }
```

## Resultados esperados

La herramienta conocida debe resolver a ubicación confiable esperada; el nombre ficticio ausente no debe resolver. Bash/Zsh y CMD reportan cero en búsqueda correcta y no cero en ausencia; PowerShell reporta marcador explícito missing, no código de salida de proceso nativo. Rutas varían y no se copian a registros compartidos. S1 comprobará identidad y ausencia representativas en QA, con sondas de versión separadas.

## Errores comunes

No suponga alias como ejecutable, elija ciegamente el primero de varios resultados ni interprete estado anterior después de otro comando. CMD where y descubrimiento PowerShell buscan de modo distinto. Resultado inesperado para nombre ficticio exige detenerse.

## Seguridad

Inspeccione PATH solo localmente; nunca publique rutas privadas ni volcados del entorno. No ejecute desconocidos, altere PATH globalmente, instale herramientas, eleve ni ejecute cadenas arbitrarias descubiertas. Verifique ejecutable real y prerrequisitos. Si no disponible, marque sin verificar.

## Actividad guiada

Compare nombres conocido y ausente en shell disponible. Registre familia de shell, categoría de herramienta confiable, encontrado/ausente, estado o marcador explícito y versión solo si herramienta confiable ofrece consulta documentada. Explique diferencia entre búsqueda y ejecución.

## Resumen

Resuelva, verifique y luego invoque solo herramienta conocida confiable. Evidencia de descubrimiento es específica del entorno.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Siguiente: Organización del workspace](../workspace-layout/README.es.md)
