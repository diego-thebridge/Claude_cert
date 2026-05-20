"""
Tool: lookup_submission

Recupera información sobre una submission concreta o todas las submissions
de un alumno.

NOTA SESIÓN 1: descripción intencionalmente básica (mejorará en sesión 2).
"""

import json

from data.sample_data import (
    get_submission_by_id,
    get_submissions_by_student,
)


lookup_submission_tool_schema = {
    "name": "lookup_submission",
    "description": "Retrieves submission details.",  # ← intencionalmente minimal
    "input_schema": {
        "type": "object",
        "properties": {
            "submission_id": {
                "type": "string",
                "description": "The submission ID (format: SUB_XXX). Use this OR student_id.",
            },
            "student_id": {
                "type": "string",
                "description": "Student ID to retrieve all their submissions. Use this OR submission_id.",
            },
        },
    },
}


def lookup_submission(submission_id: str | None = None, student_id: str | None = None) -> str:
    """
    Recupera submission(s) por ID directo o por student_id.
    """
    if submission_id is not None:
        submission = get_submission_by_id(submission_id)
        if submission is None:
            return json.dumps({"error": f"No submission found with ID {submission_id}"})
        return json.dumps(submission)

    if student_id is not None:
        submissions = get_submissions_by_student(student_id)
        return json.dumps({"submissions": submissions, "count": len(submissions)})

    return json.dumps({"error": "Must provide either submission_id or student_id"})
