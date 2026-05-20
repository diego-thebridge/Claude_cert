# Facilitator Notes — Sesión 4 (Multi-Agent Orchestration)

Guía para el facilitator. **Es la sesión más densa conceptualmente del programa** — prepárala con más antelación que las otras.

## Antes de la sesión

### 2 semanas antes

- Lee los Capítulos 3 (§3.3-3.5), 8, 10, 12 de la guía companion.
- Resuelve tú mismo los 2 TODOs del starter con cronómetro. Calibrate: ¿en cuánto los terminaste? Espera que los participantes tarden ~1.5x más.
- Ejecuta los 2 anti-patterns y observa los outputs. Para el `sequential_task_calls.py`, anota los tiempos típicos (5-15s por llamada → ~15-45s en secuencial, ~5-15s en paralelo).

### Día anterior

- Verifica que la estructura de carpetas funciona: `session-04-multi-agent/` necesita acceder a las tools de Sesión 1 (`session-01-agentic-loops/part-b-tool-design/solution/tools_improved.py`). Si el repo del equipo tiene otra estructura, ajusta los `sys.path.insert` o documéntalo.
- Ten la solución (`solution/task_tool.py`) lista para mostrar al final.

## Durante la sesión (timing — 120 min)

### 0-10 min · Apertura

- (3 min) Recap Sesiones 1-3. ¿Todos tienen el capstone single-agent funcionando con pipeline de extracción?
- (4 min) Motivación: hasta ahora hemos construido **un** agente. Hoy lo convertimos en sistema multi-agente. ¿Por qué? Especialización (subagentes con tools específicas), paralelismo (multi-concern), aislamiento (errores localizados).
- (3 min) Aviso: la sesión más densa del programa. Más teoría, hands-on con más conceptos nuevos. Pace consciente.

### 10-35 min · Teoría (25 min)

- (4 min) Slides 3-4: hub-and-spoke + el Task tool. Énfasis: el coordinator es el ÚNICO con visión global; los subagentes son especialistas aislados.
- (5 min) Slide 5: **context isolation**. Este es EL concepto contraintuitivo. Pregunta al grupo: *"si el coordinator habla del cliente X en su turno 3, ¿el subagente que spawnea en turn 4 sabe del cliente X?"*. La respuesta es NO. Espera un momento de silencio incómodo.
- (4 min) Slide 6: paralelismo. La distinción técnica: **múltiples Task calls en UNA respuesta = paralelo; en respuestas sucesivas = secuencial**. Es sutil — pídeles que repitan la idea.
- (3 min) Slide 7: tool scoping per role.
- (4 min) Slide 8: error propagation estructurada. Tabla con los 4 errorCategory.
- (3 min) Slide 9: provenance + manejo de conflictos. Resalta el matiz temporal vs contested.
- (2 min) Slide 10: iterative refinement loops.

> **Si el grupo se ve abrumado tras el slide 6 (paralelismo):** haz una pausa, vuelve a la imagen del hub-and-spoke, recapitulamos. Mejor 30 min de teoría sólida que 25 min confusos.

### 35-90 min · Hands-on (55 min)

- (2 min) Slide 11: instrucciones del hands-on. Pairs.
- (53 min) Los 2 TODOs en `task_tool.py`.

**Hitos esperables:**

- 0-30 min: TODO 1 (`run_subagent`). Es prácticamente el loop de Sesión 1 con scoped tools. Los pairs que iteraron bien en Sesión 1 lo sacan rápido.
- 30-45 min: TODO 2 (`execute_task_calls_parallel`). El truco es entender que `ThreadPoolExecutor.submit` + `f.result()` ya da paralelismo si el `with` se hace bien.
- 45-53 min: correr los tests y depurar.

**Fricciones típicas:**

