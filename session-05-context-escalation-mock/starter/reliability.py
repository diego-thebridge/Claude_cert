"""
Módulo de robustez — Sesión 5 (STARTER con 3 TODOs)

Endurece el Final Project Review Agent con:
  TODO 1 — case_facts: extracción de hechos críticos que sobreviven a la summarization.
  TODO 2 — escalation_handoff_hook: PreToolUse hook que bloquea escalaciones sin handoff estructurado.
  TODO 3 — ESCALATION_CRITERIA: criterios explícitos de escalación con few-shot examples.

Cuando los tests de tests/test_reliability.py pasen, has terminado.
"""

import json
from typing import Any


# ============================================================
# TODO 1 — extract_case_facts (15 min)
#
# Extrae hechos transaccionales clave de la conversación.
# El bloque resultante se inyecta en CADA prompt del agente, FUERA del
# summary de la conversación, para que sobreviva a la summarization
# progressive.
#
# Hechos a extraer (si están en la conversación):
#   - student_ids:        lista de IDs de alumnos mencionados (formato STU_XXX)
#   - submission_ids:     lista de IDs de submissions mencionadas (formato SUB_XXX)
#   - instructor_request: la petición original del instructor (texto literal)
#   - mentioned_deadlines: fechas/plazos mencionados
#   - explicit_concerns:  preocupaciones explícitas del instructor ("este alumno
#                         tiene historial de plagios", "el proyecto parece copiado")
#
# Pista: usa regex para los IDs (STU_\d+ y SUB_\d+). Para el resto, recorre
# los mensajes user y busca patrones obvios. Es OK que sea heurístico — el
# punto es que los DATOS estructurados sobrevivan a un /compact.
# ============================================================

def extract_case_facts(conversation: list[dict]) -> dict:
    """
    Extrae el bloque de case facts a partir de una conversación.

    Args:
        conversation: lista de mensajes [{"role": "user"|"assistant", "content": "..."}].

    Returns:
        Dict con las claves: student_ids, submission_ids, instructor_request,
        mentioned_deadlines, explicit_concerns.
    """
    # TODO 1: implementar.
    raise NotImplementedError("Implement extract_case_facts")


def format_case_facts_block(facts: dict) -> str:
    """
    Formatea el dict de case_facts como un bloque de texto que se inyecta
    al principio del system prompt del agente.

    El bloque DEBE ser conciso y estructurado — el modelo lo lee en cada
    iteración, así que no puede ser verboso.

    Returns:
        Un string con el bloque, listo para concatenar al system prompt.
    """
    lines = ["=== CASE FACTS (do NOT summarize away) ==="]
    if facts.get("student_ids"):
        lines.append(f"Students under review: {', '.join(facts['student_ids'])}")
    if facts.get("submission_ids"):
        lines.append(f"Submissions: {', '.join(facts['submission_ids'])}")
    if facts.get("instructor_request"):
        lines.append(f"Original request: {facts['instructor_request']}")
    if facts.get("mentioned_deadlines"):
        lines.append(f"Deadlines: {', '.join(facts['mentioned_deadlines'])}")
    if facts.get("explicit_concerns"):
        lines.append("Instructor concerns:")
        for c in facts["explicit_concerns"]:
            lines.append(f"  - {c}")
    lines.append("=== END CASE FACTS ===")
    return "\n".join(lines)


# ============================================================
# TODO 2 — escalation_handoff_hook (10 min)
#
# PreToolUse hook que intercepta llamadas a escalate_to_instructor.
#
# Bloquea la llamada si NO incluye un handoff estructurado adecuado:
# debe tener `student_id`, `reason` (no vacío, no genérico), y
# `recommended_action` (no vacío).
#
# Si el hook bloquea: devuelve un dict con `block=True` y un `message`
# explicando qué falta, para que el agente reintente con el handoff completo.
#
# Si el hook deja pasar: devuelve `block=False`.
#
# Concepto del exam (TS 1.5): hook = determinístico. Una regla de negocio
# que requiere garantía (cada escalación tiene handoff completo) se enforce
# con hook, no con prompt (que sería probabilístico).
# ============================================================

