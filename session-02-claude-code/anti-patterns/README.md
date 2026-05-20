# Anti-patterns showcase — Sesión 2

Dos anti-patterns de configuración de Claude Code. A diferencia de los de la Sesión 1
(que eran código ejecutable), estos son **escenarios de configuración** que el
facilitator explica y discute con el grupo.

## Los 2 archivos

| Archivo | El escenario | El error |
|---|---|---|
| `user-level-config-trap.md` | Un equipo pone sus estándares en `~/.claude/CLAUDE.md` y un nuevo dev no los recibe | Configuración compartida en el nivel user (no versionado) en vez del nivel project |
| `ci-hang-without-p-flag.md` | Un pipeline de CI con Claude Code se cuelga indefinidamente | Falta el flag `-p` para modo no-interactivo |

## Cómo usarlos en la sesión (10 min)

1. El facilitator abre cada archivo y plantea el escenario al grupo **sin la solución**.
2. Pregunta: *"¿Qué está mal aquí? ¿Cómo lo diagnosticarías?"*
3. El grupo discute, llega al diagnóstico.
4. El facilitator revela la explicación y conecta con la pregunta del exam que ataca ese patrón.

## Pregunta de cierre para el grupo

> "Los dos anti-patterns son de 'naturaleza' distinta. Uno es un error de **dónde poner
> la config**, el otro de **cómo invocar la herramienta**. ¿Qué tienen en común a nivel
> de cómo se manifiestan?"

Respuesta esperada: los dos fallan **silenciosamente al principio** y solo se detectan
cuando alguien externo (un nuevo dev, el pipeline) entra en escena. Funcionan "en tu
máquina" — que es justo lo que los hace peligrosos.
