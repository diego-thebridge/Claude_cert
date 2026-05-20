"""
ANTI-PATTERN #3: Terminar cuando la respuesta del assistant no tiene texto.

A primera vista parece sensato:
  "Si Claude no me dice nada (no hay text content), es que ya no
   tiene más que decir. Termino."

Por qué es trampa según TS 1.1:
  1. Una respuesta con `stop_reason: "tool_use"` puede tener SOLO bloques
     `tool_use` sin texto del assistant — el modelo está pidiendo herramientas
     directamente sin "explicar" qué va a hacer. NO ha terminado.
  2. La ausencia de texto no correlaciona con terminación.
  3. Al revés: cuando termina, normalmente SÍ hay texto (la respuesta al usuario).
     Este check es la inversa de la realidad.

Lo correcto: confiar en `stop_reason == "end_turn"`. Punto.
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
MAX_ITER = 30
TOOLS = [get_student_tool_schema, lookup_submission_tool_schema]


def execute_tool(name, args):
    if name == "get_student":
        return get_student(**args)
    elif name == "lookup_submission":
        return lookup_submission(**args)
    raise ValueError(f"Unknown tool: {name}")


def run_agent_BAD(user_message: str) -> str:
    client = Anthropic()
    messages = [{"role": "user", "content": user_message}]

    for _ in range(MAX_ITER):
        response = client.messages.create(
            model=MODEL,
            max_tokens=4096,
            tools=TOOLS,
            messages=messages,
        )
        messages.append({"role": "assistant", "content": response.content})

        # Extraer texto y tool_use blocks
        text_blocks = [b for b in response.content if b.type == "text"]
        tool_blocks = [b for b in response.content if b.type == "tool_use"]

        # ANTI-PATTERN: terminar si no hay texto del assistant
        if not text_blocks:
            # Pero ¡puede haber tool_use blocks que el modelo quiere ejecutar!
            # Si terminamos aquí, dejamos al modelo a medias.
            return "[no text in response — assuming done]"

        # Si hay texto, asumimos que ha terminado y devolvemos el texto.
        # Pero ¡puede haber texto + tool_use simultáneamente!
        if not tool_blocks:
            return "\n".join(b.text for b in text_blocks)

        # Si hay tools, ejecutar
        tool_results = []
        for block in tool_blocks:
            output = execute_tool(block.name, block.input)
            tool_results.append(
                {
                    "type": "tool_result",
                    "tool_use_id": block.id,
                    "content": output,
                }
            )
        messages.append({"role": "user", "content": tool_results})

    return "[Max iterations exhausted]"


if __name__ == "__main__":
    print("Lanzando query observando qué pasa con respuestas tool-only...")
    print("(Cuando Claude solo emite tool_use sin texto, este loop falla.)\n")
    result = run_agent_BAD(
        "What's in Marco's submission for the final project?"
    )
    print("--- RESULTADO ---")
    print(result)
