"""
Agentic Loop básico — Final Project Review Agent

OBJETIVO DEL EJERCICIO:
Implementar el agentic loop que orquesta llamadas a Claude con tool use.
El loop debe:
  1. Enviar el mensaje del usuario a Claude con las tools disponibles
  2. Inspeccionar `response.stop_reason`:
     - "tool_use"  → ejecutar las tools, añadir resultados al historial, continuar
     - "end_turn"  → terminar y devolver el texto final
  3. Mantener el historial de conversación correctamente entre iteraciones

REGLAS DEL EJERCICIO (¡muy importantes para el exam!):
  - Usad `stop_reason` como mecanismo PRIMARIO de parada. Punto.
  - El `MAX_ITERATIONS` está como SAFETY NET, NO como mecanismo principal.
  - NO parsead el texto de la respuesta para detectar "completado".
  - NO uséis "respuesta sin contenido de texto" como señal de terminación.

Cuando los tests en `tests/test_loop.py` pasen, habéis terminado.
"""

import os
import sys
from pathlib import Path

# Permite imports relativos desde la raíz del starter
sys.path.insert(0, str(Path(__file__).parent.parent))

from anthropic import Anthropic

from tools.get_student import get_student, get_student_tool_schema
from tools.lookup_submission import (
    lookup_submission,
    lookup_submission_tool_schema,
)


MODEL = os.environ.get("CLAUDE_MODEL", "claude-sonnet-4-5")
MAX_ITERATIONS = 20  # safety net only — NOT primary stop mechanism

TOOLS = [
    get_student_tool_schema,
    lookup_submission_tool_schema,
]

SYSTEM_PROMPT = """You are a teaching assistant for Bridge, a tech bootcamp.
You help instructors review student final projects by looking up student
information and submission details. Be concise and factual."""


def execute_tool(tool_name: str, tool_input: dict) -> str:
    """
    Despacha la llamada de tool a la implementación correspondiente.

    Args:
        tool_name: nombre de la tool tal y como Claude la pidió.
        tool_input: dict con los argumentos parseados.

    Returns:
        String JSON con el resultado de la tool.
    """
    if tool_name == "get_student":
        return get_student(**tool_input)
    elif tool_name == "lookup_submission":
        return lookup_submission(**tool_input)
    else:
        raise ValueError(f"Unknown tool: {tool_name}")


def run_agent(user_message: str) -> dict:
    """
    Loop agentic principal.

    Args:
        user_message: la petición inicial del usuario.

    Returns:
        Dict con:
          - "final_text": str con la respuesta final al usuario
          - "iterations": int con el número de iteraciones consumidas
          - "tool_calls": list[str] con los nombres de tools llamadas en orden
    """
    client = Anthropic()
    messages: list[dict] = [{"role": "user", "content": user_message}]
    tool_calls_made: list[str] = []
    iterations = 0

    # ============================================================
    # TODO 1: Implementar el loop agentic.
    #
    # Estructura sugerida:
    #
    # for iteration in range(MAX_ITERATIONS):
    #     iterations = iteration + 1
    #
    #     # 1. Llamar a la API
    #     response = client.messages.create(
    #         model=MODEL,
    #         max_tokens=4096,
    #         system=SYSTEM_PROMPT,
    #         tools=TOOLS,
    #         messages=messages,
    #     )
    #
    #     # 2. Añadir la respuesta del assistant al historial
    #     messages.append({"role": "assistant", "content": response.content})
    #
    #     # 3. Inspeccionar stop_reason (¡aquí está la decisión clave!)
    #     if response.stop_reason == "end_turn":
    #         # TODO: extraer el texto final de los content blocks
    #         #       y devolverlo en el dict de retorno.
    #         pass
    #
    #     elif response.stop_reason == "tool_use":
    #         # TODO: por cada content block tipo "tool_use":
    #         #   - llamar a execute_tool con name e input
    #         #   - construir el tool_result con el id correcto
    #         # Añadir todos los tool_results en un solo message
    #         # del role "user" con content lista.
    #         pass
    #
    #     else:
    #         raise ValueError(f"Unexpected stop_reason: {response.stop_reason}")
    #
    # # Si llegamos aquí, hemos hit el cap. Es un fallo del agente.
    # raise RuntimeError("Hit MAX_ITERATIONS without end_turn")
    # ============================================================

    raise NotImplementedError("Implement the agentic loop above")


if __name__ == "__main__":
    # Prueba manual rápida
    result = run_agent("Tell me about student STU_001 and their latest submission")
    print("--- RESULTADO ---")
    print(result["final_text"])
    print(f"\nIteraciones: {result['iterations']}")
    print(f"Tools llamadas: {result['tool_calls']}")
