# Argumentos y entrada

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Validar argumentos de scripts y tratar entradas ausentes

## Prerrequisitos

[Estructura de scripts](../script-basics/README.es.md)

## Conceptos

Los argumentos son datos posicionales, no código ejecutable. Valide cantidad y valores permitidos antes de usar. POSIX usa `$#` y `$1` entre comillas; CMD usa parámetros batch como `%~1`; PowerShell tiene `$args` y parámetros con nombre. Ausente y vacío pueden diferir; este ejercicio considera ambos inválidos.

## Ejemplos

Use un espacio de entrenamiento nuevo, vacío y privado y un shell dedicado sin elevación. Siga las lecciones de espacio seguro y entorno desechable; compruebe ruta absoluta, todos los padres e intérprete confiable. Guarde solo el script fijo como archivo nuevo regular de enlace único, texto ASCII, LF para POSIX y CRLF para CMD; PowerShell puede usar ASCII con CRLF. Invóquelo con el intérprete confiable correspondiente en proceso separado no interactivo sin perfiles personales ni AutoRun, espere la conclusión y compruebe el estado inmediatamente. No cambie la política de ejecución; si la política o las precondiciones impiden ejecutar, solo lea. Son ejemplos didácticos, no evidencia nativa M05. Las futuras pruebas representativas están en [especificación M05](../../../docs/specs/shell-scripting-automation/README.es.md). [Espacio seguro](../../m00/safe-workspace/README.es.md) · [Entorno desechable](../../m03/environment/README.es.md)

Use un script nuevo `args.sh`, `args.cmd` o `args.ps1`. Ejecute solo con el token fijo `demo`, luego sin argumentos. El ejemplo CMD presupone exactamente esas entradas confiables, no texto arbitrario con metacaracteres ni argumentos adicionales; no es un validador general. POSIX y PowerShell comprueban cantidad y valor.

Bash / Zsh:

```bash
if [ "$#" -ne 1 ] || [ "$1" != demo ]; then
  printf '%s\n' 'invalid input' >&2
  exit 2
fi
printf '%s\n' 'accepted'
exit 0
```

CMD:

```batch
@echo off
setlocal DisableDelayedExpansion
if not "%~1"=="demo" goto invalid
echo accepted
exit /b 0
:invalid
>&2 echo invalid input
exit /b 2
```

PowerShell 5.1 / 7:

```powershell
if ($args.Count -ne 1 -or $args[0] -cne 'demo') {
    [Console]::Error.WriteLine('invalid input')
    exit 2
}
Write-Output 'accepted'
exit 0
```

## Resultados esperados

Con `demo`: accepted en stdout, stderr vacío, estado cero. Ausente: stdout vacío, invalid input en stderr, estado 2. Sin cambios de archivos.

## Errores comunes

No confunda comillas con validación. La expansión porcentual CMD puede reintroducir metacaracteres; no pase cadenas externas o controladas por usuario a este batch. Evite valores predeterminados no verificados e imprimir entrada bruta en errores.

## Seguridad

Nunca ejecute scripts no confiables, interpole datos como comandos, use secretos reales, eleve ni cambie la configuración del sistema. Deténgase ante salida, estado, tipo o ruta inesperados; limpie solo archivos propios verificados, no entradas desconocidas. Las comprobaciones manuales no son atómicas frente a sustitución concurrente hostil.

## Actividad guiada

Haga una tabla de dos filas para entrada fija válida y ausente. Ejecute solo esos casos si se cumplen las precondiciones y compare stdout, stderr y estado.

## Resumen

Valide datos antes de usar; entrada obligatoria ausente es un fallo explícito.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Estructura de scripts](../script-basics/README.es.md) · [Siguiente: Condicionales](../conditions/README.es.md)
