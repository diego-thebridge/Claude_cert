# CLAUDE.md — Final Project Review Agent (SOLUCIÓN DE REFERENCIA)

> Este es el CLAUDE.md de proyecto de referencia. Va en la raíz del repo capstone.
> NO compartir con los participantes hasta el final del ejercicio.

## Qué es este proyecto

El **Final Project Review Agent** asiste a instructores de Bridge en la revisión de
proyectos finales de alumnos. Es un agente construido sobre el Claude Agent SDK con
4 MCP tools: `get_student`, `lookup_submission`, `validate_against_rubric`,
`escalate_to_instructor`.

Este proyecto es también el capstone del programa de preparación para el Claude
Certified Architect, así que el código debe ser ejemplar — es material de estudio.

## Estándares de código Python

- Python 3.10+. Type hints **obligatorios** en todas las firmas de funciones públicas.
- Docstrings en todas las funciones públicas: qué hace, args, returns.
- Las tools devuelven siempre **JSON strings**, nunca dicts. (Decisión arquitectónica:
  consistencia con el formato que espera el Agent SDK.)
- Los errores de las tools son **structured errors** con `errorCategory`,
  `isRetryable`, `message`, `attempted_query`. Nunca strings planos.
- Nombres en inglés para el código; comentarios pueden ir en español.

## Estándares de testing

Las convenciones de testing detalladas están en @.claude/rules/testing.md (se cargan
automáticamente al editar archivos de test).

Resumen: pytest, un test por comportamiento, nombres descriptivos `test_<qué>_<condición>`.

## Convenciones específicas por área

Las convenciones de los módulos de agentes están en @.claude/rules/python-conventions.md

## Decisiones arquitectónicas clave

- **Loop control:** el agentic loop termina por `stop_reason == "end_turn"`, nunca por
  parsing de texto ni por iteration cap como mecanismo primario.
- **Structured errors:** toda tool distingue access failure (transient, retryable) de
  valid empty result (query OK, sin matches — NO es error).
- **Least privilege:** cada subagente (cuando los añadamos en sesión 4) recibe solo las
  tools que su rol necesita.

## Cómo correr

```bash
pip install -r requirements.txt
export ANTHROPIC_API_KEY="sk-ant-..."
pytest tests/ -v
```
