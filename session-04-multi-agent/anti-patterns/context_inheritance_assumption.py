"""
ANTI-PATTERN (Sesión 4): asumir que el subagente hereda el contexto del coordinator.

El coordinator habla del alumno STU_001 en sus turnos previos, y luego emite una
Task call con `prompt = "Look up the student we discussed."` — SIN incluir STU_001
en el prompt. El subagente, que tiene contexto AISLADO, no tiene de dónde sacarlo.

Lo correcto: el coordinator pasa SIEMPRE el contexto necesario explícito en cada
Task call. Ver ../solution/task_tool.py y los prompts que construye coordinator.py.

Ejecuta este archivo y observa cómo el subagente pide la info que el coordinator
"asumió" que ya tenía.
"""

import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "solution"))
sys.path.insert(0, str(Path(__file__).parent.parent / "starter"))

from task_tool import run_subagent


print("=" * 60)
print("ANTI-PATTERN: coordinator emite Task call SIN contexto explícito.")
print("=" * 60)

# Simulando lo que el coordinator escribiría en una Task call mal hecha:
bad_prompt = "Look up the student we discussed. Return their profile."

print(f"\nPrompt enviado al subagente:")
print(f"  '{bad_prompt}'")
print()

result = run_subagent("research", bad_prompt)
print("--- RESPUESTA DEL SUBAGENTE ---")
print(result["result"])
print()
print(f"Tools llamadas: {result['tool_calls']}")
print()
print("→ El subagente NO sabe a qué alumno se refiere. Pide más contexto, o")
print("  llama tools con inputs inventados, o falla. El coordinator tenía la")
print("  info, pero no la pasó. Eso es context_inheritance_assumption.")
print()
print("Fix correcto: el prompt debería ser algo como:")
print('  "Look up the profile of student STU_001. The instructor wants the')
print('   cohort, email, and graduation track."')
