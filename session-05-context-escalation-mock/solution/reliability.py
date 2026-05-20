"""
SOLUCIÓN DE REFERENCIA — Sesión 5
NO compartir con los participantes hasta el final del ejercicio.
"""

import json
import re
from typing import Any


# ============================================================
# TODO 1 RESUELTO — extract_case_facts + format_case_facts_block
# ============================================================

STUDENT_ID_RE = re.compile(r"\bSTU_\d+\b")
SUBMISSION_ID_RE = re.compile(r"\bSUB_\d+\b")

# Heurística simple para deadlines (mejorable con NLP, suficiente para el ejercicio).
DEADLINE_PATTERNS = [
    re.compile(r"deadline:\s*([^\n.]+)", re.IGNORECASE),
    re.compile(r"hasta el\s+([^\n.]+)", re.IGNORECASE),
    re.compile(r"viernes\s+\d+[^\n.]*", re.IGNORECASE),
    re.compile(r"\d{1,2}\s+de\s+\w+", re.IGNORECASE),
]

CONCERN_KEYWORDS = [
    "plagio", "plagiar", "plagiarism",
    "copiado", "copy", "fraud",
    "preocupa", "preocupado", "concerned",
    "dudoso", "suspicious",
    "deficiente", "poor quality",
]


def extract_case_facts(conversation: list[dict]) -> dict:
    """Extrae case facts del conversation history."""
    student_ids: list[str] = []
    submission_ids: list[str] = []
    deadlines: list[str] = []
    concerns: list[str] = []
    instructor_request: str = ""

    for msg in conversation:
        content = msg.get("content", "")
        if not isinstance(content, str):
            continue

        # IDs (dedup preservando orden)
        for m in STUDENT_ID_RE.findall(content):
            if m not in student_ids:
                student_ids.append(m)
        for m in SUBMISSION_ID_RE.findall(content):
            if m not in submission_ids:
                submission_ids.append(m)

        # Deadlines
        if msg.get("role") == "user":
            for pat in DEADLINE_PATTERNS:
                for m in pat.findall(content):
                    candidate = m if isinstance(m, str) else m[0]
                    candidate = candidate.strip(" .,;:")
                    if candidate and candidate not in deadlines:
                        deadlines.append(candidate)

        # Concerns
        if msg.get("role") == "user":
            lower = content.lower()
            for kw in CONCERN_KEYWORDS:
                if kw in lower:
                    # Captura la frase completa que contiene la concern.
                    for sentence in re.split(r"[.\n]", content):
                        if kw in sentence.lower():
                            s = sentence.strip()
                            if s and s not in concerns:
                                concerns.append(s)
                    break  # una concern por mensaje basta

    # Instructor request = el primer mensaje user.
    for msg in conversation:
        if msg.get("role") == "user" and isinstance(msg.get("content"), str):
            instructor_request = msg["content"].strip()
            break

    return {
        "student_ids": student_ids,
        "submission_ids": submission_ids,
        "instructor_request": instructor_request,
        "mentioned_deadlines": deadlines,
        "explicit_concerns": concerns,
    }


def format_case_facts_block(facts: dict) -> str:
    lines = ["=== CASE FACTS (do NOT summarize away) ==="]
    if facts.get("student_ids"):
        lines.append(f"Students under review: {', '.join(facts['student_ids'])}")
    if facts.get("submission_ids"):
        lines.append(f"Submissions: {', '.join(facts['submission_ids'])}")
    if facts.get("instructor_request"):
        # Trim if too long — el bloque debe ser compacto.
        req = facts["instructor_request"]
        if len(req) > 300:
            req = req[:297] + "..."
        lines.append(f"Original request: {req}")
    if facts.get("mentioned_deadlines"):
        lines.append(f"Deadlines: {', '.join(facts['mentioned_deadlines'])}")
    if facts.get("explicit_concerns"):
        lines.append("Instructor concerns:")
        for c in facts["explicit_concerns"]:
            lines.append(f"  - {c}")
    lines.append("=== END CASE FACTS ===")
    return "\n".join(lines)


