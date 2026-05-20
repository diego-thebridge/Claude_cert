# Preguntas tipo exam — Sesión 1 Parte B (Tool Design + MCP)

4 preguntas multiple choice estilo exam centradas en TS 2.1–2.5. Para discusión grupal junto con las preguntas de la Parte A.

---

## Pregunta 1

Production logs muestran que tu agente, ante el query *"check the final project for Ana"*, a veces llama directamente a `lookup_submission` con `"Ana"` como input en lugar de resolver primero la identidad con `get_student`. Las dos tools tienen descripciones de una línea (`"Gets a student."` / `"Looks up a submission."`). ¿Cuál es el **primer paso** más efectivo?

**A)** Añadir 6-8 few-shot examples al system prompt mostrando el orden correcto de llamadas.

**B)** Expandir cada descripción para incluir formato de input, ejemplos, edge cases, y cuándo usar la tool vs sus alternativas (incluido el orden `get_student` → `lookup_submission`).

**C)** Implementar un router que parsea el input del usuario y pre-selecciona la tool antes de cada turno.

**D)** Consolidar las dos tools en una sola `lookup_entity` que acepta cualquier identificador.

**Respuesta correcta:** B

**Explicación:** las descripciones son el mecanismo primario de selección de tools. Cuando son mínimas, el modelo no tiene contexto para diferenciar. B ataca la causa raíz con el menor esfuerzo. A añade token overhead sin arreglar la raíz. C está sobre-ingenierizado y bypasea el entendimiento natural del LLM. D es una decisión arquitectónica mayor para lo que debería ser un "primer paso".

---

## Pregunta 2

Tu tool `validate_against_rubric` falla cuando el track del alumno no tiene rúbrica cargada (caso real: el track "Cybersecurity Analyst" todavía no tiene rúbrica). ¿Cómo debe devolver ese error?

**A)** `{"error": "operation failed"}` — genérico, para mantener la interfaz simple.

**B)** Lanzar una excepción para que el SDK la maneje y reintente automáticamente.

**C)** `{"isError": true, "errorCategory": "business", "isRetryable": false, "message": "No rubric loaded for this track; review manually or contact curriculum team.", ...}`.

**D)** Devolver scores vacíos `{}` y dejar que el agente interprete que algo fue mal.

**Respuesta correcta:** C

**Explicación:** es un **business error** — el sistema funciona perfectamente, pero hay un gap de datos/política. No es retryable (reintentar no carga la rúbrica) y el usuario debe conocer la situación. C le da al agente todo lo que necesita para comunicar bien. A esconde la información. B trataría un error no-retryable como retryable, malgastando intentos. D fabrica un resultado falso que el agente puede malinterpretar como una validación exitosa con scores cero.

---

## Pregunta 3

Tu tool `lookup_submission` se llama con un `student_id` válido, pero ese alumno todavía no ha entregado ningún proyecto. ¿Qué debe devolver?

**A)** Un structured error con `errorCategory: "validation"` porque no hay datos que devolver.

**B)** `{"submissions": [], "count": 0}` sin marca de error — es un resultado válido: la query funcionó, simplemente no hay matches.

**C)** Un structured error con `errorCategory: "transient"` y `isRetryable: true` por si el alumno entrega más tarde.

**D)** `{"error": "no submissions found"}` para que el agente sepa que no encontró nada.

**Respuesta correcta:** B

**Explicación:** este es el distractor clásico del exam: confundir **resultado vacío válido** con **fallo de acceso**. La query a `lookup_submission` se ejecutó correctamente; el alumno simplemente no ha entregado. Eso es un resultado legítimo (`count: 0`), no un error. A y D lo marcan erróneamente como error. C es absurdo (no es transient ni tiene sentido reintentar). La distinción access failure vs valid empty result es explícita en el exam guide.

---

## Pregunta 4

Estás diseñando qué tools dar a cada subagente de tu sistema (preview de la Sesión 4). El "review subagent" solo necesita validar submissions y leer datos de alumnos. ¿Qué tool set le das?

**A)** Las 4 tools del sistema, para que tenga flexibilidad si necesita escalar o buscar otra cosa.

**B)** Solo `get_student` y `validate_against_rubric` — las que su rol necesita. Si necesita escalar, eso lo decide el coordinator.

**C)** Todas las tools menos `escalate_to_instructor`, porque escalar es peligroso.

**D)** Ninguna tool — el review subagent debe recibir todos los datos pre-cargados en su prompt.

**Respuesta correcta:** B

**Explicación:** principio de least privilege per role. Darle a un agente más tools de las que su rol necesita degrada la fiabilidad de selección (más opciones = más confusión) y los agentes con tools fuera de su especialización tienden a usarlas mal. B le da exactamente lo que su rol requiere. A sobre-provisiona. C es arbitrario (mantiene tools innecesarias y elimina una por una razón equivocada). D es demasiado restrictivo — el subagente sí necesita poder consultar datos, no recibirlo todo pre-cargado.

---

## Idea fuerza para releer antes del exam

> En tool design, las trampas favoritas del exam son:
> - "mejorar el prompt / añadir few-shots" cuando la causa raíz es **una descripción pobre** → mejora la descripción.
> - error genérico "operation failed" → siempre **structured error con errorCategory + isRetryable**.
> - confundir **resultado vacío válido** con **fallo de acceso** → un `count: 0` de una query exitosa NO es un error.
> - sobre-provisionar tools "por flexibilidad" → **least privilege per role**.
