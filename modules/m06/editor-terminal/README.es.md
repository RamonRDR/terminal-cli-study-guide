# Terminal integrado al editor

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Identificar perfil y directorio del terminal integrado

## Prerrequisitos

[Organización del workspace](../workspace-layout/README.es.md)

## Conceptos

Terminal integrado aloja un shell en editor. Editor, interfaz terminal, shell y directorio actual son capas distintas; dos pestañas pueden tener entornos y perfiles distintos. VS Code y Windows Terminal son interfaces opcionales, no certificaciones adicionales de shell.

## Ejemplos

Manual/documental: si editor confiable ya disponible, abra solo carpeta privada desechable verificada, inspeccione perfil terminal y abra sesión dedicada sin cambios de inicio personal. Si no, use shell independiente existente. Lea indicadores cwd y versión correspondientes; variables Bash/Zsh indican shell activo correspondiente solo al interpretarse en él. Sin automatización GUI ni cambios de configuración.

[Especificación M06](../../../docs/specs/developer-tools-professional-cli/README.es.md) · [Espacio seguro](../../m00/safe-workspace/README.es.md) · [Entorno desechable](../../m03/environment/README.es.md)

```bash
pwd -P
printf '%s\n' "$BASH_VERSION" "$ZSH_VERSION"
```

```batch
cd
ver
```

```powershell
Get-Location
$PSVersionTable.PSVersion
```

## Resultados esperados

Cwd mostrado coincide con espacio previsto tras comprobación privada. Variable de versión Bash o Zsh puede estar poblada y otra vacía; CMD muestra versión Windows, PowerShell su versión. Registre solo shell/perfil sanitizado y coincidencia cwd. S2 cubre cwd del shell, no GUI del editor.

## Errores comunes

No deduzca shell por título del editor, suponga pestaña nueva heredar cwd de otra ni equipare Windows Terminal con PowerShell. Variable de shell sola no es identidad confiable de ejecutable.

## Seguridad

No abra espacios desconocidos, ejecute tareas/extensiones, altere ajustes personales, instale componentes del editor ni pegue comandos no confiables. Si sesión o inicio incierto, solo lea. Git Bash/WSL y emuladores no homologados.

## Actividad guiada

Compare dos sesiones dedicadas por perfil y cwd sin cambiar configuración global. Sin editor instalado, dibuje cuatro capas y registre evidencia de shell independiente; marque GUI sin verificar.

## Resumen

Identifique shell real y cwd antes del comando de proyecto; integración al editor es opcional.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Organización del workspace](../workspace-layout/README.es.md) · [Siguiente: Contexto de la CLI de Git](../git-cli-context/README.es.md)
