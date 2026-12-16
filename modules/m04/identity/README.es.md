# Identidad y mínimo privilegio

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Inspeccionar identidad sin exigir elevación administrativa

## Prerrequisitos

[Permisos y acceso](../permissions/README.es.md)

## Conceptos

Autenticación establece identidad; autorización evalúa acciones permitidas. IDs efectivos usuario/grupo POSIX pueden diferir de reales; tokens Windows y grupos no equivalen a elevación efectiva. Mínimo privilegio usa solo permisos necesarios a tarea.

## Ejemplos

Preparación de cada actividad real: siga las lecciones de [espacio seguro](../../m00/safe-workspace/README.es.md) y [entorno desechable](../../m03/environment/README.es.md) en directorio nuevo, vacío, regular y comprobado y cuenta/sesión dedicada de entrenamiento sin elevación ni secretos reales. Compruebe ubicación absoluta y cada componente de ruta, use solo ejecutables de sistema confiables resueltos a rutas absolutas verificadas y pare si un comando falla inesperadamente. No reutilice laboratorio anterior ni cargue perfiles personales. Sin estas condiciones, haga solo la actividad ficticia. Son ejemplos didácticos, no evidencia M04 probada. Casos fijos representativos y separados en Linux Bash, macOS Bash/Zsh, Windows CMD y PowerShell 5.1/7 se verificaron en el CI de Sprint 06 (106 de 108 slots nativos; los dos slots de job de PowerShell 5.1 siguen siendo solo ilustrativos), según registra la [especificación M04](../../../docs/specs/processes-permissions/README.es.md); Git Bash, WSL, emuladores y job control interactivo no están certificados.

Linux Bash/macOS Bash o Zsh: `id -u` y `id -g` inspeccionan privadamente identidades numéricas efectivas; `id` puede incluir nombres grupos, solo ilustrativo. Compruebe UID distinto de cero antes de seguir; compare con cuenta entrenamiento, no UID fijo. CMD: `whoami` localmente en cuenta dedicada; `whoami /groups` ilustra grupos pero no prueba elevación y salida cruda no forma parte de actividad.

PowerShell 5.1/7: `[System.Security.Principal.WindowsIdentity]::GetCurrent()` representa identidad actual; no imprima objeto. Use `([System.Security.Principal.WindowsPrincipal]::new([System.Security.Principal.WindowsIdentity]::GetCurrent())).IsInRole([System.Security.Principal.WindowsBuiltInRole]::Administrator)` para inspeccionar pertenencia a rol administrador del principal actual como booleano, no enumerar SIDs. Es comprobación de rol Windows, no evaluación completa de política. Si True o estado no elevado no establecido, pare práctica real. Alumno CMD necesita comprobar por separado sesión no elevada con controles confiables de cuenta/sesión; whoami solo no puede.

Identidades ficticias: cuenta A UID efectivo 1001, no elevada; B UID efectivo 0; token Windows C administrador false, D true. Ejemplos, no valores de máquina.

## Resultados esperados

Identidad puede inspeccionarse sin elevación. UID root 0 POSIX es condición de parada. Pertenencia a rol Windows es indicador; false no prueba todos permisos restringidos. Informe solo coincidencia cuenta entrenamiento y condición no elevada verificada o desconocida.

## Errores comunes

No confunda login con autorización efectiva, pertenencia cuenta con token elevado ni inspeccione todos tokens. No suponga admin necesario para leer archivo simple.

## Seguridad

Sin sudo, runas, iniciar admin, suplantación, cambios cuentas/grupos ni credenciales reales. No copie nombres reales, SIDs o grupos en informes. Pare si privilegio/cuenta no verificables; use actividad ficticia.

## Actividad guiada

Para ficticios A, B, C, D decida seguir, parar o exigir más evidencia, explicando identidad frente a autorización. Si sesión real verificada, registre solo identity-match y resultado comprobación privilegio.

## Resumen

Sepa qué identidad actúa, compruebe solo privilegios necesarios, nunca eleve solo para hacer ejercicio pasar.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Permisos y acceso](../permissions/README.es.md) · [Siguiente: Información del sistema y recursos](../system-info/README.es.md)
