# Syllabus — Claude Certified Architect (Foundations)

**Audiencia:** equipo técnico interno · **Objetivo:** todos los participantes aprueban el exam · **Duración:** 7 sesiones × 90 min + capstone asíncrono.

---

## 1. Resumen ejecutivo

El programa combina **teoría compacta + hands-on intensivo + un capstone que crece sesión a sesión**. Cada sesión introduce uno o dos nuevos task statements del exam y los ancla mediante código real sobre el capstone. La filosofía es *build-by-doing*: la teoría se introduce en bloques cortos (≤25 min) y el resto del tiempo es práctica + discusión.

**Domains cubiertos** (con su peso en el exam):

- Domain 1: Agentic Architecture & Orchestration — 27%
- Domain 2: Tool Design & MCP Integration — 18%
- Domain 3: Claude Code Configuration & Workflows — 20%
- Domain 4: Prompt Engineering & Structured Output — 20%
- Domain 5: Context Management & Reliability — 15%

**Outputs por participante al cerrar el programa:**

1. Capstone funcional desplegado (código en repo compartido).
2. Cheat-sheet personal con sus áreas débiles.
3. Mock exam aprobado (≥720 simulado) antes de programar el exam real.

---

## 2. Logística

| Aspecto | Recomendación |
|---|---|
| Cadencia | 1 sesión por semana, durante 7 semanas. Permite digerir entre sesiones. |
| Duración | 90 min con descanso opcional de 5 min. |
| Modalidad | Presencial o videoconf con cámaras. Pair coding en breakout rooms. |
| Pre-work | 30-60 min entre sesiones (lectura del PDF + ejercicio sobre capstone). |
| Repo capstone | Monorepo compartido con branches por participante. Reviews cruzadas como práctica. |
| Tooling | Cuenta API · Claude Code instalado · acceso a un MCP server propio del equipo. |
| Facilitator | Idealmente alguien que ya haya pasado el exam; si no, un líder técnico que se prepare 2 semanas antes. |

**Materiales por sesión** (responsabilidad del facilitator):

- Slides de teoría (10-15 slides, no más).
- Notebook o repo con starter code para el ejercicio.
- 5-7 preguntas tipo exam para discusión grupal.
- Un *anti-pattern showcase* (código plausible pero incorrecto).
- Mini-tarea opcional para entre sesiones.

---

## 2.5. Material de referencia (companion study guide)

