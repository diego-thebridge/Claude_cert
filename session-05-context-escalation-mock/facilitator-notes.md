# Facilitator Notes — Sesión 5 (la última)

Guía para el facilitator. Sesión atípica: menos hands-on que las otras, más teoría
conceptual, y el centerpiece es el **mock exam final**. Tono de cierre del programa.

## Antes de la sesión

### 1 semana antes

- **Prepara las 30 preguntas del mock exam.** Ver `mock-exam-final/README.md` para la
  composición (5 por scenario × 6 scenarios). Esto requiere ~1 hora de selección + preparar
  un answer key.
- Verifica que las preguntas elegidas NO se usaron ya en el baseline o mid-point.
- Decide el formato del mock: papel, Google Forms, o slides — lo que prefiera el equipo.

### Día anterior

- Ten el deck listo, el repo capstone accesible, las 30 preguntas preparadas.
- Si vas a dar cheat-sheets impresos, ten los de cada scenario disponibles para el plan
  individual del cierre.

## Durante la sesión (timing — 120 min)

### 0-5 min · Apertura (corta, es la última sesión)

- (2 min) Bienvenida a la última sesión. Marco emocional: hoy cerramos el programa.
- (3 min) Recap del journey: empezamos con un loop básico (Sesión 1), hoy tenemos un
  sistema multi-agente robusto. El mock medirá lo aprendido.

### 5-25 min · Teoría (20 min — más conceptual y menos densa)

- (4 min) Slide 3: case facts persistentes. **Concepto ancla.** El bloque sobrevive a la
  summarization.
- (3 min) Slide 4: escalación — la triada de distractores (sentiment, self-confidence,
  classifier ML). Énfasis: criterios explícitos + few-shot.
- (3 min) Slide 5: hook vs prompt. Regla mnemónica: "si la regla cuesta dinero, hookéala".
- (4 min) Slides 6-7: Conversational AI — stateless API + instruction drift.
- (3 min) Slide 8: hybrid token reduction. Extract structured + summarize general +
  verbatim recent.
- (3 min) Slide 9: preferencias contradictorias → surface y clarify.

> No es una sesión para profundizar en cada tema — es para repasar los patrones antes
> del mock. Si el grupo te pide profundizar en algo concreto, lo guardas para el
> walkthrough después.

### 25-55 min · Hands-on rápido (30 min)

- (1 min) Slide 10: instrucciones. Pairs.
- (29 min) Los 3 TODOs de `reliability.py`.

**Hitos esperables:**
- 0-15 min: TODO 1 (extract_case_facts) — regex + lectura de conversación.
- 15-25 min: TODO 2 (escalation_handoff_hook) — lógica de bloqueo.
- 25-29 min: TODO 3 (ESCALATION_CRITERIA) — escribir el string con few-shot.

**Si un pair termina pronto:** que pruebe en vivo si el hook bloquea correctamente
escalaciones genéricas (puede modificar el `__main__` para hacer pruebas).

**Si nadie termina:** se acepta. La idea es haber tocado los conceptos antes del mock,
no llegar a tests verdes. Quien no termine, lo completa como pre-trabajo del examen real.

### 55-100 min · Mock exam final (45 min)

- (2 min) Slide 11: anuncio del mock. Tono: "esto es la prueba antes del real". Reglas:
  individual, sin discusión, sin internet, sin material. 30 preguntas en 45 min.
- (43 min) El equipo responde. Tú cronometras y avisas a los 15 min restantes y a los 5.
- Al sonar los 45, todos paran y cuentan su score.

**Durante el mock:**
- NO interrumpas, NO ayudes, NO contestes preguntas sobre el contenido. Solo logística
  ("¿tengo permiso para usar el baño?" → "sí, pero el reloj sigue corriendo").
- Si alguien termina pronto, que repase silenciosamente sus respuestas.

### 100-115 min · Walkthrough en grupo (15 min)

Slide 12. Las instrucciones están en `mock-exam-final/README.md`. Resumen:

- Pregunta a pregunta del 1 al 30, voto a mano alzada de A/B/C/D.
- Si hay consenso → 5 seg, siguiente.
- Si hay disenso → 30-60 seg discusión: ¿por qué la correcta? ¿cuál es la trampa?
- Para las preguntas que >50% del grupo falló, dedica 1-2 min al patrón subyacente.

**Mantén ritmo:** 15 min / 30 preguntas = 30 seg promedio. Las fáciles van rápido para
dejar tiempo a las difíciles.

### 115-120 min · Cierre y plan individual (5 min)

- Slide 13: cada uno anota su plan (formato en `mock-exam-final/README.md`).
- Slide 14 (cierre del programa): mensaje de cierre + fechas del examen real.
- Mini-encuesta final del programa (no solo de la sesión).

## Después de la sesión

- Recoge los planes individuales (anónimos o no). Si >2 personas sacaron <22/30,
  ofrece una **office hours opcional** entre la Sesión 5 y el examen real.
- Confirma con cada uno la fecha del examen real (5-10 días después).
- Programa una **retro de cohorte** ~1 semana después del último examen del equipo.

## Cómo manejar el resultado del mock emocionalmente

- **Quien saca >720:** felicítale, dale confianza, recordatorio de no estudiar nuevo
  material en las últimas 48h.
- **Quien saca 600-720:** anímale a hacer el examen pronto pero con repaso intenso
  primero. El mock es ligeramente más difícil que el examen real en algunos casos.
- **Quien saca <600:** sin drama, sin presión. Una conversación 1:1 después de la
  sesión sobre si retrasar el examen 1-2 semanas tiene sentido. NO públicamente.

## Preguntas frecuentes

**P:** *¿El mock es más fácil o más difícil que el examen real?*
**R:** Similar, ligeramente más difícil en algunos puntos (las preguntas comunitarias
suelen ser más capciosas que las oficiales). Un 22/30 en el mock = aprobado con margen
en el real.

**P:** *¿Puedo hacer el examen sin haber sacado 720 en el mock?*
**R:** Puedes. El examen permite reintentos. Pero estadísticamente, quien aprueba el
mock aprueba el real. Quien NO aprueba el mock, mejor invertir 1-2 semanas más antes
de pagar el real.

**P:** *¿Qué hago en las 48h antes del examen real?*
**R:** Releer los cheat-sheets y nada más. Dormir bien. No estudiar material nuevo —
no ayuda y aumenta la ansiedad.

## Señales de que la sesión va bien

- El mock se ejecuta en silencio absoluto durante 45 min (señal de seriedad).
- En el walkthrough, la gente debate apasionadamente sobre 2-3 preguntas (señal de
  haber aprendido a ver las trampas).
- En la encuesta final, >70% del grupo siente confianza para sentarse al examen.

## Señales de alerta

- Múltiples personas sacando <19/30 → considera retrasar el examen del grupo 1-2
  semanas y dar office hours.
- En el walkthrough, votos dispersos uniformes (25/25/25/25) → la teoría no caló en
  ese tema. Marca el tema para refuerzo individual.

## Mensaje de cierre sugerido (slide 14 / hablado)

> "Habéis pasado de 'he usado Claude alguna vez' a tener un sistema multi-agente
> desplegable en 6 semanas. Más allá del título, eso es lo que de verdad importa: la
> capacidad de diseñar y entender sistemas agénticos de producción. El examen es
> ahora un trámite que confirma lo que ya sabéis. Suerte, y nos vemos en la retro."
