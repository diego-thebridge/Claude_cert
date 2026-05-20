# Starter — Sesión 4: Multi-Agent Orchestration

## Setup

Necesitas las tools de Sesión 1 disponibles. La estructura asume:

```
outputs/
├── session-01-agentic-loops/part-b-tool-design/solution/tools_improved.py
└── session-04-multi-agent/starter/   ← estás aquí
```

Si tu repo tiene otra estructura, ajusta el `sys.path.insert(...)` en
`subagents.py` para que apunte a `tools_improved.py`.

```bash
cd starter
pip install anthropic pytest
export ANTHROPIC_API_KEY="sk-ant-..."
```

## Lo que ya tienes funcionando

- **`subagents.py`** — definiciones completas de los 3 subagentes (research, review,
  synthesis) con sus system_prompts, scoped tools, y handlers. Sirve de referencia
  mientras implementas los TODOs.
- **`coordinator.py`** — el coordinator completo. NO tiene TODOs. Cuando completes
  el Task tool, este coordinator orquestará el sistema.

## Tu trabajo — 2 TODOs en `task_tool.py`

### TODO 1 — `run_subagent` (25 min)

Implementa el loop agentic de un subagente. Es **exactamente el patrón de Sesión 1**
(stop_reason → tool_use / end_turn), pero adaptado:

- Usa el `system_prompt` y `allowed_tools` del subagente (scoped).
- Cuando hay tool_use, llama al handler correspondiente de `config["tool_handlers"]`.
- Registra cada tool llamada en `tool_calls_log` (para los tests).
- Devuelve un dict estructurado con `result`, `tool_calls`, y `error`.

**Detalle pedagógico:** el subagente recibe SOLO el `prompt` que el coordinator le pasó.
No tiene acceso a la conversation history del coordinator. Eso es el "context isolation"
del exam.

### TODO 2 — `execute_task_calls_parallel` (20 min)

Cuando el coordinator emite **múltiples Task calls en una sola respuesta**, deben
ejecutarse **en paralelo**, no secuencialmente. La versión actual del starter es
secuencial — cámbiala a paralela usando `ThreadPoolExecutor`.

**Detalle pedagógico:** las llamadas a la API son I/O-bound, así que threads van bien
(no necesitamos asyncio aquí). El punto es: 3 Task calls → 3 subagentes corriendo a la
vez, no uno tras otro.

```python
from concurrent.futures import ThreadPoolExecutor

with ThreadPoolExecutor(max_workers=len(task_calls)) as executor:
    # Lanza un future por cada Task call, recoge resultados en orden.
    ...
```

## Cómo verificar

```bash
pytest tests/test_multi_agent.py -v
```

Los 6 tests verifican:
1. El Task tool schema está bien formado.
2. El research subagent puede usar get_student.
3. El review subagent NO puede usar get_student (scoped tools).
4. Las Task calls paralelas devuelven resultados en orden y completan rápido.
5. El coordinator invoca research ≥3 veces para una petición sobre 3 alumnos.
6. El coordinator sintetiza un reporte final.

## Mientras implementas — qué observar

- **Context isolation:** mira los logs verbose del coordinator (`run_coordinator(..., verbose=True)`).
  Verás que cada Task call lleva un prompt LARGO con todo el contexto que necesita el
  subagente. Eso es porque el subagente no hereda nada.
- **Paralelismo real:** cuando completes TODO 2, ejecuta el `__main__` de
  `coordinator.py`. Verás "invoked: ['research', 'research', 'research']" en una sola
  línea — significa que las 3 corrieron en la misma iteración del coordinator (paralelo).
  Si vieras 3 líneas distintas, sería secuencial.
- **Tool scoping:** el review subagent intenta a veces usar tools que no tiene (porque
  el modelo "querría" buscar el alumno). Como `allowed_tools` solo le da
  `validate_against_rubric`, no puede — y el sistema sigue funcionando porque el
  coordinator es quien orquesta esa búsqueda con el research subagent.

## Bonus (si terminas pronto)

1. Provoca un error en un subagente (modifica `tools_improved.py` para forzar un
   timeout simulado). Observa cómo el structured error fluye al coordinator y qué
   decide hacer.
2. Pídele al coordinator algo que requiera iterative refinement: "revisa los proyectos
   y profundiza en los que saquen menos de 70/100". Observa si re-delega después de
   la primera ronda.
3. Mide latencia con `time.time()` antes/después de `run_coordinator`. Compara la
   versión paralela con un mock de versión secuencial (revierte TODO 2 temporalmente).

## Después

- Push al repo capstone en tu branch.
- Discusión de las 8 preguntas tipo exam + los 2 anti-patterns.
