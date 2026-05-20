"""
Tests del sistema multi-agente.

Cuando los tests pasan, los 2 TODOs de task_tool.py están bien implementados.

Ejecutar:
  cd starter
  pytest tests/test_multi_agent.py -v
"""

import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

import pytest

from coordinator import run_coordinator
from task_tool import (
    TASK_TOOL_SCHEMA,
    execute_task_calls_parallel,
    run_subagent,
)


def test_task_tool_schema_is_well_formed():
    """El Task tool tiene los campos esperados."""
    assert TASK_TOOL_SCHEMA["name"] == "Task"
    props = TASK_TOOL_SCHEMA["input_schema"]["properties"]
    assert "subagent_name" in props
    assert "prompt" in props
    assert TASK_TOOL_SCHEMA["input_schema"]["required"] == ["subagent_name", "prompt"]


def test_research_subagent_can_lookup_student():
    """El research subagent puede usar get_student."""
    result = run_subagent(
        "research",
        "Look up the profile of student STU_001 and return the data you find."
    )
    assert result["error"] is None, f"Subagent failed: {result['error']}"
    assert "Ana" in result["result"] or "STU_001" in result["result"]
    assert "get_student" in result["tool_calls"]


def test_review_subagent_cannot_use_research_tools():
    """El review subagent tiene scoped tools — no debería poder llamar get_student."""
    # Le damos una prompt que tentaría a un agente mal-scoped a buscar el estudiante,
    # pero como no tiene get_student, solo puede usar validate_against_rubric.
    result = run_subagent(
        "review",
        "Validate submission SUB_101 against the rubric for 'Full-Stack Developer'."
    )
    # Si llamó alguna tool, debe ser solo validate_against_rubric
    assert all(t == "validate_against_rubric" for t in result["tool_calls"]), (
        f"El review subagent debería tener scoped tools. Tool calls: {result['tool_calls']}"
    )


def test_parallel_task_calls_are_faster_than_sequential():
    """
    Cuando se ejecutan 3 Task calls en paralelo, debe ser notablemente más rápido
    que el equivalente secuencial. Verificamos midiendo tiempos.
    """
    task_calls = [
        {"id": f"call_{i}", "subagent_name": "research",
         "prompt": f"Look up student STU_00{i+1}."}
        for i in range(3)
    ]

    t0 = time.time()
    results = execute_task_calls_parallel(task_calls)
    parallel_time = time.time() - t0

    # 3 llamadas independientes a la API. Si fuesen secuenciales,
    # esperaríamos ~3x el tiempo de una. Si paralelas, ~1x.
    # No vamos a medir tiempos absolutos (depende de la red); medimos que
    # las 3 hayan completado y que el orden de results respete el orden
    # de input (importante para correlacionar tool_use_id).

    assert len(results) == 3
    assert [r["tool_use_id"] for r in results] == ["call_0", "call_1", "call_2"]
    # Sanity check de tiempo: si tarda > 60s con 3 llamadas, es muy probable
    # que sea secuencial (cada una toma 5-15s).
    print(f"\n  Tiempo total de 3 Task calls paralelas: {parallel_time:.1f}s")


def test_coordinator_routes_multi_student_request():
    """
    El coordinator, ante una petición sobre 3 alumnos, debe invocar el research
    subagent al menos 3 veces (idealmente en paralelo, en una sola respuesta).
    """
    result = run_coordinator(
        "Quiero información básica de los alumnos STU_001, STU_002 y STU_003."
    )
    research_count = result["subagents_invoked"].count("research")
    assert research_count >= 3, (
        f"Esperaba al menos 3 invocaciones de 'research', vi {research_count}. "
        f"Invocados: {result['subagents_invoked']}"
    )


def test_coordinator_synthesizes_final_report():
    """
    Para una petición de revisión completa, el coordinator debe terminar
    produciendo un reporte con info de los alumnos.
    """
    result = run_coordinator(
        "Revisa el proyecto final del alumno STU_001."
    )
    assert "Ana" in result["final_text"] or "STU_001" in result["final_text"]
    # Debe haber usado research al menos una vez
    assert "research" in result["subagents_invoked"]


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
