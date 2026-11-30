# Configuración del terminal

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Abrir e identificar terminales locales incluidos VS Code y Windows Terminal

## Prerrequisitos

[Elección del shell](../shell-selection/README.es.md)

## Conceptos

En Windows, abre Símbolo del sistema o PowerShell desde Inicio, o selecciona un perfil instalado en Windows Terminal. En Linux usa la aplicación de terminal de la distribución; en macOS abre Terminal. En VS Code, Terminal > Nuevo terminal abre la terminal integrada; el selector permite elegir shells instalados. Un perfil define opciones de inicio, no un lenguaje nuevo. Una terminal nueva puede comenzar en el directorio del proyecto.

## Ejemplos

CMD: `cd` muestra el directorio actual, `cls` limpia la pantalla. PowerShell: `Get-Location`, `Clear-Host`. Bash/Zsh: `pwd`, `clear` (requiere terminal y TERM adecuados). Usa las consultas de versión de la lección anterior.

Los ejemplos son expectativas didácticas, no afirmaciones generales de compatibilidad. Consulta el [alcance de evidencia](../../../docs/specs/getting-started/README.es.md); solo se prueban casos fijos de los runners.

## Resultados esperados

La ubicación es una ruta; limpiar pantalla cambia la visualización, no los archivos ni el historial. Las terminales de IDE pueden abrirse en el espacio de trabajo en lugar del directorio personal.

## Errores comunes

Usar un perfil equivocado o suponer que el directorio actual es el personal causa confusión. Limpiar la pantalla puede fallar en un entorno no interactivo.

## Seguridad

No modifiques archivos de inicio ni instales extensiones. Evita abrir la terminal como administrador. Comprueba el directorio antes de ejecutar comandos que afecten archivos.

## Actividad guiada

Abre una terminal nativa o integrada, identifica el perfil, muestra la ubicación actual y limpia la pantalla. Confirma que el directorio no cambió.

## Resumen

Configurar la terminal implica seleccionar un perfil conocido y confirmar el shell y la ubicación de trabajo.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Elección del shell](../shell-selection/README.es.md) · [Siguiente: Anatomía de comandos](../command-anatomy/README.es.md)
