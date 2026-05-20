# Scenario 2 — Code Generation with Claude Code · Cheat Sheet

## La idea fuerza del scenario

Aquí no diseñas un agente desde cero — **configuras Claude Code** para un equipo. Las decisiones son sobre dónde poner qué archivo, cuándo usar plan mode, y cómo manejar sesiones largas sobre codebases grandes.

Domains primarios: **Claude Code Configuration & Workflows (20%) + Context Management & Reliability (15%)**.

---

## Los 7 botones que se evalúan

### a) Jerarquía de config — TS 3.1 · 🚩 trampa frecuente

**Tres niveles** del más amplio al más específico:

| Nivel | Ubicación | Compartido |
|---|---|---|
| User | `~/.claude/CLAUDE.md`, `~/.claude/commands/` | ❌ NO (per-user) |
| Project | `.claude/CLAUDE.md` o `CLAUDE.md` (root), `.claude/commands/`, `.claude/skills/` | ✅ SÍ (vía git) |
| Directory | `subdir/CLAUDE.md` | ✅ SÍ (vía git) |

Modulariza con `@import otros.md`. Diagnostica con `/memory`.

**🚩 Patrón de trampa:** "un team member no recibe ciertas instrucciones" → 9 de cada 10 veces, el config está en `~/.claude/` (user) en vez de `.claude/` (project). Mover a project-level es el fix canónico. Distractores tentadores: copiar manualmente, network drive con `@import`, flags inventados — todos pierden contra version control.

### b) Path-specific rules — TS 3.3

**Framework:** `.claude/rules/*.md` con frontmatter `paths: ["**/*.test.tsx"]`. Se cargan **solo** al editar archivos que matcheen el glob.

**Cuándo cuál:**

- Path rules → convención que atraviesa varios directorios (tests dispersos, archivos por extensión).
- `subdir/CLAUDE.md` → carpeta entera con reglas propias (`terraform/`, `infra/`).

**Sintaxis del glob:** `**/*.test.tsx` (doble asterisco = cualquier profundidad). Si solo escribes `*.test.tsx` matchea solo el nivel raíz — el exam puede meter esto en un distractor.

**Trampa típica:** opciones que sugieren "consolidar todo en root CLAUDE.md y dejar que Claude infiera qué sección aplica" → el matching explícito vía glob es siempre superior a inferencia.

### c) Slash commands vs skills — TS 3.2

**Slash command** (`.claude/commands/foo.md`) — atajo invocable, sin frontmatter especial. Ej: `/review`, `/lint`.

**Skill** (`.claude/skills/[name]/SKILL.md`) — workflow reusable con frontmatter:

- `context: fork` → corre en sub-agente aislado, **no contamina la conversación principal**. Para output verboso (codebase exploration).
- `allowed-tools: [...]` → restringe qué tools puede usar el skill (safety).
- `argument-hint: "..."` → prompt al usuario si invoca sin argumento.

**Project vs user scope:** project en `.claude/` (compartido), personal en `~/.claude/` (no compartido).

**Trampa típica:** distractores que inventan opciones de frontmatter (`output: summary` o similar) que no existen. `context: fork` es el mecanismo real para output isolation.

### d) Plan mode vs Direct execution — TS 3.4

**Plan mode** → multi-archivo, decisiones arquitectónicas, varios approaches válidos, migraciones de librería que tocan decenas de archivos. Exploras y diseñas antes de tocar.

**Direct execution** → cambio bien acotado, bug con stack trace claro, refactor evidente, una sola función o archivo.

**Combinado válido:** plan mode (investigación) → direct execution (ejecución del plan).

**Trampa típica:** "empezar en direct execution y switch a plan mode si encuentro complejidad" → mal, la complejidad ya está descrita en los requirements; no emerge durante la implementación.

### e) Refinamiento iterativo — TS 3.5 · 🚩 trampa frecuente

**Cuatro técnicas para escenarios distintos:**

1. **Input/output examples** cuando la prosa es ambigua. **2-3 ejemplos > más prosa**.
2. **Test-driven**: tests primero, iterar compartiendo failures.
3. **Interview pattern**: que Claude pregunte para sacar consideraciones que no anticipaste.
4. **Single message vs sequential**: si los issues interactúan, todos juntos; si son independientes, secuencial.

