# Rutas y ubicaciones

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Distinguir rutas relativas y absolutas entre plataformas

## Prerrequisitos

[Entorno seguro de práctica](../../m00/safe-workspace/README.es.md)

## Conceptos

Una ruta absoluta comienza en la raíz de un sistema de archivos; una relativa se interpreta desde la ubicación actual. En Windows, una ruta con raíz de unidad como `C:\Users\student\lab` difiere de una relativa a la unidad como `C:lab`. Linux y macOS usan una barra en la raíz, por ejemplo `/home/student/lab` o `/Users/student/lab`. Un punto indica el directorio actual y dos puntos el padre; ninguno garantiza confinamiento. Pon entre comillas las rutas con espacios. PowerShell también tiene proveedores que no son sistemas de archivos; permanece en el sistema de archivos.

## Ejemplos

En una carpeta vacía nueva de práctica M00, inspecciona su ubicación absoluta. Compara un hijo hipotético llamado `notes.txt` con su ruta completa. Estos comandos solo muestran la ubicación.

CMD: `cd`.

Windows PowerShell 5.1 / PowerShell 7: `Get-Location`.

Bash / Zsh: `pwd -P`.

Usa solo un laboratorio M00 nuevo, verificado y desechable con archivos ficticios. Comprueba la ubicación absoluta antes de cada modificación; sin elevación. Los ejemplos son didácticos; solo los casos fijos del [alcance de evidencias M01](../../../docs/specs/filesystem-navigation/README.es.md) se prueban en CI. Git Bash, WSL y emuladores de terminal no están certificados.

## Resultados esperados

La salida indica el directorio absoluto actual; los separadores y las letras de unidad varían. Un nombre relativo por sí solo no identifica un archivo único.

## Errores comunes

Una ruta relativa a la unidad en Windows no tiene raíz de unidad; la expansión de la tilde depende del shell. La sensibilidad a mayúsculas depende del sistema de archivos y la configuración, no solo del SO.

## Seguridad

No adivines una raíz ni confíes en prefijos de texto para decidir si una ruta es segura. Resuelve e inspecciona la ubicación prevista; no atravieses enlaces ni uniones.

## Actividad guiada

Anota la ruta absoluta del laboratorio y luego los nombres relativos de dos hijos ficticios. Explica cómo se resolvería cada uno tras cambiar de directorio.

## Resumen

Las rutas absolutas y relativas expresan puntos de partida distintos; comprueba siempre la ubicación actual.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Siguiente: Navegación en directorios](../navigation/README.es.md)
