# Registros y observabilidad

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Registrar eventos útiles sin datos sensibles

## Prerrequisitos

[Gestión de errores](../error-handling/README.es.md)

## Conceptos

Observabilidad responde qué ocurrió, si hubo éxito y qué etapa lógica falló. Evento útil tiene nombre estable, categoría y resultado; horarios o IDs de ejecución pueden ayudar en sistemas reales, pero no deben exponer datos personales. stdout es canal de resultado y stderr puede llevar diagnóstico acotado; mensaje en stderr no es estado de salida.

## Ejemplos

Use un espacio de entrenamiento nuevo, vacío y privado y un shell dedicado sin elevación. Compruebe ruta absoluta, todos los padres e intérprete confiable. Guarde solo el ejemplo fijo como script nuevo regular de enlace único (ASCII, LF para POSIX, CRLF para CMD). Ejecute en el intérprete correspondiente verificado, en proceso separado no interactivo sin perfiles personales ni AutoRun; espere y compruebe el estado inmediatamente. No cambie la política de ejecución; si fallan precondiciones, solo lea. Ejemplos didácticos, no evidencia nativa M05. Consulte [especificación M05](../../../docs/specs/shell-scripting-automation/README.es.md). [Espacio seguro](../../m00/safe-workspace/README.es.md) · [Entorno desechable](../../m03/environment/README.es.md)

La operación ficticia tiene éxito y emite evento fijo en stderr seguido de resultado fijo en stdout. Capture canales por separado si el entorno lo permite; de lo contrario, prediga contenido en papel. Compare con fallo explícito de la lección anterior.

Bash / Zsh:

```bash
printf '%s\n' 'event=completed category=demo' >&2
printf '%s\n' 'ready'
exit 0
```

CMD:

```batch
@echo off
setlocal DisableDelayedExpansion
>&2 echo event=completed category=demo
echo ready
exit /b 0
```

PowerShell 5.1 / 7:

```powershell
[Console]::Error.WriteLine('event=completed category=demo')
Write-Output 'ready'
exit 0
```

## Resultados esperados

stdout contiene `ready`; stderr contiene `event=completed category=demo`; salida cero. Cada canal tiene una línea. Canal diagnóstico no vacío se permite en este contrato específico documentado, no en todo script.

## Errores comunes

No mezcle flujos antes de comprobar sus funciones, vuelque entorno ni registre excepciones brutas. No infiera éxito de evento completed sin estado. Flujos warning, verbose e information de PowerShell no son simplemente idénticos a stderr nativo.

## Seguridad

Use categorías ficticias fijas y registros acotados. Nunca registre credenciales, tokens, rutas brutas, nombres de host/usuario, entorno completo ni entrada arbitraria. Mantenga capturas privadas y limpie solo artefactos propios verificados. Sin servicio externo de registros.

## Actividad guiada

Construya tabla de tres columnas evento, resultado y estado para éxito y fallo anterior. Decida información mínima necesaria al mantenedor sin exponer datos de máquina.

## Resumen

Registre lo necesario, separe resultados y diagnósticos, preserve estado y omita datos sensibles.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Gestión de errores](../error-handling/README.es.md) · [Siguiente: Idempotencia y simulación](../idempotency/README.es.md)
