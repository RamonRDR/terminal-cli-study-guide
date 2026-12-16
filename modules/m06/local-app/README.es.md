# Ciclo de aplicación local

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Planificar inicio, comprobación y parada de una aplicación local desechable

## Prerrequisitos

[Contexto de CLI de runtimes](../runtime-cli/README.es.md)

## Conceptos

Ciclo local incluye preparación, inicio, disponibilidad, comprobación, parada cooperativa, salida confirmada y limpieza. Existencia de proceso no es disponibilidad, solicitar stop no prueba salida y PID solo no identifica proceso propio. Script de shell finito en foreground ilustra ciclo simple sin Python.

## Ejemplos

Alternativa manual al estudiante sin Python: en espacio privado verificado y shell dedicado confiable, script fijo foreground correspondiente emite tres marcadores estado/resultado y retorna naturalmente. Es demostración de secuencia finita, no aplicación background independiente ni comprobación externa de disponibilidad. Guarde como script ASCII regular propio nuevo con LF para POSIX/PowerShell y CRLF para CMD solo si precondiciones M05 satisfechas; invoque intérprete verificado sin cambios de política, registre estado final; si no solo lea. Sin trabajos background ni red.

[Especificación M06](../../../docs/specs/developer-tools-professional-cli/README.es.md) · [Espacio seguro](../../m00/safe-workspace/README.es.md) · [Entorno desechable](../../m03/environment/README.es.md)

```bash
printf '%s\n' 'state=ready'
printf '%s\n' 'result=ok'
printf '%s\n' 'state=stopped'
```

```batch
@echo off
echo state=ready
echo result=ok
echo state=stopped
```

```powershell
Write-Output 'state=ready'
Write-Output 'result=ok'
Write-Output 'state=stopped'
```

## Resultados esperados

Tres líneas lógicas state=ready, result=ok, state=stopped y conclusión exitosa en ejemplo fijo foreground. Marcadores solos no son evidencia externa de proceso. El harness S3 separado, homologado en el CI de Sprint 08, usó hijo directo propio retenido, identidad/disponibilidad, check nativo shell, parada cooperativa, salida/estado reales, timeout y limpieza; supervisión harness distinta de observación nativa. Sin seis gestores nativos independientes.

## Errores comunes

No use espera fija como prueba de disponibilidad, confunda marcador stop impreso con salida confirmada ni detenga procesos por nombre/PID antiguo. Ejemplo foreground no afirma gestión de servicios ni control background.

## Seguridad

Solo hijo directo propio desechable; nunca mate procesos ajenos, abra puertos de escucha, inicie servicios persistentes ni exija elevación. Confirme propiedad/identidad antes de stop; si incierto detenga ejercicio, no proceso arbitrario. Limpieza QA acotada no es sandbox de código hostil.

## Actividad guiada

Dibuje estados ausente, iniciando, listo, deteniendo, finalizado. Para cada indique observación distinta, timeout y respuesta segura al fallo. Compare marcadores foreground con la evidencia S3 supervisada más fuerte, homologada por separado; este fragmento exacto no fue ejecutado por CI. Sin instalar Python.

## Resumen

Inicie, observe disponibilidad, detenga cooperativamente, confirme salida y limpie solo estado propio; marcadores solos no prueban salida.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Contexto de CLI de runtimes](../runtime-cli/README.es.md) · [Siguiente: Datos estructurados en la CLI](../structured-data/README.es.md)
