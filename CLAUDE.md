# Content Engine - Engineering Leadership Content Pipeline

## Proyecto

Sistema de agentes de IA para generar contenido de engineering leadership. Busca contenido relevante, redacta posts y los adapta a LinkedIn, Medium y Twitter/X.

**Autor:** VP/Director of Engineering
**Idiomas:** Español (primario) + traducción a inglés
**Plataformas:** LinkedIn (principal), Medium, Twitter/X
**Publicación:** Manual (copiar/pegar). Sin APIs de plataformas.

---

## Arquitectura de Agentes (Subagents)

Los agentes están definidos como subagents en `.claude/agents/`.

### Pipeline principal

```
INPUT ──> RESEARCHER ──> STRATEGIST ──> WRITER ──> ADAPTER ──> EDITOR ──> OUTPUT
```

### Subagents

| Subagent | Archivo | Responsabilidad |
|----------|---------|-----------------|
| **content-researcher** | `.claude/agents/content-researcher.md` | Busca trending topics en eng leadership, analiza fuentes, genera briefs |
| **content-strategist** | `.claude/agents/content-strategist.md` | Recibe inputs (notas o briefs), define ángulo, audiencia, estructura y CTA |
| **content-writer** | `.claude/agents/content-writer.md` | Redacta el contenido principal en español basado en la estrategia |
| **content-adapter** | `.claude/agents/content-adapter.md` | Adapta el contenido a LinkedIn, Medium y Twitter/X |
| **content-editor** | `.claude/agents/content-editor.md` | Revisa tono, gramática, traduce a inglés, genera versiones finales |

### Flujos de uso

**Flujo 1: Desde trending topic**
```
content-researcher → content-strategist → content-writer → content-adapter → content-editor → output/
```

**Flujo 2: Desde nota propia**
```
input/drafts/mi-nota.md → content-strategist → content-writer → content-adapter → content-editor → output/
```

**Flujo 3: Mejorar borrador existente**
```
input/drafts/borrador.md → content-editor (mejora tono/redacción) → content-adapter → output/
```

**Flujo 4: Solo traducir**
```
input/drafts/post-final-es.md → content-editor (traduce a inglés) → output/
```

---

## Estructura del proyecto

```
content-engine/
├── CLAUDE.md                    # Este archivo - contexto global
├── README.md                    # Documentación del proyecto
├── ARCHITECTURE.md              # Diagrama detallado de flujos
│
├── .claude/
│   └── agents/                  # Subagents (formato oficial Claude Code)
│       ├── content-researcher.md
│       ├── content-strategist.md
│       ├── content-writer.md
│       ├── content-adapter.md
│       └── content-editor.md
│
├── python/                      # Orquestación via Python (Claude Agent SDK)
│   ├── requirements.txt
│   ├── config.py
│   ├── agents.py
│   └── pipeline.py              # CLI: python pipeline.py --flow draft --input ...
│
├── node/                        # Orquestación via Node.js (Claude Agent SDK)
│   ├── package.json
│   ├── config.js
│   ├── agents.js
│   └── pipeline.js              # CLI: node pipeline.js --flow draft --input ...
│
├── config/
│   ├── config.yaml              # Configuración global
│   └── .env.example             # Variables de entorno necesarias
├── prompts/                     # Templates de prompts (compartidos por las 3 opciones)
│   ├── researcher.md
│   ├── strategist.md
│   ├── writer.md
│   ├── adapter-linkedin.md
│   ├── adapter-medium.md
│   ├── adapter-twitter.md
│   └── editor.md
├── schemas/                     # Estructuras de datos entre agentes
│   ├── brief.md
│   ├── strategy.md
│   ├── draft.md
│   ├── adapted-content.md
│   └── final-content.md
├── templates/                   # Templates de posts por plataforma
│   ├── linkedin-post.md
│   ├── medium-article.md
│   └── twitter-thread.md
├── input/                       # Entradas del usuario
│   ├── drafts/
│   ├── ideas/
│   └── trending/
├── output/                      # Contenido generado (listo para publicar)
│   ├── linkedin/es/ en/
│   ├── medium/es/ en/
│   ├── twitter/es/ en/
│   └── calendar/
└── utils/
    └── helpers.md
```

---

## 3 formas de ejecutar el pipeline

