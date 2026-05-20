# Sesión 3 — Prompt Engineering y Structured Output

Kit completo para la Sesión 3 del plan de 5 sesiones. Cubre **Domain 4 completo (TS 4.1–4.6)**.

## Domain principal cubierto

- **Domain 4: Prompt Engineering & Structured Output** — `tool_use` con JSON schemas, `tool_choice`, few-shot prompting, criterios explícitos vs vagos, validation-retry loops, Message Batches API, multi-pass review architectures.

## Fase del capstone

Al terminar la Sesión 3, el "Final Project Review Agent" tiene un **pipeline de extracción**: procesa emails entrantes de alumnos (texto no estructurado) y produce registros JSON validados con schema, con un loop de validation-retry. Es la pieza que conecta el mundo desordenado de los inputs reales con el agente estructurado de las sesiones 1-2.

## Estructura del kit

```
session-03-prompt-engineering/
├── README.md                       ← este archivo
├── slides/
│   └── session-03-slides.md        ← 13 slides en markdown
├── starter/
│   ├── README.md                   ← instrucciones del ejercicio
│   ├── extraction_pipeline.py      ← pipeline con TODOs
│   ├── sample_emails.py            ← 8 emails de alumnos (texto no estructurado)
│   └── tests/test_extraction.py    ← tests del pipeline
├── solution/
│   └── extraction_pipeline.py      ← pipeline completo de referencia
├── anti-patterns/
│   ├── README.md
│   ├── json_in_prose.py            ← pedir JSON en prosa en vez de tool_use
│   └── vague_criteria.py           ← instrucciones vagas vs criterios explícitos
├── exam-questions/
│   └── session-03-questions.md     ← 7 preguntas tipo exam
└── facilitator-notes.md
```

## Cómo facilitar (resumen — detalle en facilitator-notes.md)

| Bloque | Min | Qué |
|---|---|---|
| Apertura + recap | 10 | Recap Sesión 2, objetivos de hoy |
| Teoría | 25 | tool_use + JSON schemas · tool_choice · few-shot · criterios explícitos · retry loops · Batch API · multi-pass review |
| Hands-on | 55 | Construir el pipeline de extracción: schema, tool_choice, few-shot, validation-retry |
| Discusión exam | 15 | 7 preguntas tipo exam |
| Anti-pattern showcase | 15 | JSON en prosa vs tool_use · criterios vagos vs explícitos |

## Pre-requisitos para los participantes

- El repo capstone con el código de Sesiones 1-2.
- Python 3.10+, `anthropic`, `pytest`, y `pydantic` (`pip install pydantic`).

## Pre-work recomendado

- Anthropic Academy: cursos de prompt engineering / structured output.
- Guía companion: Capítulos 6 y 7 + Parte II §4.1–4.6 + Q71, Q72.

## Después de la sesión

- Push del pipeline de extracción al repo capstone.
- Pre-work para Sesión 4: Capítulos 3 (§3.3–3.5), 8, 10, 12 de la guía companion + Q1–Q15 (Multi-agent Research).
