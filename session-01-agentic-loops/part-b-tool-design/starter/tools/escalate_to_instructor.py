"""
Tool: escalate_to_instructor  [STARTER — descripción intencionalmente mala]

Escala un caso de revisión a un instructor humano.

TAREA SESIÓN 1 PARTE B:
1. Reescribe la `description` para que sea diferenciable de las otras tools.
2. Refactoriza `escalate_to_instructor()` para devolver structured errors.
3. Asegúrate de que el handoff incluye un summary estructurado (no solo "escalar").
"""

import json
import random

from data.sample_data import get_student_by_id


# Instructores disponibles por track. En producción esto sería una query a un
# sistema de scheduling; aquí lo simulamos.
INSTRUCTORS = {
    "Full-Stack Developer": ["instructor_marta", "instructor_diego"],
    "Data Scientist": ["instructor_carlos"],
    "Cybersecurity Analyst": ["instructor_elena"],
}


# ← DESCRIPCIÓN MALA: no explica cuándo escalar, ni qué incluye el handoff.
escalate_to_instructor_tool_schema = {
    "name": "escalate_to_instructor",
    "description": "Escalates to an instructor.",
    "input_schema": {
        "type": "object",
        "properties": {
            "student_id": {"type": "string"},
            "reason": {"type": "string"},
        },
        "required": ["student_id", "reason"],
    },
}


def escalate_to_instructor(student_id: str, reason: str, simulate_no_instructors: bool = False) -> str:
    """
    STARTER: devuelve strings planos en los errores, y el handoff es pobre.
    TAREA: refactorizar a structured errors + handoff estructurado.
    """
    student = get_student_by_id(student_id)
    if student is None:
        # TAREA: structured error (validation, no retryable)
        return json.dumps({"error": f"Student {student_id} not found"})

    track = student["graduation_track"]
    available = INSTRUCTORS.get(track, [])

    if simulate_no_instructors or not available:
        # TAREA: structured error (transient, retryable — los instructores
        #        pueden estar disponibles más tarde)
        return json.dumps({"error": "No instructors available right now"})

    # Escalación exitosa
    assigned = random.choice(available)
    # TAREA: el handoff debería ser estructurado — incluir student_id, nombre,
    #        track, cohorte, el reason, y una recommended_action.
    return json.dumps(
        {
            "escalated_to": assigned,
            "student_id": student_id,
            "reason": reason,
        }
    )
