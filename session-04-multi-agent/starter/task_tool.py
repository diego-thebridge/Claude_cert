"""
El Task tool — Sesión 4 (STARTER con TODOs)

Mecanismo de spawn de subagentes. Cuando el coordinator quiere delegar trabajo,
emite una llamada al tool 'Task' con (subagent_name, prompt).

CONCEPTOS QUE ESTE ARCHIVO DEMUESTRA:
  - Subagentes con contexto AISLADO (no heredan el historial del coordinator).
  - Todo el contexto que el subagente necesita va EXPLÍCITO en el prompt.
  - Scoped tool access per role (cada subagente solo sus tools).
  - Paralelismo: múltiples Task calls en una sola respuesta del coordinator
    se ejecutan concurrentemente.
  - Error propagation estructurada al coordinator.

TODOs A COMPLETAR:
  TODO 1 — run_subagent: ejecutar el loop agentic del subagente.
  TODO 2 — execute_task_calls_parallel: ejecutar N Task calls en paralelo.
"""

import json
import os
from concurrent.futures import ThreadPoolExecutor

from anthropic import Anthropic

from subagents import get_subagent


MODEL = os.environ.get("CLAUDE_MODEL", "claude-sonnet-4-5")
MAX_SUBAGENT_ITERATIONS = 10


# ============================================================
# El schema del Task tool — esto es lo que el coordinator ve.
# ============================================================

TASK_TOOL_SCHEMA = {
    "name": "Task",
    "description": (
        "Spawn a subagent to perform a specific task. The subagent runs in ISOLATED "
        "context — it does NOT see the coordinator's conversation history. "
        "Therefore the prompt MUST include ALL context the subagent needs to do its job "
        "(student IDs, prior findings, expected output format). "
        "To run subagents in PARALLEL, emit multiple Task calls in a single response. "
        "Available subagents: 'research' (lookup student/submission data), "
        "'review' (validate against rubric), 'synthesis' (combine findings into report)."
    ),
    "input_schema": {
        "type": "object",
        "properties": {
            "subagent_name": {
                "type": "string",
                "enum": ["research", "review", "synthesis"],
                "description": "Which subagent to spawn.",
            },
            "prompt": {
                "type": "string",
                "description": (
                    "The full prompt for the subagent, including ALL context it needs. "
                    "Subagents have no shared memory — be explicit."
                ),
            },
        },
        "required": ["subagent_name", "prompt"],
    },
}


# ============================================================
# Ejecutar un subagente concreto.
# ============================================================

def run_subagent(subagent_name: str, prompt: str) -> dict:
    """
    Ejecuta el loop agentic de un subagente con su system_prompt + scoped tools.

    Args:
        subagent_name: 'research', 'review', o 'synthesis'.
        prompt: el prompt completo (incluye TODO el contexto necesario).

    Returns:
        Dict con:
          - "subagent": el nombre.
          - "result": texto final del subagente.
          - "tool_calls": lista de tools llamadas (para observabilidad).
          - "error": None o un structured error si algo falla irrecuperablemente.
    """
    config = get_subagent(subagent_name)
    client = Anthropic()
    messages = [{"role": "user", "content": prompt}]
    tool_calls_log = []

    # TODO 1 — Implementar el loop agentic del subagente.
    #
    # Pista (estructura sugerida):
    #
    # for _ in range(MAX_SUBAGENT_ITERATIONS):
    #     response = client.messages.create(
    #         model=MODEL,
    #         max_tokens=4096,
    #         system=config["system_prompt"],
    #         tools=config["allowed_tools"],
    #         messages=messages,
    #     )
    #     messages.append({"role": "assistant", "content": response.content})
    #
    #     if response.stop_reason == "end_turn":
    #         # Extraer texto final y devolver dict con result.
    #         ...
    #
    #     elif response.stop_reason == "tool_use":
    #         # Por cada tool_use block, llamar al handler correspondiente
    #         # de config["tool_handlers"] y construir tool_result.
    #         # Registrar el nombre en tool_calls_log.
    #         ...
    #
    # # Salimos sin end_turn → propagar structured error al coordinator.
    # return {
    #     "subagent": subagent_name,
    #     "result": None,
    #     "tool_calls": tool_calls_log,
    #     "error": {
    #         "isError": True,
    #         "errorCategory": "transient",
    #         "isRetryable": True,
    #         "message": f"Subagent '{subagent_name}' hit MAX_ITERATIONS without finishing.",
    #         "attempted_query": {"prompt_preview": prompt[:200]},
    #     },
    # }

    raise NotImplementedError("Implement run_subagent")


# ============================================================
# Ejecutar N Task calls en paralelo.
# ============================================================

def execute_task_calls_parallel(task_calls: list[dict]) -> list[dict]:
    """
    Ejecuta múltiples Task calls del coordinator EN PARALELO.

    Args:
        task_calls: lista de dicts con {"id": tool_use_id, "subagent_name": str, "prompt": str}.

    Returns:
        Lista de dicts (mismo orden de entrada) con {"tool_use_id": ..., "result": {...}}.

    TODO 2 — Implementar paralelismo real con ThreadPoolExecutor.
    Pista: usa `executor.map` o lanza futures y luego `as_completed`.
    El punto pedagógico: cuando el coordinator emite 3 Task calls en una sola
    respuesta, los 3 subagentes deben correr CONCURRENTES, no secuenciales.
    """
    # Para que el paralelismo sea real, lanzas los subagentes en threads.
    # (Las llamadas a la API son I/O-bound, así que threads van bien.)

    # TODO 2: implementar aquí. Esta versión es SECUENCIAL (mala) para que veáis
    # la diferencia cuando la cambiéis a paralela.
    results = []
    for tc in task_calls:
        result = run_subagent(tc["subagent_name"], tc["prompt"])
        results.append({"tool_use_id": tc["id"], "result": result})
    return results


# ============================================================
# Punto de extensión: cuando el coordinator emite Task calls,
# esta función las desempaqueta y delega a execute_task_calls_parallel.
# ============================================================

def handle_task_tool_calls(response_content: list) -> tuple[list[dict], list[str]]:
    """
    Recorre los content blocks de la respuesta del coordinator, detecta las
    Task calls, las ejecuta (en paralelo) y construye los tool_result blocks
    que se devolverán al coordinator.

    Returns:
        (tool_results, subagents_invoked): los tool_result blocks y la lista
        de nombres de subagentes que se llamaron (para observabilidad).
    """
    task_calls = []
    for block in response_content:
        if block.type == "tool_use" and block.name == "Task":
            task_calls.append({
                "id": block.id,
                "subagent_name": block.input["subagent_name"],
                "prompt": block.input["prompt"],
            })

    if not task_calls:
        return [], []

    # Ejecutar todas las Task calls (en paralelo si son varias).
    results = execute_task_calls_parallel(task_calls)

    # Construir los tool_result blocks para devolver al coordinator.
    tool_results = []
    subagents_invoked = []
    for tc, res in zip(task_calls, results):
        subagents_invoked.append(tc["subagent_name"])
        # El content del tool_result es el resultado del subagente, serializado.
        tool_results.append({
            "type": "tool_result",
            "tool_use_id": res["tool_use_id"],
            "content": json.dumps(res["result"], ensure_ascii=False),
        })

    return tool_results, subagents_invoked
