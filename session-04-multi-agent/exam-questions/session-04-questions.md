# Preguntas tipo exam — Sesión 4 (Multi-Agent Orchestration)

8 preguntas multiple choice estilo exam centradas en TS 1.2, 1.3, 1.4, 1.6, 5.3, 5.6.

---

## Pregunta 1

Tu sistema multi-agente investiga el topic *"impacto de la regulación EU AI Act en startups tecnológicas españolas"*. El coordinator descompone en 3 subtopics: "EU AI Act provisions", "startups en España", "impacto financiero". El reporte cubre las primeras dos áreas pero apenas trata cómo afecta a tipos específicos de startup (B2B SaaS, fintech, healthtech). Los subagentes ejecutaron correctamente. ¿Causa raíz?

**A)** El research agent no encontró material sobre tipos de startup.
**B)** La decomposition del coordinator es demasiado estrecha — agrupa todas las startups sin segmentar por sector.
**C)** El synthesis agent compresó demasiado al unificar.
**D)** El report agent no estructuró el output con suficiente granularidad.

**Correcta: B.** Cuando un reporte multi-agente sale incompleto y los subagentes "ejecutaron bien", la causa raíz casi siempre está upstream en la decomposition del coordinator. Es un fallo silencioso porque los logs de los subagentes parecen normales.

---

## Pregunta 2

Tu coordinator delega a un subagente `issue_resolver` para 3 issues de un cliente. En la tercera Task call, el coordinator escribe: *"Resuelve el tercer issue considerando el contexto que ya vimos antes"*. El subagente responde: *"No tengo visibilidad sobre los issues anteriores. ¿Puedes darme detalles?"*. ¿Qué pasó?

**A)** El subagente tiene un bug — debería acceder a la conversation history del coordinator.
**B)** Es comportamiento esperado: subagentes operan con contexto aislado, no heredan la historia del coordinator. El coordinator debe pasar todo explícito en cada Task call.
**C)** El coordinator no incluyó `"Task"` en `allowedTools`.
**D)** El subagente tiene un session timeout que cortó la herencia.

**Correcta: B.** Subagentes reciben SOLO el prompt de la Task call que los spawneó. Ninguna opción que sugiera "shared memory" o "herencia automática" es correcta — el contexto va siempre explícito.

---

## Pregunta 3

Quieres que tu coordinator investigue 4 subtopics independientes en paralelo. Mides la latencia y ves que tarda lo mismo que ejecutarlos secuencialmente. Investigando, ves que el coordinator emite cada Task call en una respuesta distinta. ¿Cuál es el fix?

**A)** Aumentar `max_workers` del thread pool en el handler.
**B)** Instruir al coordinator (via system prompt) a emitir **todas las Task calls paralelizables en una única respuesta** — el paralelismo requiere que se agrupen en un mismo turn.
**C)** Usar `asyncio` en lugar de threads.
**D)** Dividir los subtopics en menos para reducir la latencia total.

**Correcta: B.** La distinción técnica clave: el paralelismo se materializa cuando el coordinator emite **N tool_use blocks en un mismo `response.content`**. Si las emite en respuestas sucesivas, el sistema las ejecuta una tras otra. A y C son cambios de infraestructura que no atacan la causa. D resuelve un problema distinto.

---

## Pregunta 4

Tu research subagent ha dado problemas: a veces, en lugar de hacer web search, intenta llamar a tools del synthesis (`cite_source`, `format_finding`) que también están en su tool set. ¿Mejor mitigación?

**A)** Mejorar las descripciones para que se diferencien claramente.
**B)** Restringir el tool set del research solo a las tools de su rol, eliminando las del synthesis.
**C)** Añadir un system prompt detallado indicándole qué tools usar.
**D)** Implementar un classifier que rechace tool calls fuera del scope.

**Correcta: B.** Principio de least privilege per role. Las opciones A y C tratan con prompts/descriptions un problema que se resuelve estructuralmente eliminando las tools fuera de scope. D es over-engineered.

