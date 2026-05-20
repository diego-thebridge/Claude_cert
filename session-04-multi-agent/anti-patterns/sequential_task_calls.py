"""
ANTI-PATTERN (Sesión 4): Task calls en respuestas SUCESIVAS — no es paralelismo real.

A primera vista parece paralelismo:
  "El coordinator llama a 3 subagentes — eso es paralelo, ¿no?"

NO. Si las Task calls se emiten en respuestas distintas del coordinator (una por turn),
son SECUENCIALES. El paralelismo requiere que las múltiples Task calls salgan en UN
SOLO turno (response.content con múltiples tool_use blocks).

Lo correcto: instruir al coordinator (via system prompt) a agrupar todas las
delegaciones paralelizables en una sola respuesta. Ver ../solution/coordinator.py

Este script mide tiempos para que veas la diferencia.
"""

import os
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "solution"))
sys.path.insert(0, str(Path(__file__).parent.parent / "starter"))

from task_tool import run_subagent, execute_task_calls_parallel


task_calls = [
    {"id": "call_0", "subagent_name": "research", "prompt": "Look up student STU_001 — full profile."},
    {"id": "call_1", "subagent_name": "research", "prompt": "Look up student STU_002 — full profile."},
    {"id": "call_2", "subagent_name": "research", "prompt": "Look up student STU_003 — full profile."},
]


def execute_SEQUENTIAL(task_calls):
    """Anti-pattern: ejecutar uno detrás de otro."""
    results = []
    for tc in task_calls:
        r = run_subagent(tc["subagent_name"], tc["prompt"])
        results.append(r)
    return results


print("=" * 60)
print("Comparando ejecución SECUENCIAL vs PARALELA de 3 Task calls.")
print("=" * 60)

print("\nSECUENCIAL (anti-pattern):")
t0 = time.time()
_ = execute_SEQUENTIAL(task_calls)
t_seq = time.time() - t0
print(f"  Tiempo total: {t_seq:.1f}s")

print("\nPARALELA (correcto):")
t0 = time.time()
_ = execute_task_calls_parallel(task_calls)
t_par = time.time() - t0
print(f"  Tiempo total: {t_par:.1f}s")

print(f"\nSpeedup: {t_seq / max(t_par, 0.01):.1f}x más rápido en paralelo.")
print()
print("→ La distinción técnica clave: el paralelismo requiere que las")
print("  N Task calls se emitan en el MISMO turn del coordinator (en una")
print("  sola response, con N tool_use blocks). Si van en respuestas")
print("  sucesivas, el sistema las ejecuta una tras otra.")