**🚩 Patrón de trampa:** ante output inconsistente, las opciones tentadoras son todas variantes de "más / mejor / más estructurada **prosa**". Las cuatro pierden contra **ejemplos concretos**.

> **Heurística:** si la pregunta menciona "output inconsistente / interpretado de varias formas / ambiguo", busca la opción con **input/output examples**. Las opciones de "más prosa" son distractores casi siempre.

### f) Gestión de sesión — TS 1.7 · 🚩 trampa subtle

- `--resume <name>` → continuar sesión nombrada.
- `fork_session` → branches paralelos desde un baseline compartido (comparar 2 estrategias partiendo del mismo análisis).

**Decisión clave: resume vs fresh start con summary**

| Situación | Opción |
|---|---|
| Cambios pequeños y acotados, contexto previo mayormente válido | `--resume` + informar al agente qué cambió |
| Tool results stale, archivo central cambió, varios archivos analizados modificados | **Fresh session con summary inyectado** |

> **Por qué fresh > resume cuando hay staleness real:** el razonamiento previo del agente está embebido en la conversación con referencias a código (líneas, funciones, control flow) que ya no existe. Decirle "btw cambió" no des-ancla las referencias previas. Fresh start preserva los **findings de alto nivel** y flushea el **razonamiento stale de bajo nivel**.

**🚩 Patrón de trampa:** "decirle al agente qué cambió" suena pragmático, pero cuando el archivo central de la investigación cambió, fresh start es más fiable. El guide lo dice literalmente: *"starting a new session with a structured summary is **more reliable** than resuming with stale tool results"*.

### g) Contexto en codebases grandes — TS 5.4

**Cuatro herramientas contra context degradation:**

1. **Explore subagent / subagent delegation** — aísla output verboso de descubrimiento; devuelve solo summary.
2. **Scratchpad files** — persistir hallazgos clave en disco, sobreviven límites de contexto.
3. **`/compact`** — comprimir cuando contexto se llena (tradeoff: pierdes detalle).
4. **Manifests** — agentes exportan estado, coordinator carga al resume (crash recovery).

**Trampa típica:** "leer todos los archivos relevantes upfront" → exhaustes el contexto antes de empezar. Patrón correcto: Grep para entry points → Read incremental siguiendo imports → scratchpad para no olvidar lo encontrado. Otra trampa: "modelo más grande resuelve el problema" → context degradation no es solo size; es atención y "lost in middle".

---

## Reglas rápidas (decisión en 5 segundos)

- **Team member no recibe instrucciones?** → mover a project-level (`.claude/CLAUDE.md`).
- **Convenciones para archivos dispersos por todo el repo?** → `.claude/rules/` con `paths: ["**/*..."]`.
- **Convenciones para una carpeta entera contenida?** → `subdir/CLAUDE.md`.
- **Skill produce output verboso?** → frontmatter `context: fork`.
- **Cambio simple en un archivo, stack trace claro?** → direct execution.
- **Migración multi-archivo, decisiones de approach?** → plan mode → direct execution.
- **Output inconsistente con prosa detallada?** → 2-3 ejemplos input/output, NO más prosa.
- **Resumir sesión con archivos analizados que cambiaron?** → fresh con summary > `--resume` con info.
- **Codebase grande, context degradation?** → Explore subagent + scratchpad.

---

## Mapping rápido a Task Statements

| Botón | TS |
|---|---|
| Jerarquía de config | 3.1 |
| Path-specific rules | 3.3 |
| Commands vs skills | 3.2 |
| Plan vs direct | 3.4 |
| Refinamiento iterativo | 3.5 |
| Sesión (resume / fork) | 1.7 |
| Contexto en codebases grandes | 5.4 |

---

## Tres trampas que te tocaron en la práctica (releer antes del exam)

1. 🚩 **Config hierarchy:** project-level (VC) gana siempre sobre cualquier truco con user-level + shared drive.
2. 🚩 **Refinamiento:** ejemplos concretos > más prosa. La opción "reorganizar prosa con bullets/headers" es trampa casi siempre.
3. 🚩 **Sesión stale:** fresh start con summary > `--resume` con info, cuando el archivo central cambió.
