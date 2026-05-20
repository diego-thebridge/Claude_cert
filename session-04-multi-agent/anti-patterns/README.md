# Anti-patterns showcase — Sesión 4 (Multi-Agent)

Dos anti-patterns ejecutables, los dos más caen en preguntas del exam.

## Los 2 archivos

| Archivo | Anti-pattern | Por qué falla |
|---|---|---|
| `context_inheritance_assumption.py` | El coordinator asume que el subagente "sabrá" el contexto sin pasárselo | Los subagentes operan con contexto AISLADO. No heredan la conversation history del coordinator. Si no pasas todo lo necesario en el prompt de la Task call, el subagente no tiene de dónde sacarlo |
| `sequential_task_calls.py` | El coordinator emite Task calls en respuestas sucesivas en vez de una sola | "Delegar a varios subagentes" ≠ "paralelismo". Si emites las Task calls una por respuesta, son secuenciales — multiplicas la latencia por N |

## Cómo usarlos (15 min)

### `context_inheritance_assumption.py`

1. El facilitator lo ejecuta. Observa: el coordinator dice "STU_001 has multiple issues",
   y el research subagent recibe un prompt como `"Look up the student we discussed."` —
   **sin el STU_001**.
2. El subagente responde algo como "I don't have a student ID — could you provide one?".
3. Discusión: ¿de dónde se suponía que iba a sacar el subagente el ID? El coordinator
   tenía esa info, pero NO la pasó.
4. Conexión exam: pregunta clásica → "el subagente dice que no tiene contexto, ¿qué pasa?"
   Respuesta: comportamiento esperado, el contexto debe ir explícito en cada Task call.

### `sequential_task_calls.py`

1. El facilitator lo ejecuta. Mide tiempo total.
2. Compara con la solución (paralela) ejecutando `python coordinator.py` desde
   `../solution/` con la misma petición.
3. Observan: la versión secuencial tarda 3x más cuando hay 3 alumnos. La paralela
   no tarda 3x — tarda 1x.
4. Discusión: la distinción técnica es **Task calls en una respuesta vs en respuestas
   sucesivas**. El paralelismo requiere agruparlas en un solo turn del coordinator.

## Pregunta de cierre para el grupo

> "Los dos anti-patterns son sobre 'asumir cosas': uno asume que el contexto se hereda,
> el otro asume que llamar a varios subagentes es paralelismo. ¿Qué patrón mental los
> unifica?"

Respuesta esperada: **los multi-agent systems requieren explicitud**. Nada se hereda
automáticamente (ni contexto ni concurrencia). Todo lo que quieres tiene que estar
codificado en el shape de la respuesta del coordinator: el contexto en el prompt, las
Task calls agrupadas en un mismo turn.
