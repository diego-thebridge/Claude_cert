"""
SOLUCIÓN DE REFERENCIA — Sesión 1 Parte B
NO compartir con los participantes hasta el final del ejercicio.

Las 4 tools del capstone con:
  - Descripciones diferenciadas (formato de input, ejemplos, cuándo usar vs alternativas)
  - Structured errors (errorCategory, isRetryable, message, attempted_query)
  - Distinción access failure vs valid empty result
  - Handoff estructurado en escalate_to_instructor
"""

import json
import random

from data.sample_data import (
    get_student_by_id,
    get_submission_by_id,
    get_submissions_by_student,
)


# ============================================================
# Helper: constructor de structured errors
# ============================================================

def structured_error(
    category: str,          # "transient" | "validation" | "business" | "permission"
    retryable: bool,
    message: str,
    attempted_query: dict,
) -> str:
    return json.dumps(
        {
            "isError": True,
            "errorCategory": category,
            "isRetryable": retryable,
            "message": message,
            "attempted_query": attempted_query,
        }
    )


# ============================================================
# Tool 1: get_student  — descripción mejorada
# ============================================================

get_student_tool_schema = {
    "name": "get_student",
    "description": (
        "Looks up a student by their ID and returns their full profile: "
        "full name, cohort, email, current courses, and graduation track. "
        "Input: student_id in the format STU_XXX (e.g. STU_001). "
        "Use this tool FIRST when a request mentions a student by name or partial "
        "info — it resolves identity before any submission or rubric operation. "
        "Do NOT use this for submission data; use lookup_submission for that. "
        "Returns a validation error if the student_id does not exist."
    ),
    "input_schema": {
        "type": "object",
        "properties": {
            "student_id": {
                "type": "string",
                "description": "Student ID, format STU_XXX (e.g. STU_001)",
            },
        },
        "required": ["student_id"],
    },
}


def get_student(student_id: str) -> str:
    student = get_student_by_id(student_id)
    if student is None:
        # Access to a non-existent record = validation error, not retryable.
        return structured_error(
            category="validation",
            retryable=False,
            message=f"No student exists with ID {student_id}. Verify the ID format (STU_XXX).",
            attempted_query={"student_id": student_id},
        )
    return json.dumps(student)


# ============================================================
# Tool 2: lookup_submission  — descripción mejorada
# ============================================================

lookup_submission_tool_schema = {
    "name": "lookup_submission",
    "description": (
        "Retrieves final project submission(s). Two modes: "
        "(1) by submission_id (format SUB_XXX) returns one submission with repo URL, "
        "file count, lines of code, timestamp, and review status; "
        "(2) by student_id (format STU_XXX) returns all submissions by that student. "
        "Use this AFTER get_student has resolved the student's identity. "
        "Do NOT use this to look up student profile data; use get_student for that. "
        "An empty submissions list is a valid result (the student has not submitted yet), "
        "NOT an error."
    ),
    "input_schema": {
        "type": "object",
        "properties": {
            "submission_id": {
                "type": "string",
                "description": "Submission ID, format SUB_XXX. Use this OR student_id.",
            },
            "student_id": {
                "type": "string",
                "description": "Student ID, format STU_XXX, to get all their submissions. Use this OR submission_id.",
            },
            "simulate_timeout": {
                "type": "boolean",
                "description": "Test-only flag to simulate a backend timeout.",
            },
        },
    },
}


def lookup_submission(
    submission_id: str | None = None,
    student_id: str | None = None,
    simulate_timeout: bool = False,
) -> str:
    if simulate_timeout:
        # Access failure: the query never completed. Transient, retryable.
        return structured_error(
            category="transient",
            retryable=True,
            message="The submissions backend timed out. The query did not complete; retry shortly.",
            attempted_query={"submission_id": submission_id, "student_id": student_id},
        )

    if submission_id is not None:
        submission = get_submission_by_id(submission_id)
        if submission is None:
            return structured_error(
                category="validation",
                retryable=False,
                message=f"No submission exists with ID {submission_id}.",
                attempted_query={"submission_id": submission_id},
            )
        return json.dumps(submission)

    if student_id is not None:
        submissions = get_submissions_by_student(student_id)
        # IMPORTANT: empty list is a VALID result, not an error.
        return json.dumps({"submissions": submissions, "count": len(submissions)})

    return structured_error(
        category="validation",
        retryable=False,
        message="Must provide either submission_id or student_id.",
        attempted_query={},
    )


# ============================================================
# Tool 3: validate_against_rubric  — descripción mejorada
# ============================================================

RUBRICS = {
    "Full-Stack Developer": {
        "criteria": ["code_quality", "test_coverage", "documentation", "architecture"],
        "max_score_per_criterion": 25,
    },
    "Data Scientist": {
        "criteria": ["model_performance", "data_pipeline", "reproducibility", "analysis_depth"],
        "max_score_per_criterion": 25,
    },
    # "Cybersecurity Analyst" rubric not yet loaded — handled as business error.
}

