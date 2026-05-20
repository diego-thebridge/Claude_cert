"""
Coordinator — Sesión 4 (STARTER)

El coordinator es el agente "hub" del sistema multi-agente. Recibe peticiones
del instructor, las decompone, delega a subagentes vía el Task tool, agrega
resultados, y sintetiza la respuesta final.

CONCEPTOS QUE ESTE ARCHIVO DEMUESTRA:
  - allowedTools del coordinator INCLUYE "Task" (sin eso no puede spawnear).
  - El coordinator decide CUÁNTOS subagentes invocar y EN QUÉ ORDEN.
  - Para paralelismo: emitir múltiples Task calls en UNA respuesta.
  - El coordinator es el ÚNICO que tiene visión global del caso.

NO HAY TODOs en este archivo — el coordinator ya funciona. Tu trabajo está en
task_tool.py (los dos TODOs ahí).

Cuando completéis los TODOs, este coordinator orquestará el sistema completo.
"""

import os

from anthropic import Anthropic

from task_tool import TASK_TOOL_SCHEMA, handle_task_tool_calls


MODEL = os.environ.get("CLAUDE_MODEL", "claude-sonnet-4-5")
MAX_COORDINATOR_ITERATIONS = 15


COORDINATOR_SYSTEM_PROMPT = """You are the COORDINATOR of the Final Project Review system
at Bridge. You receive requests from instructors about student final projects.

Your role:
1. DECOMPOSE the request into discrete sub-tasks.
2. DELEGATE each sub-task to the appropriate subagent via the Task tool:
   - 'research' for fetching student/submission data.
   - 'review' for validating against the rubric.
   - 'synthesis' for combining findings into a final report.
3. PARALLELIZE: if the request mentions multiple students or submissions, emit
   multiple Task calls in a SINGLE response — they will run concurrently.
4. PASS EXPLICIT CONTEXT in every Task call. Subagents have ISOLATED context —
   they do NOT see your conversation history. Include in each Task prompt:
   - The specific student/submission identifiers.
   - Any prior findings the subagent needs.
   - The expected output format.
5. HANDLE ERRORS intelligently. If a subagent returns a structured error,
   decide: retry with a modified query? proceed with partial results? escalate?
6. ITERATE: after the first round, evaluate coverage. If a topic area is
   under-explored, re-delegate with a targeted prompt — do NOT redo everything
   from scratch.

The final response to the instructor should integrate findings from research,
review, and synthesis, with full attribution preserved."""


def run_coordinator(instructor_request: str, verbose: bool = False) -> dict:
    """
    Loop agentic del coordinator.

    Args:
        instructor_request: la petición del instructor en lenguaje natural.
        verbose: imprime stop_reason y subagentes invocados en cada iteración.

    Returns:
        Dict con:
          - "final_text": la respuesta al instructor.
          - "iterations": cuántas iteraciones consumió el coordinator.
          - "subagents_invoked": lista de subagentes llamados, en orden.
    """
    client = Anthropic()
    messages = [{"role": "user", "content": instructor_request}]
    subagents_invoked_total = []
    iterations = 0

    for i in range(MAX_COORDINATOR_ITERATIONS):
        iterations = i + 1

        response = client.messages.create(
            model=MODEL,
            max_tokens=4096,
            system=COORDINATOR_SYSTEM_PROMPT,
            tools=[TASK_TOOL_SCHEMA],
            messages=messages,
        )
        messages.append({"role": "assistant", "content": response.content})

        if verbose:
            print(f"[coord iter {iterations}] stop_reason={response.stop_reason}")

        if response.stop_reason == "end_turn":
            final_text = "\n".join(
                b.text for b in response.content if b.type == "text"
            )
            return {
                "final_text": final_text,
                "iterations": iterations,
                "subagents_invoked": subagents_invoked_total,
            }

        elif response.stop_reason == "tool_use":
            # Detectar todas las Task calls de esta respuesta y ejecutarlas
            # (en paralelo si hay varias — eso lo hace handle_task_tool_calls).
            tool_results, subagents_invoked = handle_task_tool_calls(response.content)

            if verbose and subagents_invoked:
                print(f"[coord iter {iterations}] invoked: {subagents_invoked}")

            subagents_invoked_total.extend(subagents_invoked)
            messages.append({"role": "user", "content": tool_results})

        else:
            raise ValueError(f"Unexpected stop_reason: {response.stop_reason}")

    raise RuntimeError(
        f"Coordinator hit MAX_ITERATIONS ({MAX_COORDINATOR_ITERATIONS}) without end_turn."
    )


if __name__ == "__main__":
    # Prueba: petición multi-concern (3 alumnos a la vez) → debería paralelizar.
    request = (
        "Revisa los proyectos finales de los alumnos STU_001, STU_002, y STU_003. "
        "Quiero un reporte con los scores de cada uno y recomendaciones."
    )
    result = run_coordinator(request, verbose=True)
    print("\n--- REPORTE FINAL ---")
    print(result["final_text"])
    print(f"\nIteraciones: {result['iterations']}")
    print(f"Subagentes invocados: {result['subagents_invoked']}")