### Opción 1: Claude Code CLI (más simple)
```bash
cd content-engine

claude "Usa content-researcher para buscar trending topics de esta semana"
claude "Usa content-strategist para analizar input/drafts/mi-idea.md"
claude "Ejecuta el pipeline completo para input/drafts/mi-idea.md"
claude "Usa content-editor para mejorar input/drafts/mi-borrador.md"
```

### Opción 2: Python (Claude Agent SDK)
```bash
cd content-engine/python
pip install -r requirements.txt

python pipeline.py --flow research
python pipeline.py --flow draft --input input/drafts/mi-idea.md
python pipeline.py --flow improve --input input/drafts/mi-borrador.md
python pipeline.py --flow translate --input input/drafts/post-es.md
python pipeline.py --agent content-writer --prompt "Redacta sobre scaling teams"
```

### Opción 3: Node.js (Claude Agent SDK)
```bash
cd content-engine/node
npm install

node pipeline.js --flow research
node pipeline.js --flow draft --input input/drafts/mi-idea.md
node pipeline.js --flow improve --input input/drafts/mi-borrador.md
node pipeline.js --flow translate --input input/drafts/post-es.md
node pipeline.js --agent content-writer --prompt "Redacta sobre scaling teams"
```

### Comparación de opciones

| Aspecto | CLI | Python | Node.js |
|---------|-----|--------|---------|
| Setup | Ninguno | `pip install` | `npm install` |
| Ideal para | Uso casual, pruebas | Automatización, scripts | Si tu stack es JS/TS |
| Pipeline completo | Manual (paso a paso) | Un comando | Un comando |
| Extensibilidad | Limitada | Alta (custom tools) | Alta (custom tools) |
| Requiere código | No | Sí | Sí |

---

## Convenciones

### Nombres de archivos de contenido
- Formato: `YYYY-MM-DD-slug-del-tema.md`
- Ejemplo: `2026-02-15-scaling-engineering-teams.md`

### Estados de contenido
Cada archivo incluye frontmatter YAML con:
```yaml
---
title: "Título del post"
status: draft | review | ready | published
platform: linkedin | medium | twitter
language: es | en
created: 2026-02-15
tags: [engineering-leadership, scaling, teams]
---
```

### Comunicación entre agentes
Los subagents se comunican mediante archivos markdown con frontmatter YAML. Cada agente:
1. Lee su input de la carpeta correspondiente o del output del agente anterior
2. Procesa según sus instrucciones
3. Escribe su output con el schema correspondiente

### Temas de engineering leadership
Áreas principales de contenido:
- Scaling teams & organizations
- Technical strategy & decision making
- Engineering culture & hiring
- Managing managers / senior ICs
- Incident management & reliability
- Developer productivity & DX
- Architecture decisions & tech debt
- Performance management & growth
- Cross-functional collaboration
- Remote/hybrid engineering teams

---

## Restricciones

- NO publicar directamente en plataformas (sin APIs)
- Todo output es markdown listo para copiar/pegar
- El usuario SIEMPRE revisa antes de publicar
- Mantener voz auténtica del autor (no genérico)
- Contenido primario en español, traducción a inglés como paso adicional

<!-- sdlc:begin -->
## Flujo SDLC

Este repo tiene el SDLC obligatorio activado (workspace `nigav`). Un gate en los hooks de Claude Code
deniega ediciones y commits que no pertenezcan a una historia reclamada.

1. Al empezar la sesión corré `sdlc doctor`.
2. No se trabaja en la branch default: creá una branch, o un worktree en `.claude/worktrees/{slug}` para trabajo en paralelo.
3. Antes de editar, reclamá la historia con `claim_story`: el gate guarda el lease de la sesión.
4. Cada `git commit`/`git push` se valida contra el server y queda registrado.
5. Si el gate deniega, el mensaje dice el próximo paso. `sdlc bypass` es sólo para personas, desde una terminal.

Precedencia: `CLAUDE.md`, `AGENTS.md` y `.claude/skills/` mandan sobre el catálogo; los controles del gate y del server se cumplen igual y, si chocan con una instrucción del repo, frenás y se lo reportás a la persona.

No requieren historia: `CLAUDE.md`, `AGENTS.md`, `docs/**/*.md`, `.claude/skills/**`, `.claude/commands/**`, `.claude/agents/**`.
No se editan (sólo los cambia `sdlc init`): `.claude/settings*.json`, `.claude/hooks/sdlc-gate.mjs`, `.claude/sdlc/`, `.mcp.json`.
<!-- sdlc:end -->
