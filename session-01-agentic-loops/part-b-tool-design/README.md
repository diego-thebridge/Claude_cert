# Sesión 1 · Parte B — Tool Design y MCP Integration

Segunda mitad de la Sesión 1 del plan de 5 sesiones. La Parte A (agentic loops) está en la carpeta padre `session-01-agentic-loops/`. Esta parte cubre **Domain 2 completo (TS 2.1–2.5)**.

## Qué se construye

En la Parte A los participantes implementaron el loop con 2 tools que tienen descripciones **intencionalmente malas** (`"Retrieves student information."` / `"Retrieves submission details."`). En la Parte B:

1. **Mejoran las descripciones** de esas 2 tools para que Claude las route bien.
2. **Añaden las 2 tools restantes** del capstone: `validate_against_rubric` y `escalate_to_instructor`.
3. **Implementan structured errors** en las 4 tools (errorCategory, isRetryable, mensaje humano).
4. Distribuyen las tools por rol (preview del scoped tool access que se profundiza en Sesión 4).

## Estructura

```
part-b-tool-design/
├── README.md                          ← este archivo
├── EXERCISE.md                        ← instrucciones del ejercicio
├── starter/
│   └── tools/
│       ├── validate_against_rubric.py ← descripción mala, sin structured errors
│       └── escalate_to_instructor.py  ← descripción mala, sin structured errors
├── solution/
│   └── tools_improved.py              ← las 4 tools con descripciones buenas + structured errors
├── anti-patterns/
│   ├── README.md
│   └── generic_descriptions_and_errors.py
└── exam-questions/
    └── part-b-questions.md            ← 4 preguntas tipo exam sobre tool design
```

## Timing dentro de la Sesión 1 (120 min total)

| Bloque | Min | Parte |
|---|---|---|
| Apertura + recap programa | 10 | — |
| Teoría: agentic loop + anti-patterns | 15 | A |
| Hands-on Parte A: implementar el loop | 35 | A |
| Teoría: tool descriptions + structured errors | 15 | **B** |
| Hands-on Parte B: mejorar descriptions + 2 tools nuevas + structured errors | 30 | **B** |
| Discusión preguntas exam (A + B) + anti-pattern showcase | 15 | A + B |

## Pre-requisito

Haber completado la Parte A (el loop funciona, los 5 tests pasan). Si un pair no terminó la Parte A, que lo haga primero — la Parte B asume el loop funcionando.

## Conexión con el capstone

Al terminar la Sesión 1 completa, el capstone tiene: agentic loop funcional + las 4 MCP tools con descripciones diferenciadas y structured errors. Es el MVP del "Final Project Review Agent".
