# Backup & Restore Utility: solución de referencia

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Cómo usar esta página

Termina primero tu versión. Esta es una respuesta completa, no la única: compara qué comprueba y qué deja intacto, no las palabras. Comprueba los tres directorios antes de la primera copia.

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

| Situación | Estado | Salida | Raíz después |
| --- | --- | --- | --- |
| Solo source | 0 | `restored` | source intacto; backup y restored con los mismos dos archivos |
| source y un backup válido | 0 | `restored` | Solo restored es nuevo |
| Los tres directorios, todos válidos | 0 | `already-verified` | Intacta |
| source no es la fixture | 2 | `error=source` | Intacta |
| Backup con ABD en lugar de ABC | 2 | `error=backup` | Intacta, sin el directorio restored |
| restored está ocupado | 2 | `error=restored` | Intacta, KEEP sigue ahí |
| restored existe sin backup | 2 | `error=backup-missing` | Intacta |

El estado 9 indica un fallo inesperado, como una escritura denegada. Detente e inspecciona la raíz antes de volver a intentarlo.

## Por qué funciona

- Un backup solo sirve si puede restaurarse. El backup se verifica antes de cualquier restauración.
- Se comparan los bytes, no los tamaños. ABD tiene el mismo tamaño que ABC, tres bytes.
- Los tres directorios se comparan con la misma fixture. Si cada uno es igual a ella, son iguales entre sí.
- Los archivos se copian por nombre a un directorio que esta ejecución creó. No hay comodines, recursión ni sobrescritura.

## Evidencia que entregar

- Shell y versión, comando exacto, estado, stdout y stderr de cada ejecución.
- Inventario y SHA-256 de los seis archivos. Cada nombre tiene el mismo hash en los tres directorios.
- Horas de modificación iguales antes y después de la repetición.
- Los dos contrastes, cada uno en su propia raíz.
- Qué hacer después del estado 9: conservar source, inspeccionar el directorio incompleto, eliminar solo los archivos que reconoces y ejecutar de nuevo.

## Otras respuestas buenas

- Comparar hashes en lugar de bytes, o comparar cada copia directamente con source.
- Comandos separados de backup y restauración, si la restauración verifica el backup de nuevo.
- No basta: confiar en el estado de cp o copy. Dice que la copia terminó, no que el origen era el esperado.

## Navegación

[Volver al proyecto](../README.es.md)
