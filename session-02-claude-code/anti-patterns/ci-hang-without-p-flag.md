# Anti-pattern: el pipeline de CI que se cuelga

## El escenario

Un equipo monta su primer workflow de CI con Claude Code para hacer code review
automático en cada PR. El paso clave del workflow es:

```yaml
- name: Run Claude review
  run: claude "Analyze this pull request for security issues"
```

Lo prueban en local interactivamente y funciona. Lo suben a CI y... el job **se cuelga
indefinidamente**. Después de 60 minutos, el runner lo mata por timeout. Los logs
muestran que Claude Code está "esperando input".

## Diagnóstico

`claude "..."` sin más arranca Claude Code en **modo interactivo** — espera que un humano
escriba en la terminal. En un runner de CI no hay humano. El proceso se queda esperando
para siempre.

## El fix

El flag `-p` (o `--print`):

```yaml
- name: Run Claude review
  run: claude -p "Analyze this pull request for security issues"
```

`-p` arranca Claude Code en **modo no-interactivo**: procesa el prompt, imprime el
resultado a stdout, y sale. Es la única forma correcta de correr Claude Code en CI/CD.

Para CI suele combinarse con:
- `--output-format json` → salida en JSON.
- `--json-schema '{...}'` → valida la salida contra un schema, para que sea parseable
  y se puedan postear comentarios inline automáticamente.

## La conexión con el exam

Pregunta del exam guide casi literal: *"el pipeline corre `claude "..."` pero el job se
cuelga; ¿cuál es el approach correcto?"*. Respuesta: añadir `-p`. Los distractores
inventan features que no existen (`CLAUDE_HEADLESS=true`, flag `--batch`) o usan
workarounds de Unix (`< /dev/null`) que no atacan la causa.

## Por qué es insidioso

Funciona en local porque en local SÍ hay un humano en la terminal. El fallo solo aparece
en el entorno desatendido. Mismo patrón que el anti-pattern de config user-level: pasa la
prueba "en mi máquina", falla cuando lo toca un actor externo.
