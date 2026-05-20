# Anti-patterns showcase — Sesión 5

Dos anti-patterns ejecutables que materializan las trampas más caras del exam en context + escalación.

## Los 2 archivos

| Archivo | Anti-pattern | Por qué falla |
|---|---|---|
| `sentiment_based_escalation.py` | Escalar cuando el instructor "suena molesto" | El sentiment no correlaciona con la complejidad del caso. Escalas casos rutinarios (alguien estresado pidiendo algo simple) y NO escalas casos hard donde el instructor escribió tranquilo |
| `sliding_window_no_case_facts.py` | Mantener "los últimos N turnos" sin extraer hechos críticos a un bloque persistente | En una conversación larga, los datos transaccionales (IDs, deadlines, concerns) se condensan en lenguaje vago durante la summarization. Pierdes precisión sobre los números y las fechas |

## Cómo usarlos (incluido en los 15 min del walkthrough del mock)

Estos anti-patterns NO se ejecutan como un bloque separado en la Sesión 5 (no hay tiempo
— el mock exam consume la mayoría del tiempo). En su lugar:

- El facilitator los menciona durante la teoría (slides 4-5).
- Después del mock exam, si alguna pregunta del walkthrough toca estos patrones, abre el
  archivo correspondiente y muestra el output en vivo (3-5 min cada uno).

## Pregunta de cierre

> "Los dos anti-patterns son distintos pero comparten un patrón mental. ¿Cuál?"

Respuesta esperada: ambos **sustituyen una señal estructurada por una heurística**.

- Escalation: sustituyen "criterios explícitos verificables" por "sentiment" (heurística que no correlaciona).
- Context management: sustituyen "extracción estructurada de hechos" por "ventana deslizante" (heurística de tamaño).

El exam premia consistentemente las **señales estructuradas** (criterios explícitos, case facts, structured errors) sobre las heurísticas inventadas.
