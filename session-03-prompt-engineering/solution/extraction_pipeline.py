"""
SOLUCIÓN DE REFERENCIA — Sesión 3
NO compartir con los participantes hasta el final del ejercicio.

Pipeline de extracción completo: tool_use + JSON schema + tool_choice forzado
+ few-shot + validation-retry con Pydantic.
"""

import json
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "starter"))

from anthropic import Anthropic
from pydantic import BaseModel, ValidationError, field_validator

from sample_emails import SAMPLE_EMAILS


MODEL = os.environ.get("CLAUDE_MODEL", "claude-sonnet-4-5")
MAX_RETRIES = 2


# ============================================================
# Validación semántica con Pydantic
# ============================================================

class ExtractedEmail(BaseModel):
    student_name: str | None
    submission_reference: str | None
    intent: str
    intent_detail: str | None
    urgency: str
    requires_human: bool

    @field_validator("submission_reference")
    @classmethod
    def submission_ref_format(cls, v):
        if v is not None and not v.startswith("SUB_"):
            raise ValueError(
                f"submission_reference '{v}' no tiene el formato esperado SUB_XXX"
            )
        return v

    @field_validator("intent_detail")
    @classmethod
    def detail_required_for_other(cls, v, info):
        intent = info.data.get("intent")
        if intent in ("other", "unclear") and not v:
            raise ValueError(
                f"intent es '{intent}' pero intent_detail está vacío — debe explicar el caso"
            )
        return v


# ============================================================
# TODO 1 RESUELTO — JSON schema de la extraction tool
# ============================================================

EXTRACTION_TOOL = {
    "name": "extract_email_data",
    "description": (
        "Extracts structured data from an unstructured student email about their "
        "final project. Returns student name, submission reference, intent, urgency, "
        "and whether human handoff is needed."
    ),
    "input_schema": {
        "type": "object",
        "properties": {
            "student_name": {
                "type": ["string", "null"],
                "description": "Full name of the student if stated in the email; null if not present.",
            },
            "submission_reference": {
                "type": ["string", "null"],
                "description": "Submission ID in format SUB_XXX if mentioned; null if not present.",
            },
            "intent": {
                "type": "string",
                "enum": [
                    "question",
                    "correction_request",
                    "status_check",
                    "complaint",
                    "other",
                    "unclear",
                ],
                "description": (
                    "The primary intent of the email. Use 'unclear' if the email is too "
                    "vague to determine intent. Use 'other' if it doesn't fit the categories."
                ),
            },
            "intent_detail": {
                "type": ["string", "null"],
                "description": (
                    "Required when intent is 'other' or 'unclear': explain the case. "
                    "Null otherwise."
                ),
            },
            "urgency": {
                "type": "string",
                "enum": ["high", "medium", "low", "unclear"],
                "description": (
                    "Urgency level. 'high' for explicit deadlines or escalation threats; "
                    "'unclear' if the email gives no urgency signal."
                ),
            },
            "requires_human": {
                "type": "boolean",
                "description": (
                    "True if the email needs human judgment: explicit request for a human, "
                    "a complaint that needs de-escalation, or too vague to act on."
                ),
            },
        },
        # Solo los campos que SIEMPRE se pueden determinar. student_name y
        # submission_reference NO son required — pueden faltar en el email.
        "required": ["intent", "intent_detail", "urgency", "requires_human"],
    },
}


# ============================================================
# Few-shot examples (1 dado + 2 que los participantes añaden;
# aquí están los 3 de referencia)
# ============================================================

FEW_SHOT_EXAMPLES = """
<example>
Email: "Necesito ayuda con el proyecto. Gracias."
Extraction reasoning: el email casi no tiene información extraíble. No hay nombre,
no hay submission_reference, el intent es ambiguo. Lo honesto es intent="unclear" con
intent_detail explicando que el email es demasiado vago, urgency="unclear",
requires_human=true (alguien debe pedir más contexto al alumno).
</example>

<example>
Email: "el SUB_101 que entregue, se puede ver la nota desglosada por criterio?"
Extraction reasoning: hay submission_reference (SUB_101) y el intent es claro:
es una pregunta (question) sobre el formato del feedback. No hay señal de urgencia
explícita, así que urgency="low". No requiere humano — es una pregunta respondible.
intent_detail=null porque intent no es 'other' ni 'unclear'.
</example>

<example>
Email: "dos cosas: confirmar que recibisteis SUB_102, y cambiar el email de mi cuenta."
Extraction reasoning: el email tiene DOS intents (status_check + una petición de cambio
de cuenta). Cuando hay varios, se extrae el PRINCIPAL y se marca requires_human=true
para que un humano gestione el segundo. intent="status_check" (el primero mencionado y
el más relacionado con proyectos), intent_detail=null, requires_human=true porque el
cambio de email queda fuera del scope del agente de revisión.
</example>
"""


SYSTEM_PROMPT = """You extract structured data from student emails about final projects
at Bridge, a tech bootcamp. Be accurate and honest:
- If information is not in the email, use null — do NOT invent it.
- If intent or urgency is genuinely ambiguous, use "unclear" — do NOT guess.
- Set requires_human=true when the email needs human judgment (explicit request for
  a human, complaint requiring de-escalation, multiple intents, or too vague to act on)."""


def execute_extraction(email_text: str, validation_feedback: str | None = None) -> dict:
    """Llama a Claude para extraer datos del email."""
    client = Anthropic()

    user_content = f"{FEW_SHOT_EXAMPLES}\n\nEmail to extract:\n{email_text}"
    if validation_feedback:
        user_content += (
            f"\n\nYour previous extraction failed validation with this error:\n"
            f"{validation_feedback}\n"
            f"Re-extract, fixing the issue."
        )

    response = client.messages.create(
        model=MODEL,
        max_tokens=1024,
        system=SYSTEM_PROMPT,
        tools=[EXTRACTION_TOOL],
        # TODO 2 RESUELTO — forzar la tool específica.
        # Solo hay una tool y queremos garantizar que se llame: forced selection.
        tool_choice={"type": "tool", "name": "extract_email_data"},
        messages=[{"role": "user", "content": user_content}],
    )

    for block in response.content:
        if block.type == "tool_use" and block.name == "extract_email_data":
            return block.input

    raise RuntimeError("El modelo no llamó a extract_email_data")


def extract_with_retry(email_text: str) -> ExtractedEmail:
    """
    TODO 3 RESUELTO — pipeline completo con loop de validation-retry.
    """
    feedback: str | None = None
    last_error: Exception | None = None

    for attempt in range(MAX_RETRIES + 1):  # intento inicial + MAX_RETRIES
        raw = execute_extraction(email_text, validation_feedback=feedback)
        try:
            return ExtractedEmail(**raw)
        except ValidationError as e:
            last_error = e
            # Construir feedback específico para el retry.
            # El error de Pydantic ya es detallado — se lo pasamos tal cual al modelo.
            feedback = (
                f"Validation errors:\n{e}\n"
                f"The raw extraction was: {json.dumps(raw, ensure_ascii=False)}"
            )
            # Loop continúa → reintenta con el feedback.

    # Se agotaron los retries.
    raise RuntimeError(
        f"La extracción falló validación tras {MAX_RETRIES + 1} intentos. "
        f"Último error: {last_error}"
    )


if __name__ == "__main__":
    for email in SAMPLE_EMAILS:
        print(f"\n=== {email['id']} ===")
        try:
            result = extract_with_retry(email["raw"])
            print(json.dumps(result.model_dump(), indent=2, ensure_ascii=False))
        except Exception as e:
            print(f"FALLO: {e}")
