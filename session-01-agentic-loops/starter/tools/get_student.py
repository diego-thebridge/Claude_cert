"""
Tool: get_student

Esta tool es el punto de entrada para verificar la identidad y contexto
de un alumno antes de cualquier operación posterior (lookup de submissions,
validación contra rúbrica, etc).

NOTA SESIÓN 1: la descripción de la tool está intencionalmente básica.
En la sesión 2 mejoraréis las descripciones para que el modelo distinga
mejor entre tools similares (TS 2.1).
"""

import json

from data.sample_data import get_student_by_id


# Schema en formato Anthropic tool use.
# Sesión 2 expandiremos este schema con example queries y boundary conditions.
get_student_tool_schema = {
    "name": "get_student",
    "description": "Retrieves student information.",  # ← intencionalmente minimal, mejorar en sesión 2
    "input_schema": {
        "type": "object",
        "properties": {
            "student_id": {
                "type": "string",
                "description": "The student ID (format: STU_XXX)",
            },
        },
        "required": ["student_id"],
    },
}


def get_student(student_id: str) -> str:
    """
    Implementación de la tool. Recibe los args del modelo, devuelve JSON string.

    En sesión 2 añadiremos structured errors. Aquí, por ahora, devolvemos
    un mensaje plano si no se encuentra el estudiante.
    """
    student = get_student_by_id(student_id)
    if student is None:
        return json.dumps({"error": f"No student found with ID {student_id}"})
    return json.dumps(student)
