# Elección del shell

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Identificar entornos CMD, Windows PowerShell 5.1, PowerShell 7, Bash y Zsh, distinguiendo Git Bash y WSL como entornos, sin presuponer compatibilidad probada

## Prerrequisitos

[Terminal, shell y CLI](../terminal-concepts/README.es.md)

## Conceptos

CMD es el intérprete tradicional de Windows; Windows PowerShell 5.1 usa .NET Framework, mientras PowerShell 7 usa .NET moderno y es multiplataforma. Bash es común en Linux; Zsh es el shell interactivo predeterminado en instalaciones recientes de macOS. Git Bash ofrece un entorno basado en Bash con herramientas en Windows, no un sistema Linux nativo. WSL ejecuta un entorno Linux en Windows; identifica distribución y shell por separado. Elige el shell requerido por la tarea, no solo la terminal.

## Ejemplos

CMD: `ver` (compilación de Windows, no versión independiente del shell). PowerShell: `$PSVersionTable.PSVersion`. Bash: `bash --version`. Zsh: `zsh --version`. En Git Bash o WSL, identifica primero el entorno y comprueba ejecutable y versión; no deduzcas compatibilidad del nombre.

Los ejemplos son expectativas didácticas, no afirmaciones generales de compatibilidad. Consulta el [alcance de evidencia](../../../docs/specs/getting-started/README.es.md); solo se prueban casos fijos de los runners.

## Resultados esperados

La salida varía. PowerShell 5.1 y 7 pueden coexistir; la versión instalada de Bash puede diferir del shell interactivo. Git Bash/WSL no están certificados por las pruebas smoke nativas.

## Errores comunes

Suponer que CMD entiende cmdlets PowerShell o que todo Bash tiene utilidades GNU causa fallos. Una ruta de shell en el perfil puede estar desactualizada.

## Seguridad

No instales software, cambies el shell predeterminado ni eleves privilegios solo para esta lección. Usa un shell disponible.

## Actividad guiada

Registra SO, aplicación de terminal, shell y versión/compilación. Explica qué shell elegirías para un script PowerShell y otro Bash y por qué.

## Resumen

Elige según sintaxis y herramientas necesarias; registra el entorno real antes de probar compatibilidad.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Terminal, shell y CLI](../terminal-concepts/README.es.md) · [Siguiente: Configuración del terminal](../terminal-setup/README.es.md)
