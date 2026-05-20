# Facilitator Notes — Sesión Inicial (Kickoff)

Guía para quien facilita el kickoff. Esta sesión es distinta a las de trabajo: no hay
hands-on de código ni anti-patterns. Es presentación + setup + baseline. El objetivo es
que el equipo salga **alineado, con el entorno listo, y con un baseline medido**.

## Antes de la sesión

### 1 semana antes

- Une Bridge al Claude Partner Network (gratis). Verifica si entráis en los primeros
  5.000 empleados de partners → eso decide si el examen es gratis o $99/persona.
- Crea el repo capstone. Puedes reutilizar el kit `session-01-agentic-loops/` como
  contenido de arranque.
- Prepara las 12 preguntas del baseline mock exam (ver `baseline-mock-exam.md`). Sácalas
  del PDF oficial — no las improvises.

### 2 días antes

- Comparte el `setup-guide.md` con todo el equipo. Pídeles que lleguen con las cuentas
  ya creadas. Esto es CRÍTICO — si no, el bloque de setup de 15 min se queda corto.

### Día de la sesión

- Ten el deck (`slides/session-00-slides.html`) abierto y probado en el navegador.
- Ten el repo capstone listo para dar acceso en vivo.
- Ten las 12 preguntas del baseline listas en el formato elegido (papel/digital/slides).

## Durante la sesión (timing — 60 min)

### 0-15 min · Presentación del programa (slides 1-6)

- (1 min) Slide 1: bienvenida. Energía alta. Esto es el arranque de algo que el equipo
  va a recordar.
- (3 min) Slide 2: por qué la certificación. Conecta con la motivación real del equipo —
  ¿por qué les importa a ELLOS? (credibilidad, skills, proyecto desplegado al final).
- (3 min) Slide 3: formato del examen. Los números (60/120/720). Que se haga concreto.
- (3 min) Slide 4: coste y registro. Aquí confirma si es gratis para Bridge o $99.
- (3 min) Slide 5: los 5 domains. No te detengas mucho — es un mapa, no el territorio.
- (2 min) Slide 6: los scenarios. Menciona el 7º (conversacional) que cubrimos.

### 15-25 min · Cómo funciona el programa (slides 7-10)

- (3 min) Slide 7: la tabla de las 6 sesiones. Esto es el corazón del "qué vamos a hacer".
- (3 min) Slide 8: el capstone. Véndelo bien — es lo que diferencia este programa de
  "leerse un PDF". Énfasis en "queda desplegable de verdad".
- (2 min) Slide 9: calendario. Sé explícito con el compromiso de tiempo (120 min/semana
  + lectura + capstone). Que nadie se sorprenda después.
- (2 min) Slide 10: recursos. Subraya que Anthropic Academy es gratis y es la baseline.

> **Espacio para preguntas:** si surgen dudas sobre logística (fechas, compromiso de
> tiempo), atiéndelas aquí. No las dejes para el final.

### 25-40 min · Setup colectivo (15 min)

- (1 min) Slide 11: instrucciones. Reparte el `setup-guide.md` si no lo tienen ya.
- (14 min) Cada uno ejecuta el checklist de setup. Tú y quien tenga el entorno listo
  ayudáis a quien se atasca.

**Cómo manejar el setup:**
- Si compartiste el setup-guide antes, mucha gente ya tiene cuentas → este bloque es
  sobre todo verificar el `hello.py` y resolver casos puntuales.
- Si NO lo compartiste antes, 15 min se quedan cortos. Prioriza: API key + hello world
  funcionando. Lo demás (Academy, repo) se puede terminar como pre-work.
- Ten a mano la tabla de "problemas comunes" del setup-guide.

### 40-55 min · Baseline mock exam (15 min)

- (2 min) Explica las reglas (ver `baseline-mock-exam.md`). Insiste: no es una nota, es
  un punto de partida. Es normal sacar 4-7.
- (10 min) Los 12 preguntas, individual.
- (3 min) Reveláis respuestas correctas, cada uno apunta su score. SIN discusión profunda.

> El mensaje emocional clave aquí: "esto es donde empezamos, vamos a verlo crecer". NO
> conviertas el baseline en una competición.

### 55-60 min · Cierre + pre-work (slides 13-14)

- (3 min) Slide 13: pre-work para Sesión 1. Sé concreto con qué leer.
- (2 min) Slide 14: cierre, preguntas finales, confirmar día/hora de la Sesión 1.

## Después de la sesión

- Recoge los scores del baseline (anónimo o no). Calcula media y rango.
- Confirma por escrito al equipo: fecha de Sesión 1, pre-work, link a los recursos.
- Asegúrate de que todos tienen acceso al repo capstone (algún rezagado del setup).

## Preguntas frecuentes que pueden salir

**P:** *¿Cuánto tiempo me va a costar esto realmente?*
**R:** 120 min/semana de sesión + ~45 min de lectura + ~1h de capstone. Unas 3h/semana
durante 6 semanas. Es un compromiso real pero acotado.

**P:** *¿Y si suspendo el examen?*
**R:** Se puede repetir ($99/intento, o gratis si Bridge está en el partner network).
Pero el programa está diseñado para que llegues al examen con un mock final aprobado —
si apruebas el simulacro de la Sesión 5, tienes muy buenas probabilidades.

**P:** *¿Necesito saber Python?*
**R:** Sí, el capstone es en Python. No hace falta ser experto — el starter code te da
la estructura, tú completas las partes clave. Si tu Python está oxidado, los cursos de
Anthropic Academy tienen ejemplos que ayudan a refrescar.

**P:** *¿Puedo hacer el examen sin el programa?*
**R:** Puedes, pero el examen asume 6 meses de experiencia práctica. El programa
comprime esa curva: en 5 sesiones tocas todos los domains con código real.

**P:** *¿El capstone es trabajo extra o cuenta como trabajo?*
**R:** (Esto lo decide el lead / Bridge.) Lo ideal es que se reconozca como tiempo de
formación, no como horas extra — el capstone ES el aprendizaje.

## Señales de que el kickoff fue bien

- Al final, el equipo sabe la fecha de la Sesión 1 y qué leer.
- Todos (o casi) tienen el `hello.py` funcionando.
- El baseline se vivió como un punto de partida, no como un examen estresante.
- Hubo preguntas — significa que el equipo está enganchado.
