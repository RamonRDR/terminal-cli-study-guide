# Workspace Builder: solución de referencia

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Cómo usar esta página

Termina primero tu versión. Esta es una respuesta completa, no la única: compara qué comprueba y qué deja intacto, no las palabras. Crea el workspace solo en una raíz vacía.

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
| Raíz vacía | 0 | `created` | Los tres directorios y el archivo READY |
| El workspace exacto ya existe | 0 | `unchanged` | Intacta |
| Cualquier otra cosa: output es un archivo, falta un directorio, hay una entrada de más u otros bytes | 2 | `error=conflict` | Intacta |

El estado 9 indica un fallo inesperado, como una escritura denegada. Detente e inspecciona la raíz antes de volver a intentarlo.

## Por qué funciona

- Una sola comprobación, exact_workspace, responde a dos preguntas: si el trabajo ya está hecho y si la creación salió bien. El mensaje de éxito solo sale después de ella.
- Una raíz que no está vacía ni es exacta es un conflicto. El script lo decide antes de la primera escritura, así que no hay nada que deshacer.
- El archivo se compara por bytes. Un READY con salto de línea final tiene seis bytes y se rechaza.
- La creación rechaza un archivo existente: noclobber en Bash y Zsh, CreateNew en PowerShell. CMD no tiene equivalente, así que depende de la comprobación de la raíz vacía y de un único escritor.

## Evidencia que entregar

- Shell y versión, comando exacto, estado, stdout y stderr de cada ejecución.
- Inventario con tipos, tamaños y horas de modificación antes de la primera ejecución, después de ella y después de la repetición. Los dos últimos son iguales.
- En la raíz en conflicto, output sigue con los cuatro bytes KEEP y no existe otra entrada.
- La centinela externa, igual antes y después.

## Otras respuestas buenas

- Otro mensaje u otros nombres para las funciones, con los mismos tres estados.
- No basta: mkdir -p seguido de una escritura. Parece repetible, pero acepta un árbol parcial y reescribe el archivo.

## Navegación

[Volver al proyecto](../README.es.md)
