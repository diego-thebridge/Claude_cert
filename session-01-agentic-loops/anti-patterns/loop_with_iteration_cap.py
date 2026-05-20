"""
ANTI-PATTERN #1: Iteration cap como mecanismo PRIMARIO de parada.

A primera vista parece sensato:
  "La mayoría de casos resuelven en menos de 10 iteraciones,
   así que paro a las 10 y escalo. ¡Sencillo!"

Por qué es trampa según TS 1.1:
  1. El cap es arbitrario. ¿Por qué 10 y no 5 o 20?
  2. Falla en casos legítimos que necesitan más iteraciones
     (ej: una query multi-concern que requiere encadenar 12 tool calls).
  3. Enmascara loops infinitos por bug — termina "limpiamente" y
     nunca te enteras de que hay un problema en el flujo.
  4. Ignora la señal estructurada (`stop_reason`) que la API ya proporciona.

Lo correcto: usar `stop_reason == "end_turn"` como mecanismo primario,
y MAX_ITERATIONS solo como salvaguarda secundaria.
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
HARD_CAP = 10  # ← anti-pattern: este es el mecanismo PRIMARIO

TOOLS = [get_student_tool_schema, lookup_submission_tool_schema]


def execute_tool(name, args):
    if name == "get_student":
        return get_student(**args)
    elif name == "lookup_submission":
        return lookup_submission(**args)
    raise ValueError(f"Unknown tool: {name}")


def run_agent_BAD(user_message: str) -> str:
    """Versión rota: para a las HARD_CAP iteraciones, sin mirar stop_reason."""
    client = Anthropic()
    messages = [{"role": "user", "content": user_message}]

    for i in range(HARD_CAP):
        response = client.messages.create(
            model=MODEL,
            max_tokens=4096,
            tools=TOOLS,
            messages=messages,
        )
        messages.append({"role": "assistant", "content": response.content})

        # ANTI-PATTERN: ejecuta tools si hay, y SIGUE iterando
        # hasta que se acabe el cap. Sin checkear stop_reason.
        for block in response.content:
            if block.type == "tool_use":
                output = execute_tool(block.name, block.input)
                messages.append(
                    {
                        "role": "user",
                        "content": [
                            {
                                "type": "tool_result",
                                "tool_use_id": block.id,
                                "content": output,
                            }
                        ],
                    }
                )

    # Devolvemos el último mensaje del assistant. Quizás había terminado
    # hace 5 iteraciones, pero el cap nos hizo gastar todas igual.
    last_text = ""
    for msg in reversed(messages):
        if msg["role"] == "assistant":
            for block in msg["content"]:
                if block.type == "text":
                    last_text = block.text
            break
    return last_text


if __name__ == "__main__":
    print("Lanzando query simple con HARD_CAP=10 como mecanismo primario...")
    print("Observa cuántas iteraciones malgasta y cuántas API calls extra.\n")
    result = run_agent_BAD("Tell me about student STU_001")
    print("--- RESULTADO ---")
    print(result)
