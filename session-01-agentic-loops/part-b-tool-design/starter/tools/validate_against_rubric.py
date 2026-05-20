"""
Tool: validate_against_rubric  [STARTER — descripción intencionalmente mala]

Valida una submission contra la rúbrica del proyecto.

TAREA SESIÓN 1 PARTE B:
1. Reescribe la `description` para que sea diferenciable de las otras tools.
2. Refactoriza `validate_against_rubric()` para devolver structured errors.
"""

import json

from data.sample_data import get_submission_by_id


# Rúbricas disponibles por track. Si el track del alumno no está aquí,
# la validación no puede completarse (business error).
RUBRICS = {
    "Full-Stack Developer": {
        "criteria": ["code_quality", "test_coverage", "documentation", "architecture"],
        "max_score_per_criterion": 25,
    },
    "Data Scientist": {
        "criteria": ["model_performance", "data_pipeline", "reproducibility", "analysis_depth"],
        "max_score_per_criterion": 25,
    },
    # NOTA: "Cybersecurity Analyst" no tiene rúbrica cargada todavía.
    # validate_against_rubric debe manejar ese caso como business error.
}


# ← DESCRIPCIÓN MALA: genérica, no diferencia de las otras tools, sin formato de input.
validate_against_rubric_tool_schema = {
    "name": "validate_against_rubric",
    "description": "Validates a submission.",
    "input_schema": {
        "type": "object",
        "properties": {
            "submission_id": {"type": "string"},
            "graduation_track": {"type": "string"},
        },
        "required": ["submission_id", "graduation_track"],
    },
}


def validate_against_rubric(submission_id: str, graduation_track: str) -> str:
    """
    STARTER: devuelve strings planos en los errores.
    TAREA: refactorizar a structured errors.
    """
    submission = get_submission_by_id(submission_id)
    if submission is None:
        # TAREA: esto debería ser un structured error (validation, no retryable)
        return json.dumps({"error": f"Submission {submission_id} not found"})

    rubric = RUBRICS.get(graduation_track)
    if rubric is None:
        # TAREA: esto debería ser un structured error (business, no retryable,
        #        con mensaje explicando al usuario que la rúbrica no está disponible)
        return json.dumps({"error": f"No rubric for track {graduation_track}"})

    # Validación exitosa (resultado dummy)
    scores = {criterion: 20 for criterion in rubric["criteria"]}
    return json.dumps(
        {
            "submission_id": submission_id,
            "track": graduation_track,
            "scores": scores,
            "total": sum(scores.values()),
            "max_total": rubric["max_score_per_criterion"] * len(rubric["criteria"]),
        }
    )
