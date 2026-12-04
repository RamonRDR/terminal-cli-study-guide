# Idempotencia y simulación

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Diseñar operaciones repetibles y anticipar efectos

## Prerrequisitos

[Registros y observabilidad](../logging/README.es.md)

## Conceptos

Una operación idempotente alcanza estado previsto; repetirla desde ese estado no añade cambio indebido. Dry run anticipa efectos sin aplicarlos. Existencia sola no establece contenido correcto ni propiedad. Prefiera crear si falta para fixture fija de entrenamiento, rechace estado conflictivo y compruebe bytes previstos antes de declarar ausencia de cambio.

## Ejemplos

Use un espacio de entrenamiento nuevo, vacío y privado y un shell dedicado sin elevación. Compruebe ruta absoluta, todos los padres e intérprete confiable. Guarde solo el ejemplo fijo como script nuevo regular de enlace único (ASCII, LF para POSIX, CRLF para CMD). Ejecute en el intérprete correspondiente verificado, en proceso separado no interactivo sin perfiles personales ni AutoRun; espere y compruebe el estado inmediatamente. No cambie la política de ejecución; si fallan precondiciones, solo lea. Ejemplos didácticos, no evidencia nativa M05. Consulte [especificación M05](../../../docs/specs/shell-scripting-automation/README.es.md). [Espacio seguro](../../m00/safe-workspace/README.es.md) · [Entorno desechable](../../m03/environment/README.es.md)

Los scripts siguientes modelan solo la decisión: estado es observación ficticia fija, no inspección del filesystem. Empiece con absent y modo dry. En copias nuevas separadas cambie modo a apply y luego estado a ready; esto simula transiciones sin escribir fixture. Conflicto debe rechazar incluso en modo dry. El ejercicio real de crear si falta abajo usa editor y estado manual verificado, no estos scripts como guardas de filesystem.

Bash / Zsh:

```bash
state=absent
mode=dry
if [ "$state" = ready ]; then
  printf '%s\n' unchanged
elif [ "$state" != absent ]; then
  printf '%s\n' conflict >&2; exit 2
elif [ "$mode" = dry ]; then
  printf '%s\n' would-create
else
  printf '%s\n' plan-create
fi
exit 0
```

CMD:

```batch
@echo off
setlocal DisableDelayedExpansion
set "state=absent"
set "mode=dry"
if "%state%"=="ready" goto unchanged
if not "%state%"=="absent" goto conflict
if "%mode%"=="dry" (echo would-create) else (echo plan-create)
exit /b 0
:unchanged
echo unchanged
exit /b 0
:conflict
>&2 echo conflict
exit /b 2
```

PowerShell 5.1 / 7:

```powershell
$state = 'absent'
$mode = 'dry'
if ($state -ceq 'ready') { Write-Output 'unchanged' }
elseif ($state -cne 'absent') {
    [Console]::Error.WriteLine('conflict'); exit 2
} elseif ($mode -ceq 'dry') { Write-Output 'would-create' }
else { Write-Output 'plan-create' }
exit 0
```

## Resultados esperados

Absent/dry emite `would-create`; absent/apply emite `plan-create`; ready emite `unchanged`; los tres salen cero. Conflicto emite `conflict` en stderr y sale 2. Ninguna invocación del modelo cambia archivos. En actividad manual separada, primera aplicación crea exactamente un archivo y segunda no hace nada.

## Errores comunes

Vista previa que crea archivos no es dry run. No sobrescriba contenido existente, añada en cada ejecución, confíe en variable de modelo como evidencia real ni trate toda ruta existente como éxito. No prometa seguridad atómica de comprobaciones manuales.

## Seguridad

Para actividad separada use solo espacio nuevo privado verificado sin escritores concurrentes. Compruebe todos los padres, ausencia de destino fijo (incluidos enlaces rotos), propiedad regular de enlace único tras creación y bytes exactos. Rechace enlaces, reparse points, rutas/contenido inesperados y estado incierto; no sobrescriba, mueva ni borre. Si no puede comprobar, haga solo ejercicio en papel. Limpie solo fixture y script propios verificados, nunca recursivamente.

## Actividad guiada

En espacio separado vacío verificado, elija `note.txt` fijo y bytes ASCII `ready` sin salto final. Registre inventario y compruebe destino ausente. Dry run: registre would-create sin abrir editor ni escribir; compare inventario. Aplique una vez: cree solo destino ausente con editor capaz de guardar bytes exactos, compruebe identidad regular de enlace único y bytes según lecciones previas de filesystem. Registre inventario. Repita: vuelva a comprobar misma identidad y bytes; si correctos, registre unchanged sin escribir. Si difieren, deténgase sin mutar. Compare tres snapshots; limpie solo fixture conocida verificada. Demostración manual; S4 futuro probará efectos nativos por separado.

## Resumen

Simule sin mutar; aplique solo al estado esperado verificado y repita sin escrituras innecesarias.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Registros y observabilidad](../logging/README.es.md) · [Siguiente: Conceptos de programación de tareas](../scheduling/README.es.md)
