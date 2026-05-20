# Plan de Formación — Claude Certified Architect (Foundations)
## Programa de equipo: 1 sesión inicial + 5 sesiones de trabajo

**Audiencia:** equipo técnico de Bridge que se presentará al examen · **Objetivo:** todos aprueban · **Formato:** 1 kickoff (60 min) + 5 sesiones (120 min c/u) + capstone asíncrono.

---

## 1. Datos del examen (a comunicar al equipo en la sesión inicial)

| Parámetro | Valor |
|---|---|
| Nombre | Claude Certified Architect — Foundations (CCA-F) |
| Lanzamiento | 12 marzo 2026 — primera certificación oficial de Anthropic |
| Nivel | 301 (avanzado; asume 6+ meses de experiencia práctica) |
| Formato | 60 preguntas multiple-choice, proctored |
| Duración | 120 minutos |
| Passing score | 720 sobre escala 100–1000 |
| Penalización por fallar | Ninguna — contestar todas las preguntas |
| Estructura | 5 domains, 6 scenarios (4 elegidos al azar en cada examen) |
| Coste | $99/intento · gratis para los primeros 5.000 empleados de empresas del Claude Partner Network |

**Pesos de los domains:**

| Domain | Peso |
|---|---|
| 1. Agentic Architecture & Orchestration | 27% |
| 2. Tool Design & MCP Integration | 18% |
| 3. Claude Code Configuration & Workflows | 20% |
| 4. Prompt Engineering & Structured Output | 20% |
| 5. Context Management & Reliability | 15% |

**Nota sobre scenarios:** el PDF oficial describe 6 scenarios, pero la comunidad reporta un 7º ("Conversational AI Architecture Patterns") y un 8º sin documentar ("Agentic AI Tools"). Este plan cubre los 7 primeros; el 8º se solapa con material de las sesiones 1 y 4.

---

## 2. Registro y acceso (responsabilidad del lead, antes de empezar)

1. **Unir Bridge al Claude Partner Network** — es gratis. Vía `anthropic.com/news/claude-partner-network`.
2. Una vez dentro, los empleados se registran al examen a través del **portal de Skilljar / Anthropic Academy**.
3. Si Bridge entra en los primeros 5.000 empleados de partners, el examen es **gratis**; si no, $99/persona.
4. Programar las fechas de examen de cada participante para **5-10 días después de la sesión 5**.

---

## 3. Recursos del programa

