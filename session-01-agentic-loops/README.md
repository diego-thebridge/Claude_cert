# Sesión 1 — Agentic Loops y Tool Use Fundamentals

Kit completo para facilitar la primera sesión del programa de preparación para el Claude Certified Architect (Foundations).

## Domain principal cubierto

- **Domain 1: Agentic Architecture & Orchestration** — TS 1.1 (loop control con `stop_reason`)
- **Domain 2: Tool Design & MCP Integration** — TS 2.1 (intro a tool descriptions; profundización en sesión 2)

## Capstone que arranca aquí

**Final Project Review Agent** — agente que asiste a instructores de Bridge en la revisión de proyectos finales de alumnos. En esta sesión construimos la base: un loop básico con 2 tools (`get_student`, `lookup_submission`). En sesiones posteriores añadiremos validación contra rúbrica, escalación al instructor, y descomposición multi-agente.

## Estructura del kit

```
session-01-agentic-loops/
├── README.md                  ← este archivo
├── slides/
│   └── session-01-slides.md   ← 12 slides en markdown (convertibles a PowerPoint/Keynote)
├── starter/                   ← código que reciben los participantes
│   ├── README.md              ← instrucciones del ejercicio
│   ├── requirements.txt
│   ├── data/sample_data.py
│   ├── tools/
│   │   ├── get_student.py
│   │   └── lookup_submission.py
│   ├── agents/
│   │   └── loop_basic.py      ← incompleto, con TODOs
│   └── tests/test_loop.py
├── solution/
│   └── loop_basic.py          ← solución de referencia (no compartir hasta el final)
├── anti-patterns/             ← código "roto" para discutir en grupo
│   ├── README.md
│   ├── loop_with_iteration_cap.py
│   ├── loop_with_text_parsing.py
│   └── loop_checking_empty.py
├── exam-questions/
│   └── session-01-questions.md ← 5 preguntas tipo exam con explicaciones
└── facilitator-notes.md        ← qué decir, qué demostrar, timing
```

## Cómo facilitar esta sesión (resumen)

| Bloque | Min | Qué | Material |
|---|---|---|---|
| Apertura | 10 | Recap del programa, objetivos de la sesión | slides 1-2 |
| Teoría | 15 | El agentic loop, `stop_reason`, los 4 anti-patterns | slides 3-8 |
| Hands-on | 40 | Pair coding: completar `loop_basic.py` | starter/ |
| Anti-pattern showcase | 10 | Discusión en grupo de los 3 anti-patterns rotos | anti-patterns/ |
| Discusión preguntas exam | 15 | 4-5 preguntas con voto + discusión | exam-questions/ |

Detalle completo en `facilitator-notes.md`.

## Pre-requisitos para los participantes

- Python 3.10+
- Cuenta de Anthropic con API key (variable `ANTHROPIC_API_KEY`)
- IDE de su preferencia
- Haber leído (idealmente) Domain 1 del exam guide oficial

## Pre-trabajo recomendado

15 min antes de la sesión: skim Task Statement 1.1 del exam guide. No es obligatorio pero ayuda a contextualizar.

## Después de la sesión

- Cada participante hace push de su solución al repo capstone (branch propio).
- Pre-trabajo para sesión 2: skim Domain 2 del guide (TS 2.1, 2.2, 2.3).
- Lectura opcional: artículos de Anthropic sobre tool use en `docs.anthropic.com`.

## Notas para el facilitator

- **No mostrar la solución** hasta el final. Los participantes aprenden más al equivocarse.
- **Permitir que el grupo bata el muro**. Si nadie consigue terminar el TODO en 25 min, dar un hint, no la solución.
- **Hacer correr los tres anti-patterns en vivo** durante el showcase. Que los participantes vean en el output del modelo por qué fallan.
