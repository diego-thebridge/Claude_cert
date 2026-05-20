# Starter — Sesión 1: Agentic Loops

## Setup (5 min)

```bash
cd starter

# Crear venv y activar
python3 -m venv .venv
source .venv/bin/activate

# Instalar dependencias
pip install -r requirements.txt

# Configurar API key (NO commitear .env)
export ANTHROPIC_API_KEY="sk-ant-..."
```

## Ejercicio (40 min)

Abrid `agents/loop_basic.py`. Vais a encontrar un esqueleto con TODOs.

**Vuestro objetivo:** completar el loop agentic siguiendo el patrón del exam guide:

1. Enviar la petición a Claude con las tools.
2. Inspeccionar `response.stop_reason`:
   - `"tool_use"` → ejecutar tools, añadir results al historial, **continuar**.
   - `"end_turn"` → extraer texto final, **terminar**.
3. Repetir hasta `end_turn`.

**Reglas (importantes para el exam):**

- `stop_reason` es la señal **primaria** de terminación.
- `MAX_ITERATIONS` está **solo como salvaguarda**, no como mecanismo principal.
- **No** parseéis el texto de la respuesta para detectar "completado".
- **No** uséis "respuesta sin texto" como señal de terminación.

## Cómo verificar que está bien

```bash
# Ejecutar los tests
pytest tests/test_loop.py -v
```

Si los 5 tests pasan, habéis terminado. Si alguno falla, el mensaje del test
os dice qué está mal.

## Pista si te atascas (>20 min sin progreso)

El bloque comentado dentro de `run_agent` te da la estructura. Las dos
piezas que tenéis que rellenar son:

1. Cómo extraer el texto final de los `content blocks` cuando `stop_reason == "end_turn"`.
2. Cómo construir los `tool_result` blocks y añadirlos al historial cuando `stop_reason == "tool_use"`.

Estructura del `tool_result`:

```python
{
    "type": "tool_result",
    "tool_use_id": <id del tool_use block>,
    "content": <string JSON con el resultado>,
}
```

## Bonus opcional (si terminas pronto)

1. Añade logging de cada llamada a tool con tiempo transcurrido.
2. Añade un `verbose=True` flag que imprima el `stop_reason` en cada iteración.
3. Hazlo `async` (usando `AsyncAnthropic`).

## Después del ejercicio

- Push de tu solución a tu branch en el repo capstone.
- Recorre los 3 archivos de `../anti-patterns/` y discutiremos en grupo
  por qué cada uno es incorrecto.
