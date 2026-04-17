# Content Engine

Pipeline de agentes de IA para generar contenido de engineering leadership adaptado a LinkedIn, Medium y Twitter/X.

## Qué hace

1. **Investiga** trending topics en engineering leadership
2. **Estrategiza** el ángulo, audiencia y estructura de cada post
3. **Redacta** contenido en español con voz auténtica
4. **Adapta** cada pieza a 3 plataformas (LinkedIn, Medium, Twitter/X)
5. **Edita** y traduce a inglés

## Requisitos previos

- [Claude Code CLI](https://docs.anthropic.com/en/docs/claude-code) instalado y configurado
- Cuenta de Anthropic con API key (`ANTHROPIC_API_KEY`)
- macOS / Linux / WSL
- **Para Python:** Python 3.11+ y pip
- **Para Node.js:** Node.js 20+ y npm

## Setup inicial

```bash
# 1. Configurar variables de entorno
cp config/.env.example config/.env
# Edita config/.env con tu ANTHROPIC_API_KEY y datos personales

# 2. Personalizar config/config.yaml con tu nombre, URLs y timezone

# 3. (Opcional) Setup Python
cd python && pip install -r requirements.txt && cd ..

# 4. (Opcional) Setup Node.js
cd node && npm install && cd ..
```

## Estructura del proyecto

```
content-engine/
├── .claude/agents/       # Subagents para Claude Code CLI
├── python/               # Orquestación via Python (Agent SDK)
├── node/                 # Orquestación via Node.js (Agent SDK)
├── prompts/              # Templates de prompts (compartidos)
├── schemas/              # Formato de datos entre agentes
├── templates/            # Templates de posts por plataforma
├── config/               # Configuración global
├── input/                # Tus notas, ideas y borradores
│   ├── drafts/           # Borradores para procesar
│   ├── ideas/            # Ideas sueltas
│   └── trending/         # Temas trending (auto-generados)
└── output/               # Contenido final listo para publicar
    ├── linkedin/es/ en/
    ├── medium/es/ en/
    ├── twitter/es/ en/
    └── calendar/
```

## 3 formas de ejecutar

### 1. Coloca tu input

```bash
cat > input/drafts/2026-02-15-mi-idea.md << 'EOF'
---
title: "Mi idea sobre scaling teams"
type: idea
tags: [scaling, teams]
---

Aquí van mis notas sobre el tema...
EOF
```

### 2. Elige cómo ejecutar

---

### Opción A: Claude Code CLI

La más simple. Sin setup adicional.

```bash
cd content-engine

# Buscar trending topics
claude "Usa content-researcher para buscar trending topics de esta semana"

# Pipeline desde una idea propia
claude "Usa content-strategist para analizar input/drafts/mi-idea.md"
claude "Usa content-writer para redactar basado en la estrategia"
claude "Usa content-adapter para adaptar a LinkedIn, Medium y Twitter/X"
claude "Usa content-editor para revisar, pulir y traducir a inglés"

# Pipeline completo en un comando
claude "Ejecuta el pipeline completo para input/drafts/mi-idea.md"

# Solo mejorar un borrador
claude "Usa content-editor para mejorar input/drafts/mi-borrador.md"
```

---

### Opción B: Python (Claude Agent SDK)

Pipeline automatizado con un solo comando.

```bash
cd content-engine/python

# Buscar trending topics
python pipeline.py --flow research

# Pipeline desde idea propia (ejecuta 4 agentes en secuencia)
python pipeline.py --flow draft --input input/drafts/mi-idea.md

# Pipeline completo (research + todo el pipeline)
python pipeline.py --flow full

# Solo mejorar un borrador
python pipeline.py --flow improve --input input/drafts/mi-borrador.md

# Solo traducir
python pipeline.py --flow translate --input input/drafts/post-es.md

# Ejecutar un agente individual
python pipeline.py --agent content-researcher --prompt "Busca temas sobre AI y engineering"
```

---

### Opción C: Node.js (Claude Agent SDK)

Misma funcionalidad, para quienes prefieren JS.

```bash
cd content-engine/node

# Buscar trending topics
node pipeline.js --flow research

# Pipeline desde idea propia
node pipeline.js --flow draft --input input/drafts/mi-idea.md

# Pipeline completo
node pipeline.js --flow full

# Solo mejorar un borrador
node pipeline.js --flow improve --input input/drafts/mi-borrador.md

# Solo traducir
node pipeline.js --flow translate --input input/drafts/post-es.md

# Ejecutar un agente individual
node pipeline.js --agent content-researcher --prompt "Busca temas sobre AI y engineering"

# Shortcuts con npm
npm run research
npm run draft -- input/drafts/mi-idea.md
```

---

### Comparación de opciones

| Aspecto | CLI | Python | Node.js |
|---------|-----|--------|---------|
| **Setup** | Ninguno | `pip install` | `npm install` |
| **Ideal para** | Uso casual, pruebas | Automatización, cron jobs | Stack JS/TS |
| **Pipeline completo** | Manual (paso a paso) | Un comando (`--flow draft`) | Un comando (`--flow draft`) |
| **Extensibilidad** | Limitada | Alta (custom tools, MCP) | Alta (custom tools, MCP) |
| **Requiere código** | No | Sí | Sí |

### 3. Revisa y publica

Los archivos finales están en `output/<plataforma>/<idioma>/`. Revísalos y copia/pega en cada plataforma.

## Subagents disponibles

| Subagent | Qué hace | Cuándo usarlo |
|----------|----------|---------------|
| `content-researcher` | Busca trending topics | Necesitas ideas o temas nuevos |
| `content-strategist` | Define ángulo y estructura | Tienes una idea, necesitas plan editorial |
| `content-writer` | Redacta contenido en español | Tienes estrategia, necesitas el texto |
| `content-adapter` | Adapta a 3 plataformas | Tienes el draft, quieres versiones por plataforma |
| `content-editor` | Pule, revisa y traduce | Contenido final para revisar/traducir |

## Flujos disponibles (Python/Node)

| Flujo | Qué hace | Requiere --input |
|-------|----------|------------------|
| `research` | Busca trending topics | No |
| `draft` | Pipeline: strategist → writer → adapter → editor | Sí |
| `full` | Pipeline: research → strategist → writer → adapter → editor | No |
| `improve` | Solo mejora redacción/tono de un borrador | Sí |
| `translate` | Solo traduce a inglés | Sí |

## Convenciones de archivos

- Nombres: `YYYY-MM-DD-slug-del-tema.md`
- Todos los archivos usan frontmatter YAML
- Estados: `draft` → `review` → `ready` → `published`
- Idiomas: `es` (español), `en` (inglés)
