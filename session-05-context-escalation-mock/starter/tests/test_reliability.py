"""
Tests del módulo de robustez — Sesión 5.

Cuando los 7 tests pasan, los 3 TODOs están bien implementados.

Ejecutar:
  cd starter
  pytest tests/test_reliability.py -v
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

import pytest

from reliability import (
    ESCALATION_CRITERIA,
    escalation_handoff_hook,
    extract_case_facts,
    format_case_facts_block,
)


# ============================================================
# TODO 1 — case facts
# ============================================================

SAMPLE_CONV = [
    {"role": "user", "content": (
        "Revisa los proyectos de STU_001 y STU_003. "
        "STU_001 entregó SUB_101 y STU_003 entregó SUB_103. "
        "Preocupación: posible plagio en SUB_103. "
        "Deadline: viernes 30 de mayo."
    )},
    {"role": "assistant", "content": "Voy a revisarlos..."},
]


def test_case_facts_extracts_student_ids():
    facts = extract_case_facts(SAMPLE_CONV)
    assert "STU_001" in facts["student_ids"]
    assert "STU_003" in facts["student_ids"]


def test_case_facts_extracts_submission_ids():
    facts = extract_case_facts(SAMPLE_CONV)
    assert "SUB_101" in facts["submission_ids"]
    assert "SUB_103" in facts["submission_ids"]


def test_case_facts_block_is_formatted_for_prompt_injection():
    facts = extract_case_facts(SAMPLE_CONV)
    block = format_case_facts_block(facts)
    # El bloque debe ser identificable y compacto.
    assert "CASE FACTS" in block
    assert "STU_001" in block
    assert "SUB_101" in block


# ============================================================
# TODO 2 — escalation handoff hook
# ============================================================

def test_hook_blocks_escalation_without_student_id():
    result = escalation_handoff_hook(
        "escalate_to_instructor",
        {"reason": "rubric unavailable", "recommended_action": "review manually"},
    )
    assert result["block"] is True
    assert "student_id" in result["message"].lower()


def test_hook_blocks_escalation_with_generic_reason():
    result = escalation_handoff_hook(
        "escalate_to_instructor",
        {"student_id": "STU_001", "reason": "needs help", "recommended_action": "review"},
    )
    assert result["block"] is True
    assert "reason" in result["message"].lower() or "genérico" in result["message"].lower() \
        or "specific" in result["message"].lower()


def test_hook_passes_complete_handoff():
    result = escalation_handoff_hook(
        "escalate_to_instructor",
        {
            "student_id": "STU_001",
            "reason": "Rubric not loaded for Cybersecurity Analyst track.",
            "recommended_action": "Manually score submission and update rubric for future cohorts.",
        },
    )
    assert result["block"] is False


def test_hook_does_not_interfere_with_other_tools():
    """El hook solo aplica a escalate_to_instructor — el resto pasa libremente."""
    result = escalation_handoff_hook("get_student", {"student_id": "STU_001"})
    assert result["block"] is False
    result = escalation_handoff_hook("lookup_submission", {"submission_id": "SUB_101"})
    assert result["block"] is False


# ============================================================
# TODO 3 — escalation criteria
# ============================================================

def test_escalation_criteria_has_explicit_conditions():
    """Los criterios deben listar condiciones explícitas, no instrucciones vagas."""
    text = ESCALATION_CRITERIA.lower()
    # Pista de calidad: deben aparecer keywords concretos.
    assert "explicit" in text or "explícit" in text or "policy gap" in text
    # NO deben aparecer las trampas (sentiment, confidence score).
    bad_terms = ["sentiment", "confidence score"]
    for bad in bad_terms:
        # Si aparecen, deben aparecer en contexto NEGATIVO (ej: "do NOT escalate based on sentiment")
        if bad in text:
            assert "not" in text or "no escalar" in text, (
                f"Si mencionas '{bad}', debe ser en contexto negativo (anti-criterio)."
            )


def test_escalation_criteria_has_few_shot_examples():
    """Debe tener al menos 2 ejemplos para que el modelo generalice."""
    text = ESCALATION_CRITERIA
    # Heurística: buscar <example> tags o "Example" o "Decision:" patterns.
    example_indicators = ["<example>", "Example", "Decision:", "Reasoning:"]
    found = sum(1 for ind in example_indicators if ind in text)
    assert found >= 2, (
        "Debe tener al menos 2 few-shot examples (con razonamiento, no solo resultado)."
    )


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
