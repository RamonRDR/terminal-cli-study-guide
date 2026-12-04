# Automatización portable

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Separar intención lógica de implementación por shell y probar supuestos

## Prerrequisitos

[Conceptos de programación de tareas](../scheduling/README.es.md)

## Conceptos

Automatización portable comparte contrato lógico, no necesariamente sintaxis. Especifique entrada, salida, estado, codificación, efectos y entorno soportado; elija implementación por familia de shell. Bash Linux, Bash/Zsh macOS, CMD, Windows PowerShell 5.1 y PowerShell 7 son contextos nativos planificados, no garantía sobre otras versiones o emuladores.

## Ejemplos

Use espacio nuevo, vacío, privado verificado y shell dedicado sin elevación. Siga precondiciones de espacio seguro y entorno; compruebe todos los componentes de ruta e intérprete absoluto confiable. Guarde script fijo correspondiente como archivo ASCII nuevo regular de enlace único, LF para POSIX y CRLF para CMD. Invoque en proceso separado no interactivo sin perfiles personales ni AutoRun, con argumento único fijo entre comillas `"demo report"`, espere y compruebe estado. No cambie política de ejecución. Si fallan condiciones, solo lea. CMD acepta solo los dos casos fijos de entrenamiento siguientes (literal entre comillas y ausencia de argumento); nunca pase texto arbitrario. Fragmentos didácticos, no evidencia nativa.

[especificación M05](../../../docs/specs/shell-scripting-automation/README.es.md) · [Espacio seguro](../../m00/safe-workspace/README.es.md) · [Entorno desechable](../../m03/environment/README.es.md)

Bash / Zsh:

```bash
if [ "$#" -ne 1 ] || [ "$1" != 'demo report' ]; then
  printf '%s\n' 'invalid input' >&2; exit 2
fi
printf '%s\n' 'report=ready'
exit 0
```

CMD:

```batch
@echo off
setlocal DisableDelayedExpansion
if not "%~1"=="demo report" goto invalid
echo report=ready
exit /b 0
:invalid
>&2 echo invalid input
exit /b 2
```

PowerShell 5.1 / 7:

```powershell
if ($args.Count -ne 1 -or $args[0] -cne 'demo report') {
    [Console]::Error.WriteLine('invalid input'); exit 2
}
Write-Output 'report=ready'
exit 0
```

## Resultados esperados

Para argumento fijo entre comillas: una línea stdout `report=ready`, stderr vacío y estado cero. Sin argumento: stdout vacío, una línea stderr `invalid input` y estado 2. Sin cambio de fixture. Compare líneas lógicas reconociendo LF/CRLF y diferencias entre flujos nativos y objetos; bytes exactos y estado serán comprobados por pruebas representativas posteriores.

## Errores comunes

No copie flags Unix a Windows, suponga aliases equivalentes, descarte stderr ni normalice diferencias significativas de salida. Expansión porcentual CMD no es analizador seguro de entrada arbitraria; versión PowerShell y paso de argumentos nativos pueden diferir. No suponga reglas iguales de inicio o comillas.

## Seguridad

Use solo scripts, entradas fijas e intérpretes confiables; nunca ejecute texto no confiable como comandos, eleve, cambie política, contacte servicios externos ni exponga datos personales. Deténgase si fallan supuestos; limpie solo artefactos propios verificados. No afirme certificación de Git Bash, WSL ni emuladores.

## Actividad guiada

Cree tabla de contrato con dos casos antes de ejecutar. Compare argumento fijo entre comillas y ausente solo en shell confiable disponible. Registre entorno, salida lógica y estado sin rutas privadas; marque otros entornos no verificados. Explique cómo tarea cambia sintaxis pero comparte intención. Consulte plan M05 aprobado para cobertura futura.

## Resumen

Comparta contrato, adapte implementación y compruebe supuestos por entorno.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Conceptos de programación de tareas](../scheduling/README.es.md)
