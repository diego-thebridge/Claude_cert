# Preguntas tipo exam — Sesión 1

5 preguntas multiple choice estilo exam centradas en TS 1.1 (loop control). Útiles para discusión grupal en los últimos 15 min de la sesión, y para que cada participante las relea durante la semana.

**Formato:** A · B · C · D, una respuesta correcta. Después de cada pregunta hay una explicación con por qué la correcta gana y por qué los distractores son trampas plausibles.

---

## Pregunta 1

Tu equipo está construyendo un agente de revisión de proyectos. Vais a implementar la lógica de control del loop. ¿Cuál es el diseño correcto?

**A)** Iterar mientras `stop_reason == "tool_use"`, ejecutando las tools requeridas y añadiendo los resultados al historial entre iteraciones, y terminar cuando `stop_reason == "end_turn"`.

**B)** Iterar hasta un máximo de 15 ciclos como mecanismo principal de parada, ya que la mayoría de revisiones se completan en menos de 10 turnos; los casos que excedan se escalan automáticamente a un humano.

**C)** Detectar en el texto del modelo frases como "I've finished the review", "All checks passed", "Review complete", y parar cuando aparezcan.

**D)** Parar cuando el modelo devuelva una respuesta sin contenido de texto, dado que esto significa que ya no tiene más comentarios sobre la submission.

**Respuesta correcta:** A

**Explicación:**

A es la implementación canónica de TS 1.1: el `stop_reason` es la señal de control diseñada para esto. Es estructurada, fiable, y sobrevive a cambios de modelo o de idioma.

- **B** suena pragmática pero el cap arbitrario es un anti-pattern explícito. Un cap puede existir como salvaguarda secundaria (para detectar bugs), pero nunca como mecanismo primario.
- **C** es frágil: cambios de wording, idioma, o estilo del modelo lo rompen. Y `stop_reason` ya da exactamente esa señal.
- **D** correlaciona mal: una respuesta solo-tool_use no tiene texto y NO ha terminado. La ausencia de texto no implica `end_turn`.

---

## Pregunta 2

Tu agente está en producción. Logs muestran que en algunos casos el agente termina prematuramente sin haber completado la revisión. Inspeccionas el código y encuentras esto:

```python
for response in iterate(messages):
    text = "".join(b.text for b in response.content if b.type == "text")
    if "I've completed" in text or "I'm done" in text:
        return text
    # ... else execute tools and continue
```

¿Cuál es el problema más probable?

**A)** La condición de salida depende del wording del modelo, que varía entre versiones y queries. Sustituir por `if response.stop_reason == "end_turn"`.

**B)** El loop no tiene un cap de seguridad, lo que permite ciclos infinitos. Añadir un `max_iterations` para detener.

**C)** Los tool results no se están añadiendo correctamente al historial, lo que confunde al modelo.

**D)** El system prompt no está instruyendo claramente al modelo cuándo terminar. Añadir una sección "Termination criteria" al system prompt.

**Respuesta correcta:** A

**Explicación:**

El bug es exactamente el anti-pattern de "parsear texto para detectar terminación". Cuando el modelo no usa esas frases (ej: dice "Hope this helps" o "Let me know if you need anything else"), el loop sigue iterando innecesariamente; cuando dice "I'm done" mid-thought, termina prematuramente.

- **B** introduce otro anti-pattern (cap como mecanismo primario) sin arreglar el bug original.
- **C** es un bug distinto, no el descrito.
- **D** trata el síntoma con prompt engineering en lugar de usar la señal estructurada que ya existe.

---

## Pregunta 3

Estás revisando el siguiente código en una PR. ¿Cuál es el cambio que recomendarías?

```python
def run_agent(user_msg):
    messages = [{"role": "user", "content": user_msg}]
    response = client.messages.create(model=MODEL, tools=TOOLS, messages=messages)

    if response.stop_reason == "tool_use":
        tool_block = response.content[0]  # asumimos un solo tool
        result = execute_tool(tool_block.name, tool_block.input)
        messages.append({"role": "assistant", "content": response.content})
        messages.append({"role": "user", "content": [
            {"type": "tool_result", "tool_use_id": tool_block.id, "content": result}
        ]})
        # Llamada final asumiendo que ya se resuelve
        final = client.messages.create(model=MODEL, tools=TOOLS, messages=messages)
        return extract_text(final.content)

    return extract_text(response.content)
```

