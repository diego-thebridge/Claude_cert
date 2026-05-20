"""
ANTI-PATTERN (Sesión 3): pedir JSON "en prosa" en vez de tool_use + schema.

A primera vista parece sencillo:
  "Le pido a Claude que responda en formato JSON. ¿Para qué complicarse con tool_use?"

Por qué es trampa:
  1. El modelo a veces envuelve el JSON en ```json ... ``` (markdown).
  2. A veces añade "Here's the extraction:" delante o "Let me know if..." detrás.
  3. A veces produce JSON sintácticamente inválido (coma final, comillas, etc.).
  4. Y lo PEOR: a veces funciona perfecto. Pasa los tests en dev, falla intermitente
     en producción.

Lo correcto: tool_use con JSON schema GARANTIZA JSON sintácticamente válido y con la
estructura del schema, por construcción. Ver ../solution/extraction_pipeline.py

Ejecuta este archivo varias veces seguidas y observa cómo varía el output.
"""

import json
import os

from anthropic import Anthropic

MODEL = os.environ.get("CLAUDE_MODEL", "claude-sonnet-4-5")

EMAIL = (
    "Hola, soy Ana García. Entregué mi proyecto final SUB_101 ayer pero olvidé el "
    "README. ¿Puedo añadirlo? Es urgente, la revisión es esta semana."
)

# ANTI-PATTERN: pedir el JSON en el texto del prompt, sin tool_use, sin schema.
PROSE_PROMPT = f"""Extract structured data from this student email.
Respond ONLY with a JSON object with keys: student_name, submission_reference,
intent, urgency, requires_human.

Email:
{EMAIL}
"""


def extract_BAD() -> dict:
    client = Anthropic()
    response = client.messages.create(
        model=MODEL,
        max_tokens=512,
        messages=[{"role": "user", "content": PROSE_PROMPT}],
    )

    # El texto del modelo. ¿Es JSON válido? ¿Está envuelto en markdown?
    # ¿Tiene texto antes/después? No lo sabemos hasta que falla.
    raw_text = ""
    for block in response.content:
        if block.type == "text":
            raw_text += block.text

    print("--- RAW OUTPUT DEL MODELO ---")
    print(repr(raw_text))
    print("--- INTENTANDO json.loads() ---")

    # Esto peta si el modelo envolvió en markdown o añadió texto.
    return json.loads(raw_text)


if __name__ == "__main__":
    print("Ejecuta este archivo 3-4 veces. Observa cómo varía el output.\n")
    try:
        result = extract_BAD()
        print("Funcionó esta vez:", result)
    except json.JSONDecodeError as e:
        print(f"FALLÓ el json.loads(): {e}")
        print("→ Este es el problema. A veces funciona, a veces no. Inaceptable en prod.")