Además del exam guide oficial, el programa adopta como **libro de texto de referencia** una guía no oficial de la comunidad ([paullarionov/claude-certified-architect](https://github.com/paullarionov/claude-certified-architect)) que cubre toda la teoría del exam en formato lineal y completa.

Estructura de esa guía:

- **Parte I — 13 capítulos de teoría**: API, tool_use, Agent SDK, MCP, Claude Code, prompt engineering, batches, decomposition, escalation, error handling, context, provenance, built-in tools.
- **Parte II — Notes por domain**: cubre los 5 domains × las ~30 task statements del exam con explicaciones cortas.
- **76 preguntas de práctica** organizadas por scenario con explicaciones (más 12 sample questions del PDF oficial = **88 preguntas totales** para el banco).

Cómo se usa en el programa:

- **Pre-work de cada sesión** apunta a capítulos específicos de la guía (ver cada sesión en sección 4).
- **Mock exams** (sesión 0, sesión 4, sesión 7) usan subconjuntos específicos del banco de 88 preguntas.
- Los participantes consultan la guía como referencia continua durante el capstone.

### Aviso importante: 8 scenarios, no 6

El PDF oficial del exam describe **6 scenarios**, pero los exam-takers de la comunidad reportan que el exam real puede contener un **7º scenario adicional: "Conversational AI Architecture Patterns"**, con foco en context management de conversaciones largas, instruction drift, manejo de preferencias del usuario y prefilling de respuestas. La guía no oficial documenta este scenario con 16 preguntas (Q61–Q76) y nuestro syllabus lo distribuye principalmente en la **sesión 5** (con hooks puntuales en sesiones 2 y 4).

Hay también un 8º scenario reportado ("Agentic AI Tools") cuyo contenido aún no está documentado en la guía. No lo cubrimos explícitamente, pero se solapa con material que ya tratamos en sesiones 1, 2 y 6.

---

## 3. El capstone — "Customer Concern Resolution System"

A lo largo de las 7 sesiones, el equipo construye un sistema que evoluciona en complejidad:

| Fase | Sesiones | Estado del sistema |
|---|---|---|
| MVP | 1–2 | Agente single-loop con 4 MCP tools (`get_customer`, `lookup_order`, `process_refund`, `escalate_to_human`) que resuelve casos simples |
| Hardening | 3 | El mismo agente ya integrado en Claude Code con CLAUDE.md, slash commands, plan mode workflows |
| Estructurado | 4 | Pipeline de extracción que procesa emails entrantes vía tool_use + JSON schema y los pasa al agente |
| Robusto | 5 | Context management (case facts), escalation patterns, hooks para reglas de negocio |
| Multi-agente | 6 | Coordinator + subagentes (research, resolution, audit) con paralelismo y provenance |
| Productivo | 7 | CI pipeline que valida el agente sobre un test set; ready-for-deploy |

Por qué este capstone: hits **los 6 scenarios del PDF oficial + el 7º (Conversational AI Patterns)** que cubrimos en sesión 5. Los participantes verán literalmente las preguntas del exam reflejadas en el código que escribieron.

**Alternativa contextualizada (recomendada para Bridge):** sustituir "customer concern" por algo más relevante al negocio — por ejemplo, un "agente de revisión de proyectos finales" con tools `get_student`, `lookup_submission`, `validate_against_rubric`, `escalate_to_instructor`. La estructura es la misma; el dominio cambia.

---

## 4. Plan sesión a sesión

### Sesión 0 — Kickoff + setup + baseline (45 min, opcional pero recomendado)

**Objetivos:** alineación de expectativas, environment ready, baseline de conocimiento.

**Agenda:**
- (10 min) Por qué este exam, qué valida, formato (4 scenarios × N preguntas, 720+).
- (15 min) Setup colectivo: Claude Code, API key, primer "hello world" con SDK, `.claude/CLAUDE.md` mínimo en el repo capstone.
- (15 min) **Baseline mock exam** — 12 preguntas del PDF (las del Sample Questions). Sin discusión, individual, papel/digital. Solo para que cada uno vea su punto de partida.
- (5 min) Distribución de pre-work para sesión 1.

**Pre-work para sesión 1 (≈40 min lectura):**
- Guía companion · Capítulo 1 (Claude API — Fundamentals).
- Guía companion · Capítulo 3 §3.1 (What is an Agentic Loop) y §3.2 (AgentDefinition).
- Guía companion · Parte II §1.1 (TS 1.1).
- Exam guide oficial · Domain 1 introducción.

---

### Sesión 1 — Agentic loops y tool use fundamentals (90 min)

**Domain principal:** D1 (1.1, parte de 1.3) + base de D2.

**Objetivos:**
1. Implementar un agentic loop correcto basado en `stop_reason`.
2. Reconocer los anti-patterns de loop control.
3. Entender el ciclo `tool_use` → execute → append result → loop.

**Agenda:**
- (15 min) Teoría: el agentic loop, `stop_reason: "tool_use" | "end_turn"`, qué se añade al historial entre iteraciones.
- (40 min) Hands-on: cada participante implementa el loop con 2 tools (`get_customer`, `lookup_order`). El facilitator les pide que rompan el loop a propósito con cada anti-pattern (cap arbitrario, parsing de texto, detectar respuesta vacía) y comparen el comportamiento.
- (20 min) Discusión: 4 preguntas tipo exam sobre loop control. Defender cada respuesta en grupo.
- (15 min) Anti-pattern showcase: código real que parece correcto pero usa `if "done" in response.text` para terminar. ¿Por qué falla?

**Preguntas tipo exam para discusión:**
1. ¿Por qué `stop_reason` es la señal canónica vs parsing de texto?
2. Una opción dice "iterar máximo 10 veces porque la mayoría de casos resuelven en menos". ¿Por qué es trampa pese a sonar pragmática?
3. ¿Qué pasa si el coordinator no añade los tool results al historial entre iteraciones?

**Capstone deliverable:** repo con un agente single-loop funcional con 2 tools, tests unitarios sobre el control de flujo, y un README explicando los anti-patterns evitados.

**Pre-work para sesión 2 (≈45 min lectura):**
- Guía companion · Capítulo 2 (Tools y `tool_use`) completo.
- Guía companion · Capítulo 4 §4.1–4.4 (MCP fundamentos + isError flag).
- Guía companion · Parte II §2.1, §2.2, §2.3 (TS 2.1–2.3).

---

### Sesión 2 — Tool design y MCP integration (90 min)

**Domain principal:** D2 (2.1, 2.2, 2.3).

**Objetivos:**
1. Escribir tool descriptions que diferencian tools similares.
2. Implementar structured errors (errorCategory, isRetryable).
3. Distribuir tools por rol con principio de least privilege.

**Agenda:**
- (20 min) Teoría: descriptions como mecanismo primario de tool selection · structured errors · scoped tool sets · `tool_choice` (`auto`, `any`, forced).
- (40 min) Hands-on en pairs:
  - Punto de partida: dos tools con descripciones genéricas (`"Retrieves customer information"` / `"Retrieves order details"`).
  - Tarea: hacer que Claude las route bien sin tocar el código de las tools, solo descripciones.
  - Implementar structured errors con las 4 categorías + `isRetryable` flag.
  - Refactorizar para que cada tool tenga su contrato distinto (transient/validation/business/permission).
- (20 min) Discusión grupal de 5 preguntas tipo exam.
- (10 min) Anti-pattern showcase: tool con descripción de 2 líneas, error genérico `"Operation failed"`. Diagnosticar qué falla y proponer fix.

**Preguntas tipo exam:**
1. Misrouting entre dos tools similares — ¿first step? Mejorar descriptions vs few-shot vs router pre-LLM vs consolidar.
2. Tool falla con timeout — ¿qué devuelve? Generic vs structured vs swallow.
3. Acceso muy verbose — ¿qué pasa con 18 tools en un solo agente? Cómo afecta a selection reliability.

**Capstone deliverable:** las 4 tools del sistema (`get_customer`, `lookup_order`, `process_refund`, `escalate_to_human`) con descriptions diferenciadas, structured errors, y test suite que verifica routing correcto en queries ambiguas.

**Pre-work para sesión 3 (≈45 min lectura):**
- Guía companion · Capítulo 5 (Claude Code) completo — la pieza más densa del syllabus.
- Guía companion · Capítulo 13 (Built-in Tools).
- Guía companion · Parte II §3.1, §3.2, §3.3, §3.4 (TS 3.1–3.4).

---

### Sesión 3 — Claude Code config + workflows (90 min)

**Domain principal:** D3 (3.1, 3.2, 3.3, 3.4).

**Objetivos:**
1. Configurar la jerarquía CLAUDE.md (user / project / directory) correctamente.
2. Crear path-specific rules con globs y skills con frontmatter.
3. Decidir entre plan mode y direct execution con criterios concretos.

**Agenda:**
- (20 min) Teoría: la jerarquía de config, `@import`, `.claude/rules/` con `paths:` frontmatter, `.claude/skills/` con `context: fork` / `allowed-tools` / `argument-hint`, plan mode vs direct execution.
- (40 min) Hands-on:
  - El equipo configura el repo capstone como si lo recibiera un nuevo dev.
  - Añadir `.claude/CLAUDE.md` con estándares · `.claude/rules/testing.md` con `paths: ["**/*.test.tsx"]` · un `/review` slash command · un skill `/explore` con `context: fork`.
  - Probar plan mode sobre una tarea ambigua (ej: "extraer la lógica de refund a un módulo separado") y direct execution sobre una tarea acotada (ej: "añadir validación de email a `validateEmail()`").
- (20 min) Discusión: las 3 preguntas del PDF sobre Claude Code + 3 más.
- (10 min) Anti-pattern showcase: estándares en `~/.claude/CLAUDE.md` que un nuevo team member no recibe. Diagnóstico.

**Preguntas tipo exam:**
1. Un team member nuevo no recibe ciertas instrucciones. ¿Causa más probable?
2. Convenciones de testing para archivos `.test.tsx` repartidos por todo el repo. ¿Dónde?
3. Migración multi-archivo a `auth-v2`. ¿Plan mode o direct execution?

**Capstone deliverable:** repo capstone con `.claude/` completo: CLAUDE.md, rules, commands, skills. Documentar en el README qué decisión arquitectónica representa cada archivo.

**Pre-work para sesión 4 (≈45 min lectura):**
- Guía companion · Capítulo 2 §2.4 (JSON Schemas) — re-leer.
- Guía companion · Capítulo 6 (Prompt Engineering) completo.
- Guía companion · Capítulo 7 (Message Batches API).
- Guía companion · Parte II §4.1–4.5 (TS 4.1–4.5).
- **Conversational AI patterns relevantes:** revisar Q71 (system prompt placement) y Q72 (prefilling) de la guía.

---

### Sesión 4 — Prompt engineering + structured output (90 min)

**Domain principal:** D4 (4.1, 4.2, 4.3, 4.4, 4.5).

**Objetivos:**
1. Forzar output estructurado con `tool_use` + JSON schema.
2. Aplicar few-shot prompting para casos ambiguos.
3. Implementar validation-retry loops.
4. Decidir entre API síncrona y Message Batches API.

**Agenda:**
- (25 min) Teoría: `tool_use` con JSON schemas como mecanismo de structured output · `tool_choice: "auto" | "any" | forced` · few-shot examples para ambiguous-case handling · retry-with-error-feedback · Batch API (50% cost, 24h window).
- (40 min) Hands-on (pipeline de extracción para procesar emails entrantes):
  - Definir un schema JSON para emails que llegan al agente: `{customer_intent, order_ids, urgency, ...}`.
  - Forzar `tool_choice: "any"` y ver el resultado vs `"auto"` vs forced.
  - Añadir 3 few-shot examples sobre emails ambiguos.
  - Implementar retry: cuando la validation falla, mandar follow-up con el error específico.
- (15 min) Discusión: 5 preguntas tipo exam sobre prompt engineering y batch API.
- (10 min) Anti-pattern showcase: pipeline que pide JSON en prosa con `"please respond in JSON format"`. ¿Por qué tool_use es superior?

**Preguntas tipo exam:**
1. Output inconsistente con prosa detallada — ¿añadir más prosa o ejemplos input/output?
2. Cuándo usar Batch API vs API síncrona.
3. Retry tras schema validation error vs retry tras "información ausente del documento".

**Capstone deliverable:** pipeline de extracción que toma 20 emails de prueba y produce JSON validado con schema, con retry loop documentado.

**Pre-work para sesión 5 (≈50 min lectura — la sesión más cargada):**
- Guía companion · Capítulo 9 (Escalation y Human-in-the-Loop) completo.
- Guía companion · Capítulo 11 (Context Management in Production) completo.
- Guía companion · Capítulo 3 §3.5 (Hooks).
- Guía companion · Parte II §5.1, §5.2, §5.5 (TS 5.1, 5.2, 5.5).
- **Conversational AI Architecture Patterns (Scenario 7):** Q63–Q70 y Q73–Q76 de la guía companion (12 preguntas — críticas si tu exam contiene este scenario).

---

### Sesión 5 — Context management, escalation y conversational patterns (90 min)

**Domain principal:** D5 (5.1, 5.2, 5.3) + D1 (1.4, 1.5).
**Scenarios cubiertos:** Customer Support Agent (S1) + Conversational AI Patterns (S7 de la guía companion).

**Objetivos:**
1. Implementar case facts persistentes para sobrevivir summarization.
2. Diseñar criterios de escalación con few-shot, no sentiment ni confidence scores.
3. Aplicar hooks para enforcement programático.
4. Manejar instruction drift en conversaciones largas (Conversational AI patterns).
5. Resolver requests vagas y preferencias contradictorias del usuario.

**Agenda:**
- (25 min) Teoría:
  - Progressive summarization risks · case facts block · lost-in-the-middle.
  - Escalation patterns (sentiment trap, confidence trap).
  - Hooks (PreToolUse / PostToolUse) vs prompt enforcement.
  - **Conversational AI:** stateless API + necesidad de mandar history completa · instruction drift (atención dilution con assistant turns acumulándose) · hybrid approach a token reduction (extract structured + summarize general + verbatim recent) · clarificar preferencias contradictorias del usuario antes de proceder.
- (40 min) Hands-on:
  - Coger una conversación simulada de 30 turnos con 3 pedidos distintos. Observar dónde el agente confunde montos.
  - Implementar el bloque de case facts (extracción + inyección en cada prompt, fuera del summary).
  - Añadir un PreToolUse hook que bloquea `process_refund` si el monto > $500 y redirige a `escalate_to_human`.
  - Añadir criterios explícitos de escalación + few-shot al system prompt.
  - **Reto Conversational AI:** simular instruction drift al turn 12 — diagnosticar (acumulación de assistant turns) y aplicar mitigación (few-shot examples reemplazando rules verbosas, o injection periódica de reminders).
- (15 min) Discusión: 6 preguntas tipo exam (escalación + context + conversational).
- (10 min) Anti-pattern showcase: (a) agente que escala basado en sentiment analysis. (b) implementación que mantiene "sliding window de últimos 25 turnos" sin extracción estructurada de hechos críticos.

**Preguntas tipo exam:**
1. Agente con 65% FCR escala casos rutinarios y se queda con casos de policy gap. ¿Fix?
2. Tool result con 40 campos cuando solo 5 son relevantes. ¿Qué hacer y dónde?
3. Hook vs prompt para "verificar identidad antes de cualquier operación financiera". ¿Cuál?
4. **(Conversational)** Conversación de 78k tokens — ¿qué estrategia de reducción preserva mejor la información crítica?
5. **(Conversational)** Asistente que pierde guidelines del system prompt al turn 12 — ¿causa raíz?
6. **(Conversational)** Usuario expresa preferencias contradictorias en turnos distintos — ¿qué hace el asistente?

**Capstone deliverable:** sistema completo single-agent con case facts, hook de enforcement, criterios de escalación con few-shot, y manejo robusto de conversaciones largas con extracción estructurada de hechos críticos. Pasar tests sobre 15 casos representativos (incluidos casos de escalación legítima e ilegítima + conversaciones largas con drift).

**Pre-work para sesión 6 (≈50 min lectura — la sesión más conceptualmente densa):**
- Guía companion · Capítulo 3 §3.3, §3.4 (Hub-and-spoke + Task tool).
- Guía companion · Capítulo 8 (Task Decomposition Strategies) completo.
- Guía companion · Capítulo 10 (Error Handling in Multi-agent Systems) completo.
- Guía companion · Capítulo 12 (Preserving Provenance) completo.
- Guía companion · Parte II §1.2, §1.3, §1.6, §5.3, §5.6 (TS multi-agent).
- Releer Q7–Q9 del PDF oficial + Q1–Q15 de la guía companion (15 preguntas dedicadas a Multi-agent Research System).

---

### Sesión 6 — Multi-agent orchestration (90 min)

**Domain principal:** D1 (1.2, 1.3) + D2 (2.3) + D5 (5.3, 5.6).

**Objetivos:**
1. Convertir el agente single en sistema coordinator-subagent.
2. Implementar paralelismo via Task tool en una sola respuesta.
3. Pasar contexto explícito (los subagentes no heredan).
4. Preservar provenance en síntesis.

**Agenda:**
- (25 min) Teoría: hub-and-spoke architecture · Task tool y `allowedTools: ["Task"]` · contexto isolated · paralelismo via multiple Task calls in single response · structured findings con provenance · error propagation entre agentes · iterative refinement.
- (40 min) Hands-on:
  - Refactorizar el sistema en coordinator + 2 subagentes (research + resolution).
  - Hacer que el coordinator emita 2 Task calls en una sola respuesta para casos multi-concern. Medir latencia vs secuencial.
  - Diseñar el contrato de output de cada subagente: `{claim, evidence, source_url, date}`.
  - Simular un timeout en research → subagente devuelve error estructurado → coordinator decide qué hacer.
- (15 min) Discusión: 5 preguntas tipo exam sobre multi-agent.
- (10 min) Anti-pattern showcase: coordinator que asume que el subagente "sabrá" el contexto del cliente sin pasárselo. ¿Por qué falla?

**Preguntas tipo exam:**
1. Topic decomposition demasiado estrecha — ¿qué subagente arreglar?
2. Web search subagent timeout — ¿qué devuelve al coordinator?
3. Synthesis necesita verificar facts frecuentemente — ¿darle todas las tools de research o un verify_fact scoped?

**Capstone deliverable:** sistema multi-agente con 1 coordinator + 2 subagentes, paralelismo demostrado, provenance preservada en el output final. Tests sobre casos multi-concern.

**Pre-work para sesión 7 (≈30 min — sesión final, sobre todo repaso):**
- Releer cheat-sheets propios de scenarios donde tienes áreas débiles.
- Resolver 5–10 preguntas del banco que **no** se hayan visto en el mid-point del programa.
- NO estudiar material nuevo — la sesión 7 es para consolidar, no para incorporar.

---

### Sesión 7 — Mock exam final + walkthrough + plan individual (90 min)

**Objetivos:**
1. Medir progreso vs baseline.
2. Identificar áreas débiles individuales.
3. Plan de estudio personalizado para los días previos al exam.

**Agenda:**
- (5 min) Logística del mock exam.
- (45 min) **Mock exam individual** — 30 preguntas distribuidas across 4 scenarios (los 4 más probables del exam real). Sin discusión durante.
- (30 min) Walkthrough en grupo: cada pregunta, voto rápido (A/B/C/D con manos), discusión solo de las que tienen disenso o muchos errores.
- (10 min) Cada participante anota sus 2-3 áreas más débiles. Si > 3 fails en un domain, plan de re-estudio sobre ese domain antes del exam real.

**Material de mock exam:** banco de preguntas a generar específicamente para esta sesión, siguiendo el estilo y dificultad del PDF. Mantener un repo interno con ese banco para reusar en cohortes futuras.

**Post-sesión:** cada participante programa su exam real para 5-10 días después de la sesión 7. Refrescar cheat-sheets en los días previos. No estudiar nuevo material en las últimas 48h.

---

## 5. Estrategia de mock exams

El banco total disponible es de **88 preguntas** = 12 del PDF oficial + 76 de la guía companion (Q1–Q12 sample del PDF + Q1–Q15 Multi-agent + Q16–Q30 CI/CD + Q31–Q45 Code Generation + Q46–Q60 Customer Support + Q61–Q76 Conversational AI). La estrategia las distribuye en momentos específicos del programa:

### Mock exam #1 — Baseline (Sesión 0, 25 min)

**Set:** las 12 preguntas Sample del PDF oficial.

**Por qué:** son las preguntas con explicación más oficial-grade y cubren los 6 scenarios del PDF. Sirven de baseline antes de cualquier instrucción.

**Output esperado:** cada participante anota su score (típicamente 4–7 / 12 antes de empezar). El gap respecto a 8/12 indica el espacio de aprendizaje.

### Mock exam #2 — Mid-point (Sesión 4, 25 min)

**Set:** 18 preguntas, focused en D1 + D2 + D3 (los 3 domains cubiertos hasta ese momento):
- 6 preguntas del set Customer Support (Q46–Q60 de la guía) — 3 sobre tools, 3 sobre escalation.
- 6 preguntas del set Code Generation (Q31–Q45 de la guía) — 3 sobre CLAUDE.md/skills, 3 sobre plan mode.
- 6 preguntas del set Multi-agent (Q1–Q15 de la guía) — para preview de sesión 6.

**Por qué:** calibra progreso al cruzar la mitad del programa. Si un participante saca <12/18, pair-coding office hours antes de seguir.

### Mock exam #3 — Final (Sesión 7, 45 min)

**Set:** 30 preguntas distribuidas across los 7 scenarios (mismo shape que el exam real con 4 scenarios de 6+1):
- 5 Customer Support (de Q46–Q60 — distintas a las del mid-point).
- 5 Code Generation (de Q31–Q45 — distintas).
- 5 Multi-agent Research (de Q1–Q15 — distintas).
- 5 CI/CD (de Q16–Q30, no se han usado todavía).
- 5 Structured Data Extraction (mezcla de las pocas dedicadas + creación interna si hace falta).
- 5 Conversational AI (de Q61–Q76 — críticas si el exam contiene este scenario).

**Por qué:** simulación completa con cobertura proporcional. 720 simulado = ≥22/30 correctas (~73%).

### Mock exam #4 — Refresco final (Día −2 antes del exam real, 20 min, individual)

**Set:** las preguntas que cada participante falló en el mid-point + final, repetidas. No nuevas — solo reforzar lo que ya identificaste como áreas débiles.

**Importante para los 4 mock exams:**
- Se discuten **en grupo** después (no se devuelven solo con una nota). El valor está en la conversación sobre por qué los distractores son trampas plausibles.
- Mantener un repo interno con las preguntas usadas + las explicaciones. Cohortes futuras heredan este banco más enriquecido.
- Si una pregunta provoca disenso real entre participantes técnicos competentes, marcarla como "ambigua" y revisarla — el exam real evita ambigüedades.

---

## 6. Cómo facilitar bien estas sesiones

**Antes de cada sesión:**
- El facilitator hace primero el ejercicio de hands-on completo, en el repo capstone, contra el reloj. Si tarda más de 40 min, simplificar.
- Tener una versión "solución" en una branch oculta para mostrar al final.
- Preparar 2-3 preguntas de discusión más allá de las prescritas, por si el grupo va rápido.

**Durante:**
- Cortar la teoría a tiempo. Si te pasas, comprime las próximas slides; no extiendas la sesión.
- En hands-on: pair coding. Roles "driver / navigator" alternando cada 15 min.
- Discusión de preguntas exam: el facilitator no da la respuesta primero. Voto a mano alzada → discusión → consenso → confirmación.

**Después:**
- Cada sesión termina con una mini-encuesta (3 preguntas, 60 segundos): ¿qué quedó claro? ¿qué no? ¿qué quieren practicar más?
- El facilitator usa esa retroalimentación para ajustar la siguiente sesión.

---

## 7. Riesgos del programa y cómo mitigarlos

| Riesgo | Síntoma | Mitigación |
|---|---|---|
| El capstone se atrasa | En sesión 4 todavía nadie tiene D1 funcionando | Sesiones de "pair-coding office hours" entre sesiones, opcional para quien va atrasado |
| Disparidad de niveles | Algunos terminan hands-on en 15 min, otros se atascan | Ejercicios opcionales avanzados (ej: añadir streaming, prompt caching) para los rápidos |
| Drop en motivación a media programa | Asistencia baja en sesión 4-5 | Usar el mock exam de mid-point como mojón visible de progreso |
| Mock exams demasiado fáciles | Todos sacan 900+ y luego suspenden el real | Ajustar la dificultad de las preguntas usando feedback de cohortes anteriores. La primera vez, asumir que está calibrado al 80% del real |
| Facilitator menos preparado que el equipo | Rotación: cada sesión la facilita una persona distinta | Lo recomiendo de hecho — el facilitator aprende más que nadie |

---

## 8. Recursos por sesión

Para cada sesión, el equipo necesita acceso a:

- **Exam guide oficial** — PDF de Anthropic con domain weights y sample questions.
- **Guía companion (no oficial)** — [paullarionov/claude-certified-architect](https://github.com/paullarionov/claude-certified-architect): 13 capítulos de teoría + Parte II por TS + 76 preguntas con explicaciones. Se usa como libro de texto principal.
- **Anthropic docs oficiales** — `docs.anthropic.com` y `code.claude.com/docs`:
  - Agent SDK overview, Hooks, Subagents, Sessions (sesiones 1, 5, 6)
  - Claude Code memory, skills, hooks, sub-agents, GitHub Actions, headless (sesión 3, 7)
  - Tool use best practices, JSON schemas (sesiones 2, 4)
  - MCP introduction, Tools, Resources, Servers (sesión 2)
  - Prompt engineering guide, Extended thinking (sesión 4)
  - Anthropic Cookbook con code examples (todas las sesiones)
- **Repo capstone** — privado, con starter code + branch por participante.
- **Banco de preguntas (88 totales)** — 12 PDF oficial + 76 de la guía companion. Distribución específica documentada en sección 5 (Estrategia de mock exams).
- **Cheat-sheets generados durante el programa** — uno por participante por scenario, evolutivos.

---

## 9. Calendario sugerido

| Semana | Sesión | Pre-work (lectura companion guide) |
|---|---|---|
| 0 | Sesión 0: kickoff | — (lectura empieza después) |
| 1 | Sesión 1: agentic loops | Cap 1 + Cap 3 §3.1–3.2 + Parte II §1.1 (≈40 min) |
| 2 | Sesión 2: tool design | Cap 2 + Cap 4 §4.1–4.4 + Parte II §2.1–2.3 (≈45 min) |
| 3 | Sesión 3: Claude Code | Cap 5 + Cap 13 + Parte II §3.1–3.4 (≈45 min) |
| 4 | Sesión 4: prompt engineering | Cap 6 + Cap 7 + Parte II §4.1–4.5 + Q71–Q72 (≈45 min) |
| 5 | Sesión 5: context + escalation + conversational | Cap 9 + Cap 11 + Parte II §5.1–5.2, §5.5 + Q63–Q70, Q73–Q76 (≈50 min) |
| 6 | Sesión 6: multi-agent | Cap 3 §3.3–3.4 + Cap 8, 10, 12 + Parte II §1.2–1.3, §1.6, §5.3, §5.6 + Q1–Q15 multi-agent (≈50 min) |
| 7 | Sesión 7: mock exam final | Repaso de cheat-sheets propios (≈30 min) |
| 8 | — | Cada uno programa su exam |
| 9 | — | Exam |
| 10 | Retro de cohorte | Ajustes para próxima cohorte |

**Carga total de pre-work asíncrono:** ~5 horas distribuidas a lo largo del programa (~45 min/semana). Más el capstone, que añade otras 3-5h asíncronas por participante.

---

## 10. Próximos pasos para el lead del programa

1. **Reservar el slot semanal** con el equipo (90 min, mismo día y hora cada semana).
2. **Distribuir la guía companion** a todos los participantes en sesión 0. Es el material de referencia primario.
3. **Crear el repo capstone** con starter code para sesión 1 (loop básico + 2 tools sin descripción decente — los participantes mejorarán las descriptions en sesión 2). Ya disponible en `session-01-agentic-loops/` del workspace si se quiere reutilizar.
4. **Asignar facilitator(s)** — idealmente rotativo. Cada uno se prepara su sesión con 1 semana de antelación.
5. **Preparar el banco de preguntas** según la distribución de mock exams en sección 5. No hace falta generar nuevas — las 88 ya cubren bien.
6. **Comunicar el programa al equipo** — expectativas (90 min/semana sincronos + ~45 min lectura asíncrona + ~3-5h capstone), capstone, mock exams, exam real al final.
7. **Setup de feedback loops** — encuesta post-sesión, retro de cohorte al final.
8. **Decidir cobertura de Scenario 7 (Conversational AI):** está integrado en sesión 5. Si el equipo no quiere cubrirlo, simplificar la sesión 5 y aceptar que ese ~13% del exam (1 de los 4 scenarios random posibles) no estará preparado.
