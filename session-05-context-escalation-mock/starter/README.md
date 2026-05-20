# Starter — Sesión 5: Robustez para producción

## Contexto

Es la última sesión. El capstone ya es un sistema multi-agente con coordinator,
subagentes, paralelismo y provenance. Hoy le añadimos los tres pilares de
reliability que el exam evalúa.

## Setup

```bash
cd starter
pip install pytest
```

(No necesitas la API key para este hands-on — los tests son puramente de lógica.)

## Ejercicio (30 min)

Completa los **3 TODOs** en `reliability.py`. El hands-on es más corto que en
sesiones anteriores porque el mock exam final consume 60 min de la sesión.

### TODO 1 — `extract_case_facts` (15 min)

Extrae los hechos transaccionales clave de una conversación. El bloque resultante
se inyecta en cada prompt del agente, fuera del summary, para sobrevivir a la
summarization progressive.

Hechos a extraer:
- `student_ids` — formato STU_XXX (usa regex).
- `submission_ids` — formato SUB_XXX (usa regex).
- `instructor_request` — el primer mensaje user (texto literal o resumen corto).
- `mentioned_deadlines` — fechas / plazos mencionados.
- `explicit_concerns` — preocupaciones explícitas ("plagio", "calidad dudosa", etc).

> Es OK que la extracción sea heurística (regex + keywords). El punto es que los
> **datos estructurados sobrevivan** a un `/compact` o resumen.

### TODO 2 — `escalation_handoff_hook` (10 min)

PreToolUse hook que intercepta `escalate_to_instructor`. Bloquea la llamada si
no incluye:
- `student_id` no vacío
- `reason` que NO esté en `GENERIC_REASONS`
- `recommended_action` no vacío

Si bloquea: devuelve `{"block": True, "message": "explicación al agente"}` para
que reintente con el handoff completo.

> Concepto del exam (TS 1.5): hook = determinístico. Una regla que necesita
> garantía (cada escalación con handoff completo) se enforce con hook, no con
> prompt (que sería probabilístico).

### TODO 3 — `ESCALATION_CRITERIA` (5 min)

Reescribe el string con criterios explícitos + 2-3 few-shot examples.

Reglas:
- **ESCALAR cuando:** (1) el instructor lo pide explícito, (2) policy gap, (3) no puedes progresar.
- **NO ESCALAR basándose en:** sentiment / confidence score / "parece complejo".

Cada few-shot example debe mostrar el **razonamiento**, no solo el resultado.

## Cómo verificar

```bash
pytest tests/test_reliability.py -v
```

7 tests:
1. Case facts extrae student_ids.
2. Case facts extrae submission_ids.
3. El bloque formateado tiene los datos clave.
4. El hook bloquea sin student_id.
5. El hook bloquea con reason genérico.
6. El hook deja pasar handoff completo.
7. El hook no interfiere con otras tools.
8. ESCALATION_CRITERIA tiene condiciones explícitas (no solo "sé conservador").
9. ESCALATION_CRITERIA tiene al menos 2 few-shot examples con razonamiento.

## Bonus (si terminas pronto)

- Provoca instruction drift: arma una conversación de 30 turnos donde el agente
  inicialmente respeta la regla "no escalar sin handoff" y observa si la pierde.
  Aplica el hook → comprueba que ahora es imposible escalar sin handoff.
- Implementa un campo `requires_human` calibrado: extrae también del case_facts
  si el instructor pidió explícitamente humano ("hablar con alguien", "instructor").

## Después

El bloque más largo de hoy es el **mock exam final** (45 min + walkthrough).
Cuando todos terminen el ejercicio, el facilitador lanza el mock.
