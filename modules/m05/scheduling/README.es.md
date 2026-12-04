# Conceptos de programación de tareas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Comparar modelos de programación sin instalar tareas persistentes

## Prerrequisitos

[Idempotencia y simulación](../idempotency/README.es.md)

## Conceptos

La programación separa un disparador de la acción que inicia. Cron suele usar expresiones de calendario; launchd en macOS admite disparadores de calendario o intervalo; el Programador de tareas de Windows usa disparadores y acciones configurados. El tratamiento de ejecuciones perdidas, suspensión, zonas horarias, entorno y solapamiento difiere. Una agenda no prueba que la tarea terminó.

## Ejemplos

Solo documentación: compare informe ficticio a las 08:00 locales en días laborables. Cron usa representación común de cinco campos de calendario, aquí `0 8 * * 1-5` solo como expresión horaria, no entrada instalada. launchd requeriría criterios de calendario para días laborables. El Programador de tareas de Windows usaría disparador semanal con días seleccionados y acción configurada. Son comparaciones conceptuales, no instrucciones de instalación. Bash, Zsh, CMD y PowerShell pueden suministrar acciones de script adecuadas a su entorno; el shell no es el programador. En los tres modelos describa directorio de trabajo explícito, intérprete confiable, cuenta permitida, duración finita, registros sanitizados y política para ejecuciones perdidas o solapamiento. No se invoca programador real.

[especificación M05](../../../docs/specs/shell-scripting-automation/README.es.md)

## Resultados esperados

Agenda escrita y tabla de decisión, no tarea en ejecución. Si ejecución del lunes falla, estado no cero y evento fijo quedan en tabla ficticia; si hay solapamiento, política propuesta evita escrituras simultáneas. Sin afirmar comportamiento real del programador ni verificación nativa.

## Errores comunes

No suponga que tarea programada hereda entorno interactivo, ejecuta tras cada disparador perdido o tiene mismos privilegios. No suponga comportamiento idéntico de zona horaria y horario de verano. Disparador concluido no es script exitoso.

## Seguridad

No instale ni modifique entradas cron, agentes launchd, tareas programadas, servicios ni jobs persistentes. No ejecute comandos de programación, use credenciales reales ni eleve. Mantenga actividad íntegramente en papel con horarios y resultados ficticios; sin mutaciones de filesystem ni sistema.

## Actividad guiada

Dibuje calendario semanal y describa tres resultados hipotéticos: conclusión normal, disparador perdido durante suspensión y ejecución anterior aún activa. Para cada uno indique política prevista, evidencia y si debe repetirse informe. Compare tres modelos sin instalar nada.

## Resumen

Diseñe acción, disparador y política de fallos por separado; programación es solo documental en M05.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Idempotencia y simulación](../idempotency/README.es.md) · [Siguiente: Automatización portable](../portable-automation/README.es.md)
