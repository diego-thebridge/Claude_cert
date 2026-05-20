# Starter — Sesión 2: Claude Code

## Estado de partida

El repo capstone tiene el código de la Sesión 1: el agente con su loop y las 4 MCP tools. Estructura aproximada:

```
capstone/
├── agents/
│   └── loop_basic.py
├── tools/
│   ├── get_student.py
│   ├── lookup_submission.py
│   ├── validate_against_rubric.py
│   └── escalate_to_instructor.py
├── data/
│   └── sample_data.py
├── tests/
│   ├── test_loop.py
│   └── test_tools_partb.py
└── requirements.txt
```

**No tiene NADA de configuración `.claude/`.** Eso es lo que vais a añadir hoy. Imaginad que sois un nuevo dev que recibe este repo y quiere que Claude Code trabaje con los estándares del equipo.

## Ejercicio (55 min)

### Tarea 1 — CLAUDE.md de proyecto (10 min)

Crea un `CLAUDE.md` en la raíz del repo con:
- Resumen del proyecto (qué es el Final Project Review Agent).
- Estándares de código Python del equipo (type hints obligatorios, docstrings, etc.).
- Estándares de testing (pytest, cómo se nombran los tests).
- Una decisión arquitectónica (ej: "las tools devuelven siempre JSON strings, nunca dicts").

Verifica con `/memory` que Claude Code lo carga.

### Tarea 2 — Path-specific rules (10 min)

Crea `.claude/rules/testing.md` con frontmatter YAML:

```yaml
---
paths: ["**/test_*.py"]
---
```

...y el cuerpo con las convenciones de testing. Comprueba que la rule se carga **solo** cuando editas un archivo `test_*.py` y no cuando editas una tool.

Pregunta para el grupo: ¿por qué `.claude/rules/` con glob y no un `tests/CLAUDE.md`? (Pista: los tests del capstone están repartidos, no en una sola carpeta.)

### Tarea 3 — Slash command `/review` (10 min)

Crea `.claude/commands/review.md` — un prompt template que ejecute el checklist de code review del equipo sobre los cambios actuales. Debe estar en `.claude/commands/` (project scope) para que todo el equipo lo reciba al hacer `git pull`.

### Tarea 4 — Skill `/explore` con context: fork (10 min)

Crea `.claude/skills/explore/SKILL.md` con frontmatter:

```yaml
---
context: fork
allowed-tools: ["Read", "Grep", "Glob"]
argument-hint: "Directorio o módulo a explorar"
---
```

El skill explora la estructura del codebase y devuelve un summary. El `context: fork` hace que el output verboso no contamine la conversación principal. El `allowed-tools` lo restringe a operaciones de solo lectura.

### Tarea 5 — Workflow de CI (10 min)

Crea un workflow de CI (`.github/workflows/claude-review.yml` o equivalente GitLab) que:
- Corre `claude -p` en modo no-interactivo sobre los cambios de un PR.
- Usa `--output-format json` con un `--json-schema` para producir findings parseables.

### Tarea 6 — Plan mode vs direct execution (5 min)

Prueba en vivo:
- **Plan mode** sobre una tarea ambigua: *"reestructura las 4 tools para que compartan un módulo de errores común"*.
- **Direct execution** sobre una tarea acotada: *"añade un type hint que falta en `get_student`"*.

Observa cuándo plan mode aporta valor y cuándo es overhead.

## Cómo verificar

No hay tests automáticos para esta sesión — la verificación es:
1. `/memory` muestra el CLAUDE.md y las rules cargadas.
2. La rule de testing se carga al editar un `test_*.py` y NO al editar una tool.
3. `/review` y `/explore` aparecen como comandos disponibles.
4. El workflow de CI corre sin colgarse (gracias al flag `-p`).

## Después

- Push de toda la configuración `.claude/` al repo capstone.
- Discusión de las 7 preguntas tipo exam + los 2 anti-patterns.