- Olvidar handler de error cuando el modelo llama a una tool fuera de scope. La solución de referencia maneja esto explícitamente — si los pairs no lo ven, deja que su test 3 falle y discutidlo.
- En el thread pool, no usar `max_workers=len(task_calls)` y crear cuellos de botella si las llamadas son muchas. Para el test de 3 calls no se nota, pero merece mención.
- El sys.path entre directorios — algunos pairs lucharán con los imports si su estructura de repo difiere. Documenta esto al inicio.

**Si un pair termina pronto:** bonus del README de starter — provocar un error en una tool y observar la propagación; medir latencias para verificar el speedup.

**Si nadie termina:** prioriza TODO 1 sobre TODO 2. El TODO 2 es ~15 líneas — si TODO 1 funciona pero TODO 2 no, los tests 1-3 pasan y los pairs entienden el concepto.

### 90-105 min · Discusión preguntas tipo exam (15 min)

- 8 preguntas en `exam-questions/session-04-questions.md`. ~2 min por pregunta.
- Las preguntas 1, 2, 3 son las más probables que aparezcan literal en el exam (las del PDF oficial Q7, Q8, Q9 son muy similares).
- Si hay disenso real en la 6 (provenance + temporal vs contested), dedica más tiempo — es de los matices más finos del exam.

### 105-120 min · Anti-pattern showcase (15 min)

- `context_inheritance_assumption.py`: ejecutar en vivo. Observan que el subagente pide info que "debería tener". Conecta con la pregunta 2 del exam.
- `sequential_task_calls.py`: ejecuta en vivo y muestra los tiempos. Calcula el speedup. Conecta con la pregunta 3 del exam.
- Cierre: la pregunta del README de anti-patterns sobre qué unifica ambos errores. Respuesta esperada: explicitud — multi-agent no asume nada automático.

### Cierre

- Pre-work Sesión 5: Capítulos 9, 11 + Q63-Q70, Q73-Q76.
- Recordatorio: la Sesión 5 incluye el **mock exam final**. Es la prueba antes del examen real.
- Mini-encuesta de 60 segundos.

## Después de la sesión

- Push del sistema multi-agente al repo capstone.
- Si el concepto de "Task calls en una respuesta" quedó confuso, 3 min de repaso al inicio de Sesión 5 con el diagrama del response shape.

## Preguntas frecuentes

**P:** *¿Por qué los subagentes no comparten memoria por defecto?*
**R:** Por aislamiento. Que el coordinator no asuma cosas sobre lo que el subagente ya sabe → menos bugs sutiles. Y por seguridad: si un subagente compromete su contexto, no afecta a los demás.

**P:** *¿Cómo decide el coordinator si paralelizar o serializar?*
**R:** Lo decide por contexto y por instrucción en el system prompt. Si los subtopics son independientes (3 alumnos distintos), paraleliza. Si dependen en cadena (research → review usa lo de research), serializa.

**P:** *¿`asyncio` sería mejor que threads aquí?*
**R:** Para muchas Task calls concurrentes (50+), sí. Para 3-10, threads son más simples y suficientes. Las llamadas a la API son I/O-bound, así que el GIL no es problema.

**P:** *¿Cuándo NO usar multi-agent?*
**R:** Cuando una sola tarea cabe en un agente con tools bien diseñadas. El multi-agent añade complejidad (decomposition, context passing, error propagation) — solo merece la pena cuando hay especialización real o paralelismo real.

## Señales de que la sesión va bien

- En el hands-on, debate entre pairs sobre el manejo de errores en `run_subagent`.
- Risas en el showcase del anti-pattern de context inheritance (cuando ven al subagente "perdido").
- En la discusión exam, consenso en la pregunta 3 (paralelismo = misma respuesta).

## Señales de alerta

- Muchos pairs no terminan TODO 1 a tiempo → probablemente el loop de Sesión 1 no quedó claro. Refresca brevemente.
- En la pregunta exam 2, mucha gente vota A (bug del subagente) → el concepto de context isolation no caló. Vuelve a la imagen y explica de nuevo antes de seguir.
