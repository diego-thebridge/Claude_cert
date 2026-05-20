# Sesión 3 — Prompt Engineering y Structured Output

> Slides en Markdown. Cada `---` marca un slide.

---

## Slide 1 · Bienvenida

**Sesión 3 · Prompt Engineering y Structured Output**

Domain 4 (20% del exam).

Hoy: construir un pipeline de extracción que convierte emails desordenados de alumnos en
registros JSON validados.

---

## Slide 2 · Objetivos

Al terminar sabrás:

- Forzar output estructurado con `tool_use` + JSON schema.
- Configurar `tool_choice` (auto / any / forced).
- Diseñar schemas: required vs nullable, enums con "other" y "unclear".
- Aplicar few-shot prompting para casos ambiguos.
- Escribir criterios explícitos en lugar de instrucciones vagas.
- Implementar validation-retry loops.
- Decidir entre API síncrona y Message Batches API.

---

## Slide 3 · tool_use + JSON schema = output estructurado fiable

`tool_use` con un JSON schema es **la forma más fiable** de obtener output estructurado:

- ✅ Garantiza JSON sintácticamente válido (sin comas finales, sin comillas rotas).
- ✅ Garantiza la estructura del schema (los required están presentes).
- ❌ NO garantiza corrección semántica (los valores pueden estar mal).

> Errores de **sintaxis** → eliminados por tool_use.
> Errores **semánticos** (totales que no suman, valor en campo equivocado) → necesitan
> validación + retry.

---

## Slide 4 · tool_choice — las 3 opciones

| Valor | Comportamiento | Cuándo |
|---|---|---|
| `{"type": "auto"}` | El modelo decide si llama tool o responde texto | Default general |
| `{"type": "any"}` | DEBE llamar alguna tool, elige cuál | Garantizar output estructurado con varias tools |
| `{"type": "tool", "name": "X"}` | DEBE llamar la tool X | Forzar un primer paso / una extracción concreta |

Para el pipeline de hoy: solo hay una extraction tool y queremos garantizarla → **forced**.

---

## Slide 5 · Diseño de schema — las 4 reglas

1. **Required vs optional:** marca required SOLO lo que SIEMPRE está disponible. Un campo
   required fuerza al modelo a inventar valores cuando el dato falta.
2. **Nullable:** `"type": ["string", "null"]` para info que puede no estar. El modelo
   devuelve `null` en vez de alucinar.
3. **Enum con "other" + detail:** añade `"other"` + un campo detalle para no perder datos
   fuera de tus categorías.
4. **Enum con "unclear":** para casos donde el modelo no puede elegir con confianza. Un
   `"unclear"` honesto es mejor que una categoría equivocada.

---

## Slide 6 · Few-shot prompting

2-4 ejemplos input/output en el prompt. **Más efectivo que las descripciones de texto.**

- Una instrucción vaga ("sé más preciso") se interpreta de mil formas.
- Un ejemplo muestra sin ambigüedad el formato y la lógica de decisión.
- El modelo **generaliza** el patrón a casos nuevos — no solo repite los ejemplos.

Especialmente potente para: casos ambiguos, formatos variados de documento, mediciones
informales ("dos puñados de arroz" → "~100g").

> Clave para el exam: cada few-shot example debe mostrar el **razonamiento**, no solo el
> resultado.

---

## Slide 7 · Criterios explícitos vs instrucciones vagas

**Vago (no funciona):**
```
Revisa los comentarios del código. Sé conservador, reporta solo lo de alta confianza.
```

**Explícito (funciona):**
```
Marca un comentario como problemático SOLO si:
1. Describe un comportamiento que CONTRADICE el código real.
2. Referencia una función/variable que no existe.
3. Es un TODO sobre un bug ya arreglado.
NO marques: comentarios estilísticamente anticuados, imprecisiones menores de wording.
```

"Conservador" no es un criterio. Una lista de condiciones verificables sí.

---

## Slide 8 · Validation-retry loops

```
1. Extraer datos del documento
2. Validar (Pydantic, JSON Schema, reglas de negocio)
3. Si hay error → retry con contexto:
   - El documento original
   - La extracción anterior (incorrecta)
   - El error específico: "Field 'total'=150 pero sum(items)=145. Re-revisa."
```

**El retry FUNCIONA para:** errores de formato, errores estructurales, inconsistencias
aritméticas (el modelo puede re-verificar).

**El retry NO ayuda si:** la información simplemente no está en el documento source.

---

## Slide 9 · Pydantic — validación semántica

Pydantic valida los valores DESPUÉS de recibir el JSON de Claude:

- **Validación estructural:** tipos, requiredness, enums (en código).
- **Validación semántica:** validators custom — "la suma de items = total",
  "start_date < end_date", "submission_reference tiene formato SUB_XXX".
- **Validate-retry loops:** si Pydantic falla, construyes el mensaje de error y
  re-prompteas a Claude con ese contexto.
- **Genera JSON Schema:** los modelos Pydantic pueden generar el schema para `tool_use` —
  una sola fuente de verdad.

---

## Slide 10 · Message Batches API

| Característica | Valor |
|---|---|
| Ahorro de coste | 50% |
| Ventana de procesamiento | hasta 24h |
| SLA de latencia | ninguno garantizado |
| Multi-turn tool calling | ❌ no soportado en una request |
| Correlación request/response | campo `custom_id` |

**Úsala para:** trabajos no bloqueantes y tolerantes a latencia (reportes nocturnos,
auditorías semanales). **NO para:** workflows bloqueantes (checks pre-merge).

---

## Slide 11 · Multi-pass review

**Self-review tiene límites:** el modelo que generó el código retiene su contexto de
razonamiento y es menos probable que cuestione sus propias decisiones.

- **Instancia independiente** (sin el contexto de generación) es más efectiva detectando
  bugs sutiles que cualquier instrucción de "revísate".
- **Multi-pass:** dividir reviews grandes en pasadas per-file (issues locales) + una
  pasada de integración (cross-file) → evita la dilución de atención.

---

## Slide 12 · Hands-on (55 min)

Construir el pipeline de extracción del capstone:

1. **TODO 1** — diseñar el JSON schema (required/nullable/enums).
2. **TODO 2** — configurar `tool_choice` forzado.
3. **TODO 3** — implementar el loop de validation-retry con Pydantic.
4. **Extra** — añadir 2 few-shot examples para casos ambiguos.

Cuando los 7 tests pasen, terminado. Instrucciones en `starter/README.md`.

---

## Slide 13 · Cierre

**Lo que has aprendido:**

- ✅ tool_use + JSON schema para output estructurado fiable.
- ✅ tool_choice: auto / any / forced.
- ✅ Diseño de schema: nullable, enums con "unclear".
- ✅ Few-shot y criterios explícitos.
- ✅ Validation-retry con Pydantic.
- ✅ Cuándo usar la Batch API.

**Pre-work para Sesión 4 (multi-agente):**

- Anthropic Academy: cursos de Agent SDK.
- Guía companion: Capítulos 3 (§3.3–3.5), 8, 10, 12 + Q1–Q15.

**Preguntas tipo exam:** `exam-questions/session-03-questions.md` — 7 con explicaciones.
