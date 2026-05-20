---
paths: ["**/test_*.py", "**/*_test.py"]
---

# Convenciones de testing — SOLUCIÓN DE REFERENCIA

> Esta rule se carga SOLO cuando Claude Code edita un archivo de test.
> Por eso va en `.claude/rules/` con `paths:` y no en un `tests/CLAUDE.md`:
> los tests del capstone están repartidos (al lado de cada módulo + en `tests/`),
> no en una sola carpeta.

## Framework y estructura

- pytest. Un archivo de test por módulo (`test_<modulo>.py`).
- Un test = un comportamiento. Si un test verifica 3 cosas, son 3 tests.
- Nombres descriptivos: `test_<qué_se_prueba>_<condición>`.
  - Bien: `test_lookup_submission_returns_empty_list_for_student_with_no_submissions`
  - Mal: `test_lookup_2`

## Reglas de contenido

- Usar los helpers de `data/sample_data.py` como fixtures. No hardcodear datos de prueba.
- No mockear las tools entre sí — usar los datos de sample reales.
- Cada test que llame a la API de Claude debe poder correr de forma aislada.
- Mensajes de assert descriptivos: `assert x in result, "el agente debería haber..."`.

## Qué NO testear aquí

- No testear detalles de implementación interna (variables privadas, orden de llamadas
  internas que no afecta al output observable).
- Testear comportamiento observable: ¿el agente devuelve lo correcto? ¿el loop termina?