# ============================================================
# TODO 2 RESUELTO — escalation_handoff_hook
# ============================================================

GENERIC_REASONS = {
    "needs help", "ayuda", "help", "review needed",
    "necesita revisión", "escalar", "escalate", "",
}


def escalation_handoff_hook(tool_name: str, tool_input: dict) -> dict:
    if tool_name != "escalate_to_instructor":
        return {"block": False, "message": None}

    student_id = tool_input.get("student_id", "")
    reason = (tool_input.get("reason") or "").strip()
    recommended = (tool_input.get("recommended_action") or "").strip()

    if not student_id:
        return {
            "block": True,
            "message": (
                "Escalation blocked: missing 'student_id'. A structured handoff requires "
                "the student_id so the human instructor knows which student. Retry with "
                "student_id populated."
            ),
        }

    if reason.lower() in GENERIC_REASONS:
        return {
            "block": True,
            "message": (
                f"Escalation blocked: 'reason' is too generic ('{reason}'). A structured "
                "handoff requires a specific reason — what about this case requires the "
                "instructor? (e.g., 'rubric unavailable for Cybersecurity Analyst track', "
                "'submission scoring contested between two rubrics', etc)."
            ),
        }

    if not recommended:
        return {
            "block": True,
            "message": (
                "Escalation blocked: missing 'recommended_action'. The human instructor "
                "needs to know what you recommend they do (review manually, contact student, "
                "etc). Retry with recommended_action populated."
            ),
        }

    return {"block": False, "message": None}


# ============================================================
# TODO 3 RESUELTO — ESCALATION_CRITERIA con few-shot
# ============================================================

ESCALATION_CRITERIA = """
## Escalation criteria

ESCALATE to an instructor ONLY when one of these explicit conditions applies:

1. **The instructor explicitly requests it.** If the instructor says "I want a human
   to look at this" or "escalate this", do it immediately — do not first attempt
   to resolve.

2. **Policy gap.** If the situation falls outside what the rubric or system covers
   (e.g., rubric is not loaded for the student's track, or the submission spans
   tracks that don't share a rubric).

3. **Inability to make meaningful progress.** If conflicting data or unavailable
   sources prevent you from giving a confident, complete answer after a reasonable
   attempt.

Do NOT escalate based on:

- **Sentiment** — the instructor sounding frustrated does not mean the case is hard.
- **Self-reported confidence** — your own confidence score is poorly calibrated,
  especially on hard cases. Do not use it as the trigger.
- **"This looks complex"** — without one of the 3 explicit criteria, complexity
  alone is not a reason. Attempt the case first.

<example>
Request: "Can you ask an instructor to take a look at SUB_103?"
Decision: ESCALATE.
Reasoning: explicit request from the user. Do not first try to resolve.
</example>

<example>
Request: "Validate SUB_103 against the rubric." (Student's track is Cybersecurity
Analyst, which has no rubric loaded.)
Decision: ESCALATE after confirming the rubric is truly unavailable.
Reasoning: policy gap — the system has no way to score this without manual review.
</example>

<example>
Request: "Score SUB_101. Be careful, I'm having a stressful week."
Decision: RESOLVE autonomously.
Reasoning: the instructor's tone suggests stress, but the case itself (a standard
rubric validation) is within the agent's capability. Sentiment is not a valid trigger.
</example>
"""


# ============================================================
# Demo
# ============================================================

if __name__ == "__main__":
    sample = [
        {"role": "user", "content": (
            "Revisa STU_001 y STU_003. STU_001 → SUB_101, STU_003 → SUB_103. "
            "Preocupación: posible plagio en SUB_103. Deadline: viernes 30 de mayo."
        )},
        {"role": "assistant", "content": "Voy a revisarlos..."},
    ]
    facts = extract_case_facts(sample)
    print(json.dumps(facts, indent=2, ensure_ascii=False))
    print()
    print(format_case_facts_block(facts))
