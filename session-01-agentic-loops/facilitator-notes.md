# Facilitator Notes — Sesión 1

Guía detallada para quien facilita esta sesión. Léelo entero al menos una vez antes de la sesión, e idealmente haz tú mismo el ejercicio con cronómetro para calibrar.

## Antes de la sesión (preparación)

### 1 semana antes

- Lee el README global del kit y los slides.
- Haz el ejercicio del starter completo, contra el reloj. Deberías terminar el TODO en 20-30 min. Si tardas más, simplifica algo (quita una validación, etc).
- Ejecuta los 3 anti-patterns en vivo y observa el comportamiento. Toma notas de qué pasa exactamente con cada uno.
- Configura tu pantalla compartida y un proyector si vas presencial.

### Día anterior

- Verifica que cada participante tiene API key (no debería ser tarea para el día de la sesión).
- Crea las branches en el repo capstone (una por participante).
- Imprime o ten a mano: estos facilitator notes, los slides, la solución.

### 30 min antes

- Llega temprano. Ten tu entorno corriendo.
- Verifica que los tests del starter fallan (porque el TODO no está hecho) — esto es lo correcto.
- Verifica que la solución pasa los tests.

## Durante la sesión (timing detallado)

### 0-10 min · Apertura

- (1 min) Bienvenida, energía alta.
- (3 min) Recap del programa: 7 sesiones, capstone Bridge, mock exam final.
- (3 min) Slide 2 — objetivos de la sesión. Subraya: "al final, todos vais a tener un agente funcionando con tools y vais a saber por qué los anti-patterns son trampas".
- (3 min) Slide 3 — el agentic loop en una imagen. Tómate tu tiempo aquí. Es la imagen mental que llevarán a casa. Pregunta: *"¿quién ya ha implementado un loop así? ¿Quién nunca?"*. Calibra el grupo.

> **Si nadie ha implementado uno antes:** despacio en los siguientes slides.
> **Si todos sí:** acelera, pasa más rápido a hands-on.

### 10-25 min · Teoría

- (3 min) Slide 4 — `stop_reason`. La tabla. Énfasis en `tool_use` vs `end_turn`.
- (4 min) Slide 5 — pseudocódigo. Recórrelo línea por línea. Pregunta clave: *"¿qué pasa si me olvido de la línea `messages.append(response.content)` antes del check?"*. Espera respuesta. Si nadie sabe: el modelo pierde contexto entre iteraciones y vuelve a llamar a las mismas tools.
- (5 min) Slide 6 — los 4 anti-patterns. Aquí es donde se grava la heurística. Pregunta al grupo si reconocen alguno de patrones que han visto en código real (suele haber alguien que diga "yo hice algo así una vez"). Bien, valida la confesión y úsalo: *"y por qué te pareció buena idea entonces?"*.
- (3 min) Slide 7 — tool use anatomy. Explica los content blocks y cómo se construyen los tool_results.

> **Trampa común:** participantes que confunden `tool_use` (lo que el modelo te pide que ejecutes) con `tool_result` (lo que tú le devuelves). Asegúrate de aclarar.

### 25-65 min · Hands-on (40 min)

- (2 min) Slide 8 (preview de session 2 sobre descriptions) y slide 9 (capstone). Esto orienta antes de codear.
- (1 min) Slide 10 — instrucciones del hands-on.
- (37 min) **Pair coding.**

**Cómo manejar el hands-on:**

- Distribuye en pairs. Si número impar, un trio.
- Roles: driver (escribe) y navigator (revisa y comenta), alternando cada 15 min.
- Tu rol como facilitator: pasea (literal o virtual). NO des soluciones.
- Si un pair se atasca >15 min sin progreso: pregunta dónde están. Si ves que están confundidos sobre `tool_result`, da el hint pequeño (slide 7 o el README). Nunca des el código.

**Hitos esperables:**

- 5-10 min: setup completo, leyendo el TODO.
- 10-25 min: implementando la rama `tool_use`. Es la parte más compleja.
- 25-35 min: implementando la rama `end_turn` (más fácil). Primer test pasando.
- 35-40 min: depurando los tests que fallan. Suelen ser tests 3 o 4 (corner cases).

**Qué hacer si nadie termina:**

- A los 30 min: si nadie ha pasado ningún test, da una pista grande sobre la estructura de `tool_result`.
- A los 35 min: si solo 1-2 pairs están avanzando, puedes detener el hands-on y hacer una mini-revisión de los content blocks en pizarra.
- A los 40 min: cierra el hands-on. Quien no terminó, lo termina como pre-trabajo de sesión 2.

**Qué hacer si todos terminan rápido:**

- Que activen el bonus opcional del README (logging, async, etc).
- O que hagan una segunda implementación: refactorizar para que sea más limpia.

