# Anti-patterns showcase — Sesión 1 Parte B

Un archivo con dos anti-patterns de tool design, para discusión grupal (5 min al final de la sesión).

## El archivo

`generic_descriptions_and_errors.py` — contiene una versión del agente con:

1. **Descripciones genéricas** en las 4 tools (`"Validates a submission."`, `"Escalates to an instructor."`, etc.).
2. **Errores genéricos** — todas las tools devuelven `{"error": "operation failed"}` cuando algo va mal.

## Cómo usarlo en la sesión

1. El facilitator abre el archivo y lo ejecuta con un query ambiguo en vivo.
2. Observan dos fallos:
   - **Misrouting:** con descripciones genéricas, Claude llama a la tool equivocada o salta pasos (ej: intenta `validate_against_rubric` antes de confirmar que la submission existe).
   - **Recovery ciego:** con errores genéricos, cuando una tool falla el agente no sabe si reintentar (¿era un timeout?) o explicar al usuario (¿era un business error?). Acaba reintentando errores no-retryables o rindiéndose ante errores transient.
3. Discusión: ¿qué información perdió el agente en cada caso?

## Preguntas para el grupo

> "El error genérico dice 'operation failed'. ¿Qué TRES decisiones distintas no puede tomar el agente sin más información?"

Respuesta esperada: (1) reintentar o no — no sabe si es transient; (2) qué decirle al usuario — no sabe si es un business error que el usuario debe conocer; (3) si el problema es del input — no sabe si es validation y debe pedir otro input.

> "Las 4 descripciones genéricas tienen todas la forma 'Verb-s a noun.'. ¿Por qué eso es exactamente el problema?"

Respuesta esperada: no hay nada que diferencie cuándo usar cada una. El modelo elige por similitud semántica superficial, no por propósito. La descripción es el mecanismo PRIMARIO de selección — si es genérica, la selección es aleatoria.
