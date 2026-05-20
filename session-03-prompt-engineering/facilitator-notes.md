# Facilitator Notes — Sesión 3 (Prompt Engineering & Structured Output)

Guía para quien facilita. Hazlo tú primero con cronómetro.

## Antes de la sesión

### 1 semana antes

- Haz el ejercicio completo (los 3 TODOs + los 2 few-shot extra). Deberías terminar en
  35-40 min. Si tardas más, simplifica un test.
- Ejecuta los 2 anti-patterns varias veces y toma nota de qué outputs salen — el de
  `json_in_prose.py` es no-determinista, así que necesitas ejecutarlo unas cuantas veces
  hasta ver un fallo que mostrar en vivo.
- Verifica que la solución pasa los 7 tests.

### Día anterior

- Verifica que el equipo tiene `pydantic` instalado (`pip install pydantic`).
- Ten el archivo `solution/extraction_pipeline.py` listo para mostrar al final.

## Durante la sesión (timing — 120 min)

### 0-10 min · Apertura

- (3 min) Recap Sesión 2. ¿Todos tienen el repo capstone configurado?
- (4 min) Slides 1-2. Énfasis: hoy conectamos el "mundo desordenado" (emails reales de
  alumnos) con el agente estructurado. El pipeline de extracción es el adaptador.
- (3 min) Aviso: hoy se vuelve a escribir código Python (la Sesión 2 era configuración).

### 10-35 min · Teoría (25 min)

- (4 min) Slide 3: tool_use + JSON schema. **El concepto ancla.** La distinción
  syntax errors (eliminados) vs semantic errors (necesitan validación).
- (3 min) Slide 4: tool_choice. La tabla auto/any/forced.
- (5 min) Slide 5: diseño de schema. Las 4 reglas. La regla #1 (required solo lo que
  siempre está) es la que más cae en el exam — dale tiempo.
- (4 min) Slide 6: few-shot. Énfasis: el ejemplo muestra el RAZONAMIENTO, no solo el
  resultado.
- (3 min) Slide 7: criterios explícitos vs vagos. El contraste del ejemplo de los
  comentarios de código.
- (3 min) Slide 8-9: validation-retry + Pydantic. Cuándo el retry funciona y cuándo no.
- (3 min) Slides 10-11: Batch API + multi-pass review. Más ligeros, pero caen en el exam.

> **Si el grupo va rápido:** comprime Batch API y multi-pass (slides 10-11) a 2 min total.
> **Si va lento:** prioriza schema design (slide 5) y few-shot (slide 6) — son el núcleo
> del hands-on.

### 35-90 min · Hands-on (55 min)

- (2 min) Slide 12: instrucciones. Pairs.
- (53 min) Los 3 TODOs + los 2 few-shot extra.

**Cómo manejar el hands-on:**

- TODO 1 (schema, 15 min): la parte más conceptual. La fricción típica es la sintaxis
  de nullable (`"type": ["string", "null"]`). Si varios pairs se atascan, escríbela en
  pizarra — no es el aprendizaje, es solo sintaxis.
- TODO 2 (tool_choice, 5 min): rápido. Una línea. El aprendizaje es elegir `forced` y
  saber por qué.
- TODO 3 (retry loop, 20 min): la parte más sustancial. La fricción típica: olvidar
  pasar el `feedback` al siguiente `execute_extraction`, o no resetear bien entre
  intentos. El test `test_clear_email_extraction` falla rápido si el loop está mal.
- Few-shot extra (10 min): que escriban ejemplos con RAZONAMIENTO. Si solo ponen
  input→output sin el "por qué", recuérdales que el modelo aprende del razonamiento.

**Hitos esperables:**
- 0-15 min: TODO 1. Algún pair adelantado ya con TODO 2.
- 15-40 min: TODO 3 — el grueso del tiempo.
- 40-53 min: few-shot extra + depurar tests que fallan.

**Si un pair termina pronto:** el bonus de la Batch API en `starter/README.md` — implementar
la versión batch y comparar. O añadir el campo `extraction_confidence` y discutir si el
self-reported confidence es fiable (spoiler del exam: no lo es).

### 90-105 min · Discusión preguntas tipo exam (15 min)

- 7 preguntas en `exam-questions/session-03-questions.md`.
- La pregunta 6 (few-shot vs más prosa) es la que más conecta con un patrón recurrente
  del exam — asegúrate de que el grupo lo internaliza.

### 105-120 min · Anti-pattern showcase (15 min)

- `json_in_prose.py`: ejecútalo 3-4 veces EN VIVO. La gracia es que es no-determinista
  — a veces funciona, a veces el `json.loads()` peta. Ese "a veces funciona" es
  exactamente lo que lo hace peligroso (pasa los tests en dev).
- `vague_criteria.py`: ejecuta los dos prompts (vago y explícito) y compara la
  consistencia entre runs.
- Cierre: la pregunta del README de anti-patterns sobre por qué "a veces funciona" es
  peor que "nunca funciona".

### Cierre

- Slide 13 + pre-work Sesión 4.
- Mini-encuesta de 60 segundos.

## Después de la sesión

- Push del pipeline al repo capstone.
- Si el concepto nullable/required quedó confuso, 3 min de repaso al inicio de Sesión 4.

## Preguntas frecuentes

**P:** *¿Por qué Pydantic si tool_use ya valida el schema?*
**R:** tool_use valida la SINTAXIS y la ESTRUCTURA (tipos, required, enums). Pydantic
valida la SEMÁNTICA: que `submission_reference` tenga formato SUB_XXX, que `intent_detail`
no esté vacío cuando `intent` es "unclear". Son capas distintas. tool_use elimina el JSON
roto; Pydantic atrapa valores que son válidos como JSON pero incorrectos como datos.

**P:** *¿`tool_choice: "any"` o forced si solo tengo una tool?*
**R:** Con una sola tool, forced (`{"type": "tool", "name": "..."}`) es lo más explícito y
es lo que usamos en la solución. `"any"` también funcionaría (solo hay una opción), pero
forced comunica la intención mejor. `"any"` brilla cuando hay VARIAS tools y quieres
garantizar estructura sin forzar cuál.

**P:** *¿Cuántos few-shot examples son suficientes?*
**R:** 2-4. Más no suele añadir valor y consume tokens. La clave no es la cantidad sino
que cubran los CASOS AMBIGUOS y muestren el razonamiento.

**P:** *Si el email no tiene la info, ¿el retry la encontrará?*
**R:** No. El retry funciona para errores de formato/estructura/aritmética. Si la
información no está en el source, el retry no la inventa (ni debe). Por eso el schema
permite `null` y `unclear` — para que "no está" sea un resultado válido, no un error.

## Señales de que la sesión va bien

- En el hands-on, debate entre pairs sobre qué campos marcar required.
- Risas en el showcase de `json_in_prose.py` cuando el output sale envuelto en markdown.
- Consenso rápido en la pregunta 1 y 6.

## Señales de alerta

- Pairs marcando todo como required "por si acaso" → recordar la regla #1 del slide 5.
- El retry loop entrando en bucle infinito → revisar que `MAX_RETRIES` corta bien.
