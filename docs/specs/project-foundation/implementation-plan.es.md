# Plan de implementación

[English](implementation-plan.md) · [Português](implementation-plan.pt-BR.md) · [Español](implementation-plan.es.md)

01A: verificar repo público, metadatos, MIT y commit inicial. 01B: PR enfocado con docs de gobernanza, nueve ADRs, configuración, validador/pruebas iniciales y CI. 01C: descubrir nombres reales de checks; autorizar configuración y verificar por separado. 01D: segundo PR autorizado para manifiesto curricular previsto, IDs y prerrequisitos, contratos preliminares y fixtures negativas. Sprints posteriores entregan lecciones, proyectos, referencia, evaluaciones y consumidor final. Publicación solo después de identidad, social preview real y autorización separada; integración independiente.

Arquitectura: Markdown localizado es la fuente didáctica; manifiesto estructurado (Sprint 01D) describirá IDs, orden, objetivos y prerrequisitos. Catálogo JSON canónico (120 operaciones lógicas en 14 categorías), bancos de evaluación, esquemas y validadores evolucionan en sus sprints. Consumidor confiable independiente, versiones exactas y lock externo en Sprint 14; rechazar rutas inseguras, contenido ausente/extra/modificado, claves JSON duplicadas, enlaces simbólicos/submódulos, versiones no admitidas, IDs inválidos y referencias rotas. Nunca ejecutar código del snapshot; preparar staging, validar, activar solo revisiones aprobadas; conservar revisión anterior y probar reversión. Práctica local; marcar compatibilidad no verificada y distinguir evidencia por shell/versión/SO.

Cada PR: aprobar alcance, verificar base, rama autorizada, implementar/probar, PR, logs Actions, Codex Review en HEAD exacto, corregir y revalidar hallazgos, Final Pre-Merge Audit separada, autorización explícita de squash, squash, verificar CI main/commit/tree/parent/rama/protección después de fusionar, cierre. Sin push directo a main, auto-merge, bypass, force push ni hilos pendientes. Conventional Commits EN; autoría noreply del mantenedor; verificar metadatos reales. Luz verde no es permiso. PR inicial antes de configurar comprobaciones obligatorias; administrador autoriza por separado ruleset activo, checks reales estrictos, historial lineal, conversaciones resueltas, PR obligatorio, solo squash, sin bypass, force/eliminación de main, auto-delete; verificar antes de continuar. Nunca deshabilitar checks para fusionar.

## Candidato de Sprint 01D

Registro histórico (en aquella etapa; sustituido por el cierre de Sprint 01 abajo).

El manifiesto planificado, esquema y validación están implementados en el candidato; no hay contenido didáctico publicado. Contratos preliminares requieren gates del PR antes de aceptación. [Contratos](contracts/README.es.md).

## Cierre Sprint 01 / Sprint 02

Sprint 01 y 01D cerradas, 24/24 aceptados. Tres runners aprobados, 22 pruebas y 16 fixtures cada uno, seis pruebas smoke fijas, cero errores. FMA-01–04 y CR-01 cerrados. Resultados históricos. 2026-11-30 · main `12d3ab109893aed1bf93577f2d13339ed177f27a` · [Cierre oficial](https://github.com/RamonRDR/terminal-cli-study-guide/pull/2#issuecomment-7285826225) · [CI](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/46470039347).

Instantánea histórica de publicación Sprint 02; sustituida solo en recuentos de publicación por el candidato Sprint 03 abajo.

Contrato 0.2.0 (candidato Sprint 02): estado de guía planned sin entradas publicadas, in-progress con publicación parcial, published con todas; entradas planned o published. Published exige archivos UTF-8 exactos, rastreados, regulares y no vacíos en tres idiomas; lecciones requieren secciones localizadas ordenadas, objetivos correspondientes y navegación. Rutas planned siguen ausentes, incluidas colisiones sin distinguir mayúsculas. Prerrequisitos de entradas publicadas deben estar publicados. IDs, rutas, dependencias e inventario Standard preservados. Published significa disponibilidad en repositorio, no release. Solo M00 materializado aquí. Paridad semántica y corrección de ejemplos requieren revisión.

## Cierre Sprint 02 / candidato Sprint 03

Sprint 02 cerrada, 24/24 aceptados. Main `0c65587cac83dfffc755c9b7772760420d4a097e`; tree aprobada `31f7140fb766b595685694fcaa4405ad3cadffb7`. Tres runners posteriores al merge aprobados, 108 ejecuciones de pruebas unitarias, 54 fixtures negativos, 1440 mutaciones FMA-05, 468 subcasos negativos y 54 positivos FMA-07, seis smoke tests de shell y 17 casos fijos M00. Recuentos de subcasos derivados del código y métodos agregados aprobados. FMA-01–07 y CR-01–02 cerrados. [Cierre oficial](https://github.com/RamonRDR/terminal-cli-study-guide/pull/3#issuecomment-7289258737) · [CI](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/46490832072).

Candidato Sprint 03: M00 y M01 materializados (16 entradas, 48 archivos de lecciones), 72 entradas planificadas. Contrato 0.2.0 aceptado en Sprint 02 sigue normativo; sin cambiar versión. Gates y cierre Sprint 03 pendientes.
