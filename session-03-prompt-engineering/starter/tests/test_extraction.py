"""
Tests para el pipeline de extracción.

Cuando los tests pasan, el ejercicio está terminado.

Ejecutar:
  cd starter
  pytest tests/test_extraction.py -v
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

import pytest

from extraction_pipeline import extract_with_retry, EXTRACTION_TOOL
from sample_emails import get_email


def test_schema_has_required_fields():
    """El schema debe tener properties definidas y los required correctos."""
    props = EXTRACTION_TOOL["input_schema"]["properties"]
    assert "intent" in props, "El schema debe tener un campo 'intent'"
    assert "urgency" in props, "El schema debe tener un campo 'urgency'"
    assert "requires_human" in props, "El schema debe tener 'requires_human'"

    required = EXTRACTION_TOOL["input_schema"]["required"]
    # student_name y submission_reference NO deben ser required (pueden faltar en el email)
    assert "student_name" not in required, (
        "student_name no debe ser required — puede no estar en el email"
    )
    assert "submission_reference" not in required, (
        "submission_reference no debe ser required"
    )


def test_schema_intent_is_enum_with_unclear():
    """intent debe ser un enum que incluya 'unclear'."""
    intent_schema = EXTRACTION_TOOL["input_schema"]["properties"].get("intent", {})
    assert "enum" in intent_schema, "intent debe ser un enum"
    assert "unclear" in intent_schema["enum"], (
        "el enum de intent debe incluir 'unclear' para casos ambiguos"
    )


def test_schema_nullable_fields():
    """student_name y submission_reference deben aceptar null."""
    props = EXTRACTION_TOOL["input_schema"]["properties"]
    for field in ("student_name", "submission_reference"):
        field_type = props.get(field, {}).get("type")
        assert field_type == ["string", "null"] or "null" in str(field_type), (
            f"{field} debe ser nullable (type: ['string', 'null'])"
        )


def test_clear_email_extraction():
    """Un email claro y completo se extrae correctamente."""
    email = get_email("EMAIL_01")  # Ana García, SUB_101, urgente
    result = extract_with_retry(email["raw"])

    assert result.student_name is not None and "Ana" in result.student_name
    assert result.submission_reference == "SUB_101"
    assert result.urgency == "high"


def test_ambiguous_email_uses_unclear():
    """Un email casi vacío debe extraerse con intent='unclear', no inventar."""
    email = get_email("EMAIL_03")  # "Necesito ayuda con el proyecto. Gracias."
    result = extract_with_retry(email["raw"])

    assert result.intent == "unclear", (
        "Un email tan vago debe dar intent='unclear', no un intent inventado"
    )
    assert result.intent_detail is not None, (
        "intent='unclear' requiere intent_detail explicando por qué"
    )
    assert result.student_name is None, (
        "El email no tiene nombre — debe ser null, no inventado"
    )


def test_explicit_human_request_sets_requires_human():
    """Un email que pide explícitamente un humano debe dar requires_human=True."""
    email = get_email("EMAIL_08")  # "Prefiero hablar con un instructor..."
    result = extract_with_retry(email["raw"])

    assert result.requires_human is True


def test_complaint_email_high_urgency():
    """Un email de queja con lenguaje urgente debe extraerse como high urgency."""
    email = get_email("EMAIL_05")  # Laura, queja, "HOY"
    result = extract_with_retry(email["raw"])

    assert result.urgency == "high"
    assert result.submission_reference == "SUB_103"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
