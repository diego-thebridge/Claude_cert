# Sesión 2 — Claude Code: Configuración y Workflows

> Slides en Markdown. Cada `---` marca un slide. Convertir con Marp/Pandoc/Slidev.

---

## Slide 1 · Bienvenida

**Sesión 2 · Claude Code: Configuración y Workflows**

Domain 3 (20% del exam) — el segundo domain con más peso después de Agentic Architecture.

Hoy: configurar el repo capstone como lo haría un equipo de desarrollo real.

---

## Slide 2 · Objetivos

Al terminar sabrás:

- Configurar la jerarquía CLAUDE.md (user / project / directory) correctamente.
- Crear `.claude/rules/` con path globs para convenciones condicionales.
- Distinguir slash commands de skills, y cuándo usar cada uno.
- Decidir entre plan mode y direct execution con criterios concretos.
- Integrar Claude Code en CI/CD con el flag `-p`.

---

## Slide 3 · La jerarquía CLAUDE.md

Tres niveles, del más amplio al más específico:

| Nivel | Ubicación | Compartido vía git |
|---|---|---|
| **User** | `~/.claude/CLAUDE.md` | ❌ NO — solo para ti |
| **Project** | `.claude/CLAUDE.md` o `CLAUDE.md` (root) | ✅ SÍ — todo el equipo |
| **Directory** | `subdir/CLAUDE.md` | ✅ SÍ — aplica a esa carpeta |

**El error #1 del exam:** un team member "no recibe" instrucciones → casi siempre porque están en `~/.claude/` (user) en vez de `.claude/` (project).

---

## Slide 4 · `@import` para modularidad

CLAUDE.md puede referenciar archivos externos con `@path`:

```markdown
# Project CLAUDE.md

Coding standards: @./standards/coding-style.md
Testing requirements: @./standards/testing-requirements.md
Project overview: @README.md
```

- `@` pegado al path, sin espacio.
- Paths relativos se resuelven respecto al archivo que importa.
- Profundidad máxima de anidamiento: 5.

Evita el CLAUDE.md monstruoso — cada paquete importa solo lo relevante.

---

## Slide 5 · `.claude/rules/` con path globs

Alternativa a un CLAUDE.md monolítico. Rules por tema, con **YAML frontmatter** que las activa condicionalmente:

```yaml
---
paths: ["**/*.test.py", "**/test_*.py"]
---

Tests usan pytest con describe/it implícito por funciones.
Usar fixtures y data factories, no hardcodear.
No mockear la BBDD — usar una BBDD de test.
```

La rule se carga **solo** cuando Claude edita un archivo que matchea el glob → ahorra contexto.

---

## Slide 6 · rules con globs vs subdir/CLAUDE.md

**Cuándo cada uno:**

- **`.claude/rules/` con `paths:`** → la convención atraviesa varios directorios (tests dispersos, migraciones, archivos por extensión).
- **`subdir/CLAUDE.md`** → la convención está atada a una carpeta concreta y no se necesita fuera.

Ejemplo capstone:
- `rules/testing.md` con `paths: ["**/test_*.py"]` → tests están repartidos.
- `agents/CLAUDE.md` → convenciones específicas de la carpeta de agentes.

---

## Slide 7 · Slash commands vs Skills

**Slash command** (`.claude/commands/foo.md`): atajo invocable, prompt template, sin frontmatter especial. Ej: `/review`, `/lint`.

**Skill** (`.claude/skills/[name]/SKILL.md`): workflow reusable con frontmatter:

| Frontmatter | Qué hace |
|---|---|
| `context: fork` | Corre en sub-agente aislado — output verboso no contamina la sesión |
| `allowed-tools` | Restringe qué tools puede usar (seguridad) |
| `argument-hint` | Pide un argumento si se invoca sin parámetros |

> Nota: en versiones recientes commands y skills se unifican — ambos crean `/name`. El formato `.claude/commands/` sigue soportado.

---

## Slide 8 · Project scope vs User scope

| | Project | User |
|---|---|---|
| Commands | `.claude/commands/` | `~/.claude/commands/` |
| Skills | `.claude/skills/` | `~/.claude/skills/` |
| Compartido vía git | ✅ SÍ | ❌ NO |

**Variante personal de un skill del equipo:** créala en `~/.claude/skills/` con **nombre distinto** para no pisar a los compañeros.

---

## Slide 9 · Plan mode vs Direct execution

**Plan mode** → el modelo solo investiga y planifica, no toca nada. Produce un plan que apruebas.

Úsalo cuando: cambios multi-archivo, decisiones arquitectónicas, varios approaches válidos, codebase desconocido, migraciones de librería de 45+ archivos.

**Direct execution** → ejecuta directamente.

Úsalo cuando: fix de un solo archivo con stack trace claro, añadir una validación, cambio bien acotado.

**Combinado:** plan mode para investigar → apruebas → direct execution para implementar.

---

## Slide 10 · El Explore subagent

Subagente especializado para explorar el codebase:

- Aísla el output verboso de descubrimiento.
- Devuelve solo un summary.
- Previene el agotamiento del contexto en tareas multi-fase.

No confundir: plan mode es un *modo*, Explore subagent es una *herramienta* dentro del flujo.

---

## Slide 11 · Claude Code en CI/CD

**El flag `-p` (o `--print`):**

```bash
claude -p "Analyze this pull request for security issues"
```

- Modo no-interactivo: procesa el prompt, imprime a stdout, sale.
- **La única forma correcta** de correr Claude Code en CI/CD.
- Sin `-p`, el job se cuelga esperando input interactivo.

**Output estructurado para CI:**

```bash
claude -p "Review this PR" --output-format json --json-schema '{...}'
```

El resultado se parsea para postear comentarios inline automáticamente.

---

## Slide 12 · Hands-on (55 min)

Configurar el repo capstone como si lo recibiera un nuevo dev:

1. `CLAUDE.md` de proyecto con estándares de código y testing.
2. `.claude/rules/testing.md` con `paths: ["**/test_*.py"]`.
3. Slash command `/review` en `.claude/commands/`.
4. Skill `/explore` con `context: fork` en `.claude/skills/`.
5. Workflow CI que corre `claude -p` con `--output-format json`.
6. Probar plan mode (tarea ambigua) vs direct execution (tarea acotada).

Instrucciones completas en `starter/README.md`.

---

## Slide 13 · Cierre

**Lo que has aprendido:**

- ✅ La jerarquía CLAUDE.md y dónde va cada cosa.
- ✅ rules con path globs vs subdir CLAUDE.md.
- ✅ Commands vs skills, project vs user scope.
- ✅ Plan mode vs direct execution.
- ✅ Claude Code en CI/CD con `-p`.

**Pre-work para Sesión 3:**

- Anthropic Academy: cursos de prompt engineering.
- Guía companion: Capítulos 6 y 7 + Parte II §4.1–4.6.

**Preguntas tipo exam:** `exam-questions/session-02-questions.md` — 7 preguntas con explicaciones.
