# Estado de salida

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Leer e interpretar estados de salida sin asumir sintaxis idéntica

## Prerrequisitos

[Comillas y escape](../quoting-escaping/README.es.md)

## Conceptos

El estado de salida comunica finalización: programas nativos suelen usar cero para éxito y no cero para otros resultados; el significado exacto depende del programa. Léelo inmediatamente. CMD expone ERRORLEVEL; Bash/Zsh exponen `$?`; PowerShell `$LASTEXITCODE` informa del código del último programa nativo y `$?` es booleano de la última operación. Errores de cmdlets no son intercambiables con códigos nativos.

## Ejemplos

CMD: ejecuta `cmd /d /c exit 7`, luego por separado `echo %ERRORLEVEL%`. PowerShell en Windows: ejecuta `cmd.exe /d /c exit 7`, luego `$LASTEXITCODE`; usa `Write-Output 'ok'` e inspecciona `$?` inmediatamente para un cmdlet exitoso. Bash/Zsh: `(exit 7)`, luego `printf '%s\n' "$?"`. Los paréntesis aíslan la salida del shell interactivo. En CMD, antes del comando observado, ejecuta `set "ERRORLEVEL="` para que ninguna variable de entorno heredada llamada ERRORLEVEL oculte el valor dinámico; `%ERRORLEVEL%` se expande al último código de salida solo mientras las command extensions estén habilitadas (predeterminado; no inicies CMD con `/e:off`).

Los ejemplos son expectativas didácticas, no afirmaciones generales de compatibilidad. Consulta el [alcance de evidencia](../../../docs/specs/getting-started/README.es.md); solo se prueban casos fijos de los runners.

## Resultados esperados

El estado nativo/hijo debe ser 7; Write-Output exitoso da True para `$?`. No deduzcas una causa concreta solo de 7. Ejecuta comandos en líneas separadas.

## Errores comunes

Ejecutar otro comando antes de leer el estado puede sobrescribirlo. `$?` de PowerShell no es el entero de Bash. En CMD, expansión porcentual en una línea compuesta puede ocurrir demasiado pronto.

## Seguridad

Cierra solo un proceso hijo/subshell como se muestra; no cierres el shell interactivo por accidente. No uses estado para repetir ciegamente una operación destructiva.

## Actividad guiada

Ejecuta el ejemplo de salida de hijo con 0 y 7; registra el estado inmediato y explica qué puede o no deducirse.

## Resumen

Comprueba estado inmediatamente, distingue códigos nativos de indicadores propios del shell y consulta documentación del comando.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Comillas y escape](../quoting-escaping/README.es.md) · [Siguiente: Entorno seguro de práctica](../safe-workspace/README.es.md)
