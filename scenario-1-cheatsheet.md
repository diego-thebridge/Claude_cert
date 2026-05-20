# Scenario 1 — Customer Support Resolution Agent · Cheat Sheet

## Arquitectura en una línea

`user → API call → stop_reason? → [PreToolUse hook] → tool → [PostToolUse hook] → result added to history → loop` · termina cuando `stop_reason == "end_turn"`.

**4 tools MCP:** `get_customer` (identidad) · `lookup_order` (pedidos) · `process_refund` (acción financiera, debe estar gated) · `escalate_to_human` (handoff estructurado).

**Objetivo:** 80%+ first-contact resolution.

---

## Los 6 botones que se evalúan

### a) Loop control — TS 1.1 · ⚠️ trampa favorita del exam

**Regla:** iterar mientras `stop_reason == "tool_use"` (ejecutar tools, añadir resultados al historial), terminar cuando `stop_reason == "end_turn"`. Punto.

**Anti-patterns explícitos** (los cuatro son distractores típicos):

- ❌ Parsear texto buscando "all done" / "completado" → frágil, dependiente del idioma.
- ❌ Cap de iteraciones como mecanismo *principal* de parada → arbitrario; ok solo como salvaguarda secundaria.
- ❌ Detectar respuesta sin contenido de texto → no correlaciona con terminación.
- ❌ Cualquier alternativa al `stop_reason` → siempre incorrecta.

### b) Tool descriptions — TS 2.1

**Regla:** la descripción de cada tool debe incluir propósito, formato de inputs, ejemplos de queries, edge cases, y *cuándo usar esta tool vs sus alternativas*. Es el mecanismo PRIMARIO de selección del LLM.

**Trampa típica:** ante misrouting entre dos tools similares, los distractores ofrecen "añadir 5-8 few-shot examples", "router pre-LLM", "consolidar las tools en una". El correcto suele ser **mejorar la descripción** porque ataca la causa raíz con menor coste.

### c) Hook vs prompt — TS 1.4 / 1.5

**Regla:** *hook* si la regla tiene consecuencia material (dinero, datos, compliance) o requiere un orden obligatorio. *Prompt* si es criterio interpretativo, tono, o guía estilística.

| Caso | Mecanismo |
|---|---|
| Verificar `get_customer` antes de `process_refund` | hook (PreToolUse, prerequisite gate) |
| Bloquear refund > $500 | hook (PreToolUse, redirige a `escalate_to_human`) |
| Cuándo escalar vs resolver | prompt + few-shot |
| Tono al cliente | prompt |

**Idea fuerza:** prompts son *probabilísticos* (tasa de fallo no-cero); hooks son *determinísticos*. Si una violación cuesta dinero, hookéalo.

### d) Structured errors — TS 2.2

**Regla:** las tools devuelven errores estructurados, no genéricos. Mínimo:

```json
{
  "isError": true,
  "errorCategory": "transient" | "validation" | "business" | "permission",
  "isRetryable": true | false,
  "message": "human-readable",
  "attempted_query": { ... }
}
```

Y se distingue siempre **fallo de acceso** (timeout, retryable) de **resultado vacío válido** (`{"isError": false, "orders": []}`).

**Anti-patterns:** devolver `"Operation failed"` genérico · tragarse el error y devolver vacío como éxito · lanzar excepciones que el SDK reintenta silenciosamente.

### e) Escalación — TS 5.2

**Escalar cuando:**

- el cliente lo pide explícitamente (escalar inmediato, sin investigar primero)
- hay **policy gap** o la política es ambigua sobre el caso
- el agente no puede progresar de forma significativa

**NUNCA escalar basándose en:**

- sentiment / frustración del cliente
- self-reported confidence score del modelo (mal calibrado, peor en casos difíciles)
- "el caso parece complejo" sin criterio concreto

**Cómo implementarlo:** criterios explícitos en system prompt + few-shot examples mostrando casos límite (escalar vs resolver, incluyendo policy gap). No hace falta clasificador ML.

### f) Case facts — TS 5.1

**Regla:** los hechos transaccionales (`customer_id`, `order_ids`, `amounts`, `dates`, `statuses`, `customer_expectations`) viven en un bloque persistente que se inyecta en cada prompt **fuera del summary** de la conversación. Y los outputs verbosos de tools se recortan a los campos relevantes *antes* de que se acumulen.

**Por qué:** progressive summarization condensa números, fechas y expectativas en lenguaje vago. Y el "lost in the middle" hace que datos en mitad de un contexto largo se ignoren.

**Trampa típica:** opciones que proponen `/compact` automático cada N turnos sin escape para los hechos transaccionales.

---

## Reglas rápidas (decisión en 5 segundos)

- ¿La pregunta menciona "deterministic compliance" / consecuencia financiera? → **hook**.
- ¿Misrouting entre tools similares y "first step"? → **mejorar tool descriptions**.
- ¿Confunde fallo de acceso con resultado vacío? → **structured errors con `isRetryable` y `errorCategory`**.
- ¿Sentiment / self-confidence / classifier ML para escalar? → **siempre distractor**. Correcto: criterios explícitos + few-shot.
- ¿Pierde números/fechas en conversaciones largas? → **case facts block fuera del summary**.
- ¿Cómo termina el loop? → **`stop_reason`**, nunca parsing de texto ni iteration cap como mecanismo principal.

---

## Mapping rápido a Task Statements

| Botón | TS | Domain weight |
|---|---|---|
| Loop control | 1.1 | 27% |
| Tool descriptions | 2.1 | 18% |
| Hook vs prompt | 1.4 / 1.5 | 27% |
| Structured errors | 2.2 | 18% |
| Escalación | 5.2 | 15% |
| Case facts | 5.1 | 15% |

Domains primarios del Scenario 1: **Agentic Architecture & Orchestration · Tool Design & MCP Integration · Context Management & Reliability** (≈60% del peso del exam).
