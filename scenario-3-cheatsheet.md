# Scenario 3 — Multi-Agent Research System · Cheat Sheet

## La idea fuerza del scenario

Aquí construyes un sistema donde un **coordinator** orquesta a varios **subagentes especializados** (search, analysis, synthesis, report). El scenario es el más denso conceptualmente del exam y toca tres dominios pesados: D1 (27%) + D2 (18%) + D5 (15%) = ~60% del peso del exam.

La tensión clave: los subagentes operan **aislados**, así que toda comunicación pasa por el coordinator (hub-and-spoke), y todo contexto debe ir explícito.

---

## Los 7 botones que se evalúan

### a) Decomposition del coordinator — TS 1.2 · 🚩 fallo silencioso

**Framework:** el coordinator descompone el topic en subtopics distribuibles. La calidad de esa decomposition determina la cobertura del reporte final.

**Por qué importa:** es el punto de fallo más insidioso porque es **silencioso** — los logs de los subagentes parecen normales, pero las tareas asignadas no cubren todo el dominio.

**🚩 Patrón de trampa (Q7 PDF):** un reporte sale incompleto y los subagentes "ejecutaron bien". Las opciones culpan a synthesis, search queries o filter del analysis. La correcta es **decomposition demasiado estrecha del coordinator**. *Cuando algo está incompleto en multi-agent, la causa raíz suele estar upstream, no downstream.*

**Mejor pattern:** prompts del coordinator que especifican *research goals + quality criteria* (no step-by-step procedural).

### b) Context passing explícito — TS 1.3

**Framework:** subagentes operan con contexto **aislado**. NO heredan automáticamente la conversation history del coordinator. Todo lo que necesiten saber debe ir **literal en el prompt** de la Task call.

**Trampa típica:** opciones que sugieren "shared memory" o "el subagente accede al contexto del coordinator automáticamente" → no existen.

**Pattern correcto:** incluir findings completos de agentes anteriores literal en el prompt downstream. Usar formatos estructurados que separen content de metadata (URLs, dates, doc names).

### c) Paralelismo via Task tool — TS 1.3

**Framework:** para que los subagentes corran en paralelo, el coordinator emite **múltiples llamadas al Task tool en UNA SOLA respuesta** (múltiples `tool_use` blocks en el mismo `response.content`). Si las emite en respuestas sucesivas, son secuenciales.

**Pre-requisito:** `allowedTools` del coordinator debe incluir `"Task"`. Sin eso, no puede spawnear subagentes en absoluto.

**Trampa típica:** confundir "delegar a varios" con "paralelismo". La distinción técnica está en el *shape* de la respuesta del coordinator.

### d) Tool scoping per role — TS 2.3

**Framework:** cada subagente tiene un tool set **restringido a su rol**. Synthesis NO debería tener `web_search`; research NO debería tener `verify_fact`; etc.

**Por qué:** dar a un agente más tools de las que necesita degrada su tool selection (con 18 tools en lugar de 4-5, la fiabilidad cae notablemente). Y los agentes con tools fuera de su especialización tienden a usarlas mal.

**Patrón híbrido importante (Q9 PDF):** *scoped tool sets per role + scoped cross-role tools para high-frequency needs*. Si synthesis verifica facts mucho, dale un `verify_fact` ligero — pero NO le des todas las tools del research.

### e) Error propagation entre agentes — TS 5.3

**Framework:** subagente devuelve al coordinator **structured error context** cuando no puede recovery local:

```json
{
  "failure_type": "timeout",
  "attempted_query": "...",
  "partial_results": [...],
  "alternative_approaches": [...]
}
```

**Anti-patterns explícitos:**

- ❌ Errores genéricos ("search unavailable") → esconden info necesaria.
- ❌ Silent suppression (empty as success) → engaña al coordinator.
- ❌ Propagar exception y matar workflow → desproporcionado para errores recoverable.

**Patrón:** subagentes implementan recovery LOCAL para transient failures (retry razonable). Solo propagan al coordinator errores que no pueden resolver, **incluyendo** qué se intentó y partial results.

### f) Provenance + manejo de conflictos — TS 5.6 · ⚠ matiz fino

**Framework:** cada finding incluye structured claim-source mapping: `{claim, evidence_excerpt, source_url, publication_date}`. La síntesis **preserva los mappings**; no los descarta al resumir.

