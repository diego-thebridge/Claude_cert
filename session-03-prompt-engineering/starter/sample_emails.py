"""
Emails de prueba para el pipeline de extracción de la Sesión 3.

Representan emails reales que un instructor de Bridge recibiría de alumnos
sobre sus proyectos finales. Son intencionalmente variados en claridad,
estructura y completitud — el pipeline tiene que manejarlos todos.
"""

SAMPLE_EMAILS = [
    # 1 — Claro y completo
    {
        "id": "EMAIL_01",
        "raw": (
            "Hola, soy Ana García. Entregué mi proyecto final SUB_101 ayer pero me di "
            "cuenta de que olvidé incluir el README. ¿Puedo todavía añadirlo o ya está "
            "cerrada la entrega? Es bastante urgente porque la revisión es esta semana."
        ),
    },
    # 2 — Ambiguo: no se sabe a qué submission se refiere
    {
        "id": "EMAIL_02",
        "raw": "mi proyecto no aparece en la plataforma. pueden revisar? gracias",
    },
    # 3 — Casi sin información extraíble
    {
        "id": "EMAIL_03",
        "raw": "Necesito ayuda con el proyecto. Gracias.",
    },
    # 4 — Claro, intent de status check
    {
        "id": "EMAIL_04",
        "raw": (
            "Buenas, Marco Bianchi de la cohorte DataScience-2026-Q1. Quería saber si "
            "ya han revisado mi submission SUB_102 o todavía está pendiente. Sin prisa."
        ),
    },
    # 5 — Queja / complaint, urgente
    {
        "id": "EMAIL_05",
        "raw": (
            "Esto es inaceptable. Llevo DOS SEMANAS esperando feedback de mi proyecto "
            "final y nadie me responde. Soy Laura Rodríguez, SUB_103. Necesito que "
            "alguien me conteste HOY o escalaré esto a coordinación académica."
        ),
    },
    # 6 — Estructura informal, info repartida
    {
        "id": "EMAIL_06",
        "raw": (
            "hey! pregunta rapida — el SUB_101 que entregue, se puede ver la nota "
            "desglosada por criterio? o solo el total? gracias!! ana"
        ),
    },
    # 7 — Múltiples intents en un email
    {
        "id": "EMAIL_07",
        "raw": (
            "Hola, dos cosas: (1) confirmar que recibisteis mi entrega SUB_102, y "
            "(2) si es posible, me gustaría cambiar el email de contacto de mi cuenta. "
            "Marco Bianchi."
        ),
    },
    # 8 — Pide explícitamente un humano
    {
        "id": "EMAIL_08",
        "raw": (
            "Prefiero hablar directamente con un instructor sobre mi proyecto final. "
            "¿Pueden ponerme en contacto con alguien? Laura Rodríguez, Cybersecurity."
        ),
    },
]


def get_email(email_id: str) -> dict | None:
    """Helper para tests."""
    for email in SAMPLE_EMAILS:
        if email["id"] == email_id:
            return email
    return None
