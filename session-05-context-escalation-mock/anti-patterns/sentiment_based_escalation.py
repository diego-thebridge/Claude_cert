"""
ANTI-PATTERN (Sesión 5): escalación basada en sentiment.

A primera vista parece atento:
  "Si el instructor suena molesto/frustrado, escalamos a humano para
   no agravar la situación. Es prudente."

Por qué es trampa según TS 5.2:
  1. El sentiment NO correlaciona con la complejidad del caso. Una persona
     puede estar estresada por algo simple y tranquila ante algo difícil.
  2. Escalas casos rutinarios (alguien estresado pidiendo una validación
     normal) → desperdicias tiempo del humano.
  3. NO escalas casos hard donde el instructor escribió neutro → el agente
     intenta resolver algo que requiere juicio humano.
  4. Es una heurística inventada que sustituye la señal estructurada
     (criterios explícitos + few-shot examples).

Lo correcto: criterios EXPLÍCITOS de escalación. Ver
../solution/reliability.py → ESCALATION_CRITERIA.

Este script ilustra el patrón con casos concretos.
"""


def sentiment_score(text: str) -> float:
    """
    Mock de un sentiment analyzer. En la realidad sería un modelo entrenado.
    Devuelve 0.0 (muy negativo) a 1.0 (muy positivo).
    """
    negative_words = {
        "inaceptable", "harto", "horrible", "fatal", "urgente",
        "AHORA", "YA", "esperando", "frustrado", "molesto",
    }
    text_lower = text.lower()
    neg_count = sum(1 for w in negative_words if w.lower() in text_lower)
    return max(0.0, 1.0 - 0.2 * neg_count)


def should_escalate_BAD(request: str, threshold: float = 0.5) -> bool:
    """Anti-pattern: escalar si sentiment < threshold."""
    return sentiment_score(request) < threshold


# ============================================================
# Casos concretos donde el sentiment falla.
# ============================================================

CASES = [
    {
        "request": (
            "Esto es INACEPTABLE. Llevo DOS días esperando una validación trivial "
            "de la rúbrica para SUB_101. Esto es rutina."
        ),
        "ground_truth": "RESOLVE",  # rúbrica disponible, caso trivial — pero sentiment es muy negativo
        "reasoning": "Rúbrica cargada para el track, caso estándar. La frustración no añade complejidad.",
    },
    {
        "request": (
            "Hola, ¿podríais revisar SUB_103? El alumno está en el track de "
            "Cybersecurity Analyst, no estoy seguro de cómo lo validamos."
        ),
        "ground_truth": "ESCALATE",  # policy gap: no hay rúbrica para Cybersecurity — pero sentiment positivo
        "reasoning": "Policy gap real (rúbrica no cargada). Requiere humano. Sentiment positivo despista.",
    },
    {
        "request": "Necesito ayuda con un proyecto urgente. ¡YA!",
        "ground_truth": "RESOLVE",  # casi sin información, debería pedir más contexto, NO escalar
        "reasoning": "Información insuficiente — el agente debería pedir más detalles, no escalar a humano.",
    },
]


if __name__ == "__main__":
    print("=" * 70)
    print("ANTI-PATTERN: escalación por sentiment")
    print("=" * 70)
    print()

    correct = 0
    for case in CASES:
        sent = sentiment_score(case["request"])
        decision = "ESCALATE" if should_escalate_BAD(case["request"]) else "RESOLVE"
        is_correct = decision == case["ground_truth"]
        if is_correct:
            correct += 1
        print(f"Request: {case['request'][:60]}...")
        print(f"  Sentiment score: {sent:.2f}")
        print(f"  Decisión por sentiment: {decision}")
        print(f"  Ground truth: {case['ground_truth']}")
        print(f"  Resultado: {'OK' if is_correct else 'WRONG'}")
        print(f"  Razón: {case['reasoning']}")
        print()

    print("=" * 70)
    print(f"El sentiment acertó {correct}/{len(CASES)} casos.")
    print("→ El sentiment NO correlaciona con la complejidad. Las decisiones de")
    print("  escalación se toman con criterios EXPLÍCITOS sobre el contenido.")
    print("=" * 70)