**Conflictos REALES (mismo periodo, fuentes credibles, datos incompatibles):**
- Anotar como **contested finding** con atribución completa de cada fuente.
- Reporte distingue *well-established* vs *contested*.
- NO elegir arbitrariamente, NO promediar.

**Diferencias TEMPORALES (no son conflict):**
- Datos de años distintos → preservar ambos con sus fechas.
- TS 5.6 explícito: *"requiring publication/collection dates in structured outputs to prevent temporal differences from being misinterpreted as contradictions"*.
- Ej: "$X en 2023 (fuente A); $Y en 2024 (fuente B)" → no contradicción, evolución.

**⚠ Distinción clave:** el matiz que separa `contested vs evolving` es uno de los más finos del exam. Si la pregunta menciona dos fuentes con cifras distintas, mira las **fechas**: si coinciden → conflict; si difieren → preservación temporal.

### g) Iterative refinement loops — TS 1.2 · 🚩 trampa "redo desde cero"

**Framework:** tras la primera ronda, el coordinator evalúa el synthesis output buscando gaps de cobertura. Si los hay, **re-delega targeted** a los subagentes apropiados con queries específicas, y re-invoca synthesis. Loop hasta cobertura suficiente.

**🚩 Patrón de trampa:** ante gaps detectados, opciones que proponen "iterar TODO desde cero con un decomposition mejor" o "marcar el área como out of scope" → ambas son trampa. La opción "redo everything" suena disciplinada pero es **wasteful** y no ataca la causa raíz cuando solo hay un gap específico.

**Idea fuerza:** iterative refinement es **targeted, no wholesale**. Llenas el gap específico que detectaste, no rebooteas el sistema. Esto se alinea con el principio recurrente del exam: *respuesta proporcionada al problema*.

---

## Reglas rápidas (decisión en 5 segundos)

- **Reporte incompleto, subagentes "ejecutaron bien"?** → causa raíz en **decomposition del coordinator** (upstream, no downstream).
- **Subagente "no tiene contexto" del coordinator?** → comportamiento esperado, contexto debe ir explícito en cada Task call.
- **Latencia alta porque los subagentes no parecen paralelos?** → revisar si el coordinator emite todas las Task calls en una sola respuesta.
- **Subagente usa tools que no le tocan?** → restringir su tool set, no resolverlo con prompt.
- **Subagente falla con timeout?** → structured error context con partial results.
- **Dos fuentes con cifras distintas?** → mira las fechas. Mismo periodo = contested; periodos distintos = preservación temporal.
- **Gap de cobertura en una sola área tras synthesis?** → re-delegar targeted, NO redo desde cero.

---

## Mapping rápido a Task Statements

| Botón | TS |
|---|---|
| Decomposition del coordinator | 1.2 |
| Context passing explícito | 1.3 |
| Paralelismo via Task tool | 1.3 |
| Tool scoping per role | 2.3 |
| Error propagation | 5.3 |
| Provenance + conflictos | 5.6 |
| Iterative refinement loops | 1.2 |

---

## Tres trampas que conviene releer antes del exam

1. 🚩 **Decomposition silencioso:** la causa raíz de un reporte incompleto suele estar upstream en el coordinator, no downstream en los subagentes.
2. ⚠ **Conflict vs temporal:** si dos fuentes credibles dan stats distintos, mira las fechas. Mismo periodo = contested; periodos distintos = evolución temporal preservada.
3. 🚩 **Targeted refinement vs wholesale redo:** ante gaps, llenas el gap específico, no rebooteas el sistema. La opción "redo everything" es casi siempre distractor.

---

## Errores favoritos de los distractores en este scenario

| Distractor sonará... | Pero la respuesta es... |
|---|---|
| "El subagente downstream tiene un bug" (cuando el reporte es incompleto) | "El decomposition upstream es estrecho" |
| "Shared memory entre agentes" | "Context explícito en cada Task call" |
| "Devolver error genérico para no abrumar al coordinator" | "Devolver structured error con partial results" |
| "Elegir la fuente más reciente" / "Promediar" (en conflicts) | "Preservar ambas con atribución" |
| "Iterar todo desde cero" / "Marcar out of scope" (en gaps) | "Re-delegar targeted al área específica" |
| "Mejorar el system prompt para que el subagente no use tools fuera de scope" | "Eliminar las tools fuera de scope del tool set" |
