# Sesión 2 — Claude Code: Configuración y Workflows

Kit completo para la Sesión 2 del plan de 5 sesiones. Cubre **Domain 3 completo (TS 3.1–3.6)**, incluida la integración en CI/CD.

## Domain principal cubierto

- **Domain 3: Claude Code Configuration & Workflows** — jerarquía CLAUDE.md, `@import`, `.claude/rules/` con path globs, slash commands, skills con frontmatter, plan mode vs direct execution, Claude Code en CI/CD.

## Fase del capstone

Al terminar la Sesión 2, el repo capstone "Final Project Review Agent" pasa de ser solo código Python a estar **configurado para un equipo de desarrollo**: CLAUDE.md con estándares, rules path-scoped, slash commands compartidos, un skill con `context: fork`, y un workflow de CI que corre Claude Code en modo no-interactivo.

## Estructura del kit

```
session-02-claude-code/
├── README.md                       ← este archivo
├── slides/
│   └── session-02-slides.md        ← 13 slides en markdown
├── starter/
│   └── README.md                   ← instrucciones del ejercicio + estado del repo de partida
├── solution/                       ← configuración .claude/ de referencia (NO compartir hasta el final)
│   ├── CLAUDE.md
│   ├── rules/
│   │   ├── python-conventions.md
│   │   └── testing.md
│   ├── commands/
│   │   └── review.md
│   ├── skills/
│   │   └── explore/SKILL.md
│   └── ci/
│       └── claude-review.yml
├── anti-patterns/
│   ├── README.md
│   ├── user-level-config-trap.md
│   └── ci-hang-without-p-flag.md
├── exam-questions/
│   └── session-02-questions.md     ← 7 preguntas tipo exam
└── facilitator-notes.md
```

## Cómo facilitar (resumen — detalle en facilitator-notes.md)

| Bloque | Min | Qué |
|---|---|---|
| Apertura + recap | 10 | Recap de Sesión 1, objetivos de hoy |
| Teoría | 25 | Jerarquía config · rules con globs · commands vs skills · plan mode · CI/CD |
| Hands-on | 55 | Configurar el repo capstone: CLAUDE.md, rules, command, skill, workflow CI |
| Discusión exam | 15 | 7 preguntas tipo exam con voto + discusión |
| Anti-pattern showcase | 15 | Los 2 anti-patterns: user-level config que no propaga, CI que cuelga sin `-p` |

## Pre-requisitos para los participantes

- El repo capstone con el código de la Sesión 1 ya commiteado.
- Claude Code instalado y funcionando localmente.
- Acceso a un repo Git (GitHub/GitLab) para probar el workflow de CI — puede ser un fork del capstone.

## Pre-work recomendado

- Anthropic Academy: los cursos de Claude Code.
- Guía companion: Capítulo 5 completo + Capítulo 13 + Parte II §3.1–3.6.

## Después de la sesión

- Push de la configuración `.claude/` al repo capstone.
- Pre-work para Sesión 3: Capítulos 6 y 7 de la guía companion + cursos de prompt engineering de Anthropic Academy.
