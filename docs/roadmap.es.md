# Hoja de ruta v1.0.0

[English](roadmap.md) · [Português](roadmap.pt-BR.md) · [Español](roadmap.es.md)

- 00 · Descubrimiento y planificación: aprobada
- 01 · Fundación y gobernanza: cerrada
- 02 · Primeros pasos: cerrada
- 03 · Archivos y navegación: cerrada
- 04 · Canalizaciones y texto: cerrada
- 05 · Entorno y configuración: cerrada
- 06 · Procesos y permisos: planificada
- 07 · Scripts y automatización: planificada
- 08 · CLI profesional: planificada
- 09 · Proyectos prácticos: planificada
- 10 · Referencia de comandos: planificada
- 11 · Cuestionarios y retos: planificada
- 12 · Entrevistas técnicas: planificada
- 13 · Simulacros: planificada
- 14 · Fundación Learning Hub: planificada
- 15 · QA curricular final: planificada
- 16 · Identidad visual: planificada
- 17 · README y presentación: planificada
- 18 · Publicación final v1.0.0: planificada

Integración tras la publicación requiere aprobación separada.

Sprint 01 y 01D cerradas, 24/24 aceptados. 2026-11-30 · main `12d3ab109893aed1bf93577f2d13339ed177f27a` · [Cierre oficial](https://github.com/RamonRDR/terminal-cli-study-guide/pull/2#issuecomment-7285826225) · [CI](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/46470039347).

Sprint 02 cerrada, 24/24 aceptados. Main `0c65587cac83dfffc755c9b7772760420d4a097e`; tree aprobada `31f7140fb766b595685694fcaa4405ad3cadffb7`. Tres runners posteriores al merge aprobados, 108 ejecuciones de pruebas unitarias, 54 fixtures negativos, 1440 mutaciones FMA-05, 468 subcasos negativos y 54 positivos FMA-07, seis smoke tests de shell y 17 casos fijos M00. Recuentos de subcasos derivados del código y métodos agregados aprobados. FMA-01–07 y CR-01–02 cerrados. [Cierre oficial](https://github.com/RamonRDR/terminal-cli-study-guide/pull/3#issuecomment-7289258737) · [CI](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/46490832072).

[Especificación Sprint 03](specs/filesystem-navigation/README.es.md).

Sprint 03 cerrada, 24/24 aceptados; 171 ejecuciones unitarias, 48 casos M01, 39 pasos, FMA-01–09 y CR-01–02 cerrados. Main `63eb3e889862c903fd938e2cb096cfd53dfc74ea` · Tree `239cc2441e2b32e63403573f3cad4f72c5b41319` · [Closure](https://github.com/RamonRDR/terminal-cli-study-guide/pull/4#issuecomment-7296747370) · [CI](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/46547968414).

[Especificación Sprint 04](specs/pipelines-redirection-text/README.es.md).

Sprint 04 cerrada, 24/24 aceptados. FMA-01–12, CR-01–04 y CI-04.01–04 cerrados. CI posterior: 225 ejecuciones unitarias, 42 grupos M02, 193 comandos fijos, 42 pasos; cero errores. Main `4d8076afcf59dc7bed1d190fffb236c48a68ab53` · Tree `9cfd094a6f1dfa101e5ed112e67f5c2725206e03` · [Closure](https://github.com/RamonRDR/terminal-cli-study-guide/pull/5#issuecomment-7317290662) · [CI](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/46688455933).

[Sprint 05 · Variables de entorno](specs/environment-configuration/README.es.md).

Sprint 05 cerrada el 03/12/2026, 24/24 aceptados. FMA-01–15, CR-01–06, CI-04.01–04 y CI-05.01–02 cerrados (27); HOLD operativo macOS superado por reejecución aprobada. Squash PR #6, firma válida, parent único, tree aprobada intacta, rama eliminada, Ruleset 28407104 intacto. 30 publicados / 58 planificados, 90 archivos de lecciones, 88 IDs, 264 rutas, Standard y 0.2.0 intactos. Main `0647296e67c624315d83456fb3a124a9c1692f1d` · Tree `97e6befb2a40659ac5770e6caaf0f4c3d316ffb7` · Parent `4d8076afcf59dc7bed1d190fffb236c48a68ab53` · Manifest `896e76f6c292c2a98c6c67f396083299d8e60aec`. [Closure](https://github.com/RamonRDR/terminal-cli-study-guide/pull/6#issuecomment-7380125111) · [Squash](https://github.com/RamonRDR/terminal-cli-study-guide/pull/6#issuecomment-7358360576) · [Gates](https://github.com/RamonRDR/terminal-cli-study-guide/pull/6#issuecomment-7332262994) · [Reaudit](https://github.com/RamonRDR/terminal-cli-study-guide/pull/6#issuecomment-7353476011) · [HOLD](https://github.com/RamonRDR/terminal-cli-study-guide/pull/6#issuecomment-7360516984) · [Retry](https://github.com/RamonRDR/terminal-cli-study-guide/pull/6#issuecomment-7380042839) · [CI attempt 2](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/46967226174/attempts/2).

Sprint 06A: solo alcance aprobado: nueve IDs M04 existentes, 27 futuros archivos localizados, 270 secciones, 54 grupos/108 casos principales en seis entornos nativos. Meta 39 publicados / 49 planificados tras publicación, no estado actual. Conservar 90 blobs anteriores, manifiesto, contrato 0.2.0 y Standard. 18 nuevos métodos M04 más uno curricular estiman 126 por runner / 378 agregados; recuentos reales sujetos a implementación y revisión. 06B lecciones, 06C harness/pruebas y PR candidato, 06D CI/Codex/auditoría independiente, 06E squash autorizado por separado y cierre posterior pendientes. [M04](specs/processes-permissions/README.es.md).
