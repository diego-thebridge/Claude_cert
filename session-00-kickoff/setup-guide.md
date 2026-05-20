# Guía de Setup — antes / durante la Sesión Inicial

Esta guía la usan **los participantes**. Idealmente se comparte 1-2 días antes del kickoff
para que la gente llegue con cuentas creadas — así el bloque de setup de 15 min de la
sesión se dedica a verificar y resolver problemas, no a crear cuentas desde cero.

## 1. Cuenta en Anthropic Academy

- Ve a `anthropic.skilljar.com`.
- Crea una cuenta (gratis, no requiere partner access ni suscripción de pago).
- Verifica que puedes ver el catálogo de 13 cursos.

## 2. Claude Code instalado

```bash
npm install -g @anthropic-ai/claude-code
claude --version    # debe imprimir una versión sin error
```

Si `npm` no está disponible, instala Node.js primero (versión 18+).

## 3. API key configurada

- Consigue una API key desde la consola de Anthropic (`console.anthropic.com`).
- Configúrala como variable de entorno:

```bash
export ANTHROPIC_API_KEY="sk-ant-..."
```

- Para que persista, añádela a tu `~/.zshrc` o `~/.bashrc`.
- **No la commitees nunca** a ningún repo.

## 4. Acceso al repo capstone

- El lead del programa te dará acceso al repo capstone.
- Clónalo y crea tu branch propio:

```bash
git clone <url-del-repo-capstone>
cd capstone
git checkout -b <tu-nombre>
```

## 5. Hello world con el SDK

Verifica que todo conecta. Crea un archivo `hello.py`:

```python
from anthropic import Anthropic

client = Anthropic()  # usa ANTHROPIC_API_KEY del entorno
response = client.messages.create(
    model="claude-sonnet-4-5",   # ajustar al modelo que uséis
    max_tokens=256,
    messages=[{"role": "user", "content": "Di 'setup OK' en una frase."}],
)
print(response.content[0].text)
```

```bash
pip install anthropic
python hello.py
```

Si imprime una respuesta del modelo, tu entorno está listo.

## Checklist de verificación (durante la sesión)

Marca cada uno cuando esté hecho:

- [ ] Cuenta de Anthropic Academy creada, catálogo visible.
- [ ] `claude --version` funciona.
- [ ] `ANTHROPIC_API_KEY` configurada (y persistida en el shell profile).
- [ ] Repo capstone clonado, branch propio creado.
- [ ] `hello.py` imprime una respuesta del modelo.

## Problemas comunes

| Problema | Solución |
|---|---|
| `claude: command not found` | Node.js no instalado o `npm install -g` falló. Reinstala Node 18+. |
| `AuthenticationError` al correr `hello.py` | La API key no está en el entorno. `echo $ANTHROPIC_API_KEY` debe mostrarla. |
| `pip install anthropic` falla | Usa un virtualenv: `python3 -m venv .venv && source .venv/bin/activate`. |
| El modelo da error de "model not found" | Ajusta el nombre del modelo al que tenga acceso tu cuenta. |
