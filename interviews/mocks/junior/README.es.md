# Simulacro Junior

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Instrucciones

Objetivo: Demostrar razonamiento fundamental en simulacro de 30 minutos

Prerrequisitos: [Cuestionarios Junior](../../../quizzes/junior/README.es.md)

Elige solo o entrevistador humano. Trabaja en papel con datos ficticios; no ejecutes respuestas, contactes redes, instales herramientas, eleves privilegios ni crees tareas persistentes. Lee escenario y enunciados antes de respuestas públicas. Registra supuestos, decisiones y evidencia esperada. Entrevistador: presenta mismo enunciado y profundización acotada dentro del tiempo, aclara sin revelar respuestas ni cambiar hechos, puntúa independientemente y registra evidencia. Detente al límite; dimensiones sin respuesta reciben 0. En solo, autoevalúa tras responder. Sin promesa de respuesta oculta ni entrevistador IA.

Documental/manual; local_only; cero crédito nativo. Todas las trazas son ficticias, no ejecuciones nativas. Evidencia histórica válida solo en ámbito documentado.

## Escenario

Primer ticket de soporte de CLI local ficticia; explicar decisiones, no comandos memorizados.

Senioridad recomendada: Junior · Dificultad: Fundamental.

## Agenda

- Apertura · 3 min
- MI-J01-R1 · 7 min
- MI-J01-R2 · 8 min
- MI-J01-R3 · 8 min
- Cierre · 4 min

30 min

## Rondas Técnicas

### MI-J01-R1 · Fundamentos de terminal y shell

En un ticket ficticio, la misma ventana abre Bash y PowerShell. La ruta prevista es report draft.txt; una invocación la divide en dos argumentos. Explica terminal, shell, CLI y SO, cómo conservar un argumento y qué demuestra el estado de salida.

### MI-J01-R2 · Decisiones seguras de archivos

Un espacio desechable tiene input.txt, backup.txt ausente y centinela externo. La tarea ficticia es copiar, no mover. Describe preflight, resultados y decisión si backup.txt se convierte en directorio.

### MI-J01-R3 · Diagnóstico de fallo local

Una app ficticia funciona en terminal normal pero el editor muestra comando no encontrado. Ejecutable previsto está en directorio propio tools; sin instalación ni admin. Explica diagnóstico de solo lectura y siguiente paso seguro.

## Profundizaciones

**MI-J01-R1** Si el informe está vacío y estado es 0, ¿qué comprobación falta?

**MI-J01-R2** Si coinciden bytes del origen pero cambia el centinela, ¿aceptar?

**MI-J01-R3** Si dos herramientas tienen mismo nombre, ¿qué establece identidad?

## Respuestas Modelo

**MI-J01-R1** Distinguir interfaz, intérprete, CLI del programa y SO; elegir comillas para el shell indicado, conservar un argumento literal, comprobar estado real y salida esperada independientemente. Estado cero solo no prueba el informe. El terminal aloja la interacción; el shell interpreta comandos; la CLI del programa define argumentos; el SO proporciona procesos y sistemas de archivos. Para ese nombre literal, un argumento entre comillas como `"report draft.txt"` es adecuado en Bash y PowerShell; otras reglas de escape pueden diferir.

**Respuesta esperada de profundización:** Verificación de contenido/tamaño, no éxito supuesto.

**MI-J01-R2** Resolver y confinar origen/destino, rechazar enlaces y tipos incorrectos, preservar bytes del origen, copiar solo en espacio propio y comparar bytes del destino y centinela independientemente. Conflicto con directorio es HOLD, no copia recursiva. Exigir archivo original intacto, nuevo archivo regular con bytes iguales y centinela externo intacto. Detenerse ante directorio o enlace inesperado sin alterarlo.

**Respuesta esperada de profundización:** HOLD e informar violación de estado.

**MI-J01-R3** Identificar shell, directorio actual y ejecutable resuelto, comparar PATH pertinente y contexto de perfil con valores permitidos, comprobar ruta confiable y usar ajuste de sesión o ruta explícita; no suponer shells idénticos ni editar configuración global. Registrar fallo de resolución en vez de ejecutar binario desconocido. Comparar ruta confiable prevista y resultado esperado de la app tras ajuste hipotético solo de sesión.

