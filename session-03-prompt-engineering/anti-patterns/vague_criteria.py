"""
ANTI-PATTERN (Sesión 3): instrucciones vagas en vez de criterios explícitos.

A primera vista parece prudente:
  "Le digo a Claude que sea conservador y que solo reporte lo de alta confianza.
   Así reduzco los falsos positivos."

Por qué es trampa:
  1. "Conservador" no define QUÉ reportar y qué no. El modelo lo interpreta distinto
     cada vez → output inconsistente entre runs.
  2. "Solo alta confianza" no mejora la precisión — el modelo ya cree que tiene alta
     confianza en sus errores.
  3. No le has dado un criterio VERIFICABLE, solo un adjetivo.

Lo correcto: criterios categóricos explícitos. "Reporta X solo si se cumple A, B o C.
NO reportes D, E, F." Ver ../solution/extraction_pipeline.py (system prompt) y la
guía companion §6.2.

Ejecuta este archivo varias veces con el mismo email y observa la inconsistencia.
"""

import os

from anthropic import Anthropic

MODEL = os.environ.get("CLAUDE_MODEL", "claude-sonnet-4-5")

EMAIL = "mi proyecto no aparece en la plataforma. pueden revisar? gracias"

# ANTI-PATTERN: instrucciones vagas.
VAGUE_PROMPT = f"""Analiza este email de un alumno y decide si requiere atención humana.
Sé conservador. Solo marca requires_human si tienes alta confianza.

Email:
{EMAIL}

Responde: requires_human (true/false) y una frase de justificación.
"""

# CONTRASTE — lo que SÍ funciona (criterios explícitos):
EXPLICIT_PROMPT = f"""Analiza este email de un alumno y decide si requiere atención humana.

Marca requires_human=true SOLO si se cumple al menos una de estas condiciones:
1. El alumno pide explícitamente hablar con un humano/instructor.
2. Es una queja con lenguaje de escalación ("inaceptable", "escalaré", deadlines).
3. El email es demasiado vago para actuar sin pedir más contexto.
4. El email contiene múltiples peticiones, alguna fuera del scope de revisión de proyectos.

Marca requires_human=false si es una pregunta o petición concreta y respondible.

Email:
{EMAIL}

Responde: requires_human (true/false) y qué condición (1-4) aplica, o "ninguna".
"""


def run(prompt: str, label: str):
    client = Anthropic()
    print(f"\n=== {label} ===")
    for i in range(3):
        response = client.messages.create(
            model=MODEL,
            max_tokens=256,
            messages=[{"role": "user", "content": prompt}],
        )
        text = "".join(b.text for b in response.content if b.type == "text")
        print(f"Run {i + 1}: {text.strip()[:150]}")


if __name__ == "__main__":
    print("Compara la consistencia entre los 3 runs de cada prompt.\n")
    run(VAGUE_PROMPT, "PROMPT VAGO ('sé conservador')")
    run(EXPLICIT_PROMPT, "PROMPT EXPLÍCITO (criterios 1-4)")
    print(
        "\n→ El prompt vago da justificaciones distintas cada vez. "
        "El explícito apunta a una condición concreta y verificable."
    )
