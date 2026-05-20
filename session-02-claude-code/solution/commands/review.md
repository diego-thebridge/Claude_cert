# /review — Code review checklist del equipo (SOLUCIÓN DE REFERENCIA)

> Slash command de proyecto. Va en `.claude/commands/review.md`.
> Project-scoped: todo el equipo lo recibe al hacer `git pull`.

Revisa los cambios actuales (git diff) del Final Project Review Agent contra el checklist
del equipo. Reporta solo issues reales, no estilo menor.

## Checklist

**Tools:**
- ¿Cada tool tiene una descripción que la diferencia de las demás (input format,
  ejemplos, cuándo usarla vs alternativas)?
- ¿Los errores son structured errors (`errorCategory`, `isRetryable`, `message`)?
- ¿Se distingue access failure de valid empty result?

**Agentic loop:**
- ¿La terminación depende de `stop_reason`, no de parsing de texto?
- ¿`MAX_ITERATIONS` es solo salvaguarda, no mecanismo primario?
- ¿Los tool results se añaden al historial entre iteraciones?

**Código:**
- ¿Type hints en las firmas públicas?
- ¿Docstrings en funciones públicas?
- ¿Las tools devuelven JSON strings, no dicts?

**Tests:**
- ¿Hay tests para los comportamientos nuevos?
- ¿Los tests verifican comportamiento observable, no implementación interna?

## Formato del output

Por cada issue encontrado:
```
[SEVERIDAD] path/al/archivo.py:línea
Issue: <descripción concreta>
Fix sugerido: <qué cambiar>
```

Severidades: CRITICAL (bug en runtime), HIGH (anti-pattern del exam), MEDIUM (calidad).
NO reportes: estilo menor, preferencias subjetivas, comentarios ausentes.

Si no hay issues, di "No issues found" — no inventes findings para parecer útil.