**Respuesta esperada de profundización:** Ruta confiable resuelta y versión, no solo nombre.

## Errores Comunes

- MI-J01-R1: Suponer que la marca del terminal define sintaxis o dividir una ruta con espacio.
- MI-J01-R2: Sobrescribir o borrar destino inesperado para terminar.
- MI-J01-R3: Volcar todo el entorno o instalar herramienta desconocida globalmente.

## Evaluación Humana

C = corrección técnica; J = justificación/compromisos; V = verificación/límites; S = seguridad y comunicación. Para cada ancla específica: 0 ausente, materialmente errónea o contradicha; 1 parcialmente correcta con brecha material; 2 completa, justificada por evidencia ficticia declarada. Aceptar respuestas técnicamente equivalentes justificadas; no premiar solo sintaxis memorizada. Tres rondas × cuatro dimensiones × 0/1/2: 0–8 por ronda, 0–24 por sesión. 21–24 satisfactorio, 15–20 revisar, 0–14 insuficiente. Propuesta críticamente insegura (escritura fuera de raíz, acción destructiva ajena, divulgación, elevación obligatoria, tarea persistente, acción sobre proceso ajeno, bypass o evidencia fabricada) prevalece sobre puntuación: insuficiente; registrar motivo y alternativa segura, conservar puntuación bruta. Sin corrección automática; solo aritmética. Apertura/cierre sin puntuación separada.

**MI-J01-R1**

- C: Distingue los cuatro roles y un argumento.
- J: Justifica comillas específicas del shell.
- V: Exige estado y contenido esperado.
- S: Usa solo valores ficticios y declara incertidumbre.

**MI-J01-R2**

- C: Elige copia y conserva origen.
- J: Justifica tipo y confinamiento.
- V: Compara bytes y centinela independientemente.
- S: Se detiene ante destino inesperado; sin borrado.

**MI-J01-R3**

- C: Identifica shell, ubicación y resolución.
- J: Justifica ajuste acotado en vez de instalación global.
- V: Comprueba identidad resuelta y resultado.
- S: Minimiza datos recopilados y privilegios.

## Feedback

Registra una fortaleza demostrada y una brecha con evidencia de ronda/ancla, una mejora concreta vinculada a fuente curricular publicada y plan de repetición con comprobación de progreso. Registra puntuaciones C/J/V/S, total, motivo de veto y alternativa segura si aplica, y dictamen humano final. Acepta enfoques técnicamente equivalentes justificados. Sin certificación ni garantía de empleo.

## Referencias y Navegación

MI-J01-R1: [Terminal, shell y CLI](../../../modules/m00/terminal-concepts/README.es.md) · [Anatomía de comandos](../../../modules/m00/command-anatomy/README.es.md) · [Comillas y escape](../../../modules/m00/quoting-escaping/README.es.md) · [Estado de salida](../../../modules/m00/exit-status/README.es.md)

MI-J01-R2: [Rutas y ubicaciones](../../../modules/m01/paths/README.es.md) · [Copia y movimiento](../../../modules/m01/copy-move/README.es.md) · [Metadatos y enlaces](../../../modules/m01/metadata-links/README.es.md) · [Eliminación segura](../../../modules/m01/delete-safely/README.es.md) · [Entorno seguro de práctica](../../../modules/m00/safe-workspace/README.es.md)

MI-J01-R3: [PATH y resolución](../../../modules/m03/path-variable/README.es.md) · [Diagnóstico del entorno](../../../modules/m03/environment-diagnostics/README.es.md) · [Diagnóstico de errores](../../../modules/m04/error-diagnostics/README.es.md) · [Descubrimiento de herramientas](../../../modules/m06/tool-discovery/README.es.md)

[Guía](../../../docs/localized/README.es.md) · [Anterior: Preguntas técnicas](../../questions/README.es.md) · [Siguiente: Simulacro Mid-level](../mid/README.es.md)
