# Especificación

[English](specification.md) · [Português](specification.pt-BR.md) · [Español](specification.es.md)

Meta v1.0.0, público MIT, ID `terminal-cli-study-guide`. El estudiante podrá configurar una terminal, navegar archivos, procesar texto, gestionar entornos y diagnosticar errores, escribir scripts seguros y reproducir la ejecución local de una aplicación. Windows CMD, Windows PowerShell 5.1, PowerShell 7, Bash, Zsh, Git Bash, WSL, Windows Terminal y terminal de VS Code están en el alcance. Distinguir SO, shell, CLI, consola y emulador; comparar sintaxis, parámetros, efectos, alias, salidas (objetos o texto), comillas, rutas, codificación y códigos de salida; GNU y BSD cuando corresponda. No equiparar alias ni afirmar compatibilidad no probada. Ejemplos desechables, sin credenciales reales ni elevación obligatoria. Sin simulador web, shell en servidor, evaluación o entrevistas por IA, servicio de pago, Python/Git obligatorio ni modificaciones de otras guías.

Arquitectura: Markdown localizado es la fuente didáctica; manifiesto estructurado (Sprint 01D) describirá IDs, orden, objetivos y prerrequisitos. Catálogo JSON canónico (120 operaciones lógicas en 14 categorías), bancos de evaluación, esquemas y validadores evolucionan en sus sprints. Consumidor confiable independiente, versiones exactas y lock externo en Sprint 14; rechazar rutas inseguras, contenido ausente/extra/modificado, claves JSON duplicadas, enlaces simbólicos/submódulos, versiones no admitidas, IDs inválidos y referencias rotas. Nunca ejecutar código del snapshot; preparar staging, validar, activar solo revisiones aprobadas; conservar revisión anterior y probar reversión. Práctica local; marcar compatibilidad no verificada y distinguir evidencia por shell/versión/SO.

Standard: 36 cuestionarios (12/12/12), 12 retos (4/4/4), 24 preguntas técnicas (8/8/8), 8 proyectos (3/3/2), 3 simulacros (1/1/1; 30/45/60 minutos), en orden Junior/Mid-level/Senior. 75 registros de evaluación más 8 proyectos; idiomas y variantes de shell no multiplican los recuentos. Dificultad y senioridad recomendada son distintas.

## Currículo planificado

- M00 Primeros pasos y fundamentos: 8
- M01 Sistema de archivos y navegación: 8
- M02 Canalizaciones, redirección y texto: 7
- M03 Entorno y configuración: 7
- M04 Procesos, permisos y diagnóstico: 9
- M05 Scripts de shell y automatización: 10
- M06 Herramientas de desarrollo y CLI profesional: 9
- M07 Proyectos prácticos: 8
- M08 Referencia de comandos: 14
- M09 Práctica y entrevistas técnicas: 8

Total: 88 entradas planificadas, no completadas.

## Proyectos prácticos

- Junior: Workspace Builder
- Junior: File Inventory Reporter
- Junior: Environment Inspector
- Mid-level: Log Analyzer
- Mid-level: Backup & Restore Utility
- Mid-level: Local Application Runner
- Senior: Cross-platform Health Check
- Senior: Resilient Automation Pipeline

Local Application Runner tendrá alternativa independiente de Python y evidencia para la ruta Junior Python Backend. Todos los proyectos requieren datos ficticios, instrucciones, validación y rúbrica.

## Candidato de Sprint 01D

El manifiesto planificado, esquema y validación están implementados en el candidato; no hay contenido didáctico publicado. Contratos preliminares requieren gates del PR antes de aceptación. [Contratos](contracts/README.es.md).
