# Bucles e iteración

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Iterar sobre registros desechables con comportamiento previsible

## Prerrequisitos

[Condicionales](../conditions/README.es.md)

## Conceptos

Los bucles repiten un cuerpo sobre una colección finita o mientras se cumple una condición. Lista fija hace previsibles cantidad y orden. POSIX y CMD iteran palabras aquí; foreach PowerShell itera objetos. Texto o nombres arbitrarios requieren reglas explícitas de análisis, no división accidental por espacios.

## Ejemplos

Use un espacio de entrenamiento nuevo, vacío y privado y un shell dedicado sin elevación. Compruebe ruta absoluta, todos los padres e intérprete confiable. Guarde solo el ejemplo fijo como script nuevo regular de enlace único (ASCII, LF para POSIX, CRLF para CMD). Ejecute en el intérprete correspondiente verificado, en proceso separado no interactivo sin perfiles personales ni AutoRun, espere y compruebe el estado inmediatamente. No cambie la política de ejecución; si falla una precondición, solo lea. Ejemplos didácticos, no evidencia nativa M05. Consulte [especificación M05](../../../docs/specs/shell-scripting-automation/README.es.md). [Espacio seguro](../../m00/safe-workspace/README.es.md) · [Entorno desechable](../../m03/environment/README.es.md)

Itere solo sobre los tres registros ficticios siguientes. Omita el pendiente y emita un evento por registro listo; use literales, no listado de archivos ni entrada externa.

Bash / Zsh:

```bash
for state in ready pending ready; do
  if [ "$state" = ready ]; then
    printf '%s\n' 'process'
  fi
done
exit 0
```

CMD:

```batch
@echo off
setlocal DisableDelayedExpansion
for %%S in (ready pending ready) do if "%%S"=="ready" echo process
exit /b 0
```

PowerShell 5.1 / 7:

```powershell
foreach ($state in @('ready', 'pending', 'ready')) {
    if ($state -ceq 'ready') { Write-Output 'process' }
}
exit 0
```

## Resultados esperados

Tres iteraciones, dos líneas `process`, sin salida para pending, estado cero. Número de líneas de salida no es cantidad de entradas.

## Errores comunes

CMD usa porcentaje doble en variable de bucle batch, no sintaxis interactiva. No dependa de glob para lista fija ni escriba while ilimitado. No ignore fallos dentro del bucle.

## Seguridad

Nunca ejecute scripts no confiables, interpole datos como comandos, use secretos, eleve ni altere configuración del sistema. Deténgase ante estados o rutas inesperados; limpie solo artefactos propios verificados. Las comprobaciones manuales no son atómicas frente a sustitución hostil.

## Actividad guiada

Trace los tres registros en papel. Prediga el resultado si el literal central pasa a ready en copia nueva separada. Compare cantidad recorrida con emitida.

## Resumen

Acote la iteración, defina la rama y compruebe cantidad y orden de resultados.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Condicionales](../conditions/README.es.md) · [Siguiente: Funciones y reutilización](../functions/README.es.md)
