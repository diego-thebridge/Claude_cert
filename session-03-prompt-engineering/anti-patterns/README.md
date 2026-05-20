# Anti-patterns showcase — Sesión 3

Dos anti-patterns de prompt engineering / structured output, ejecutables.

## Los 2 archivos

| Archivo | El anti-pattern | Por qué falla |
|---|---|---|
| `json_in_prose.py` | Pedir JSON "en prosa" (`"responde en formato JSON"`) en vez de usar tool_use + schema | El modelo a veces devuelve JSON malformado, lo envuelve en markdown, añade texto antes/después. tool_use + JSON schema elimina los errores de sintaxis por construcción |
| `vague_criteria.py` | Instrucciones vagas (`"sé conservador"`, `"solo reporta findings de alta confianza"`) en vez de criterios explícitos | Las instrucciones vagas se interpretan de mil formas. El modelo no mejora su precisión — solo se vuelve inconsistente. Los criterios categóricos explícitos sí funcionan |

## Cómo usarlos en la sesión (15 min)

1. El facilitator ejecuta `json_in_prose.py` varias veces seguidas. Observan que el output
   varía: a veces JSON limpio, a veces envuelto en ```json ... ```, a veces con un
   "Here's the extraction:" delante que rompe el `json.loads()`.
2. Comparan con la solución (`tool_use`): el output es siempre estructuralmente válido.
3. El facilitator ejecuta `vague_criteria.py` con el mismo email varias veces. Observan
   que con `"be conservative"` la extracción es inconsistente entre runs.
4. Discusión: ¿por qué "sé más conservador" no mejora nada?

## Preguntas para el grupo

> "El anti-pattern de JSON-en-prosa a veces funciona. ¿Por qué eso lo hace MÁS peligroso,
> no menos?"

Respuesta esperada: porque pasa los tests en dev (donde lo pruebas 3 veces y las 3
funcionan) y falla en producción de forma intermitente. Un fallo determinista se
detecta; uno intermitente se cuela.

> "'Sé conservador' y 'solo reporta lo de alta confianza' suenan a buenas instrucciones.
> ¿Qué les falta?"

Respuesta esperada: un criterio **categórico y verificable**. "Conservador" no define qué
reportar y qué no. Lo que funciona: "reporta X solo si se cumple la condición concreta A,
B o C; NO reportes D, E, F". El exam premia siempre los criterios explícitos sobre los
adjetivos vagos.
