"""
SOLUCIÓN DE REFERENCIA — task_tool.py de Sesión 4.
NO compartir con los participantes hasta el final del ejercicio.

Los 2 TODOs implementados:
  - run_subagent: loop agentic completo del subagente.
  - execute_task_calls_parallel: paralelismo real con ThreadPoolExecutor.
"""

import json
import os
from concurrent.futures import ThreadPoolExecutor

from anthropic import Anthropic

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent / "starter"))
from subagents import get_subagent


MODEL = os.environ.get("CLAUDE_MODEL", "claude-sonnet-4-5")
MAX_SUBAGENT_ITERATIONS = 10


TASK_TOOL_SCHEMA = {
    "name": "Task",
    "description": (
        "Spawn a subagent to perform a specific task. The subagent runs in ISOLATED "
        "context — it does NOT see the coordinator's conversation history. "
        "Therefore the prompt MUST include ALL context the subagent needs to do its job. "
        "To run subagents in PARALLEL, emit multiple Task calls in a single response. "
        "Available subagents: 'research', 'review', 'synthesis'."
    ),
    "input_schema": {
        "type": "object",
        "properties": {
            "subagent_name": {
                "type": "string",
                "enum": ["research", "review", "synthesis"],
            },
            "prompt": {"type": "string"},
        },
        "required": ["subagent_name", "prompt"],
    },
}


# ============================================================
# TODO 1 RESUELTO — Loop agentic del subagente
# ============================================================

def run_subagent(subagent_name: str, prompt: str) -> dict:
    config = get_subagent(subagent_name)
    client = Anthropic()
    messages = [{"role": "user", "content": prompt}]
    tool_calls_log = []

    for _ in range(MAX_SUBAGENT_ITERATIONS):
        response = client.messages.create(
            model=MODEL,
            max_tokens=4096,
            system=config["system_prompt"],
            tools=config["allowed_tools"],   # ← scoped per role
            messages=messages,
        )
        messages.append({"role": "assistant", "content": response.content})

        if response.stop_reason == "end_turn":
            final_text = "\n".join(b.text for b in response.content if b.type == "text")
            return {
                "subagent": subagent_name,
                "result": final_text,
                "tool_calls": tool_calls_log,
                "error": None,
            }

        elif response.stop_reason == "tool_use":
            tool_results = []
            for block in response.content:
                if block.type == "tool_use":
                    handler = config["tool_handlers"].get(block.name)
                    if handler is None:
                        # El modelo intentó una tool que no está en el scope.
                        # Devolvemos un error claro y dejamos que reaccione.
                        tool_results.append({
                            "type": "tool_result",
                            "tool_use_id": block.id,
                            "content": json.dumps({
                                "isError": True,
                                "errorCategory": "permission",
                                "isRetryable": False,
                                "message": (
                                    f"Tool '{block.name}' not available to '{subagent_name}'. "
                                    f"Allowed: {list(config['tool_handlers'].keys())}"
                                ),
                            }),
                            "is_error": True,
                        })
                        continue
                    tool_calls_log.append(block.name)
                    output = handler(**block.input)
                    tool_results.append({
                        "type": "tool_result",
                        "tool_use_id": block.id,
                        "content": output,
                    })
            messages.append({"role": "user", "content": tool_results})

        else:
            raise ValueError(f"Unexpected stop_reason: {response.stop_reason}")

    # Salimos sin end_turn → propagar error estructurado al coordinator.
    return {
        "subagent": subagent_name,
        "result": None,
        "tool_calls": tool_calls_log,
        "error": {
            "isError": True,
            "errorCategory": "transient",
            "isRetryable": True,
            "message": f"Subagent '{subagent_name}' hit MAX_ITERATIONS without finishing.",
            "attempted_query": {"prompt_preview": prompt[:200]},
        },
    }


# ============================================================
# TODO 2 RESUELTO — Paralelismo real con ThreadPoolExecutor
# ============================================================

def execute_task_calls_parallel(task_calls: list[dict]) -> list[dict]:
    """
    Ejecuta múltiples Task calls EN PARALELO usando un thread pool.
    Las llamadas a la API son I/O-bound, así que threads van perfectos
    (no necesitamos asyncio).
    """
    if not task_calls:
        return []

    # Lanzamos un thread por cada Task call. max_workers = N para garantizar
    # que las N corren a la vez (no se forman colas).
    with ThreadPoolExecutor(max_workers=len(task_calls)) as executor:
        futures = [
            executor.submit(run_subagent, tc["subagent_name"], tc["prompt"])
            for tc in task_calls
        ]
        # .result() bloquea esperando cada future, pero como los lanzamos en
        # paralelo, todos avanzan a la vez. El for preserva el ORDEN de entrada.
        results = [f.result() for f in futures]

    return [
        {"tool_use_id": tc["id"], "result": res}
        for tc, res in zip(task_calls, results)
    ]


# ============================================================
# (Sin cambios desde el starter — solo punto de entrada del coordinator)
# ============================================================

def handle_task_tool_calls(response_content: list) -> tuple[list[dict], list[str]]:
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

    results = execute_task_calls_parallel(task_calls)

    tool_results = []
    subagents_invoked = []
    for tc, res in zip(task_calls, results):
        subagents_invoked.append(tc["subagent_name"])
        tool_results.append({
            "type": "tool_result",
            "tool_use_id": res["tool_use_id"],
            "content": json.dumps(res["result"], ensure_ascii=False),
        })

    return tool_results, subagents_invoked