validate_against_rubric_tool_schema = {
    "name": "validate_against_rubric",
    "description": (
        "Scores a final project submission against the official rubric for the "
        "student's graduation track. Input: submission_id (SUB_XXX) and graduation_track "
        "(one of: 'Full-Stack Developer', 'Data Scientist', 'Cybersecurity Analyst'). "
        "Returns per-criterion scores and a total. "
        "Use this only AFTER lookup_submission confirms the submission exists. "
        "Do NOT use this to escalate or to fetch raw submission data. "
        "Returns a business error if no rubric is loaded for the track — that case "
        "must be communicated to the instructor, not retried."
    ),
    "input_schema": {
        "type": "object",
        "properties": {
            "submission_id": {"type": "string", "description": "Submission ID, format SUB_XXX"},
            "graduation_track": {
                "type": "string",
                "enum": ["Full-Stack Developer", "Data Scientist", "Cybersecurity Analyst"],
            },
        },
        "required": ["submission_id", "graduation_track"],
    },
}


def validate_against_rubric(submission_id: str, graduation_track: str) -> str:
    submission = get_submission_by_id(submission_id)
    if submission is None:
        return structured_error(
            category="validation",
            retryable=False,
            message=f"No submission exists with ID {submission_id}. Cannot validate.",
            attempted_query={"submission_id": submission_id, "graduation_track": graduation_track},
        )

    rubric = RUBRICS.get(graduation_track)
    if rubric is None:
        # Business error: the system works fine, but policy/data gap.
        # Not retryable — retrying won't load the rubric. Must tell the user.
        return structured_error(
            category="business",
            retryable=False,
            message=(
                f"No rubric is currently loaded for the '{graduation_track}' track. "
                f"This submission cannot be auto-validated; please review it manually "
                f"or contact the curriculum team to load the rubric."
            ),
            attempted_query={"submission_id": submission_id, "graduation_track": graduation_track},
        )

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


# ============================================================
# Tool 4: escalate_to_instructor  — descripción mejorada + handoff estructurado
# ============================================================

INSTRUCTORS = {
    "Full-Stack Developer": ["instructor_marta", "instructor_diego"],
    "Data Scientist": ["instructor_carlos"],
    "Cybersecurity Analyst": ["instructor_elena"],
}

escalate_to_instructor_tool_schema = {
    "name": "escalate_to_instructor",
    "description": (
        "Hands off a project review to a human instructor. Use this when: the rubric "
        "is unavailable for the track, the submission is ambiguous or borderline, the "
        "instructor explicitly asks for human review, or the agent cannot make "
        "meaningful progress. Input: student_id (STU_XXX) and a reason string. "
        "Returns a STRUCTURED HANDOFF (student details, track, cohort, reason, "
        "recommended action) so the human instructor has full context without the "
        "conversation transcript. Do NOT use this for routine lookups — only for "
        "genuine handoffs."
    ),
    "input_schema": {
        "type": "object",
        "properties": {
            "student_id": {"type": "string", "description": "Student ID, format STU_XXX"},
            "reason": {
                "type": "string",
                "description": "Concise reason for the escalation (e.g. 'rubric unavailable for track').",
            },
            "recommended_action": {
                "type": "string",
                "description": "What the agent recommends the instructor do.",
            },
            "simulate_no_instructors": {
                "type": "boolean",
                "description": "Test-only flag to simulate no instructors available.",
            },
        },
        "required": ["student_id", "reason"],
    },
}


def escalate_to_instructor(
    student_id: str,
    reason: str,
    recommended_action: str = "Review the submission manually.",
    simulate_no_instructors: bool = False,
) -> str:
    student = get_student_by_id(student_id)
    if student is None:
        return structured_error(
            category="validation",
            retryable=False,
            message=f"No student exists with ID {student_id}. Cannot escalate.",
            attempted_query={"student_id": student_id, "reason": reason},
        )

    track = student["graduation_track"]
    available = INSTRUCTORS.get(track, [])

    if simulate_no_instructors or not available:
        # Transient: instructors may become available later. Retryable.
        return structured_error(
            category="transient",
            retryable=True,
            message=(
                f"No instructors are currently available for the '{track}' track. "
                f"Retry shortly, or queue the escalation."
            ),
            attempted_query={"student_id": student_id, "reason": reason},
        )

    assigned = random.choice(available)
    # Structured handoff: the human instructor gets everything they need
    # WITHOUT access to the conversation transcript.
    return json.dumps(
        {
            "escalated_to": assigned,
            "handoff": {
                "student_id": student_id,
                "student_name": student["full_name"],
                "cohort": student["cohort"],
                "graduation_track": track,
                "reason": reason,
                "recommended_action": recommended_action,
            },
        }
    )


# ============================================================
# Registro de las 4 tools
# ============================================================

ALL_TOOLS = [
    get_student_tool_schema,
    lookup_submission_tool_schema,
    validate_against_rubric_tool_schema,
    escalate_to_instructor_tool_schema,
]
