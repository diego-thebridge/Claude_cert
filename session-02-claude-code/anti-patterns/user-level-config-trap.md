# Anti-pattern: la trampa de la configuración user-level

## El escenario

El equipo lleva 3 meses usando Claude Code. Un ingeniero senior, al principio, configuró
los estándares de código del equipo y dejó que Claude Code los aplicara. Funciona genial
para él — Claude siempre respeta los type hints obligatorios, el formato de los structured
errors, las convenciones de testing.

Entra una ingeniera nueva al equipo. Clona el repo, abre Claude Code, y nota que **no
aplica ninguno de esos estándares**. Claude genera código sin type hints, con errores en
formato string plano. Ella pregunta y le dicen "pero si a nosotros nos funciona".

## Diagnóstico

El senior configuró los estándares en `~/.claude/CLAUDE.md` — el nivel **user**. Ese
archivo:

- Vive en SU home directory.
- **NO está en el repositorio.** No se versiona, no se comparte vía git.
- Aplica solo a su máquina.

La ingeniera nueva clonó el repo pero el repo no contiene esos estándares. Su
`~/.claude/CLAUDE.md` está vacío o tiene sus propias cosas.

## El fix

Mover los estándares de `~/.claude/CLAUDE.md` (user) a `.claude/CLAUDE.md` o `CLAUDE.md`
en la raíz del repo (project). El nivel project:

- Vive en el repositorio.
- Se versiona con git.
- Todo el equipo lo recibe automáticamente al hacer `git clone` / `git pull`.

## La conexión con el exam

Esta es **literalmente** una de las preguntas del exam guide. El patrón: *"un team member
no recibe ciertas instrucciones"* → la causa raíz casi siempre es config en nivel user en
vez de project. Los distractores típicos: copiar manualmente el archivo, usar un network
drive, inventar un flag de "config global". Todos pierden contra: **mover a project-level
y dejar que version control lo distribuya.**

## Por qué es insidioso

Funciona perfectamente para quien lo configuró. El fallo solo aparece cuando entra
alguien nuevo — y para entonces el equipo ya asume que "así funciona". Es un fallo
silencioso hasta que hay un observador externo.
