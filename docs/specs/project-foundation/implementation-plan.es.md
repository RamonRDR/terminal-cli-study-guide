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

## Cierre oficial Sprint 05 / alcance Sprint 06A

Sprint 05 cerrada el 03/12/2026, 24/24 aceptados. FMA-01–15, CR-01–06, CI-04.01–04 y CI-05.01–02 cerrados (27); HOLD operativo macOS superado por reejecución aprobada. Squash PR #6, firma válida, parent único, tree aprobada intacta, rama eliminada, Ruleset 28407104 intacto. 30 publicados / 58 planificados, 90 archivos de lecciones, 88 IDs, 264 rutas, Standard y 0.2.0 intactos.

Main `0647296e67c624315d83456fb3a124a9c1692f1d` · Tree `97e6befb2a40659ac5770e6caaf0f4c3d316ffb7` · Parent `4d8076afcf59dc7bed1d190fffb236c48a68ab53` · Manifest `896e76f6c292c2a98c6c67f396083299d8e60aec`.

[Closure](https://github.com/RamonRDR/terminal-cli-study-guide/pull/6#issuecomment-7380125111) · [Squash](https://github.com/RamonRDR/terminal-cli-study-guide/pull/6#issuecomment-7358360576) · [Gates](https://github.com/RamonRDR/terminal-cli-study-guide/pull/6#issuecomment-7332262994) · [Reaudit](https://github.com/RamonRDR/terminal-cli-study-guide/pull/6#issuecomment-7353476011) · [HOLD](https://github.com/RamonRDR/terminal-cli-study-guide/pull/6#issuecomment-7360516984) · [Retry](https://github.com/RamonRDR/terminal-cli-study-guide/pull/6#issuecomment-7380042839) · [CI attempt 2](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/46967226174/attempts/2).

Sprint 06A: solo alcance aprobado: nueve IDs M04 existentes, 27 futuros archivos localizados, 270 secciones, 54 grupos/108 casos principales en seis entornos nativos. Meta 39 publicados / 49 planificados tras publicación, no estado actual. Conservar 90 blobs anteriores, manifiesto, contrato 0.2.0 y Standard. 18 nuevos métodos M04 más uno curricular estiman 126 por runner / 378 agregados; recuentos reales sujetos a implementación y revisión. 06B lecciones, 06C harness/pruebas y PR candidato, 06D CI/Codex/auditoría independiente, 06E squash autorizado por separado y cierre posterior pendientes.

[M04](../processes-permissions/README.es.md).

## Cierre oficial Sprint 06 / alcance Sprint 07A

Sprint 06 cerrada el 04/12/2026, 24/24 aceptados. Main exacta firmada `4d9e2ac0f17dea9a7a4807cc4996743758c02833`, tree `a8639a31b0054a44041f83edc32489161844f8d4`, parent único `0647296e67c624315d83456fb3a124a9c1692f1d`, manifiesto `fe2b530c449ead6ea635b8afe00e741f0a35170c`. Squash PR #7, rama feature eliminada, Ruleset 28407104 intacto. CI posterior al merge intento 1: 426/426 ejecuciones unitarias (142 por runner; 102 M04, 93 M03), 48/48 pasos; 108 slots planificados, 106/106 nativos obligatorios, exactamente dos slots ilustrativos Windows PowerShell 5.1 no ejecutados (jobs B y stop-process B), 52 grupos íntegramente nativos y dos mixtos, cero fallos. CR-06.01 cerrado, CI-06.01–02 PASS, CI-06.03 excepción de cobertura autorizada, no defecto reparado ni causa demostrada; M04-01–02 PASS, M04-03 PASS condicional. Los 27 findings históricos permanecen cerrados. 117 archivos de lecciones localizadas (90 blobs anteriores idénticos), 39 publicados / 49 planificados, 88 IDs, 264 rutas, Standard y 0.2.0 intactos. [Cierre](https://github.com/RamonRDR/terminal-cli-study-guide/pull/7#issuecomment-7411108247) · [Auditoría](https://github.com/RamonRDR/terminal-cli-study-guide/pull/7#issuecomment-7410255633) · [Squash](https://github.com/RamonRDR/terminal-cli-study-guide/pull/7#issuecomment-7410761533) · [CI](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/47329622119).

Sprint 07A: alcance aprobado exclusivamente documental: diez IDs M05 existentes, 30 futuros archivos localizados, 300 secciones obligatorias; 49 publicados / 39 planificados y 147 archivos de lecciones son metas posteriores a la publicación, no el estado actual. Cinco escenarios representativos en cada uno de los seis entornos nativos (30 en total); programación de tareas exclusivamente documental, sin tareas persistentes. Sin cuota artificial de pruebas unitarias. Preservar seguridad, findings anteriores, los 117 blobs de lecciones, manifiesto, Standard y 0.2.0. 07B lecciones, 07C pruebas fijas y un paso CI, 07D gates reales/Codex/auditoría independiente, 07E squash autorizado por separado y cierre posterior real. Sin implementación ni release en 07A. [M05](../shell-scripting-automation/README.es.md).
