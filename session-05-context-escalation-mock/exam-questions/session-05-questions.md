# Preguntas tipo exam — Sesión 5 (Contexto, Escalación, Conversational AI)

8 preguntas centradas en TS 5.1, 5.2, 5.4, 5.5 + Scenario 7. **Estas preguntas son
de uso opcional** — el bloque grande de hoy es el mock exam final (30 preguntas).
Estas 8 son útiles para refrescar conceptos durante la teoría de los primeros 20 min.

---

## Pregunta 1

Tu agente lleva 30 turnos con un instructor que ha mencionado 3 alumnos distintos con problemas distintos. Observas que el agente confunde montos entre casos ($89 cuando era $189) y olvida la preocupación sobre plagio del turno 3. ¿Cuál es la mejor mitigación?

**A)** Bajar `max_tokens` de cada respuesta para condensar el contexto.
**B)** Implementar `/compact` automático cada 10 turnos para comprimir la historia.
**C)** Extraer hechos transaccionales (IDs, montos, concerns, deadlines) en un bloque "case facts" estructurado que se inyecta en cada prompt independientemente del summary.
**D)** Cambiar a un modelo con context window mayor.

**Correcta: C.** La progressive summarization condensa números y expectativas en lenguaje vago. El case facts block vive fuera del summary, sobrevive a la compactación. B es la causa del problema. A pierde info indiscriminadamente. D ignora el "lost in the middle".

---

## Pregunta 2

Tu agente alcanza un 65% de first-contact resolution. Logs muestran que escala casos rutinarios cuando el instructor "suena molesto", y se queda con casos donde la rúbrica no cubre el track. ¿Mejor mitigación?

**A)** Implementar sentiment analysis para escalar cuando negative > threshold.
**B)** Self-reported confidence score (1-10) y rutear < 7 a humano.
**C)** Añadir criterios explícitos de escalación al system prompt + few-shot examples (incluido el caso de policy gap).
**D)** Entrenar un classifier sobre tickets históricos.

**Correcta: C.** Triada de distractores tentadores en el exam: sentiment (no correlaciona), self-confidence (mal calibrado en casos hard), classifier (over-engineered). Lo proporcional es criterios explícitos + few-shot.

---

## Pregunta 3

Tu agente debe verificar la identidad del alumno con `get_student` antes de cualquier operación que modifique su submission. En el 8% de casos salta directo a `validate_against_rubric`. ¿Mejor approach?

**A)** Hook `PreToolUse` sobre `validate_against_rubric` que verifica que en el historial exista un tool_result de `get_student` con student_id válido, y bloquea si no.
**B)** Mejorar el system prompt indicando que verificar identidad es obligatorio.
**C)** Few-shot examples mostrando el orden correcto.
**D)** Un router que pre-selecciona tools por palabra clave.

**Correcta: A.** Regla crítica con consecuencia de negocio = hook (determinístico). B y C son probabilísticos. D es over-engineered y bypasea el modelo.

---

## Pregunta 4 (Conversational AI — Scenario 7)

Un usuario en turno 3 dijo "tengo muy baja tolerancia al riesgo" y en turno 12 dijo "quiero maximizar mis returns". Ahora pregunta "¿en qué debería invertir?". ¿Mejor approach?

**A)** Surface the contradiction y preguntar cuál prioridad importa más.
**B)** Dar recomendaciones para ambos escenarios.
**C)** Proceder con la preferencia más reciente.
**D)** Recomendar un portfolio balanceado sin abordar el conflicto.

**Correcta: A.** Cuando las preferencias del usuario son directamente contradictorias, surface y clarify. Cualquier otra opción implica asumir cosas que pueden estar mal.

---

## Pregunta 5 (Conversational AI)

Tu asistente sigue las guidelines del system prompt durante los primeros 10-15 turnos, pero luego empieza a desviarse. La conversación está dentro de los token limits. ¿Mejor solución?

**A)** Mover las guidelines al primer mensaje user.
**B)** Empezar conversación nueva después de 20 turnos.
**C)** Insertar mensajes user que refuerzan las guidelines en breakpoints de la conversación.
**D)** Validación post-respuesta + regenerar si no compliant.

**Correcta: C.** Instruction drift por acumulación de assistant turns. La inyección periódica de reminders combate el drift sin destruir contexto. A reduce autoridad. B destruye contexto. D es corrective, no preventive.

---

## Pregunta 6

Tu coordinator delega a 3 subagentes en paralelo. Uno (research) sufre un timeout no recuperable a mitad. Los otros 2 completaron. ¿Qué debería ocurrir?

**A)** Matar el workflow entero — un fallo invalida todo.
**B)** El research devuelve structured error con `partial_results` y `alternative_approaches`; el coordinator decide proceder con datos parciales o reintentar.
**C)** Silenciar el error y devolver los 2 que sí completaron como si fuese el output completo.
**D)** El coordinator reintenta automáticamente los 3 subagentes desde cero.

**Correcta: B.** Structured error propagation (TS 5.3). A es desproporcionado. C es silent suppression. D descarta trabajo correcto y multiplica coste.

---

## Pregunta 7

Tras 50 turnos sobre un proyecto literario, el usuario pregunta "¿qué concluimos sobre el tema del aislamiento?". El agente responde de forma genérica en lugar de referenciar discusiones previas. ¿Mejor approach?

**A)** Truncar la ventana a los últimos N turnos.
**B)** Progressive summarization capturing key conclusions.
**C)** Semantic embeddings + retrieval de exchanges relevantes.
**D)** Añadir tags XML marcando las conclusiones de discusión.

**Correcta: C.** Para historias muy largas (meses, decenas de miles de tokens), retrieval semántico es la única estrategia que escala. Las otras truncan, compactan abstrayendo, o requieren restructurar el pasado.

---

## Pregunta 8

Tu sistema permite al usuario revisar tu output y darle thumbs up/down, y los thumbs down salen "low confidence" cuando el modelo se autoreporta. Tu producto manager propone autoroutear "low confidence" a revisión humana. ¿Cómo lo evalúas?

**A)** Es excelente — los humanos revisan exactamente lo que el modelo duda.
**B)** Es problemático — el self-reported confidence está mal calibrado especialmente en los casos hard, justo donde lo necesitarías; mejor calibrar con un labeled validation set primero.
**C)** Es excelente — reduce la carga del humano filtrando lo fácil.
**D)** Es problemático — el modelo va a empezar a marcar todo como "low confidence" defensivamente.

**Correcta: B.** El self-confidence del LLM está mal calibrado, particularmente en casos difíciles donde el modelo está erróneamente confiado. Para usarlo como señal de ruteo, hay que calibrarlo contra un labeled validation set primero (TS 5.5). D suena posible pero no es el problema documentado.

---

## Idea fuerza para releer antes del exam

> Las trampas favoritas del exam en context + escalación + conversational:
> - "olvidar números/fechas" → **case facts block** (no sliding window, no /compact agresivo).
> - escalar por sentiment / confidence → **criterios explícitos + few-shot**.
> - reglas críticas con consecuencia → **hook**, no prompt.
> - preferencias contradictorias del usuario → **surface y clarify**.
> - instruction drift → **inyección periódica** en breakpoints, no mover al user message, no regenerar.
> - error en subagente → **structured error con partial_results**.
> - "low confidence routing" → calibrar contra **labeled validation set** primero.
