# Sesión 5 — Contexto, Escalación, Conversational + Mock Exam Final

Kit completo de la **última sesión** del programa. Cubre **Domain 5 (TS 5.1, 5.2, 5.4, 5.5) + Scenario 7 (Conversational AI Patterns)** y culmina con el **mock exam final**.

## Domains y scenarios cubiertos

- **Domain 5 — Context Management & Reliability (15%):**
  - TS 5.1 — case facts persistentes, lost-in-the-middle
  - TS 5.2 — patrones de escalación
  - TS 5.4 — context management en codebases grandes
  - TS 5.5 — workflows con human oversight
- **Scenario 7 — Conversational AI Architecture Patterns:**
  - Stateless API + necesidad de mandar history completa
  - Instruction drift en conversaciones largas
  - Hybrid token reduction
  - Manejo de preferencias contradictorias del usuario
  - Prefilling de respuestas

## Fase del capstone (final)

El "Final Project Review Agent" se endurece para producción:
- **Case facts persistentes** — los hechos críticos sobreviven a la summarization.
- **Hook de enforcement** — bloquea escalaciones sin handoff estructurado.
- **Criterios de escalación explícitos** con few-shot examples (no sentiment, no confidence scores).

Y se ejecuta el **simulacro final del examen** — 30 preguntas en 45 min.

## Estructura del kit

```
session-05-context-escalation-mock/
├── README.md                          ← este archivo
├── slides/
│   └── session-05-slides.html         ← 15 slides HTML
├── starter/
│   ├── README.md                      ← instrucciones del hands-on
│   ├── reliability.py                 ← módulo con 3 TODOs
│   └── tests/test_reliability.py
├── solution/
│   └── reliability.py                 ← módulo completo
├── anti-patterns/
│   ├── README.md
│   ├── sentiment_based_escalation.py
│   └── sliding_window_no_case_facts.py
├── exam-questions/
│   └── session-05-questions.md        ← 8 preguntas tipo exam (para revisar antes del mock)
├── mock-exam-final/
│   ├── README.md                      ← cómo administrar el mock (composición, scoring, walkthrough)
│   └── scoring-and-walkthrough.md
└── facilitator-notes.md
```

## Cómo facilitar (resumen — la sesión es atípica)

| Bloque | Min | Qué |
|---|---|---|
| Apertura + recap programa | 5 | Bienvenida a la última sesión |
| Teoría | 20 | Context · escalación · Conversational AI patterns |
| Hands-on rápido | 30 | Case facts + hook + criterios escalación |
| **Mock exam final** | 45 | 30 preguntas individual |
| Walkthrough en grupo | 15 | Voto + discusión de las preguntas con disenso |
| Cierre + plan individual | 5 | Cada uno anota áreas débiles y programa su examen real |

> **Diferencias con las sesiones anteriores:** hands-on más corto (30 min en vez de 55) porque el mock exam consume 60 min entre prueba y walkthrough. Más teoría conceptual (20 min en vez de 25 min para evitar saturar).

## Pre-requisitos

- Capstone con código de Sesiones 1-4.
- Las **30 preguntas del mock exam** preparadas por el facilitator antes de la sesión (ver `mock-exam-final/README.md` para la composición).

## Pre-work

- Anthropic Academy: cursos de context management / reliability.
- Guía companion: Capítulos 9, 11 + Parte II §5.1, §5.2, §5.5.
- **Conversational AI (crítico si el exam contiene Scenario 7):** Q63-Q70 y Q73-Q76 de la guía companion.

## Después de la sesión — programar el examen real

Cada participante programa su examen para **5-10 días después** de hoy. En los días previos:
- Releer los cheat-sheets de las áreas débiles identificadas en el mock.
- Refrescar las preguntas que falló (mock-exam #4 personalizado).
- No estudiar material nuevo en las últimas 48h.
