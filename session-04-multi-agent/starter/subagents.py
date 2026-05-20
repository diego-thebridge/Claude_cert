"""
Definiciones de los subagentes — Sesión 4.

Cada subagente es una AgentDefinition: system_prompt + allowed_tools + handlers.
Principio: least privilege per role — cada subagente solo tiene las tools que su
rol necesita.

NO hay TODOs aquí. Este archivo está completo. Sirve de referencia mientras
implementáis el Task tool (task_tool.py) y el coordinator (coordinator.py).
"""

import sys
from pathlib import Path

# Acceso a las tools de Sesión 1
sys.path.insert(0, str(Path(__file__).parent.parent.parent / "session-01-agentic-loops" / "part-b-tool-design" / "solution"))

from tools_improved import (
    get_student,
    get_student_tool_schema,
    lookup_submission,
    lookup_submission_tool_schema,
    validate_against_rubric,
    validate_against_rubric_tool_schema,
    structured_error,
)


# ============================================================
# Subagente 1: RESEARCH
# Rol: buscar información de alumnos y submissions.
# Tools: solo las de búsqueda.
# ============================================================

RESEARCH_SUBAGENT = {
    "name": "research",
    "system_prompt": (
        "You are the research subagent for the Final Project Review system at Bridge. "
        "Your role is to retrieve student profiles and submission details from the system. "
        "You have ONLY two tools: get_student and lookup_submission. "
        "Do NOT attempt validation, scoring, or escalation — those belong to other subagents. "
        "Return ALL relevant findings as structured data with full attribution: "
        "include the student_id, the source tool, and any retrieved fields. "
        "If a tool returns an error, propagate the structured error to the coordinator — "
        "do not retry indefinitely and do not fabricate data."
    ),
    "allowed_tools": [
        get_student_tool_schema,
        lookup_submission_tool_schema,
    ],
    "tool_handlers": {
        "get_student": get_student,
        "lookup_submission": lookup_submission,
    },
}


# ============================================================
# Subagente 2: REVIEW
# Rol: validar submissions contra la rúbrica del track.
# Tools: solo validate_against_rubric.
# ============================================================

REVIEW_SUBAGENT = {
    "name": "review",
    "system_prompt": (
        "You are the review subagent for the Final Project Review system at Bridge. "
        "Your role is to validate a submission against the rubric for the student's "
        "graduation track. You have ONLY one tool: validate_against_rubric. "
        "Do NOT attempt to fetch student data or submission details — those should be "
        "provided to you in the coordinator's prompt. "
        "Return scores per criterion and a total, with explicit attribution to the "
        "submission_id and the rubric used. "
        "If the rubric is unavailable (business error), propagate that to the coordinator — "
        "the instructor must be informed, not silently bypassed."
    ),
    "allowed_tools": [
        validate_against_rubric_tool_schema,
    ],
    "tool_handlers": {
        "validate_against_rubric": validate_against_rubric,
    },
}


# ============================================================
# Subagente 3: SYNTHESIS
# Rol: combinar findings de research + review en un reporte estructurado.
# Tools: NINGUNA. Solo razonamiento sobre los inputs.
# ============================================================

SYNTHESIS_SUBAGENT = {
    "name": "synthesis",
    "system_prompt": (
        "You are the synthesis subagent for the Final Project Review system at Bridge. "
        "Your role is to combine the findings from research and review subagents into a "
        "structured report for the instructor. You have NO tools — you reason over the "
        "structured findings provided in the coordinator's prompt.\n\n"
        "CRITICAL: preserve provenance. Every claim in your report must include the source "
        "(which subagent provided it) and the relevant identifier (student_id, submission_id, "
        "rubric_track). Do NOT compress findings into vague summaries — keep numbers, scores, "
        "and dates verbatim. If two findings conflict, ANNOTATE the conflict with both sources; "
        "do not arbitrarily pick one.\n\n"
        "Output a markdown report with sections: Student, Submission, Rubric Scores, "
        "Recommendations. If any area has missing or errored data, mark it explicitly as "
        "'data unavailable' rather than glossing over it."
    ),
    "allowed_tools": [],   # ← scoped: synthesis no tiene tools
    "tool_handlers": {},
}


# ============================================================
# Registro de subagentes — el Task tool busca aquí por nombre.
# ============================================================

SUBAGENT_REGISTRY = {
    "research": RESEARCH_SUBAGENT,
    "review": REVIEW_SUBAGENT,
    "synthesis": SYNTHESIS_SUBAGENT,
}


def get_subagent(name: str) -> dict:
    """Lookup helper. Levanta KeyError si no existe."""
    if name not in SUBAGENT_REGISTRY:
        raise KeyError(
            f"Unknown subagent '{name}'. Available: {list(SUBAGENT_REGISTRY.keys())}"
        )
    return SUBAGENT_REGISTRY[name]
