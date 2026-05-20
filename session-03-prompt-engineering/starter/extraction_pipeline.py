"""
Pipeline de extracción — Sesión 3 (STARTER con TODOs)

OBJETIVO: extraer datos estructurados de emails de alumnos (texto no estructurado)
usando tool_use + JSON schema, con un loop de validation-retry.

Vais a completar 3 TODOs:
  TODO 1 — Diseñar el JSON schema de la extraction tool.
  TODO 2 — Configurar tool_choice correctamente.
  TODO 3 — Implementar el loop de validation-retry.

Cuando los tests en tests/test_extraction.py pasen, habéis terminado.
"""

import json
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

from anthropic import Anthropic
from pydantic import BaseModel, ValidationError, field_validator

from sample_emails import SAMPLE_EMAILS


MODEL = os.environ.get("CLAUDE_MODEL", "claude-sonnet-4-5")
MAX_RETRIES = 2


# ============================================================
# Modelo Pydantic para validación SEMÁNTICA del resultado.
# (tool_use + JSON schema elimina errores de SINTAXIS;
#  Pydantic verifica que los valores tengan sentido.)
# ============================================================

class ExtractedEmail(BaseModel):
    student_name: str | None
    submission_reference: str | None
    intent: str  # question | correction_request | status_check | complaint | other | unclear
    intent_detail: str | None
    urgency: str  # high | medium | low | unclear
    requires_human: bool

    @field_validator("submission_reference")
    @classmethod
    def submission_ref_format(cls, v):
        # Validación semántica: si hay submission_reference, debe tener formato SUB_XXX.
        if v is not None and not v.startswith("SUB_"):
            raise ValueError(
                f"submission_reference '{v}' no tiene el formato esperado SUB_XXX"
            )
        return v

    @field_validator("intent_detail")
    @classmethod
    def detail_required_for_other(cls, v, info):
        # Validación semántica: si intent es 'other' o 'unclear', intent_detail no puede ser null.
        intent = info.data.get("intent")
        if intent in ("other", "unclear") and not v:
            raise ValueError(
                f"intent es '{intent}' pero intent_detail está vacío — "
                f"debe explicar el caso"
            )
        return v


# ============================================================
# TODO 1 — Diseñar el JSON schema de la extraction tool.
#
# Pistas de diseño (del exam guide):
#   - student_name y submission_reference: NULLABLE — pueden no estar en el email.
#     Usar "type": ["string", "null"] para que el modelo devuelva null en vez de inventar.
#   - intent: ENUM. Incluir "unclear" para casos ambiguos y "other" para los que no encajan.
#   - intent_detail: NULLABLE — solo se rellena si intent es "other" o "unclear".
#   - urgency: ENUM con "unclear" incluido.
#   - requires_human: boolean.
#   - required: solo los campos que SIEMPRE se pueden determinar (intent, urgency,
#     requires_human). student_name / submission_reference NO son required.
# ============================================================

EXTRACTION_TOOL = {
    "name": "extract_email_data",
    "description": (
        "Extracts structured data from an unstructured student email about their "
        "final project. Returns student name, submission reference, intent, urgency, "
        "and whether human handoff is needed."
    ),
    "input_schema": {
        # TODO 1: completar el schema siguiendo las pistas de arriba.
        "type": "object",
        "properties": {},
        "required": [],
    },
}


# ============================================================
# Few-shot examples — se inyectan en el prompt para casos ambiguos.
# (Ya hay 1 de ejemplo. En el ejercicio añadiréis 2 más — ver TODO en starter/README.md)
# ============================================================

FEW_SHOT_EXAMPLES = """
<example>
Email: "Necesito ayuda con el proyecto. Gracias."
Extraction reasoning: el email casi no tiene información extraíble. No hay nombre,
no hay submission_reference, el intent es ambiguo (¿pregunta? ¿queja?). Lo honesto
es intent="unclear" con intent_detail explicando que el email es demasiado vago,
urgency="unclear", requires_human=true (alguien debe pedir más contexto al alumno).
</example>
"""


SYSTEM_PROMPT = """You extract structured data from student emails about final projects
at Bridge, a tech bootcamp. Be accurate and honest:
- If information is not in the email, use null — do NOT invent it.
- If intent or urgency is genuinely ambiguous, use "unclear" — do NOT guess.
- Set requires_human=true when the email needs human judgment (explicit request for
  a human, complaint requiring de-escalation, or too vague to act on)."""


def execute_extraction(email_text: str, validation_feedback: str | None = None) -> dict:
    """
    Llama a Claude para extraer datos del email.

    Args:
        email_text: el texto crudo del email.
        validation_feedback: si es un retry, el error de validación de la vez anterior.

    Returns:
        El dict extraído (el input del tool_use).
    """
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
        # TODO 2 — Configurar tool_choice.
        # Queremos GARANTIZAR que el modelo llame a extract_email_data
        # (no que responda en texto). ¿Qué valor de tool_choice usar?
        # tool_choice=...,
        messages=[{"role": "user", "content": user_content}],
    )

    # Extraer el input del bloque tool_use
    for block in response.content:
        if block.type == "tool_use" and block.name == "extract_email_data":
            return block.input

    raise RuntimeError("El modelo no llamó a extract_email_data")


def extract_with_retry(email_text: str) -> ExtractedEmail:
    """
    Pipeline completo: extraer + validar + retry-con-feedback si la validación falla.

    TODO 3 — Implementar el loop:
      1. Llamar a execute_extraction.
      2. Validar el resultado con ExtractedEmail(**result) (Pydantic).
      3. Si la validación pasa → devolver el ExtractedEmail.
      4. Si falla → capturar el ValidationError, construir un mensaje de feedback,
         y reintentar (hasta MAX_RETRIES) pasando el feedback a execute_extraction.
      5. Si se agotan los retries → relanzar el último error.

    Pista: las validaciones de formato/estructura SÍ se arreglan con retry.
    Si la información simplemente no está en el email, el retry no ayuda — pero
    en este pipeline el schema permite null/unclear, así que eso no debería
    causar ValidationError.
    """
    # TODO 3: implementar aquí.
    raise NotImplementedError("Implementar el loop de validation-retry")


if __name__ == "__main__":
    for email in SAMPLE_EMAILS:
        print(f"\n=== {email['id']} ===")
        try:
            result = extract_with_retry(email["raw"])
            print(json.dumps(result.model_dump(), indent=2, ensure_ascii=False))
        except Exception as e:
            print(f"FALLO: {e}")
