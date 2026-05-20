# Starter — Sesión 3: Prompt Engineering y Structured Output

## Setup (5 min)

```bash
cd starter
python3 -m venv .venv && source .venv/bin/activate
pip install anthropic pytest pydantic python-dotenv
export ANTHROPIC_API_KEY="sk-ant-..."
```

## Estado de partida

`extraction_pipeline.py` es un pipeline que extrae datos estructurados de emails de
alumnos (`sample_emails.py` tiene 8 emails de prueba, intencionalmente variados en
claridad). El pipeline tiene **3 TODOs** que vais a completar.

## Ejercicio (55 min)

### TODO 1 — Diseñar el JSON schema (15 min)

En `EXTRACTION_TOOL["input_schema"]`, completa el schema de extracción. Reglas de diseño
del exam guide:

- **`student_name`, `submission_reference`** → NULLABLE (`"type": ["string", "null"]`).
  Pueden no estar en el email. Si los marcas required, el modelo los inventará.
- **`intent`** → ENUM. Incluye `"unclear"` para casos ambiguos y `"other"` para los que
  no encajan en tus categorías. Categorías sugeridas: `question`, `correction_request`,
  `status_check`, `complaint`, `other`, `unclear`.
- **`intent_detail`** → NULLABLE. Solo se rellena cuando intent es `"other"` o `"unclear"`.
- **`urgency`** → ENUM con `"unclear"` incluido: `high`, `medium`, `low`, `unclear`.
- **`requires_human`** → boolean.
- **`required`** → solo `intent`, `urgency`, `requires_human`. Los otros NO.

### TODO 2 — Configurar tool_choice (5 min)

En `execute_extraction`, configura `tool_choice` para **garantizar** que el modelo llame
a `extract_email_data` en vez de responder en texto.

Recuerda las opciones:
- `{"type": "auto"}` — el modelo decide (puede responder en texto). NO queremos esto.
- `{"type": "any"}` — el modelo DEBE llamar alguna tool, pero elige cuál.
- `{"type": "tool", "name": "..."}` — el modelo DEBE llamar esa tool específica.

Como solo hay una tool y queremos forzarla, ¿cuál usas?

### TODO 3 — El loop de validation-retry (20 min)

Implementa `extract_with_retry`:

1. Llama a `execute_extraction(email_text)`.
2. Valida con `ExtractedEmail(**result)` (Pydantic).
3. Si valida → devuelve el `ExtractedEmail`.
4. Si lanza `ValidationError` → construye un mensaje de feedback con el error específico
   y reintenta, pasando ese feedback a `execute_extraction(email_text, validation_feedback=...)`.
5. Hasta `MAX_RETRIES`. Si se agotan → relanza el último error.

**Concepto clave del exam:** el retry-con-feedback funciona para errores de formato y
estructura (el modelo puede corregirse). NO funciona si la información simplemente no
está en el source — pero como nuestro schema permite `null` y `unclear`, eso no debería
causar `ValidationError`.

### Tarea extra — Few-shot examples (10 min)

En `FEW_SHOT_EXAMPLES` hay 1 ejemplo (email vago → `unclear`). Añade **2 más** para
casos ambiguos:
- Un email con submission_reference pero intent ambiguo.
- Un email con múltiples intents (¿cuál es el "principal"? ¿requires_human?).

Cada ejemplo debe mostrar el **razonamiento** de por qué se eligió esa extracción, no
solo el resultado. Los few-shot examples enseñan al modelo a generalizar el criterio.

## Cómo verificar

```bash
pytest tests/test_extraction.py -v
```

Los 7 tests verifican: schema bien diseñado (required/nullable/enum), extracción correcta
de emails claros, uso honesto de `unclear` en emails vagos, `requires_human` en
peticiones explícitas de humano, y `high` urgency en quejas.

## Bonus (si terminas pronto)

- Implementa una versión que use la **Message Batches API** para procesar los 8 emails
  de golpe. Compara: ¿qué cambia? ¿cuándo merece la pena? (50% coste, hasta 24h, sin SLA).
- Añade un campo `extraction_confidence` (0-1) al schema y observa si el modelo lo
  calibra bien. Discusión: ¿es fiable el self-reported confidence?

## Después

Discusión de las 7 preguntas tipo exam + anti-pattern showcase (JSON en prosa vs
tool_use, criterios vagos vs explícitos).