| Recurso | Qué es | Cómo se usa |
|---|---|---|
| **Anthropic Academy** (`anthropic.skilljar.com`) | 13 cursos oficiales gratuitos self-paced | Baseline obligatorio. Cada participante hace los cursos relevantes como pre-work antes de cada sesión |
| **Exam guide oficial** (PDF de Anthropic) | Domain weights, task statements, 12 sample questions, 4 ejercicios | Referencia de estructura + baseline mock exam |
| **Guía companion no oficial** ([paullarionov/claude-certified-architect](https://github.com/paullarionov/claude-certified-architect)) | 13 capítulos de teoría + Parte II por TS + 76 preguntas | Libro de texto principal del programa. Pre-work apunta a capítulos concretos |
| **Guía companion alternativa** ([daronyondem/claude-architect-exam-guide](https://github.com/daronyondem/claude-architect-exam-guide)) | Otra study guide comunitaria | Segunda opinión / preguntas adicionales |
| **Repo capstone** | Monorepo con el "Final Project Review Agent" + branch por participante | Vehículo principal de aprendizaje activo |
| **Kit de Sesión 1 ya generado** | `session-01-agentic-loops/`: slides, starter code, solución, anti-patterns, preguntas, facilitator notes | Reutilizable directamente para la Sesión 1 de este plan |
| **Banco de preguntas** | 88 totales: 12 del PDF + 76 de la guía companion | Distribuido en los mock exams (ver sección 7) |

**Recomendación:** los 13 cursos de Anthropic Academy son la baseline. La filosofía del programa es: *Academy da la teoría base async → las sesiones la anclan con hands-on y discusión → el capstone la consolida → los mock exams la verifican.*

---

## 4. Estructura del programa — visión general

| # | Touchpoint | Duración | Foco | Domains |
|---|---|---|---|---|
| 0 | **Sesión inicial** (kickoff + presentación) | 60 min | Presentar el programa, logística del examen, setup, baseline mock | — |
| 1 | **Sesión 1** — Fundamentos agénticos | 120 min | Agentic loops + tool design + MCP | D1 (base) + D2 |
| 2 | **Sesión 2** — Claude Code | 120 min | CLAUDE.md, rules, skills, plan mode, CI/CD | D3 |
| 3 | **Sesión 3** — Prompt engineering | 120 min | tool_use + JSON schemas, few-shot, validación, batch | D4 |
| 4 | **Sesión 4** — Orquestación multi-agente | 120 min | Coordinator-subagent, paralelismo, error propagation, provenance | D1 (avanzado) + D5 (parcial) |
| 5 | **Sesión 5** — Contexto, escalación, conversacional + Mock exam | 120 min | Context management, escalación, conversational patterns + simulacro final | D5 + Scenario 7 |

**Total síncrono:** 60 min + 5×120 min = **11 horas**. **Async:** ~45 min lectura/semana + ~4-6h capstone repartidas.

> **Decisión de formato a confirmar:** las sesiones están dimensionadas a 120 min (mismo tiempo que el examen real, y necesario para comprimir 7 áreas en 5 sesiones). Si el equipo solo puede hacer 90 min, hay que mover más contenido a pre-work asíncrono y aceptar sesiones más densas.

---

## 5. El capstone — "Final Project Review Agent"

Un agente que asiste a instructores de Bridge en la revisión de proyectos finales de alumnos. Crece a lo largo de las 5 sesiones:

| Fase | Sesión | Estado del sistema |
|---|---|---|
| MVP | 1 | Agente single-loop con 4 MCP tools (`get_student`, `lookup_submission`, `validate_against_rubric`, `escalate_to_instructor`), descriptions diferenciadas, structured errors |
| Hardening | 2 | Integrado en Claude Code: CLAUDE.md, `.claude/rules/`, slash commands, skills, workflow de plan mode |
| Estructurado | 3 | Pipeline de extracción que procesa submissions y emails vía tool_use + JSON schema, con validation-retry |
| Multi-agente | 4 | Refactorizado en coordinator + subagentes (research, review, audit) con paralelismo, error propagation y provenance |
| Robusto | 5 | Case facts persistentes, hooks de enforcement, criterios de escalación, manejo de conversaciones largas |

Al cerrar el programa, el equipo tiene un agente desplegable de uso interno real. Eso consolida el aprendizaje mucho después del examen.

---

## 6. Plan sesión a sesión

### Sesión inicial — Kickoff y presentación (60 min)

**Objetivo:** alinear expectativas, comunicar logística, dejar a todos con el entorno listo y un baseline medido.

**Agenda:**
- (15 min) Presentación del programa: por qué la certificación, qué valida, el formato del examen (60Q/120min/720), coste y registro.
- (10 min) Cómo funciona el programa: 5 sesiones, capstone, mock exams, exam real al final. Expectativas de pre-work (~45 min/semana lectura + capstone).
- (15 min) Setup colectivo: cuentas en Anthropic Academy, Claude Code instalado, API key, acceso al repo capstone. Primer "hello world" con el SDK.
- (15 min) **Baseline mock exam:** las 12 sample questions del PDF oficial. Individual, sin discusión. Solo para que cada uno vea su punto de partida.
- (5 min) Reparto de pre-work para Sesión 1.

**Pre-work para Sesión 1:**
- Anthropic Academy: cursos "Claude 101" + "Building Applications with the Claude API" + "Introduction to Model Context Protocol".
- Guía companion: Capítulos 1, 2, 3 (§3.1–3.2), 4 (§4.1–4.4) + Parte II §1.1, §2.1–2.3.

---

### Sesión 1 — Fundamentos agénticos (120 min)

**Domains:** D1 base (TS 1.1) + D2 completo (TS 2.1–2.5).
**Material reutilizable:** el kit `session-01-agentic-loops/` ya generado cubre la primera mitad de esta sesión.

**Objetivos:**
1. Implementar un agentic loop correcto basado en `stop_reason`.
2. Reconocer los anti-patterns de loop control.
3. Escribir tool descriptions que diferencian tools similares.
4. Implementar structured errors (errorCategory, isRetryable) y distribuir tools por rol.

**Agenda:**
- (20 min) Teoría: el agentic loop · `stop_reason` · los 4 anti-patterns de loop control · tool descriptions como mecanismo primario de selección · structured errors · `tool_choice`.
- (60 min) Hands-on (pair coding):
  - Parte A: implementar el loop con 2 tools (kit ya disponible — `loop_basic.py` con TODOs + tests).
  - Parte B: añadir las 4 tools del capstone con descriptions diferenciadas y structured errors. Hacer que Claude las route bien en queries ambiguas.
- (25 min) Discusión: 8 preguntas tipo exam (4 de loop control del kit + 4 de tool design).
- (15 min) Anti-pattern showcase: los 3 anti-patterns ejecutables del kit + una tool con descripción genérica que causa misrouting.

**Capstone deliverable:** agente single-loop con 4 MCP tools, descriptions diferenciadas, structured errors, test suite que verifica routing correcto.

**Pre-work para Sesión 2:**
- Anthropic Academy: cursos de Claude Code.
- Guía companion: Capítulo 5 completo + Capítulo 13 + Parte II §3.1–3.6.

---

### Sesión 2 — Claude Code: configuración y workflows (120 min)

**Domain:** D3 completo (TS 3.1–3.6, incluye CI/CD).

**Objetivos:**
1. Configurar la jerarquía CLAUDE.md (user / project / directory).
2. Crear path-specific rules con globs y skills con frontmatter.
3. Decidir entre plan mode y direct execution.
4. Integrar Claude Code en CI/CD (flag `-p`, `--output-format json`).

**Agenda:**
- (25 min) Teoría: jerarquía de config · `@import` · `.claude/rules/` con `paths:` · `.claude/skills/` con `context: fork` / `allowed-tools` / `argument-hint` · plan mode vs direct execution · Claude Code en CI/CD.
- (55 min) Hands-on:
  - Configurar el repo capstone como si lo recibiera un nuevo dev: CLAUDE.md, rules, slash command `/review`, skill `/explore` con `context: fork`.
  - Probar plan mode (tarea ambigua) vs direct execution (tarea acotada).
  - Montar un pipeline CI simple que corre Claude Code con `-p` y `--output-format json`.
- (25 min) Discusión: 7 preguntas tipo exam (Claude Code config + CI/CD).
- (15 min) Anti-pattern showcase: estándares en `~/.claude/CLAUDE.md` que un nuevo team member no recibe · CI que cuelga porque le falta el flag `-p`.

**Capstone deliverable:** repo capstone con `.claude/` completo + un workflow CI básico.

**Pre-work para Sesión 3:**
- Anthropic Academy: cursos de prompt engineering / structured output / API avanzada.
- Guía companion: Capítulos 6, 7 + Parte II §4.1–4.6 + Q71, Q72.

---

### Sesión 3 — Prompt engineering y structured output (120 min)

**Domain:** D4 completo (TS 4.1–4.6).

**Objetivos:**
1. Forzar output estructurado con `tool_use` + JSON schema.
2. Aplicar few-shot prompting para casos ambiguos.
3. Implementar validation-retry loops.
4. Decidir entre API síncrona y Message Batches API.
5. Diseñar multi-pass review architectures.

**Agenda:**
- (25 min) Teoría: `tool_use` + JSON schemas · `tool_choice` (auto/any/forced) · few-shot examples · explicit criteria vs vague instructions · retry-with-error-feedback · Batch API (50% coste, 24h window) · multi-instance review.
- (55 min) Hands-on (pipeline de extracción del capstone):
  - Definir schema JSON para submissions/emails entrantes.
  - Forzar `tool_choice: "any"` vs `"auto"` vs forced y comparar.
  - Añadir 3 few-shot examples sobre casos ambiguos.
  - Implementar retry: cuando la validación falla, follow-up con el error específico.
- (25 min) Discusión: 7 preguntas tipo exam.
- (15 min) Anti-pattern showcase: pipeline que pide JSON en prosa con "please respond in JSON" · prompt con "be conservative" en lugar de criterios explícitos.

**Capstone deliverable:** pipeline de extracción que procesa 20 inputs de prueba y produce JSON validado, con retry loop documentado.

**Pre-work para Sesión 4:**
- Anthropic Academy: cursos de Agent SDK / multi-agent.
- Guía companion: Capítulos 3 (§3.3–3.5), 8, 10, 12 + Parte II §1.2, §1.3, §1.6, §5.3, §5.6 + Q1–Q15 (Multi-agent Research).

---

### Sesión 4 — Orquestación multi-agente (120 min)

**Domains:** D1 avanzado (TS 1.2, 1.3, 1.4, 1.6) + D5 parcial (TS 5.3, 5.6).

**Objetivos:**
1. Convertir el agente single en sistema coordinator-subagent.
2. Implementar paralelismo via Task tool en una sola respuesta.
3. Pasar contexto explícito (los subagentes no heredan).
4. Implementar error propagation estructurada entre agentes.
5. Preservar provenance en síntesis.

**Agenda:**
- (25 min) Teoría: hub-and-spoke · Task tool y `allowedTools: ["Task"]` · contexto isolated · paralelismo via multiple Task calls in single response · decomposition (riesgo de demasiado estrecha) · structured findings con provenance · error propagation · iterative refinement.
- (55 min) Hands-on:
  - Refactorizar el capstone en coordinator + 2-3 subagentes.
  - Coordinator emite múltiples Task calls en una sola respuesta — medir latencia vs secuencial.
  - Diseñar el contrato de output de cada subagente: `{claim, evidence, source, date}`.
  - Simular timeout en un subagente → error estructurado → coordinator decide.
- (25 min) Discusión: 7 preguntas tipo exam (multi-agent).
- (15 min) Anti-pattern showcase: coordinator que asume que el subagente "sabrá" el contexto sin pasárselo · subagente que devuelve error genérico "search unavailable".

**Capstone deliverable:** sistema multi-agente con coordinator + subagentes, paralelismo demostrado, error propagation y provenance.

**Pre-work para Sesión 5:**
- Anthropic Academy: cursos de context management / reliability.
- Guía companion: Capítulos 9, 11 + Parte II §5.1, §5.2, §5.5 + Q63–Q70, Q73–Q76 (Conversational AI).

---

### Sesión 5 — Contexto, escalación, conversational + Mock exam final (120 min)

**Domain:** D5 (TS 5.1, 5.2, 5.4, 5.5) + Scenario 7 (Conversational AI Patterns).

**Objetivos:**
1. Implementar case facts persistentes.
2. Diseñar criterios de escalación con few-shot (no sentiment, no confidence scores).
3. Manejar instruction drift y conversaciones largas (Conversational AI patterns).
4. Medir progreso con el mock exam final.

**Agenda:**
- (20 min) Teoría: progressive summarization risks · case facts block · lost-in-the-middle · escalation patterns (sentiment trap, confidence trap) · hooks vs prompt enforcement · Conversational AI: stateless API, instruction drift, hybrid token reduction, preferencias contradictorias del usuario.
- (30 min) Hands-on rápido: añadir case facts + hook de enforcement + criterios de escalación al capstone. Simular instruction drift y aplicar mitigación.
- (45 min) **Mock exam final:** 30 preguntas distribuidas across los scenarios. Individual, sin discusión.
- (20 min) Walkthrough en grupo: voto rápido por pregunta, discusión solo de las que tienen disenso o muchos fallos.
- (5 min) Cada participante anota sus 2-3 áreas débiles y programa su examen real.

**Capstone deliverable:** sistema final completo con context management, escalación y manejo de conversaciones largas. Listo para deploy interno.

**Post-sesión:** cada participante programa su examen real para 5-10 días después. Refresca cheat-sheets en los días previos. Mock exam #4 (refresco) el día -2.

---

## 7. Estrategia de mock exams

El examen real es **60 preguntas / 120 min**. Los mock exams escalan hacia eso:

| Momento | Preguntas | Set | Para qué |
|---|---|---|---|
| Sesión inicial | 12 | Sample questions del PDF oficial | Baseline; cada uno ve su punto de partida |
| Entre sesión 2 y 3 (async, opcional) | 18 | D1+D2+D3 de la guía companion | Calibración de medio camino |
| Sesión 5 | 30 | Mezcla de los 7 scenarios | Simulacro final; 720 ≈ 22/30 correctas |
| Día −2 antes del examen real | Las que cada uno falló antes | Personalizado | Refresco final, sin material nuevo |

**Importante:** los mock exams se discuten **en grupo** después. El valor está en la conversación sobre por qué los distractores son trampas plausibles, no en la nota.

---

## 8. Calendario sugerido

| Semana | Touchpoint | Pre-work |
|---|---|---|
| 0 | Sesión inicial | — (empezar Anthropic Academy después) |
| 1 | Sesión 1: fundamentos agénticos | Academy (Claude 101, API, MCP) + guía Cap 1-4 |
| 2 | Sesión 2: Claude Code | Academy (Claude Code) + guía Cap 5, 13 |
| 3 | Sesión 3: prompt engineering | Academy (prompt eng) + guía Cap 6, 7 |
| 4 | Sesión 4: multi-agente | Academy (Agent SDK) + guía Cap 3, 8, 10, 12 |
| 5 | Sesión 5: contexto + mock final | Academy (context/reliability) + guía Cap 9, 11 |
| 6 | — | Cada uno hace su examen real (5-10 días después de S5) |
| 7 | Retro de cohorte | Ajustes para próxima cohorte |

**Cadencia:** 1 touchpoint por semana. Si el equipo prefiere intensivo, 2 por semana durante 3 semanas también funciona — pero deja al menos 5 días entre la sesión 5 y el examen real.

---

## 9. Próximos pasos para el lead del programa

1. **Unir Bridge al Claude Partner Network** (gratis) y verificar si entráis en los primeros 5.000 empleados (examen gratis).
2. **Reservar el slot semanal** (120 min, mismo día/hora) para 6 semanas.
3. **Distribuir recursos** en la sesión inicial: links a Anthropic Academy, la guía companion, el repo capstone.
4. **Crear el repo capstone** — el kit de Sesión 1 ya está en `session-01-agentic-loops/` y se puede reutilizar tal cual.
5. **Asignar facilitator(s)** — rotativo recomendado (el facilitator aprende más que nadie).
6. **Preparar materiales de sesiones 2-5** — pendiente de generar (la Sesión 1 ya está completa). Mismo formato: slides + starter code + solución + anti-patterns + preguntas + facilitator notes.
7. **Comunicar el compromiso al equipo:** 120 min/semana síncrono + ~45 min lectura + capstone (~1h/semana).
8. **Decidir cobertura del Scenario 7** — está integrado en sesión 5. Si se elimina, ese ~13% del examen (1 de 4 scenarios posibles) queda sin preparar.

---

## Apéndice — Diferencias con el syllabus de 7 sesiones

Existe también una versión de **7 sesiones × 90 min** (`syllabus-claude-certified-architect.md`) con el mismo contenido más espaciado. Diferencias:

| | Plan 5 sesiones (este) | Syllabus 7 sesiones |
|---|---|---|
| Touchpoints | 1 inicial + 5 (120 min) | 1 kickoff + 7 (90 min) |
| Total síncrono | 11 h | ~10.5 h |
| Densidad por sesión | Alta (combina domains) | Media (1 domain por sesión) |
| Mejor para | Equipos que prefieren menos reuniones más largas | Equipos que prefieren digestión más gradual |

Ambos cubren el mismo material y el mismo capstone. La elección es de logística de calendario, no de contenido.
