# Resilient Automation Pipeline: solución de referencia

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Cómo usar esta página

Termina primero tu versión. Esta es una respuesta completa, no la única: compara qué comprueba y qué deja intacto, no las palabras. Tiene cuatro etapas: validar, mirar, preparar y publicar.

## La solución

| Shell | Archivo | Comando, desde la raíz |
| --- | --- | --- |
| Bash | [solution.sh](solution.sh) | `bash ../solution.sh` |
| Zsh | [solution.sh](solution.sh) | `zsh ../solution.sh` |
| CMD | [solution.cmd](solution.cmd) | `cmd /d /c ..\solution.cmd` |
| Windows PowerShell 5.1 | [solution.ps1](solution.ps1) | `powershell -NoProfile -File ..\solution.ps1` |
| PowerShell 7 | [solution.ps1](solution.ps1) | `pwsh -NoProfile -File ..\solution.ps1` |

Guarda el script una carpeta por encima de la raíz privada, para que nunca aparezca en el inventario. Si copias a mano el texto de CMD, guárdalo con fin de línea CRLF. No cambies la política de ejecución: si bloquea el script, solo lee el ejemplo. Para inyectar el fallo, añade el argumento inject al comando.

Las pruebas unitarias ejecutan exactamente estos archivos. La CI cubre Bash en Linux, y CMD, PowerShell 5.1 y PowerShell 7 en Windows. Zsh se probó solo en Linux, fuera de la CI. macOS no se verifica.

## Resultados esperados

Después de una ejecución correcta, result.txt tiene una línea:

```text
total=5
```

| Situación | Estado | Salida | Raíz después |
| --- | --- | --- | --- |
| Entrada válida, sin resultado | 0 | `published` | result.txt es nuevo, sin stage.txt |
| Repetición | 0 | `unchanged` | Intacta |
| inject, con o sin resultado anterior | 7 | `error=injected` | Intacta, sin stage.txt |
| Registro mal formado, ID repetido, tercer registro o registro en blanco, sin salto de línea final | 2 | `error=input` | Intacta |
| Registros válidos con otro total | 2 | `error=total` | Intacta |
| result.txt tiene otro contenido | 2 | `error=result-conflict` | Intacta |
| stage.txt ya existe | 2 | `error=stage-exists` | Intacta |
| Argumento desconocido | 2 | `error=mode` | Intacta |

En CMD las líneas de entrada y el resultado terminan con CRLF. En los otros shells el resultado termina con LF. No mezcles shells en la misma raíz.

El estado 9 indica un fallo inesperado, como una escritura denegada. Detente e inspecciona la raíz antes de volver a intentarlo.

## Por qué funciona

- result.txt nunca tiene contenido parcial. El trabajo ocurre en stage.txt, y el cambio de nombre solo llega después de releer y comparar los bytes preparados.
- El total se calcula a partir de la entrada, y el registro esperado se escribe aparte. Si la suma fuera incorrecta, la comparación lo detectaría.
- En CMD, SET /P lee solo la primera línea y FOR /F omite las líneas en blanco. El script compara el SHA-256 del registro, así que una línea de más no pasa inadvertida.
- La repetición sigue validando la entrada y el resultado anterior. Solo omite la escritura.
- El script elimina stage.txt solo si esta ejecución lo creó. Un archivo que ya estaba allí puede ser evidencia de otro fallo, así que se detiene.

## Evidencia que entregar

- Shell y versión, comando exacto, estado, stdout y stderr de cada ejecución.
- Una línea para cada fase: entrada válida, total calculado, preparación verificada, resultado publicado.
- Bytes y hora de modificación de result.txt, iguales después de la repetición y después del fallo inyectado.
- orders.txt intacto en todas las raíces, y la centinela externa también.
- El límite: esto protege contra fallos en mitad de la ejecución, no contra otro programa que escriba en la misma raíz.

## Otras respuestas buenas

- Un trap en Bash o Zsh que elimina el stage.txt propio en cualquier salida.
- Un log separado de las fases, fuera de la raíz.
- No basta: escribir directamente en result.txt y borrarlo si falla. Un buen resultado anterior se perdería.

## Navegación

[Volver al proyecto](../README.es.md)
