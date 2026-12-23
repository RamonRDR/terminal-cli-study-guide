# Cross-Platform Health Check: solución de referencia

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Cómo usar esta página

Termina primero tu versión. Esta es una respuesta completa, no la única: compara qué comprueba y qué deja intacto, no las palabras. La versión en PowerShell comprueba cmd.exe, así que es solo para Windows.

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

Con la fixture, el estado es 0 y el informe tiene cuatro líneas. Las dos primeras dependen de la máquina. Un ejemplo de Linux:

```text
os=linux
shell=bash 5.2.21(1)-release
tool=OK
read=OK
```

En Windows la primera línea es os=windows, y la segunda empieza con shell=cmd o shell=powershell, seguido de la versión. En CMD ese número es la compilación de Windows.

Si health.txt no existe o tiene otros bytes, el estado es 2, no hay informe y stderr tiene `error=read`. Las otras comprobaciones fallan del mismo modo, con os, shell o tool en el mensaje.

El estado 9 indica un fallo inesperado, como una escritura denegada. Detente e inspecciona la raíz antes de volver a intentarlo.

## Por qué funciona

- El informe solo se imprime al final, después de todas las comprobaciones. Un informe parcial no puede confundirse con uno sano.
- El sistema y la versión se observan en la ejecución. El script lee la variable del shell que lo ejecuta, no $SHELL, que indica el shell de inicio de sesión.
- La ruta de la herramienta se compara con el archivo de sistema conocido. Nunca se ejecuta ni se imprime, porque una ruta puede contener el nombre de usuario.
- OK tiene un sentido limitado: esta herramienta se encontró y este archivo se leyó. No dice nada sobre disco, memoria o red.

## Evidencia que entregar

- Shell y versión, comando exacto, estado, stdout y stderr de cada ejecución.
- El sistema y la versión confirmados por otro comando, como uname -s y bash --version, o ver.
- El rechazo sin health.txt y la raíz intacta.
- Una tabla de comparación solo con los sistemas que realmente usaste. Marca los otros como no probados.

## Otras respuestas buenas

- Más detalle en el campo shell, si no tiene ruta, nombre de usuario ni de la máquina.
- Una lista de las comprobaciones que fallaron en lugar de solo la primera, siempre con estado 2.
- No basta: uname -a o systeminfo. Muestran el nombre de la máquina y mucho más de lo que el proyecto permite.

## Navegación

[Volver al proyecto](../README.es.md)
