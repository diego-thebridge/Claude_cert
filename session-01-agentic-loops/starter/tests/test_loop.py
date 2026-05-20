"""
Tests para el agentic loop.

Cuando los 5 tests pasan, el ejercicio está terminado.

Ejecutar:
  cd starter
  pytest tests/test_loop.py -v
"""

import sys
from pathlib import Path

# Permitir import desde la raíz del starter
sys.path.insert(0, str(Path(__file__).parent.parent))

import pytest

from agents.loop_basic import run_agent


def test_simple_query_uses_get_student():
    """
    El agente debe usar get_student cuando se le pregunta sobre un alumno.
    """
    result = run_agent("Tell me about student STU_001")

    assert "Ana García" in result["final_text"], (
        "El agente debería haber recuperado y mencionado a Ana García"
    )
    assert "get_student" in result["tool_calls"], (
        "El agente debería haber llamado a get_student"
    )


def test_chained_tool_calls():
    """
    El agente debe encadenar llamadas: primero get_student, luego lookup_submission.
    """
    result = run_agent(
        "What did student STU_001 submit for their final project?"
    )

    # Debe mencionar al alumno y datos de la submission
    assert "Ana García" in result["final_text"] or "Ana" in result["final_text"]
    assert (
        "machine-learning-pipeline" in result["final_text"]
        or "47" in result["final_text"]  # files count, también es match válido
    )

    # Debe haber llamado a las dos tools
    assert "get_student" in result["tool_calls"]
    assert "lookup_submission" in result["tool_calls"]


def test_terminates_on_end_turn_not_iteration_cap():
    """
    El loop debe terminar de forma natural por end_turn,
    NUNCA por hit del MAX_ITERATIONS.
    Un query simple no debería consumir más de 5 iteraciones.
    """
    result = run_agent("Tell me about student STU_002")

    assert result["iterations"] < 10, (
        f"Tomó {result['iterations']} iteraciones — el loop debería terminar "
        f"naturalmente por end_turn en pocos turnos. ¿Se está usando "
        f"max_iterations como mecanismo principal?"
    )


def test_loop_handles_unknown_student_gracefully():
    """
    Cuando una tool devuelve error, el agente debe manejar la situación
    y comunicar al usuario, sin entrar en bucle infinito.
    """
    result = run_agent("Tell me about student STU_999 (does not exist)")

    # Debe terminar (no quedarse infinitamente reintentando)
    assert result["iterations"] < 10
    # Y debe comunicar la situación
    text_lower = result["final_text"].lower()
    assert any(word in text_lower for word in ["not found", "no existe", "doesn't exist", "no student"])


def test_no_text_parsing_used():
    """
    Smoke test: si el agente termina con stop_reason="end_turn",
    debe devolver final_text aunque el final_text esté vacío
    o sea un único caracter. NO debe depender del contenido del texto.

    (Este test no puede verificar al 100% que no hay text parsing,
    pero falla si el código asume cosas sobre el contenido del texto.)
    """
    result = run_agent("List all student IDs you can access via get_student.")

    # No estamos verificando el contenido — solo que el loop terminó
    # de forma ordenada y devolvió el dict esperado
    assert "final_text" in result
    assert "iterations" in result
    assert "tool_calls" in result
    assert isinstance(result["final_text"], str)


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
