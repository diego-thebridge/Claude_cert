"""
ANTI-PATTERN #2: Detectar terminación parseando el texto del modelo.

A primera vista parece sensato:
  "Cuando el modelo dice 'I've completed this' o 'All done',
   sé que ha terminado. Hago un check sencillo del texto."

Por qué es trampa según TS 1.1:
  1. Frágil al idioma — ¿"He terminado", "Listo", "Done", "完成"?
  2. Frágil al estilo del modelo — el modelo puede decir
     "Let me know if you need anything else" sin pretender terminar.
  3. Frágil a las versiones del modelo — el wording cambia
     entre claude-3 / claude-4 / etc.
  4. Mezclar negocio (qué quería el usuario) con protocolo (cuándo parar)
     viola el principio de capa.
  5. Y lo más importante: `stop_reason` ya te da la señal exacta.
     Reinventarla con regex es trabajo extra y peor.

Lo correcto: confiar en `stop_reason == "end_turn"` que la API te da.
"""

import os
import re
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

# ← anti-pattern: la "señal" de terminación se inventa parseando texto
COMPLETION_PHRASES = re.compile(
    r"\b(I've completed|all done|that's it|let me know if|hope this helps|finished)\b",
    re.IGNORECASE,
)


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

        # Extraer texto del assistant
        assistant_text = ""
        for block in response.content:
            if block.type == "text":
                assistant_text += block.text

        # ANTI-PATTERN: decidir terminación por regex sobre el texto
        if COMPLETION_PHRASES.search(assistant_text):
            return assistant_text

        # Si no, asumir que hay tools que ejecutar (sin checkear)
        tool_results = []
        for block in response.content:
            if block.type == "tool_use":
                output = execute_tool(block.name, block.input)
                tool_results.append(
                    {
                        "type": "tool_result",
                        "tool_use_id": block.id,
                        "content": output,
                    }
                )
        if tool_results:
            messages.append({"role": "user", "content": tool_results})
        else:
            # No tools y no completion phrase → seguimos iterando
            # (mal: deberíamos haber terminado)
            messages.append(
                {
                    "role": "user",
                    "content": "Please continue or finish.",
                }
            )

    return "[Max iterations exhausted]"


if __name__ == "__main__":
    print("Lanzando query con detección por regex de 'completion phrases'...")
    print("Observa qué pasa cuando el modelo NO dice ninguna frase mágica.\n")
    result = run_agent_BAD(
        "Show me Ana's student record. Just the basics."
    )
    print("--- RESULTADO ---")
    print(result)
