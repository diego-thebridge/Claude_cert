# Sesión 1 — Agentic Loops y Tool Use Fundamentals

> Slides en formato Markdown. Para convertir a PowerPoint/Keynote, usar [Marp](https://marp.app/), [Pandoc](https://pandoc.org/) o cargar directamente en plataformas que soporten markdown slides (Slidev, Reveal.js, etc.).
>
> Cada `---` marca un nuevo slide.

---

## Slide 1 · Bienvenida

**Sesión 1 · Agentic Loops y Tool Use Fundamentals**

Programa de preparación para el Claude Certified Architect — Foundations

Duración: 90 minutos

Capstone que arrancamos hoy: **Final Project Review Agent** para Bridge.

---

## Slide 2 · Objetivos de la sesión

Al terminar, sabrás:

- Implementar el agentic loop canónico basado en `stop_reason`.
- Reconocer los 4 anti-patterns de loop control que aparecen en el exam.
- Entender cómo se mantiene el historial de conversación entre iteraciones.
- Tener tu primer tool use funcionando.

Domain principal: **D1 (TS 1.1)** · 27% del peso del exam.

---

## Slide 3 · El agentic loop en una imagen

```
                       ┌─────────────────────┐
                       │   user_message      │
                       └─────────┬───────────┘
                                 │
                                 ▼
                       ┌─────────────────────┐
                       │  client.messages    │
                       │     .create()       │  ←──┐
                       └─────────┬───────────┘     │
                                 │                  │
                                 ▼                  │
                       ┌─────────────────────┐     │
                       │  response.stop_     │     │
                       │     reason ?        │     │
                       └────┬───────────┬────┘     │
                            │           │          │
                  "tool_use"│           │"end_turn"│
                            │           │          │
                            ▼           ▼          │
                      ┌──────────┐  ┌─────────┐   │
                      │ execute  │  │ extract │   │
                      │  tools   │  │  text   │   │
                      │ + append │  │ + return│   │
                      │ results  │  └─────────┘   │
                      └────┬─────┘                 │
                           │                       │
                           └───────────────────────┘
```

**3 elementos clave:**
1. La señal de control es `stop_reason` (no el texto, no un cap).
2. Los tool results se añaden al historial entre iteraciones.
3. El loop termina cuando el modelo dice "ya está" via `end_turn`.

---

## Slide 4 · `stop_reason` — la señal canónica

Cada llamada a `client.messages.create()` con tools devuelve un `stop_reason`:

| Valor | Significado | Acción |
|---|---|---|
| `"tool_use"` | El modelo quiere ejecutar una o más tools antes de continuar | Ejecutar las tools, añadir resultados al historial, llamar de nuevo |
| `"end_turn"` | El modelo ha terminado su turno | Extraer el texto final y devolverlo |
| `"max_tokens"` | Hit el límite de tokens | Error: revisar `max_tokens` |
| `"stop_sequence"` | Hit una stop sequence | (raro en este flujo) |

**Para el exam:** `tool_use` y `end_turn` son los únicos dos valores con los que tienes que decidir control de flujo en el loop normal.

---

## Slide 5 · Patrón canónico — pseudocódigo

```python
def run_agent(user_message):
    messages = [{"role": "user", "content": user_message}]

    for _ in range(MAX_ITERATIONS):  # safety net only
        response = client.messages.create(
            model=MODEL, tools=TOOLS, messages=messages, max_tokens=4096
        )

        # Siempre añadir la respuesta del assistant al historial
        messages.append({"role": "assistant", "content": response.content})

        if response.stop_reason == "end_turn":
            return extract_text(response.content)  # ← terminamos

        elif response.stop_reason == "tool_use":
            tool_results = execute_tool_blocks(response.content)
            messages.append({"role": "user", "content": tool_results})
            # ← seguimos iterando

        else:
            raise ValueError(...)  # defensivo

    raise RuntimeError("MAX_ITERATIONS hit")  # fallback, no normal
```

---

## Slide 6 · Los 4 anti-patterns que el exam te va a tirar

| # | Anti-pattern | Por qué falla |
|---|---|---|
| 1 | Cap de iteraciones como mecanismo PRIMARIO | Arbitrario; falla en casos legítimos largos; enmascara bugs |
| 2 | Parsear texto buscando "all done", "completed" | Frágil al idioma, estilo, versión del modelo |
| 3 | Terminar cuando no hay texto en la respuesta | Una respuesta solo-tool_use no tiene texto y NO ha terminado |
| 4 | Asumir que el assistant comparte historia automáticamente entre invocaciones | Cada llamada es stateless; tú mantienes el historial |

**Heurística para el exam:** cualquier opción que sustituye `stop_reason` por una heurística inventada es trampa.

---

## Slide 7 · Tool use — anatomía de una respuesta

Cuando `stop_reason == "tool_use"`, `response.content` es una lista de bloques:

```python
response.content = [
    {"type": "text", "text": "Let me look up that student..."},
    {"type": "tool_use", "id": "toolu_01ABC", "name": "get_student",
     "input": {"student_id": "STU_001"}},
    {"type": "tool_use", "id": "toolu_01XYZ", "name": "lookup_submission",
     "input": {"student_id": "STU_001"}},
]
```

Para responder, construyes un mensaje del role `"user"` con tool_results:

```python
messages.append({
    "role": "user",
    "content": [
        {"type": "tool_result", "tool_use_id": "toolu_01ABC", "content": "..."},
        {"type": "tool_result", "tool_use_id": "toolu_01XYZ", "content": "..."},
    ],
})
```

---

## Slide 8 · Tool descriptions — preview de la sesión 2

Las tools tienen descripciones. Las descripciones son cómo el modelo sabe **cuándo usar cuál**.

Ejemplo del starter (intencionalmente malo, lo mejoramos en sesión 2):

```python
{
    "name": "get_student",
    "description": "Retrieves student information.",  # ← genérico
    "input_schema": {...}
}
```

Esto causa misrouting cuando hay tools similares. En sesión 2 aprendemos cómo escribir descripciones que el modelo usa correctamente.

> **Spoiler:** mejorar la descripción es la **respuesta canónica del exam** ante un problema de routing entre tools similares. No few-shot, no router pre-LLM, no consolidar.

---

## Slide 9 · Capstone que arranca aquí

**Final Project Review Agent** — un agente que ayuda a instructores de Bridge a revisar proyectos finales.

| Sesión | Estado del agente |
|---|---|
| 1 (hoy) | Loop básico + 2 tools (`get_student`, `lookup_submission`) |
| 2 | Tool descriptions diferenciadas, structured errors |
| 3 | Integrado en Claude Code con CLAUDE.md, slash commands |
| 4 | Pipeline de extracción de emails con tool_use + JSON schema |
| 5 | Case facts, hooks, escalation patterns |
| 6 | Multi-agente: coordinator + research subagent + review subagent |
| 7 | CI pipeline + mock exam final |

---

## Slide 10 · Hands-on (40 min)

**Pair coding.** Cada pair completa el TODO en `agents/loop_basic.py`.

Estructura:

```bash
cd starter
pip install -r requirements.txt
export ANTHROPIC_API_KEY="sk-ant-..."

# Editar agents/loop_basic.py — completar el TODO

# Cuando crees que está bien:
pytest tests/test_loop.py -v
```

**Cuando los 5 tests pasen, habéis terminado.**

Reglas:
- 25 min: trabajad solos. Si os atascáis, leed los hints del README.
- 25-40 min: si nadie ha pasado los 5, el facilitator da un hint.
- Después: discutimos los 3 anti-patterns juntos.

---

## Slide 11 · Anti-pattern showcase (10 min)

Veremos juntos los 3 archivos de `anti-patterns/`:

1. `loop_with_iteration_cap.py` — el cap como mecanismo primario.
2. `loop_with_text_parsing.py` — buscar "completed" en el texto.
3. `loop_checking_empty.py` — terminar al ver respuesta sin texto.

Para cada uno:

1. Lo abrimos juntos en pantalla.
2. ¿Qué hay de incorrecto?
3. Lo lanzamos en vivo y observamos el comportamiento.
4. Discutimos: ¿qué pregunta del exam atacaría este patrón?

---

## Slide 12 · Cierre

**Lo que has aprendido hoy:**

- ✅ El loop agentic basado en `stop_reason`.
- ✅ Cómo se construyen los `tool_result` blocks.
- ✅ Los 4 anti-patterns de loop control.
- ✅ Has hecho tu primera contribución al capstone.

**Pre-trabajo para sesión 2:**

- Skim Domain 2 del exam guide (TS 2.1, 2.2, 2.3).
- Push de tu solución al repo capstone (branch propio).
- Lectura opcional: Anthropic docs sobre tool use best practices.

**Preguntas tipo exam (para ojear esta semana):**

`exam-questions/session-01-questions.md` — 5 preguntas con explicaciones.
