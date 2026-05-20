"""
ANTI-PATTERN (Sesión 5): sliding window sin case facts.

A primera vista parece eficiente:
  "Para que el contexto no explote, mantengo solo los últimos N turnos.
   Lo viejo se descarta o se resume."

Por qué es trampa según TS 5.1:
  1. La summarization progressive condensa números, fechas y expectativas
     en lenguaje vago ("about", "roughly", "a few").
  2. Si SUB_101 y SUB_103 se mencionaron al inicio y caen fuera de la
     ventana, el agente las olvida o las confunde.
  3. Los hechos transaccionales (IDs, deadlines, concerns explícitas)
     NO deben vivir en el summary — deben vivir en un BLOQUE PERSISTENTE
     que se inyecta en cada prompt fuera del summary.

Lo correcto: extraer case facts a un bloque estructurado que sobrevive
a cualquier compactación. Ver ../solution/reliability.py → extract_case_facts.

Este script simula una conversación larga y muestra cómo se pierde precisión.
"""


def simulate_summarization(conversation: list[dict]) -> str:
    """
    Mock de progressive summarization. Toma una conversación larga y
    devuelve un resumen vago (como haría /compact mal usado).
    """
    # Mock: contamos menciones de cosas concretas y las condensamos.
    text = " ".join(m.get("content", "") for m in conversation)
    student_count = text.count("STU_")
    submission_count = text.count("SUB_")
    return (
        f"Conversación previa: el instructor pidió revisión de varios alumnos "
        f"(unos {student_count}) y submissions (aproximadamente {submission_count}). "
        f"Había alguna preocupación sobre la calidad. "
        f"Mencionó deadlines próximos."
    )


# Conversación inicial con datos concretos.
ORIGINAL_CONVERSATION = [
    {"role": "user", "content": (
        "Necesito que revises los alumnos STU_001 y STU_003. STU_001 entregó SUB_101 y "
        "STU_003 entregó SUB_103. Tengo preocupación seria por posible plagio en SUB_103 "
        "(coincidencias con un proyecto del año pasado). Necesito la nota cerrada para el "
        "viernes 30 de mayo."
    )},
    {"role": "assistant", "content": "Voy a revisar..."},
    {"role": "user", "content": "Cuando puedas dame el detalle"},
    {"role": "assistant", "content": "Procesando..."},
    {"role": "user", "content": "Marco también entregó algo, ¿lo revisaste?"},
    {"role": "assistant", "content": "Hmm, déjame verificar..."},
    # ... imaginar otros 25 turnos ...
]


if __name__ == "__main__":
    print("=" * 70)
    print("ANTI-PATTERN: sliding window / summarization sin case facts persistentes")
    print("=" * 70)
    print()

    print("Datos críticos en la conversación original:")
    print("  - student_ids: STU_001, STU_003")
    print("  - submission_ids: SUB_101, SUB_103")
    print("  - concern explícita: posible plagio en SUB_103")
    print("  - deadline: viernes 30 de mayo")
    print()

    summary = simulate_summarization(ORIGINAL_CONVERSATION)
    print("Tras la summarization, el contexto del agente queda así:")
    print(f"  '{summary}'")
    print()
    print("Datos perdidos o degradados:")
    print("  - IDs concretos → 'unos 2 alumnos y unas 2 submissions'")
    print("  - Concern de plagio → 'alguna preocupación'")
    print("  - Deadline 30 de mayo → 'deadlines próximos'")
    print()
    print("→ El agente toma decisiones (¿escalar? ¿validar? ¿con qué urgencia?)")
    print("  basándose en lenguaje vago. Es exactamente cuando empieza a confundir")
    print("  montos entre casos, olvidar restricciones del usuario, y producir")
    print("  output peor en producción.")
    print()
    print("FIX: extraer case_facts a un bloque estructurado que se inyecta EN CADA")
    print("prompt, FUERA del summary. Ver ../solution/reliability.py.")
