---
paths: ["agents/**/*.py", "tools/**/*.py"]
---

# Convenciones de código — agentes y tools (SOLUCIÓN DE REFERENCIA)

> Esta rule se carga al editar archivos en `agents/` o `tools/`.

## Tools

- Cada tool tiene dos exports: el `<name>_tool_schema` (dict con el JSON schema) y la
  función `<name>(...)` que la implementa.
- La descripción del schema debe incluir: qué hace, formato de inputs con ejemplos,
  edge cases, y cuándo usar la tool vs sus alternativas.
- La función devuelve siempre un JSON string. Los errores van por el helper
  `structured_error(category, retryable, message, attempted_query)`.

## Agentes

- El agentic loop vive en `agents/`. La condición de parada es `stop_reason`.
- `MAX_ITERATIONS` existe solo como salvaguarda, nunca como mecanismo primario.
- El modelo se lee de la env var `CLAUDE_MODEL` con un default sensato.

## General

- Type hints obligatorios. Docstrings en funciones públicas.
- Imports ordenados: stdlib, terceros, locales.
- Nada de lógica de negocio en el `if __name__ == "__main__"` — solo demo/manual test.
