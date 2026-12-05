# Prácticas profesionales de CLI

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Revisar un flujo local por seguridad, claridad y verificación

## Prerrequisitos

[Flujos CLI reproducibles](../reproducibility/README.es.md)

## Conceptos

Práctica profesional CLI combina intención previsible, mínimo privilegio, comprobación explícita y documentación reproducible. Buena revisión distingue efecto previsto de evidencia real y explica tratamiento de fallo. Comando exitoso no autoriza alterar entorno compartido.

## Ejemplos

Lista documental para flujo ficticio solo lectura; bloque es contrato propuesto, no script. Revise identidad de herramienta, cwd, entradas confiables, comillas, resultado exacto esperado, estado explícito de fallo, ejecución acotada y limpieza propia antes de ejecutar comando. Compare con actividades M06 anteriores. Sin instalación ni ejecución obligatoria.

[Especificación M06](../../../docs/specs/developer-tools-professional-cli/README.es.md) · [Espacio seguro](../../m00/safe-workspace/README.es.md) · [Entorno desechable](../../m03/environment/README.es.md)

```text
intent=inspect fictional report
input=demo report.txt
expected=ready
effect=read-only
missing-input=stop
cleanup=owned workspace only
evidence=manual or unverified
```

## Resultados esperados

Revisor identifica fixture propio, efecto solo lectura, resultado esperado, condición de parada y alcance limpieza sin rutas privadas. Evidencia ausente sigue sin verificar. S1–S4 futuros cubren operaciones representativas, no cada herramienta o práctica profesional.

## Errores comunes

No etiquete ejemplo manual como homologado nativamente, trate estado verde como aprobación, oculte fallo, omita limpieza ni suponga un SO/shell probar otro. No mezcle slots planificados con invocaciones reales.

## Seguridad

Use mínimo privilegio y alcance explícito; sin elevación, código arbitrario, red externa, credenciales reales, cambios globales, borrado amplio ni servicios persistentes. Escale estado inseguro/desconocido en vez de improvisar. Mantenga límites aprobados y contextos sin verificar visibles.

## Actividad guiada

Revise contrato propuesto con cinco preguntas: herramienta confiable, espacio correcto, salida/estado esperado explícito, fallo y limpieza, clase de evidencia. Marque cada como verificado, manual/documental o sin verificar, con razón. Explique por qué cambio de entrada o identidad exige nueva comprobación. No afirme ejecución real si solo lectura.

## Resumen

Trabajo profesional CLI es contrato verificable: intención, prerrequisitos, efectos, evidencia y fallo seguro.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Flujos CLI reproducibles](../reproducibility/README.es.md)
