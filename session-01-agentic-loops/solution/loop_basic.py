"""
SOLUCIÓN DE REFERENCIA — Sesión 1
NO compartir con los participantes hasta el final del ejercicio.

Implementación canónica del agentic loop:
  - stop_reason como mecanismo primario de parada
  - MAX_ITERATIONS solo como salvaguarda
  - Sin text parsing
  - Sin checks de empty content
"""

import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "starter"))

from anthropic import Anthropic

from tools.get_student import get_student, get_student_tool_schema
from tools.lookup_submission import (
    lookup_submission,
    lookup_submission_tool_schema,
)


MODEL = os.environ.get("CLAUDE_MODEL", "claude-sonnet-4-5")
MAX_ITERATIONS = 20  # safety net only

TOOLS = [
    get_student_tool_schema,
    lookup_submission_tool_schema,
]

SYSTEM_PROMPT = """You are a teaching assistant for Bridge, a tech bootcamp.
You help instructors review student final projects by looking up student
information and submission details. Be concise and factual."""


def execute_tool(tool_name: str, tool_input: dict) -> str:
    """Despacha la llamada de tool a su implementación."""
    if tool_name == "get_student":
        return get_student(**tool_input)
    elif tool_name == "lookup_submission":
        return lookup_submission(**tool_input)
    else:
        raise ValueError(f"Unknown tool: {tool_name}")


def _extract_final_text(content_blocks) -> str:
    """
    Extrae todo el texto de los content blocks de la respuesta final.
    Concatena bloques de tipo "text". Ignora otros tipos.
    """
    parts = []
    for block in content_blocks:
        if block.type == "text":
            parts.append(block.text)
    return "\n".join(parts)


def _build_tool_results(content_blocks, tool_calls_log: list[str]) -> list[dict]:
    """
    Por cada bloque tool_use en la respuesta del assistant,
    ejecuta la tool y construye el tool_result correspondiente.
    """
    results = []
    for block in content_blocks:
        if block.type == "tool_use":
            tool_calls_log.append(block.name)
            output = execute_tool(block.name, block.input)
            results.append(
                {
                    "type": "tool_result",
                    "tool_use_id": block.id,
                    "content": output,
                }
            )
    return results


def run_agent(user_message: str) -> dict:
    """
    Loop agentic completo, según el pattern canónico del exam guide.
    """
    client = Anthropic()
    messages: list[dict] = [{"role": "user", "content": user_message}]
    tool_calls_made: list[str] = []
    iterations = 0

    for iteration in range(MAX_ITERATIONS):
        iterations = iteration + 1

        response = client.messages.create(
            model=MODEL,
            max_tokens=4096,
            system=SYSTEM_PROMPT,
            tools=TOOLS,
            messages=messages,
        )

        # Añadir la respuesta del assistant al historial (independientemente del stop_reason)
        messages.append({"role": "assistant", "content": response.content})

        # === Decisión clave: basada en stop_reason ===

        if response.stop_reason == "end_turn":
            # Terminación canónica. Extraer texto y devolver.
            final_text = _extract_final_text(response.content)
            return {
                "final_text": final_text,
                "iterations": iterations,
                "tool_calls": tool_calls_made,
            }

        elif response.stop_reason == "tool_use":
            # Ejecutar tools y añadir resultados como nuevo mensaje user
            tool_results = _build_tool_results(response.content, tool_calls_made)
            messages.append({"role": "user", "content": tool_results})
            # Continuar el loop
            continue

        else:
            # Defensivo: cualquier otro stop_reason es un error semántico
            # ("max_tokens", "stop_sequence" no se esperan en este flujo)
            raise ValueError(
                f"Unexpected stop_reason: {response.stop_reason}. "
                f"Esperado 'tool_use' o 'end_turn'."
            )

    # Si salimos del for sin return, hemos hit el cap.
    # Esto NO es la condición normal de terminación — es un fallback.
    raise RuntimeError(
        f"Hit MAX_ITERATIONS ({MAX_ITERATIONS}) without end_turn. "
        f"Esto suele indicar un loop infinito por mala configuración."
    )


if __name__ == "__main__":
    result = run_agent("Tell me about student STU_001 and their latest submission")
    print("--- RESULTADO ---")
    print(result["final_text"])
    print(f"\nIteraciones: {result['iterations']}")
    print(f"Tools llamadas: {result['tool_calls']}")
