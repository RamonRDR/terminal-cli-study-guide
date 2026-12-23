# File Inventory Reporter: solución de referencia

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Cómo usar esta página

Termina primero tu versión. Esta es una respuesta completa, no la única: compara qué comprueba y qué deja intacto, no las palabras. Muestra el informe solo cuando todo el inventario es correcto.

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

Con los dos archivos de la fixture, cada ejecución devuelve estado 0 y este informe:

```text
data/a.txt|1
data/demo report.txt|3
count=2
```

Una entrada de más, oculta o ausente, un directorio u otro tamaño devuelve estado 2, ningún informe y `error=unexpected-inventory`. El directorio data queda intacto.

El estado 9 indica un fallo inesperado, como una escritura denegada. Detente e inspecciona la raíz antes de volver a intentarlo.

## Por qué funciona

- Las rutas y los tamaños vienen del disco. Las filas esperadas se escriben aparte y sirven solo para la comparación.
- Las entradas ocultas cuentan. Un * simple en Bash, o DIR sin /a en CMD, no las vería y el informe parecería correcto.
- Los nombres nunca se dividen en el espacio: comillas en Bash y Zsh, delims= en CMD, -LiteralPath en PowerShell.
- El orden no depende del idioma del sistema: LC_ALL=C en Bash y Zsh, orden ordinal en PowerShell. DIR /on en CMD basta para estos dos nombres fijos, no para cualquier conjunto.

## Evidencia que entregar

- Shell y versión, comando exacto, estado, stdout y stderr de cada ejecución.
- El tamaño de cada archivo medido con otro comando, como ls -l o dir.
- Los dos informes de la raíz válida, idénticos, y data intacto entre ellos.
- Un rechazo para cada contraste: extra.txt, un archivo ausente y un tamaño incorrecto.

## Otras respuestas buenas

- Un informe guardado en un archivo fuera de data, en lugar de stdout.
- Un mensaje específico para cada rechazo, siempre que no se acepte ningún informe.
- No basta: imprimir las tres líneas esperadas tras comprobar solo que los archivos existen.

## Navegación

[Volver al proyecto](../README.es.md)
