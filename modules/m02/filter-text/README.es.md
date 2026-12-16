# Filtrado de texto

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Seleccionar líneas u objetos con patrones adecuados

## Prerrequisitos

[Lectura de texto](../read-text/README.es.md)

## Conceptos

Coincidencia literal y regex difieren; línea completa excluye registros más largos. Mayúsculas y dialectos varían. Select-String emite MatchInfo; Where-Object filtra por predicado.

## Ejemplos

Usa laboratorio M00 nuevo, comprobado y desechable, sin enlaces/uniones ni salidas existentes. Crea records.txt con beta, alpha, beta, gamma, una palabra por línea, salto final, UTF-8 sin BOM y finales de línea nativos. Ejemplos didácticos; solo casos fijos del [alcance de evidencias M02](../../../docs/specs/pipelines-redirection-text/README.es.md) se prueban en CI. Sin certificación de Git Bash, WSL ni emuladores.

POSIX: `grep -Fx beta records.txt`; `grep -Fx absent records.txt`. CMD: `findstr /x /l /c:"beta" records.txt`; repite con absent. PowerShell: `Get-Content -LiteralPath records.txt | Where-Object { $_ -ceq 'beta' }`; repite con absent. Opcional `Select-String -LiteralPath records.txt -SimpleMatch -Pattern 'beta' | ForEach-Object { $_.Line }`.

Crea contrast.txt separado con estas 13 líneas en orden (misma codificación y finales de línea):

```text
beta
alpha
beta
gamma
Beta
betamax
prebeta
a.*
aZ
za
betabeta
Alpha
a.*
```

POSIX: `grep -Fx beta contrast.txt`; `grep -F beta contrast.txt`; `grep -Fix beta contrast.txt`; `grep -Fx 'a.*' contrast.txt`; `grep -Ex 'a.*' contrast.txt`; `grep -Fx bet contrast.txt`; `grep -E 'a.*' contrast.txt`; `grep -F bet contrast.txt`.

CMD: `findstr /x /l /c:"beta" contrast.txt`; `findstr /l /c:"beta" contrast.txt`; `findstr /i /x /l /c:"beta" contrast.txt`; `findstr /x /l /c:"a.*" contrast.txt`; `findstr /x /r /c:"a.*" contrast.txt`; `findstr /x /l /c:"bet" contrast.txt`; `findstr /r /c:"a.*" contrast.txt`; `findstr /l /c:"bet" contrast.txt`.

PowerShell: `Get-Content -LiteralPath contrast.txt | Where-Object { $_ -ceq 'beta' }`; `Get-Content -LiteralPath contrast.txt | Where-Object { $_ -clike '*beta*' }`; `Get-Content -LiteralPath contrast.txt | Where-Object { $_ -ieq 'beta' }`; `Get-Content -LiteralPath contrast.txt | Where-Object { $_ -ceq 'a.*' }`; `Get-Content -LiteralPath contrast.txt | Where-Object { $_ -cmatch '^a.*$' }`; `Get-Content -LiteralPath contrast.txt | Where-Object { $_ -ceq 'bet' }`; `Get-Content -LiteralPath contrast.txt | Where-Object { $_ -cmatch 'a.*' }`; `Get-Content -LiteralPath contrast.txt | Where-Object { $_ -clike '*bet*' }`.

## Resultados esperados

Dos líneas beta; absent no emite nada. grep/findstr devuelven 1 en esos casos sin coincidencia; el predicado PowerShell tiene éxito sin objetos.

Resultados de contrast.txt en el orden de los comandos: beta exacto → beta, beta; subcadena → beta, beta, betamax, prebeta, betabeta; ignorando mayúsculas y minúsculas → beta, beta, Beta; a.* literal → a.*, a.*; regex de línea completa → alpha, a.*, aZ, a.*; bet exacto → ningún registro; regex sin anclas → las 13 líneas; subcadena bet → los mismos cinco registros de subcadena. Conserva el orden y los duplicados. Inmediatamente después de cada filtro (antes de cualquier otro comando), consulta `echo $?` en Bash/Zsh, `echo %ERRORLEVEL%` en CMD (en un comando separado, fuera de un bloque compuesto) o `$?` para el pipeline de cmdlets de PowerShell. Los comandos nativos grep/findstr devuelven 0 si hay coincidencias y 1 en estos ejemplos sin coincidencia; PowerShell devuelve True en el pipeline vacío exitoso. `$LASTEXITCODE` de un comando nativo no es el estado del pipeline de cmdlets. En CMD, antes del comando observado, ejecuta `set "ERRORLEVEL="` para que ninguna variable de entorno heredada llamada ERRORLEVEL oculte el valor dinámico; `%ERRORLEVEL%` se expande al último código de salida solo mientras las command extensions estén habilitadas (predeterminado; no inicies CMD con `/e:off`).

## Errores comunes

Subcadena no es línea completa; Select-String ignora mayúsculas por defecto.

## Seguridad

Comprueba ubicación absoluta, archivos normales y destinos ausentes antes de crear. Nunca redirijas a entrada, sistema o archivos personales; sin elevación. Conserva origen y centinela separado.

## Actividad guiada

Predice cada resultado ordenado antes de ejecutar; compara exacto y subcadena, mayúsculas, literal y regex, anclado y sin anclas, bet exacto y subcadena bet. Explica por qué cambiar una opción altera la salida sin modificar el archivo.

## Resumen

Elige semántica deliberadamente; conserva duplicados.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Lectura de texto](../read-text/README.es.md) · [Siguiente: Ordenación y transformación](../transform-text/README.es.md)