**A)** Está bien — simplifica el flujo asumiendo una sola iteración de tool_use, que cubre el 95% de los casos.

**B)** Convertir en un loop real basado en `stop_reason`, dado que algunas queries requieren múltiples iteraciones de tool calls antes del `end_turn`.

**C)** Añadir error handling para el caso en que `execute_tool` lance una excepción.

**D)** Añadir parsing del texto de `final.content` para detectar respuestas de error del modelo.

**Respuesta correcta:** B

**Explicación:**

El código asume que tras una sola iteración de tool_use el modelo ya termina, lo cual es falso para cualquier query que requiera encadenar varias tools (o cuando el modelo decide hacer una segunda lookup tras ver el primer resultado). El fix es **convertirlo en un loop real basado en `stop_reason`**.

- **A** acepta una restricción artificial que rompe casos legítimos.
- **C** es un nice-to-have pero no es el problema descrito.
- **D** introduce un anti-pattern (parsing de texto).

---

## Pregunta 4

Tu agente debe ejecutar una sola tool y devolver el resultado al usuario. Tras analizar logs, ves que en un 7% de casos el agente devuelve una respuesta vacía aunque la tool ejecutó correctamente. ¿Cuál es el bug más probable en tu loop?

**A)** Los tool results se añaden al historial con role `"assistant"` en lugar de `"user"`.

**B)** El loop termina al ver una respuesta del modelo sin contenido de texto, devolviendo string vacío. Si el modelo emite tool_use sin "explicar" antes, este check dispara.

**C)** El parámetro `max_tokens` está demasiado bajo y la respuesta del modelo se trunca.

**D)** Las tool descriptions son muy genéricas y el modelo no sabe qué tool llamar, devolviendo respuestas vacías.

**Respuesta correcta:** B

**Explicación:**

El patrón "terminar al ver respuesta sin texto" es un anti-pattern explícito. Cuando el modelo emite directamente `tool_use` sin texto previo (lo cual hace cuando la query es clara), un check de `if not text_blocks: return` falla incorrectamente y devuelve vacío.

- **A** sí es un bug pero produce un comportamiento distinto (probable error 400 de la API o confusión del modelo).
- **C** produce truncado, no respuesta vacía estructural.
- **D** produce misrouting, no respuesta vacía. Y se atiende con TS 2.1 (descriptions), no con la lógica del loop.

---

## Pregunta 5

¿Cuál de las siguientes es la implementación correcta de la condición de continuación del loop?

**A)** `while response.stop_reason != "end_turn":` — invierte la lógica, sale solo cuando explícitamente termina.

**B)** `while response.content and any(b.type == "tool_use" for b in response.content):` — sigue mientras haya tool calls pendientes.

**C)** `for _ in range(MAX_ITERATIONS): ...; if response.stop_reason == "end_turn": return ...` — usa un for con `MAX_ITERATIONS` como salvaguarda y `stop_reason` como mecanismo primario de salida.

**D)** `while True: ...; if response.stop_reason == "end_turn" or text_contains_completion_signal(response): return ...` — combina la señal estructurada con el parsing de texto para mayor robustez.

**Respuesta correcta:** C

**Explicación:**

C es el patrón canónico: `MAX_ITERATIONS` como salvaguarda secundaria (defensive ceiling), y `stop_reason` como mecanismo primario de salida (return).

- **A** es funcionalmente correcta pero no tiene salvaguarda — un bug que produzca tool_use indefinidamente causaría un loop infinito sin techo.
- **B** ignora `stop_reason` y depende del shape de `response.content`. Frágil y reinventa la señal.
- **D** mezcla el patrón correcto (`stop_reason`) con el anti-pattern (text parsing). El text parsing añade complejidad sin valor: o `stop_reason` está bien, o algo está roto a un nivel más profundo.

---

## Idea fuerza para releer antes del exam

> Cuando una pregunta sobre loop control te ofrezca:
> - "parsear el texto" → trampa
> - "usar un cap como mecanismo principal" → trampa
> - "checkear contenido vacío" → trampa
> - "asumir que una iteración basta" → trampa
> - **"usar stop_reason"** → la respuesta correcta

La señal está estructurada y diseñada para esto. Cualquier alternativa inventada es distractor.
