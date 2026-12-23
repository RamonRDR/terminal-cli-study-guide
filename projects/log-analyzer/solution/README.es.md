# Log Analyzer: solución de referencia

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Cómo usar esta página

Termina primero tu versión. Esta es una respuesta completa, no la única: compara qué comprueba y qué deja intacto, no las palabras. Valida todo el log antes de aceptar cualquier recuento.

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

Con los cuatro registros de la fixture, cada ejecución devuelve estado 0 y este resumen:

```text
INFO=2
WARN=1
ERROR=1
```

Cada rechazo devuelve estado 2, no imprime resumen y deja events.log intacto:

| Mensaje | Causa |
| --- | --- |
| `error=syntax` | Un registro fuera de la gramática: nivel desconocido, separador de más, letra mayúscula, línea en blanco o sin salto de línea final |
| `error=semantic` | Registros válidos, pero los recuentos no son 2, 1 y 1 |
| `error=input` | events.log no existe o no es un archivo regular |

El estado 9 indica un fallo inesperado, como una escritura denegada. Detente e inspecciona la raíz antes de volver a intentarlo.

## Por qué funciona

- El patrón cubre la línea completa, de principio a fin. Sin las anclas, xINFO|a o INFO|a|b pasarían.
- Sintaxis y significado son comprobaciones separadas. Un log puede estar bien formado y aun así no ser el esperado.
- En CMD, FOR /F omite las líneas en blanco. El script primero pide a FINDSTR /V cualquier línea inválida, y después compara el número de líneas físicas, numeradas por FINDSTR /N, con los registros leídos por FOR /F.
- Los intervalos de FINDSTR pueden seguir el orden del idioma, así que [a-z] puede aceptar mayúsculas. El script enumera las letras una a una.

## Evidencia que entregar

- Shell y versión, comando exacto, estado, stdout y stderr de cada ejecución.
- Los recuentos hechos a mano a partir de los cuatro registros: 2, 1 y 1.
- Un log mal formado y un log válido con recuentos incorrectos, ambos rechazados.
- El hash o los bytes de events.log, iguales antes y después de dos ejecuciones válidas.

## Otras respuestas buenas

- Usar grep -c para cada nivel después de un grep -vE que no encuentra ninguna línea inválida.
- No basta: contar las líneas que contienen INFO. Eso ignora registros mal formados y puede contar la palabra en el campo equivocado.

## Navegación

[Volver al proyecto](../README.es.md)