GENERIC_REASONS = {
    "needs help", "ayuda", "help", "review needed",
    "necesita revisión", "escalar", "escalate", "",
}


def escalation_handoff_hook(tool_name: str, tool_input: dict) -> dict:
    """
    PreToolUse hook para escalate_to_instructor.

    Args:
        tool_name: nombre de la tool que el modelo quiere llamar.
        tool_input: los argumentos que el modelo le pasaría.

    Returns:
        Dict con:
          - "block": bool — True si la llamada debe bloquearse.
          - "message": str | None — explicación al agente si block=True.
    """
    # Solo interceptamos escalate_to_instructor — el resto pasa.
    if tool_name != "escalate_to_instructor":
        return {"block": False, "message": None}

    # TODO 2 — Implementar la validación del handoff.
    #
    # Reglas:
    #  1. Debe existir `student_id` en tool_input.
    #  2. Debe existir `reason` que NO esté en GENERIC_REASONS (lowercased+stripped).
    #  3. Debe existir `recommended_action` no vacío.
    #
    # Si falla cualquiera de las 3, devuelve:
    #   {"block": True, "message": "explicación al agente de qué falta"}
    #
    # Si pasa todo:
    #   {"block": False, "message": None}

    raise NotImplementedError("Implement escalation_handoff_hook")


# ============================================================
# TODO 3 — ESCALATION_CRITERIA (5 min)
#
# Define los criterios EXPLÍCITOS de escalación, con few-shot examples.
# Este string se concatena al system prompt del coordinator.
#
# Reglas (del exam guide):
#   ESCALAR cuando:
#     1. El instructor lo pide explícitamente.
#     2. Hay un policy gap (la rúbrica no cubre el caso).
#     3. El agente no puede progresar (datos contradictorios, etc).
#
#   NO ESCALAR basándose en:
#     - Sentiment / frustración del instructor.
#     - Self-reported confidence score del modelo.
#     - "El caso parece complejo" sin criterio concreto.
#
# Añade 2-3 few-shot examples que muestren el RAZONAMIENTO, no solo el resultado.
# ============================================================

ESCALATION_CRITERIA = """
# TODO 3: Reescribir esta sección con criterios explícitos + few-shot examples.
#
# Estructura sugerida:
#
# ESCALATE ONLY when one of these conditions applies:
#   1. ... (criterio 1)
#   2. ... (criterio 2)
#   3. ... (criterio 3)
#
# Do NOT escalate based on:
#   - ... (anti-criterio 1)
#   - ... (anti-criterio 2)
#
# <example>
#   Request: "..."
#   Decision: escalate / resolve
#   Reasoning: ...
# </example>
#
# (2-3 examples más)
"""


# ============================================================
# Helper para mostrar el módulo en uso (no es un TODO).
# ============================================================

if __name__ == "__main__":
    # Demo de extract_case_facts con una conversación corta.
    sample_conversation = [
        {"role": "user", "content": (
            "Revisa los proyectos finales de los alumnos STU_001 y STU_003. "
            "El STU_001 entregó SUB_101, y el STU_003 entregó SUB_103. "
            "El instructor está preocupado por posible plagio en SUB_103. "
            "Tenemos hasta el viernes 30 de mayo para cerrar las notas."
        )},
        {"role": "assistant", "content": "Voy a revisarlos..."},
    ]

    try:
        facts = extract_case_facts(sample_conversation)
        print("=== Case facts extraídos ===")
        print(json.dumps(facts, indent=2, ensure_ascii=False))
        print("\n=== Bloque formateado para inyectar al prompt ===")
        print(format_case_facts_block(facts))
    except NotImplementedError:
        print("(Implementa TODO 1 para ver el output.)")
