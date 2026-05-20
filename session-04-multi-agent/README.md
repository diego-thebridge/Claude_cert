# Sesión 4 — Orquestación Multi-Agente

Kit completo para la Sesión 4 del plan de 5 sesiones. **La sesión más densa conceptualmente del programa.** Cubre **Domain 1 avanzado (TS 1.2, 1.3, 1.4, 1.6) + Domain 5 parcial (TS 5.3, 5.6)**.

## Domains cubiertos

- **Domain 1 — Agentic Architecture & Orchestration (27% del exam):**
  - TS 1.2 — coordinator-subagent (hub-and-spoke, decomposition)
  - TS 1.3 — invocación de subagentes, paso de contexto explícito, paralelismo
  - TS 1.4 — workflows multi-step con enforcement
  - TS 1.6 — task decomposition strategies
- **Domain 5 — Context Management & Reliability (15%):**
  - TS 5.3 — error propagation entre agentes
  - TS 5.6 — preservar provenance en síntesis multi-fuente

## Fase del capstone

El "Final Project Review Agent" se refactoriza de single-agent a **multi-agente**:
- **Coordinator** — recibe peticiones del instructor, decompone, delega.
- **Research subagent** — busca info de alumno y submission (tools de Sesión 1).
- **Review subagent** — valida contra rúbrica (tool de Sesión 1).
- **Synthesis subagent** — combina findings preservando atribución.

Se demuestra paralelismo en peticiones multi-concern (revisar 3 alumnos a la vez) y error propagation estructurada cuando un subagente falla.

## Estructura del kit

```
session-04-multi-agent/
├── README.md                       ← este archivo
├── slides/
│   └── session-04-slides.html      ← 14 slides HTML navegables
├── starter/
│   ├── README.md                   ← instrucciones del ejercicio
│   ├── coordinator.py              ← coordinator con TODOs
│   ├── subagents.py                ← definiciones de subagentes
│   ├── task_tool.py                ← implementación del Task tool con TODOs
│   └── tests/test_multi_agent.py   ← tests
├── solution/
│   ├── coordinator.py              ← coordinator completo
│   ├── subagents.py                ← subagentes completos
│   └── task_tool.py                ← Task tool con paralelismo y error propagation
├── anti-patterns/
│   ├── README.md
│   ├── context_inheritance_assumption.py   ← asumir que el subagente "sabe" el contexto
│   └── sequential_task_calls.py            ← Task calls en respuestas sucesivas (sin paralelismo)
├── exam-questions/
│   └── session-04-questions.md     ← 8 preguntas tipo exam
└── facilitator-notes.md
```

## Cómo facilitar (resumen)

| Bloque | Min | Qué |
|---|---|---|
| Apertura + recap | 10 | Recap Sesión 3, motivación del multi-agente |
| Teoría | 25 | Hub-and-spoke · Task tool · context isolation · paralelismo · tool scoping · error propagation · provenance · iterative refinement |
| Hands-on | 55 | Refactorizar el capstone en multi-agente: coordinator + subagentes con paralelismo y error propagation |
| Discusión exam | 15 | 8 preguntas tipo exam |
| Anti-pattern showcase | 15 | Asumir herencia de contexto · Task calls sucesivas (no paralelismo real) |

## Pre-requisitos

- Repo capstone con código de Sesiones 1-3.
- `pip install anthropic pytest pydantic`

## Pre-work

- Anthropic Academy: cursos de Agent SDK.
- Guía companion: Capítulos 3 (§3.3-3.5), 8, 10, 12 + Parte II §1.2-1.3, §1.6, §5.3, §5.6.
- Q1-Q15 de la guía (15 preguntas dedicadas a Multi-agent Research System).

## Después

- Push del sistema multi-agente al repo capstone.
- Pre-work Sesión 5: Capítulos 9, 11 de la guía + Q63-Q70, Q73-Q76 (Conversational AI).
