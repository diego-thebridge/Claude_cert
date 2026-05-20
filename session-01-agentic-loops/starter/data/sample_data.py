"""
Datos de prueba para el Final Project Review Agent.

Representa estudiantes y submissions del bootcamp de Bridge.
En producción esto sería una BBDD; aquí lo mantenemos en memoria
para que la sesión se centre en el loop, no en infraestructura.
"""

STUDENTS = {
    "STU_001": {
        "student_id": "STU_001",
        "full_name": "Ana García López",
        "cohort": "FullStack-2026-Q1",
        "email": "ana.garcia@bridge-students.es",
        "current_courses": ["Backend Avanzado", "DevOps Practices"],
        "graduation_track": "Full-Stack Developer",
    },
    "STU_002": {
        "student_id": "STU_002",
        "full_name": "Marco Bianchi",
        "cohort": "DataScience-2026-Q1",
        "email": "marco.bianchi@bridge-students.es",
        "current_courses": ["Machine Learning", "Data Visualization"],
        "graduation_track": "Data Scientist",
    },
    "STU_003": {
        "student_id": "STU_003",
        "full_name": "Laura Rodríguez Pérez",
        "cohort": "Cybersecurity-2026-Q1",
        "email": "laura.rodriguez@bridge-students.es",
        "current_courses": ["Penetration Testing", "Security Operations"],
        "graduation_track": "Cybersecurity Analyst",
    },
}

SUBMISSIONS = {
    "SUB_101": {
        "submission_id": "SUB_101",
        "student_id": "STU_001",
        "project_name": "machine-learning-pipeline-final",
        "submitted_at": "2026-04-15T14:23:00Z",
        "repo_url": "https://github.com/bridge-students/ana-garcia-final",
        "files_count": 47,
        "lines_of_code": 3420,
        "status": "pending_review",
    },
    "SUB_102": {
        "submission_id": "SUB_102",
        "student_id": "STU_002",
        "project_name": "predictive-analytics-platform",
        "submitted_at": "2026-04-18T09:45:00Z",
        "repo_url": "https://github.com/bridge-students/marco-bianchi-final",
        "files_count": 62,
        "lines_of_code": 4180,
        "status": "pending_review",
    },
    "SUB_103": {
        "submission_id": "SUB_103",
        "student_id": "STU_003",
        "project_name": "vulnerability-scanner-tool",
        "submitted_at": "2026-04-20T16:10:00Z",
        "repo_url": "https://github.com/bridge-students/laura-rodriguez-final",
        "files_count": 28,
        "lines_of_code": 2150,
        "status": "pending_review",
    },
}


def get_student_by_id(student_id: str) -> dict | None:
    """Helper for tests and tools."""
    return STUDENTS.get(student_id)


def get_submission_by_id(submission_id: str) -> dict | None:
    """Helper for tests and tools."""
    return SUBMISSIONS.get(submission_id)


def get_submissions_by_student(student_id: str) -> list[dict]:
    """Helper for tools that filter submissions by student."""
    return [s for s in SUBMISSIONS.values() if s["student_id"] == student_id]
