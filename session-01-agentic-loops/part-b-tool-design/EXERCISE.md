# Ejercicio — Parte B: Tool Design y MCP

## Contexto

Tu agente de la Parte A funciona, pero tiene dos problemas que vas a arreglar:

1. **Las descripciones de las tools son genéricas.** `get_student` dice `"Retrieves student information."` y `lookup_submission` dice `"Retrieves submission details."`. Cuando un instructor pregunta algo ambiguo, Claude se confunde sobre cuál llamar.

2. **Los errores no están estructurados.** Si una tool falla, devuelve un string plano. El agente no puede decidir si reintentar, escalar, o explicar al usuario.

Además, el capstone necesita **2 tools más** para estar completo: `validate_against_rubric` y `escalate_to_instructor`.

## Tarea 1 — Mejorar las descripciones (15 min)

Reescribe las descripciones de `get_student` y `lookup_submission` (en `../starter/tools/`). Una buena descripción incluye:

- Qué hace la tool y qué devuelve.
- Formato de los inputs, con ejemplos.
- Edge cases y constraints.
- **Cuándo usar esta tool vs las alternativas similares.**

Criterio de éxito: dado el query ambiguo `"check the final project for Ana"`, Claude debe llamar primero a `get_student` (para resolver "Ana" → student_id) y luego a `lookup_submission`. Con las descripciones malas, a veces salta directo a `lookup_submission` con "Ana" como input.

## Tarea 2 — Añadir las 2 tools nuevas (10 min)

En `../starter/tools/` tienes los esqueletos de:

- `validate_against_rubric.py` — valida una submission contra la rúbrica del proyecto. Devuelve scores por criterio.
- `escalate_to_instructor.py` — escala un caso a un instructor humano con un handoff estructurado.

Vienen con descripciones malas. Mejóralas siguiendo el mismo criterio de la Tarea 1.

## Tarea 3 — Structured errors en las 4 tools (15 min)

Refactoriza las 4 tools para que, cuando fallen, devuelvan un error estructurado en lugar de un string plano:

```python
{
    "isError": True,
    "errorCategory": "transient" | "validation" | "business" | "permission",
    "isRetryable": True | False,
    "message": "mensaje legible para humano",
    "attempted_query": { ... }   # qué se intentó
}
```

Y distingue siempre **fallo de acceso** (timeout → retryable) de **resultado vacío válido** (la query funcionó, no hay matches → no es error).

Casos a cubrir:
- `get_student` con un student_id que no existe → `validation`, no retryable.
- `lookup_submission` con timeout simulado → `transient`, retryable.
- `validate_against_rubric` cuando la rúbrica del proyecto no está disponible → `business`, no retryable, con mensaje explicando al usuario.
- `escalate_to_instructor` cuando no hay instructores disponibles → `transient`, retryable.

## Cómo verificar

```bash
cd ../starter   # o donde tengas el código de la Parte A
pytest tests/ -v
```

Hay tests nuevos en `tests/test_tools_partb.py` (pídeselos al facilitator o están en el repo capstone). Verifican: routing correcto en queries ambiguas, las 4 tools registradas, y structured errors en los 4 casos de fallo.

## Bonus (si terminas pronto)

- Añade un 5º caso de error que sea un `permission` error (ej: el instructor que pregunta no tiene permiso sobre la cohorte de ese alumno).
- Escribe una tool description tan buena que funcione incluso con el query más ambiguo que se te ocurra. Compártela con el grupo.

## Después

Discusión grupal de las 4 preguntas tipo exam en `../exam-questions/part-b-questions.md` + el anti-pattern showcase.
