# Preguntas tipo exam — Sesión 2 (Claude Code Configuration & Workflows)

7 preguntas multiple choice estilo exam centradas en TS 3.1–3.6. Para discusión grupal.

---

## Pregunta 1

Quieres crear un slash command `/review` que ejecute el checklist de code review del equipo, disponible para todos los devs al clonar el repo. ¿Dónde lo creas?

**A)** En `.claude/commands/` del repositorio del proyecto.
**B)** En `~/.claude/commands/` del home de cada developer.
**C)** En el `CLAUDE.md` del root del proyecto.
**D)** En un `.claude/config.json` con un array `commands`.

**Correcta: A.** Los slash commands de proyecto van en `.claude/commands/`, versionados y disponibles para todos al clonar. B es para comandos personales no compartidos. C es para instrucciones de proyecto, no definiciones de comandos. D describe un mecanismo que no existe.

---

## Pregunta 2

Una ingeniera nueva clona el repo y nota que Claude Code no aplica los estándares de código del equipo, aunque sus compañeros confirman que a ellos sí les funciona. Investigando, los estándares están en `~/.claude/CLAUDE.md` de un dev senior. ¿Fix correcto?

**A)** Que cada dev copie el `~/.claude/CLAUDE.md` del senior a su home.
**B)** Mover los estándares a `.claude/CLAUDE.md` en el repositorio del proyecto.
**C)** Un flag `--shared-config` en el comando de Claude Code.
**D)** `@import` desde un network drive compartido del equipo.

**Correcta: B.** El nivel project se versiona con git y llega a todos automáticamente. A es manual y frágil. C inventa un flag. D introduce dependencias externas y sigue requiriendo setup per-user.

---

## Pregunta 3

Tu codebase tiene tests en formato `test_*.py` repartidos por todo el repo (al lado de cada módulo y también en `tests/`). Quieres que Claude aplique las convenciones de testing automáticamente al editar cualquier archivo de test, sin invocación manual. ¿Cómo?

**A)** Rule en `.claude/rules/` con frontmatter `paths: ["**/test_*.py"]`.
**B)** Todas las convenciones en el root `CLAUDE.md` bajo un header "Testing".
**C)** Un skill en `.claude/skills/` que incluya las convenciones de testing.
**D)** Un `CLAUDE.md` en cada subdirectorio que contenga tests.

**Correcta: A.** `.claude/rules/` con glob aplica por patrón de path sin importar la ubicación — ideal para archivos dispersos. B depende de inferencia. C requiere invocación manual. D no escala a archivos repartidos por muchos directorios.

---

## Pregunta 4

Te asignan reestructurar las 4 tools del agente para que compartan un módulo de errores común. Esto toca los 4 archivos de tools, el agente, y los tests. Hay varias formas de organizar el módulo compartido. ¿Qué approach usas?

**A)** Plan mode para explorar las dependencias y diseñar el módulo compartido antes de tocar nada, luego direct execution para implementar.
**B)** Direct execution con instrucciones detalladas describiendo exactamente cómo estructurar el módulo.
**C)** Direct execution archivo por archivo, cambiando a plan mode si surge complejidad inesperada.
**D)** Direct execution — son solo 4 tools, no es tan complejo.

**Correcta: A.** Cambios multi-archivo + múltiples formas válidas de organizarlo + decisión arquitectónica = plan mode para investigar y diseñar, direct execution para implementar el plan aprobado. B asume que ya conoces la estructura correcta. C ignora que la complejidad ya está descrita. D subestima — toca 4 tools + agente + tests con decisión de diseño.

---

## Pregunta 5

Tu pipeline de CI corre `claude "Review this PR"` y el job se cuelga indefinidamente hasta que el runner lo mata por timeout. ¿Cuál es el fix correcto?

**A)** Añadir el flag `-p`: `claude -p "Review this PR"`.
**B)** Setear `CLAUDE_HEADLESS=true` antes del comando.
**C)** Redirigir stdin desde /dev/null: `claude "Review this PR" < /dev/null`.
**D)** Añadir el flag `--batch`: `claude --batch "Review this PR"`.

**Correcta: A.** `-p` (--print) es la forma documentada de correr Claude Code en modo no-interactivo: procesa, imprime a stdout, sale. B y D inventan features inexistentes. C es un workaround de Unix que no aborda la sintaxis de Claude Code correctamente.

---

## Pregunta 6

Estás creando un skill `/explore` que mapea la estructura del codebase. El output es verboso (10k-30k tokens). Quieres que los devs lo invoquen sin que el output llene su contexto principal. ¿Qué frontmatter usas?

**A)** `allowed-tools: ["Read", "Grep", "Glob"]` para restringir el acceso del skill.
**B)** `context: fork` para correr el skill en un sub-agente aislado.
**C)** `argument-hint: "directorio a explorar"` para garantizar input correcto.
**D)** `output: summary` para comprimir los findings antes de devolverlos.

**Correcta: B.** `context: fork` corre el skill en sub-agente aislado — el output verboso no contamina la conversación principal, solo vuelve el summary. A es para seguridad (qué tools puede usar), no para output isolation. C es para input. D no existe como opción de frontmatter.

---

## Pregunta 7

Necesitas que el output de tu CI review de Claude Code se pueda parsear automáticamente para postear comentarios inline en el PR. ¿Qué combinación de flags usas?

**A)** `-p` solo — el output siempre es parseable.
**B)** `-p --output-format json --json-schema '{...}'` para producir findings estructurados validados contra un schema.
**C)** `-p --verbose` para que el output tenga toda la información necesaria.
**D)** `-p` y luego un regex sobre el texto plano de salida para extraer los findings.

**Correcta: B.** `--output-format json` produce salida en JSON y `--json-schema` la valida contra un schema, garantizando estructura parseable para postear comentarios automáticos. A produce texto no estructurado. C añade verbosidad sin estructura. D es frágil — parsear texto plano con regex es exactamente lo que estos flags evitan.

---

## Idea fuerza para releer antes del exam

> Las trampas favoritas del exam en Claude Code config:
> - "team member no recibe instrucciones" → **mover a project-level** (no copiar manual, no network drive).
> - "convención para archivos dispersos" → **`.claude/rules/` con glob** (no root CLAUDE.md, no subdir CLAUDE.md).
> - "skill con output verboso" → **`context: fork`** (no `allowed-tools`, que es para seguridad).
> - "CI se cuelga" → **flag `-p`** (no env vars inventadas, no workarounds de Unix).
> - "cambio multi-archivo con decisión arquitectónica" → **plan mode → direct execution**.
