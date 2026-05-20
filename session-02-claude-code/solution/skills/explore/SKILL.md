---
context: fork
allowed-tools: ["Read", "Grep", "Glob"]
argument-hint: "Directorio o módulo a explorar (ej: tools/ o agents/)"
---

# /explore — Exploración de codebase (SOLUCIÓN DE REFERENCIA)

> Skill de proyecto. Va en `.claude/skills/explore/SKILL.md`.
>
> Frontmatter explicado:
> - `context: fork` → corre en un sub-agente aislado. El output verboso de la
>   exploración NO contamina la conversación principal; solo vuelve el summary.
> - `allowed-tools: ["Read", "Grep", "Glob"]` → solo lectura. El skill no puede
>   escribir, ejecutar bash, ni modificar nada. Seguridad.
> - `argument-hint` → si alguien invoca `/explore` sin argumento, se le pide uno.

Explora la estructura del directorio o módulo indicado. Produce un summary conciso con:

1. **Estructura:** qué archivos hay y qué hace cada uno (una línea por archivo).
2. **Puntos de entrada:** funciones/clases públicas exportadas.
3. **Dependencias:** qué importa de fuera del directorio explorado, qué lo importa a él.
4. **Patrones:** convenciones que se repiten (cómo se manejan errores, cómo se nombran
   las cosas, etc.).
5. **Riesgos / deuda:** algo que parezca frágil o inconsistente.

## Cómo trabajar

- Empieza con Glob para mapear los archivos del directorio.
- Usa Grep para encontrar los exports y los imports.
- Usa Read solo en los archivos clave — no leas todo upfront (eso agota el contexto
  incluso en un sub-agente).
- Devuelve SOLO el summary estructurado. No vuelques el contenido de los archivos.

## Por qué este skill usa context: fork

Explorar un codebase genera mucho output intermedio (listados, contenidos parciales,
trazas de imports). Si eso entrara en la conversación principal, agotaría el contexto.
Con `context: fork`, toda esa verbosidad queda en el sub-agente y a la sesión principal
solo vuelve el summary de ~20 líneas.
