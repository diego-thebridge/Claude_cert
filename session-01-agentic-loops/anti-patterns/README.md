# Anti-patterns showcase — Sesión 1

Tres ejemplos de código que **a primera vista parecen razonables**, pero violan los principios del agentic loop según el exam guide (TS 1.1).

Para la discusión en grupo (10 min):

1. El facilitator abre cada archivo en orden.
2. Pregunta al grupo: *"¿Qué hay de incorrecto aquí?"*
3. Hace correr el archivo en vivo (con la API key configurada) y observan el comportamiento.
4. Discute en grupo qué pasa y por qué el patrón canónico (`stop_reason`) lo evita.

## Los 3 archivos

| Archivo | El "truco" que parece razonable | Por qué es trampa |
|---|---|---|
| `loop_with_iteration_cap.py` | Limitar a 10 iteraciones porque "la mayoría de casos resuelven antes" | Cap arbitrario como mecanismo PRIMARIO. Falla cuando un caso legítimo necesita 11+ iteraciones, y enmascara loops infinitos por bug en lugar de detectarlos. |
| `loop_with_text_parsing.py` | Detectar frases tipo "I've completed" / "All done" en la respuesta | Frágil al idioma, al estilo, y a variaciones del modelo. Y `stop_reason` ya da exactamente esa señal — ¿por qué reinventar? |
| `loop_checking_empty.py` | Terminar cuando la respuesta no tiene texto del assistant | Falsamente correlacionado. El modelo puede devolver un mensaje sin texto cuando solo está llamando una tool, sin haber terminado. |

## Cómo se ejecutan

Todos requieren la misma config que el starter:

```bash
cd starter
source .venv/bin/activate
export ANTHROPIC_API_KEY="sk-ant-..."
python ../anti-patterns/loop_with_iteration_cap.py
```

## Pregunta para el grupo después del showcase

> "¿Qué los tres anti-patterns tienen en común?"

Respuesta: **los tres ignoran la señal estructurada (`stop_reason`) que la API ya da, y la sustituyen por una heurística inventada**. El modelo mental para el exam:

> *"La API te da una señal explícita. Cualquier opción que la sustituye por algo inventado es trampa."*
