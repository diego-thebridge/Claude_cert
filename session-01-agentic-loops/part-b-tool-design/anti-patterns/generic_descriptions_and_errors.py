"""
ANTI-PATTERN (Sesión 1 Parte B): descripciones genéricas + errores genéricos.

Este archivo es para el showcase. Ejecútalo con un query ambiguo y observa:
  1. Misrouting — Claude no sabe qué tool usar ni en qué orden.
  2. Recovery ciego — cuando una tool falla, el agente no puede decidir bien.

Lo correcto está en ../solution/tools_improved.py
"""

import json

from data.sample_data import (
    get_student_by_id,
    get_submission_by_id,
    get_submissions_by_student,
)


# ============================================================
# ANTI-PATTERN 1: las 4 descripciones son genéricas e intercambiables.
# Todas tienen la forma "Verb-s a noun." — nada diferencia cuándo usar cuál.
# ============================================================

get_student_tool_schema = {
    "name": "get_student",
    "description": "Gets a student.",                    # ← genérico
    "input_schema": {
        "type": "object",
        "properties": {"student_id": {"type": "string"}},
        "required": ["student_id"],
    },
}

lookup_submission_tool_schema = {
    "name": "lookup_submission",
    "description": "Looks up a submission.",              # ← genérico
    "input_schema": {
        "type": "object",
        "properties": {
            "submission_id": {"type": "string"},
            "student_id": {"type": "string"},
        },
    },
}

validate_against_rubric_tool_schema = {
    "name": "validate_against_rubric",
    "description": "Validates a submission.",             # ← genérico, casi idéntico al de arriba
    "input_schema": {
        "type": "object",
        "properties": {
            "submission_id": {"type": "string"},
            "graduation_track": {"type": "string"},
        },
        "required": ["submission_id", "graduation_track"],
    },
}

escalate_to_instructor_tool_schema = {
    "name": "escalate_to_instructor",
    "description": "Escalates to an instructor.",         # ← genérico
    "input_schema": {
        "type": "object",
        "properties": {
            "student_id": {"type": "string"},
            "reason": {"type": "string"},
        },
        "required": ["student_id", "reason"],
    },
}


# ============================================================
# ANTI-PATTERN 2: todas las tools devuelven el mismo error genérico.
# El agente no puede distinguir transient / validation / business / permission,
# ni sabe si reintentar.
# ============================================================

GENERIC_ERROR = json.dumps({"error": "operation failed"})


def get_student(student_id: str) -> str:
    student = get_student_by_id(student_id)
    if student is None:
        return GENERIC_ERROR        # ← ¿era validation? ¿retryable? el agente no lo sabe
    return json.dumps(student)


def lookup_submission(submission_id=None, student_id=None, simulate_timeout=False) -> str:
    if simulate_timeout:
        return GENERIC_ERROR        # ← era un timeout (transient, retryable), pero parece igual que todo
    if submission_id is not None:
        sub = get_submission_by_id(submission_id)
        return json.dumps(sub) if sub else GENERIC_ERROR
    if student_id is not None:
        subs = get_submissions_by_student(student_id)
        # ← ¡y si la lista está vacía, también devuelve algo que parece error!
        return GENERIC_ERROR if not subs else json.dumps({"submissions": subs})
    return GENERIC_ERROR


def validate_against_rubric(submission_id: str, graduation_track: str) -> str:
    # Si la rúbrica no existe, era un business error que el usuario debería conocer.
    # Pero aquí parece exactamente igual que cualquier otro fallo.
    return GENERIC_ERROR


def escalate_to_instructor(student_id: str, reason: str) -> str:
    # Si no hay instructores, era transient (retryable). Genérico = el agente no lo sabe.
    return GENERIC_ERROR


# ============================================================
# Punto de discusión:
#   - Con descripciones "Verb-s a noun.", ¿cómo elige Claude entre
#     lookup_submission y validate_against_rubric? (semántica superficial)
#   - Con GENERIC_ERROR, ¿cómo decide el agente entre reintentar,
#     escalar, o explicar al usuario? (no puede)
#   - Nota el bug extra: lookup_submission devuelve GENERIC_ERROR cuando
#     la lista de submissions está VACÍA — confunde "resultado vacío válido"
#     con "fallo de acceso".
# ============================================================
