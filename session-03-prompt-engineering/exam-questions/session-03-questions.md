# Preguntas tipo exam — Sesión 3 (Prompt Engineering & Structured Output)

7 preguntas multiple choice estilo exam centradas en TS 4.1–4.6.

---

## Pregunta 1

Tu pipeline de extracción a veces falla porque el modelo devuelve JSON malformado (lo envuelve en markdown, añade texto antes). Actualmente pides el JSON en el texto del prompt. ¿Cuál es la mejora más fiable?

**A)** Añadir al prompt "responde SOLO con JSON, sin markdown, sin texto adicional".
**B)** Usar `tool_use` con un JSON schema — garantiza JSON sintácticamente válido por construcción.
**C)** Parsear el output con un regex que extraiga el bloque JSON aunque venga envuelto.
**D)** Bajar la temperature a 0 para que el formato sea más consistente.

**Correcta: B.** tool_use con JSON schema elimina los errores de sintaxis por construcción — no es una mejora probabilística, es estructural. A sigue siendo probabilístico (el modelo puede ignorar la instrucción). C trata el síntoma con un parser frágil. D reduce variabilidad pero no garantiza estructura válida.

---

## Pregunta 2

Estás diseñando el schema de extracción para emails. El campo `submission_reference` (formato SUB_XXX) puede no estar presente en muchos emails. ¿Cómo lo modelas?

**A)** Como required, para forzar al modelo a buscarlo siempre.
**B)** Como nullable (`"type": ["string", "null"]`) y NO required, para que el modelo devuelva `null` cuando no está.
**C)** Como required con un default de `"SUB_000"` cuando no se encuentra.
**D)** Lo omites del schema y lo extraes con un regex aparte.

**Correcta: B.** Si marcas required un campo que puede no existir, el modelo **inventará** un valor para satisfacer el schema. Nullable + no required permite que devuelva `null` honestamente. A causa alucinaciones. C contamina los datos con un valor falso. D fragmenta el pipeline innecesariamente.

---

## Pregunta 3

Tienes un pipeline con varias extraction tools distintas y no sabes de antemano qué tipo de documento llega. Quieres garantizar que el modelo siempre produzca output estructurado (no texto). ¿Qué `tool_choice` usas?

**A)** `{"type": "auto"}` — el modelo elige.
**B)** `{"type": "any"}` — el modelo debe llamar alguna tool, pero elige cuál según el documento.
**C)** `{"type": "tool", "name": "extract_generic"}` — fuerzas una tool concreta.
**D)** No uses tool_choice; confía en que el modelo elija bien.

**Correcta: B.** `"any"` garantiza output estructurado (el modelo DEBE llamar una tool) pero le deja elegir cuál según el tipo de documento. A permite que responda en texto. C fuerza una tool concreta aunque el documento sea de otro tipo. D es lo mismo que "auto".

---

## Pregunta 4

Tu extracción falla la validación de Pydantic: el campo `total` no coincide con la suma de los `line_items`. ¿Será efectivo un retry-con-feedback?

**A)** Sí — es un error aritmético/estructural; el modelo puede re-verificar con el documento y el error específico.
**B)** No — los errores de validación nunca se arreglan con retry.
**C)** No — habría que cambiar el schema para que `total` sea nullable.
**D)** Sí, pero solo si subes la temperature para que el modelo "piense distinto".

**Correcta: A.** El retry-con-feedback funciona para errores de formato, estructurales y aritméticos — el modelo recibe el documento + la extracción fallida + el error específico y puede corregirse. El retry NO ayuda cuando la información simplemente no está en el source, pero ese no es el caso aquí (los datos están, el modelo solo se equivocó al sumar). B es falso. C esconde el problema. D no tiene sentido.

---

## Pregunta 5

Tu equipo quiere reducir costes de API. Tenéis dos workflows: (1) un check pre-merge bloqueante que el dev espera, y (2) un reporte de deuda técnica que se genera cada noche. Os proponen pasar ambos a la Message Batches API por el 50% de ahorro. ¿Cómo lo evalúas?

**A)** Pasar ambos a Batch API — el ahorro lo justifica.
**B)** Usar Batch API solo para el reporte nocturno; mantener real-time para el check pre-merge.
**C)** Mantener real-time para ambos — la Batch API tiene problemas de ordenación de resultados.
**D)** Pasar ambos a Batch API con un timeout fallback a real-time.

**Correcta: B.** La Batch API ofrece 50% de ahorro pero con ventana de hasta 24h y sin SLA de latencia — inadecuada para un check bloqueante donde el dev espera, ideal para un job nocturno. A rompe el workflow bloqueante. C tiene una concepción errónea (los resultados se correlacionan con `custom_id`). D añade complejidad innecesaria cuando la solución simple es emparejar cada API a su caso de uso.

---

## Pregunta 6

Has descrito en 3 párrafos de prosa cómo debe clasificar el modelo los intents de los emails, pero el output sigue siendo inconsistente. ¿Qué es probablemente más efectivo?

**A)** Reescribir la prosa con bullet points y headers para mejorar la claridad.
**B)** Añadir 2-4 few-shot examples mostrando el razonamiento de por qué se eligió cada intent.
**C)** Aumentar `max_tokens` para darle más espacio al modelo para razonar.
**D)** Cambiar a un modelo más capaz que entienda mejor la prosa.

**Correcta: B.** Cuando la prosa se interpreta de forma inconsistente, el fix es **ejemplos concretos**, no más/mejor prosa. Los few-shot examples muestran sin ambigüedad la lógica de decisión y el modelo generaliza el patrón. A, C y D son todas variantes de "más prosa / más recursos" que no atacan la raíz (la ambigüedad inherente de la descripción textual).

---

## Pregunta 7

Tu pipeline procesa 500 documentos cada noche en un job no bloqueante. ¿Qué es cierto sobre usar la Message Batches API aquí?

**A)** No se puede — la Batch API no soporta más de 100 documentos por batch.
**B)** Es ideal: 50% de ahorro, el job es nocturno y tolerante a latencia, y usas `custom_id` para correlacionar cada request con su response.
**C)** Funciona, pero pierdes la capacidad de hacer tool_use en las requests.
**D)** Es ideal, pero necesitas que cada documento sea una conversación multi-turn.

**Correcta: B.** Un job nocturno no bloqueante es el caso de uso canónico de la Batch API: 50% de ahorro, tolera la ventana de hasta 24h, y `custom_id` correlaciona request/response. A es falso (no hay ese límite). C es parcialmente cierto pero mal enfocado — la Batch API sí soporta tool_use de un solo turno; lo que NO soporta es multi-turn tool calling dentro de una request, lo cual para extracción de un solo paso no importa. D es al revés — la extracción de un solo paso es justo lo que la Batch API maneja bien.

---

## Idea fuerza para releer antes del exam

> Trampas favoritas del exam en prompt engineering:
> - JSON malformado → **tool_use + JSON schema** (no instrucciones, no regex, no temperature).
> - campo que puede faltar → **nullable + no required** (marcarlo required causa alucinación).
> - output inconsistente con prosa → **few-shot examples** (no más prosa, no mejor estructurada).
> - "sé conservador" → reemplazar por **criterios categóricos explícitos y verificables**.
> - workflow bloqueante → **API síncrona**; job nocturno tolerante a latencia → **Batch API**.
> - retry funciona para errores de formato/estructura/aritmética; NO para info ausente del source.