### 65-75 min · Anti-pattern showcase (10 min)

- (3 min) `loop_with_iteration_cap.py` — abre, lee con el grupo, pregunta *"¿qué hay de incorrecto?"*. Ejecuta en vivo. Observan que gasta API calls innecesarias (el cap = 10 fuerza 10 iteraciones aunque ya haya terminado a la 3).
- (3 min) `loop_with_text_parsing.py` — mismo formato. Ejecuta. El modelo NO dice ninguna de las completion phrases del regex en una query simple, así que se va al "Please continue or finish" en bucle hasta hit el cap.
- (3 min) `loop_checking_empty.py` — mismo formato. Ejecuta. Observan que la primera respuesta del modelo es solo `tool_use` sin texto, y el loop termina con "[no text in response]" sin haber resuelto nada.
- (1 min) Pregunta de cierre: *"¿qué tienen los tres en común?"*. Respuesta esperada: *"todos sustituyen `stop_reason` por una heurística inventada"*.

### 75-85 min · Discusión preguntas tipo exam (10 min)

- Abre `exam-questions/session-01-questions.md`.
- Para cada una de las 5 preguntas:
  - Lee la pregunta en alto.
  - Voto a mano alzada (A/B/C/D — todos tienen que votar).
  - Si hay consenso en la correcta y entendimiento, pasa a la siguiente.
  - Si hay disenso: pide a alguien que defienda B, otro que defienda A, etc. Discute.
  - Solo cuando el grupo llegue a la respuesta, confirma con la explicación del documento.

> Manten ritmo: ~2 min por pregunta. Si una se complica >3 min, marca para revisar después y sigue.

### 85-90 min · Cierre

- Slide 12 — resumen.
- Pre-trabajo para sesión 2.
- Mini-encuesta (60 segundos): *"En una escala 1-5, ¿qué tan claro tienes el agentic loop después de esta sesión?"* + *"¿Qué quedó menos claro y quieres revisar en la próxima sesión?"*.

## Después de la sesión

- Recopila las encuestas y revisa.
- Si >30% del grupo dice <3 en claridad, considera dedicar 10 min de la sesión 2 a refrescar el loop antes de avanzar.
- Comparte la solución con quienes no terminaron, junto con el mensaje *"intenta entender por qué funciona antes de la próxima sesión"*.
- Push de la solución a una branch `solution/session-01` del repo (si quieres que esté disponible públicamente para el equipo).

## Preguntas frecuentes que pueden salir

**P:** *¿Por qué no usar el Agent SDK directamente que ya implementa el loop?*

**R:** En sesiones posteriores lo usaremos. Hoy implementamos el loop manualmente para entender qué hace por debajo. El exam te puede preguntar específicamente sobre `stop_reason`, así que necesitas haberlo manipulado. En producción usarás el SDK, pero entender qué hay dentro es lo que diferencia un practitioner de un usuario.

**P:** *¿`tool_choice` hay que setearlo?*

**R:** Por defecto es `"auto"`, que es lo que queremos en este caso. En sesión 4 veremos cuándo usar `"any"` o forced selection. Para hoy, déjalo en default.

**P:** *¿Qué pasa si el modelo llama a una tool que no existe?*

**R:** En este código levantarías un `ValueError`. En producción querrías devolver un tool_result de error y dejar que el modelo se recupere. Veremos eso en sesión 2 con structured errors.

**P:** *¿Por qué el role de los tool_results es "user" si los devuelve el sistema?*

**R:** Convención de la API. Los tool_results se le presentan al modelo como si fueran "más input del usuario". Es contraintuitivo pero es así. No le des más vueltas.

**P:** *¿Cuántos tokens consume esta sesión?*

**R:** Por participante, ~5-15 dólares en API calls durante el hands-on (depende de cuánto experimenten). Si es preocupación, usa `claude-haiku` durante la sesión y avisa que en producción se usaría sonnet o opus. Pero la pedagogía es mejor con sonnet por la calidad del razonamiento.

## Señales de que la sesión va bien

- Pares trabajando absortos sin pedir ayuda durante 15+ min.
- Risas durante el anti-pattern showcase (los anti-patterns son cómicos cuando los ves fallar).
- Voto rápido y consenso en las preguntas tipo exam.
- En la encuesta final, >70% del grupo en 4-5 de claridad.

## Señales de alerta

- Múltiples participantes preguntando lo mismo en el hands-on → el TODO no está claro, considera hacer un mini-debrief de pizarra.
- Voto disperso (25/25/25/25) en las preguntas exam → la teoría no caló, refuerza en sesión 2.
- Encuesta con muchos 1-2 en claridad → escalar al líder del programa para considerar repetir esta sesión.
