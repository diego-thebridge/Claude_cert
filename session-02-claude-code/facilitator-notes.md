# Facilitator Notes — Sesión 2 (Claude Code)

Guía para quien facilita. Léela entera antes de la sesión y, idealmente, configura tú
mismo el repo capstone una vez con cronómetro para calibrar.

## Antes de la sesión

### 1 semana antes

- Lee los slides y haz el ejercicio del starter completo en el repo capstone.
- Configura tú una versión de referencia de `.claude/` (la tienes en `solution/`, pero
  hazla tú para entender los puntos de fricción).
- Prepara un repo de prueba (fork del capstone) donde probar el workflow de CI de verdad.

### Día anterior

- Verifica que todos los participantes tienen el código de Sesión 1 commiteado en sus
  branches del repo capstone.
- Verifica que Claude Code está instalado en las máquinas del equipo.
- Ten lista la `solution/` en una carpeta separada para mostrar al final.

## Durante la sesión (timing — 120 min)

### 0-10 min · Apertura

- (3 min) Recap de Sesión 1: ¿todos tienen el agente con loop + 4 tools funcionando?
  Quien no, que lo termine como pre-trabajo — la Sesión 2 no depende del código, sino del
  repo, así que pueden seguir.
- (4 min) Slides 1-2: objetivos. Énfasis: Domain 3 es el 20% del exam, segundo en peso.
- (3 min) Recordar que hoy NO se escribe código Python — se configura. Cambio de modo
  mental respecto a la Sesión 1.

### 10-35 min · Teoría (25 min)

- (5 min) Slide 3: la jerarquía CLAUDE.md. La tabla user/project/directory. Énfasis
  fuerte en "user NO se versiona". Pregunta al grupo: *"¿quién tiene cosas en su
  `~/.claude/CLAUDE.md` ahora mismo?"* — suele haber confesiones útiles.
- (3 min) Slide 4: `@import`. Rápido.
- (5 min) Slides 5-6: `.claude/rules/` con globs. Este es el concepto más sutil de la
  sesión. Dedica tiempo a la distinción rules-con-glob vs subdir-CLAUDE.md. Usa el
  ejemplo de los tests dispersos del capstone.
- (5 min) Slides 7-8: commands vs skills, project vs user scope. La tabla de frontmatter
  (`context: fork`, `allowed-tools`, `argument-hint`).
- (5 min) Slides 9-10: plan mode vs direct execution + Explore subagent. Aclarar la
  confusión típica: plan mode es un MODO, Explore es una HERRAMIENTA.
- (2 min) Slide 11: el flag `-p` para CI/CD.

> **Si el grupo va rápido:** salta detalles de `@import` y del Explore subagent, son
> los menos pesados en el exam. **Si va lento:** prioriza rules-con-globs y plan mode,
> que son los que más caen.

### 35-90 min · Hands-on (55 min)

- (2 min) Slide 12: instrucciones. Repartir en pairs.
- (53 min) Configurar el repo capstone siguiendo `starter/README.md` (6 tareas).

**Cómo manejar el hands-on:**

- Esta sesión es menos "código" y más "configuración + probar". Los participantes pasan
  más tiempo leyendo docs y probando que escribiendo.
- Pasa por los pairs. Las fricciones típicas:
  - Confunden dónde va cada archivo (`.claude/rules/` vs `.claude/commands/` vs
    `.claude/skills/`). Ten la estructura de carpetas a mano para mostrar.
  - El frontmatter YAML mal formado (faltan los `---`, indentación). Es el bug #1.
  - El workflow de CI: muchos no tienen experiencia con GitHub Actions. Si un pair se
    atasca ahí, que use el `solution/ci/claude-review.yml` como base y se centre en
    entender el flag `-p`, no en la sintaxis de Actions.

**Hitos esperables:**
- 0-15 min: Tareas 1-2 (CLAUDE.md + rules). La parte más conceptual.
- 15-35 min: Tareas 3-4 (command + skill). Aquí está el frontmatter, que da guerra.
- 35-50 min: Tarea 5 (CI workflow). La más técnica para quien no toca CI.
- 50-55 min: Tarea 6 (plan mode vs direct execution en vivo).

**Si un pair termina pronto:** que escriban una rule adicional con un glob distinto
(ej: para `data/`) y verifiquen que carga condicionalmente. O que añadan `allowed-tools`
restrictivos a un command y observen el efecto.

### 90-105 min · Discusión preguntas tipo exam (15 min)

- 7 preguntas en `exam-questions/session-02-questions.md`.
- ~2 min por pregunta. Voto a mano alzada → discusión → confirmación.
- Las preguntas 2 y 5 (user-level config trap, CI hang) conectan directamente con el
  anti-pattern showcase que viene después — puedes hacerlas justo antes para encadenar.

### 105-120 min · Anti-pattern showcase (15 min)

- Los 2 anti-patterns están en `anti-patterns/`. Son escenarios de configuración, no
  código ejecutable.
- Para cada uno: plantea el escenario SIN la solución, deja que el grupo diagnostique,
  luego revela.
- Cierra con la pregunta: *"¿qué tienen en común los dos?"* → ambos pasan la prueba "en
  mi máquina" y solo fallan cuando entra un actor externo (nuevo dev / pipeline).

### Cierre

- Slide 13 + pre-work para Sesión 3.
- Mini-encuesta de 60 segundos.

## Después de la sesión

- Que cada uno haga push de su `.claude/` al repo capstone.
- Si la rule-con-globs quedó confusa para >30% del grupo, dedica 5 min de repaso al
  inicio de la Sesión 3.

## Preguntas frecuentes que pueden salir

**P:** *¿`.claude/commands/` o `.claude/skills/`? Oí que se han unificado.*
**R:** En versiones recientes se unifican — ambos crean `/name`. El formato
`.claude/commands/` sigue soportado y el exam lo referencia. Para la sesión, usa
`.claude/commands/` para el command simple (`/review`) y `.claude/skills/` para el que
necesita frontmatter (`/explore` con `context: fork`). El punto pedagógico es el
frontmatter, no la carpeta.

**P:** *¿Por qué `context: fork` y no simplemente un command normal?*
**R:** Porque `/explore` produce output verboso. Sin `context: fork`, esa verbosidad
entra en la conversación principal y agota el contexto. Con fork, corre aislado y solo
vuelve el summary.

**P:** *¿El `@import` puede traer archivos de fuera del repo?*
**R:** Soporta paths absolutos, pero para config de equipo siempre usa paths relativos
dentro del repo — si no, vuelves a tener el problema del anti-pattern user-level (config
que no viaja con el repo).

**P:** *¿Plan mode hace cambios?*
**R:** No. Plan mode solo investiga y planifica — usa Read/Grep/Glob, no escribe nada.
Produce un plan que apruebas, y luego ejecutas en direct execution. Es exploración segura.

## Señales de que la sesión va bien

- En el hands-on, los pairs probando `/memory` para verificar qué se carga.
- Risas / "ahá" durante el anti-pattern showcase (los dos escenarios son reconocibles).
- En las preguntas exam, consenso rápido en las 2, 3 y 5.

## Señales de alerta

- Mucha confusión sobre dónde va cada archivo → al inicio de Sesión 3, 3 min de repaso
  con la estructura de carpetas en pantalla.
- El frontmatter YAML rompiéndose en muchos pairs → considera dar un snippet de
  frontmatter correcto como referencia rápida (no la solución completa, solo el shape).
