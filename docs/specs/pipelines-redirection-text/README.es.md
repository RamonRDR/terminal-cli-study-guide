# Sprint 04 · Pipelines, redirección y texto

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Main: `63eb3e889862c903fd938e2cb096cfd53dfc74ea` · Tree: `239cc2441e2b32e63403573f3cad4f72c5b41319` · [Sprint 03 closure](https://github.com/RamonRDR/terminal-cli-study-guide/pull/4#issuecomment-7296747370) · [CI](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/46547968414).

Alcance: siete IDs M02 existentes, 21 nuevas lecciones localizadas, 23 publicados / 65 planificados; 48 blobs M00/M01 intactos. 04A especificación; 04B lecciones; 04C harness fijo y regresiones; 04D PR, logs reales, Codex en HEAD exacto y auditoría independiente; 04E squash explícito y cierre posterior. Siete grupos fijos por shell: Linux Bash; macOS Bash/Zsh; CMD, Windows PowerShell 5.1 y PowerShell 7. Cada caso usa fixture temporal nuevo y estado exacto de archivos normales antes/después de cada comando. Valida stdout, stderr y estado por separado, registros ordenados con duplicados, bytes exactos de redirección incluido BOM por versión, y codificación/finales. Registros de consola permiten LF o CRLF uniforme en Windows, solo LF en POSIX; bytes de archivos nunca se normalizan. Estado nativo 1 sin coincidencia difiere de fallo; objetos PowerShell vacíos pueden indicar éxito. CMD fc /b comprueba igualdad y diferencia por estado, con presentación localizada redirigida a NUL. Redirección de salida PowerShell probada; formato de flujo de error de cmdlets sigue didáctico. POSIX od comprueba hex, BitConverter PowerShell comprueba bytes y decodificación explícita UTF-8. No ejecutes Markdown arbitrario. Sin elevación, pruebas interactivas de paginadores, garantía frente a concurrencia adversarial, certificación Git Bash/WSL/emuladores, release o integración. Criterios sin marcar hasta evidencia y aceptación.

RC04-01/CR-03: CMD recibe una línea de comandos Windows literal con ejecutable explícito y envoltura /d /s /c; las comillas internas quedan intactas y solo se permiten valores Step fijos exactos. Las regresiones nativas Windows ejecutan nueve comandos FINDSTR, FIND y FOR /F con comillas, incluidos casos con y sin coincidencia, y comprueban el estado independiente del fixture. Otros shells mantienen secuencias de argumentos. RC04-02: la evidencia hexadecimal consta de una fila de datos con bytes exactos. GNU acepta un LF final; Darwin permite una línea vacía final adicional de BSD od (observada en el job 142312854313). Rechaza filas extra de datos, tercer LF, CR, tokens malformados, bytes incorrectos y líneas extra con espacios; no normalices bytes de archivos. Compatibilidad nativa pendiente de CI real.

## Criterios de aceptación

- [ ] AC-04.01 · Cierre Sprint 03 y baseline exacta
- [ ] AC-04.02 · Gobernanza preservada
- [ ] AC-04.03 · Especificación trilingüe
- [ ] AC-04.04 · Siete lecciones canónicas M02
- [ ] AC-04.05 · 21 documentos localizados
- [ ] AC-04.06 · 48 blobs M00/M01 preservados
- [ ] AC-04.07 · Paridad estructural y semántica
- [ ] AC-04.08 · Objetivos, IDs y dependencias canónicos
- [ ] AC-04.09 · 264 rutas preservadas
- [ ] AC-04.10 · Inventario Standard preservado
- [ ] AC-04.11 · Contrato 0.2.0 preservado
- [ ] AC-04.12 · 23 publicados / 65 planificados
- [ ] AC-04.13 · Flujos de entrada y salida
- [ ] AC-04.14 · Redirección segura y efectos exactos
- [ ] AC-04.15 · Pipelines de texto y objetos
- [ ] AC-04.16 · Lectura completa y parcial
- [ ] AC-04.17 · Filtrado y coincidencias
- [ ] AC-04.18 · Ordenación, recuento y transformación
- [ ] AC-04.19 · Codificación, BOM y finales de línea
- [ ] AC-04.20 · Fixtures seguros y validación independiente
- [ ] AC-04.21 · Regresiones anteriores y CI real en tres runners
- [ ] AC-04.22 · Codex en HEAD exacto y auditoría independiente
- [ ] AC-04.23 · Squash autorizado explícitamente
- [ ] AC-04.24 · Validación posterior al merge y cierre