---

## Pregunta 5

El document analysis subagent procesa 7 documentos. A mitad, uno sufre timeout no recuperable. Ya procesó 3 correctamente. ¿Qué devuelve al coordinator?

**A)** Error genérico `"document analysis unavailable"`.
**B)** Lanzar timeout exception sin manejarla.
**C)** Structured error con `{failure_type, attempted_query, partial_results: [los 3 procesados], alternative_approaches}` para que el coordinator decida.
**D)** Catch silencioso y devolver solo los 3 como output completo.

**Correcta: C.** Structured errors con partial results dan al coordinator info para decidir entre reintentar, alternativo, o proceder con partial. A esconde info. B mata el workflow. D es silent suppression — el coordinator cree que fue éxito.

---

## Pregunta 6

Dos subagentes devuelven datos. Research dice "Gartner 2023 proyectó $500B en 2025". Analysis dice "IDC 2025 midió $390B en 2025". El synthesis debe consolidar. ¿Patrón correcto?

**A)** Elegir IDC 2025 por ser la medición más reciente.
**B)** Promediar y reportar $445B.
**C)** Anotar como contested finding con atribución completa de cada fuente, dejando ver la naturaleza (proyección vs medición) y la discrepancia.
**D)** Descartar ambas y pedir nueva ronda de research.

**Correcta: C.** TS 5.6 — preservar provenance, no resolver arbitrariamente conflictos entre fuentes credibles. A descarta información valiosa (la proyección errada es un dato útil). B oculta los datos originales. D es over-engineered.

---

## Pregunta 7

Tras la primera ronda de delegation, el synthesis output revela que un área (regulación) está poco cubierta — solo 2 fuentes superficiales, mientras las otras tienen 8-12 con buena profundidad. ¿Qué debe hacer el coordinator?

**A)** Aceptar el primer synthesis como reporte final.
**B)** Re-delegar al search subagent una query targeted sobre regulación y re-invocar synthesis.
**C)** Marcar regulación como "out of scope" y limitar el reporte.
**D)** Iterar de cero con TODOS los subagentes, descartando la primera ronda.

**Correcta: B.** Iterative refinement es **targeted, no wholesale**. TS 1.2 explícito: re-delegar a search/analysis con queries targeted, no rebootear el sistema. D descarta trabajo bueno; C abandona el topic; A acepta gap evitable.

---

## Pregunta 8

Tu synthesis subagent necesita verificar facts frecuentemente — añade 40% de latencia por round-trips al coordinator. 85% de verificaciones son simples; 15% requieren investigación profunda. ¿Mejor approach?

**A)** Dar al synthesis un `verify_fact` scoped para el 85% común; las verificaciones complejas siguen delegando al search vía coordinator.
**B)** Acumular todas las verificaciones y mandarlas al final al search en batch.
**C)** Dar al synthesis todas las tools del search.
**D)** Que el search proactivamente cachee context extra anticipando lo que synthesis verificará.

**Correcta: A.** Principio least privilege + scoped cross-role tool para high-frequency need. Resuelve el 85% común localmente, mantiene la coordinación para el 15% complejo. B crea dependencias bloqueantes. C sobre-provisiona violando separation of concerns. D depende de predicción especulativa.

---

## Idea fuerza para releer antes del exam

> Las trampas favoritas del exam en multi-agent:
> - "reporte incompleto, subagentes OK" → **decomposition del coordinator** (upstream, no downstream).
> - "subagente no tiene contexto" → **comportamiento esperado**, el contexto va explícito.
> - "delegar a varios = paralelo" → solo si las Task calls salen en **una sola respuesta**.
> - "subagente usa tools que no le tocan" → **restringir el tool set**, no el prompt.
> - error en subagente → **structured error con partial_results**, nunca genérico ni silent.
> - fuentes credibles con datos distintos → **preservar ambas con atribución** (mismo año = contested, distinto año = temporal).
> - gap en una sola área → **re-delegar targeted**, no redo wholesale.
