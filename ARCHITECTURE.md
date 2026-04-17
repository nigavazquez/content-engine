# Arquitectura - Content Engine

## Diagrama general

```
┌─────────────────────────────────────────────────────────────────────┐
│                           INPUTS                                     │
│                                                                      │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐              │
│  │ input/drafts/ │  │ input/ideas/ │  │   Web/RSS    │              │
│  │ Tus notas y   │  │ Bullet points│  │  HackerNews  │              │
│  │ borradores    │  │ ideas sueltas│  │  Newsletters │              │
│  └──────┬───────┘  └──────┬───────┘  └──────┬───────┘              │
│         │                  │                  │                       │
└─────────┼──────────────────┼──────────────────┼─────────────────────┘
          │                  │                  │
          │                  │                  ▼
          │                  │     ┌────────────────────┐
          │                  │     │   1. RESEARCHER     │
          │                  │     │                      │
          │                  │     │ - Escanea fuentes    │
          │                  │     │ - Identifica trends  │
          │                  │     │ - Genera briefs      │
          │                  │     │                      │
          │                  │     │ Output: brief.md     │
          │                  │     └──────────┬───────────┘
          │                  │                │
          ▼                  ▼                ▼
     ┌─────────────────────────────────────────────┐
     │              2. STRATEGIST                    │
     │                                               │
     │ - Recibe: notas propias O briefs              │
     │ - Define ángulo editorial                     │
     │ - Identifica audiencia target                 │
     │ - Propone estructura del contenido            │
     │ - Define CTA (call to action)                 │
     │ - Sugiere hashtags y keywords                 │
     │                                               │
     │ Output: strategy.md                           │
     └───────────────────┬─────────────────────────┘
                         │
                         ▼
     ┌─────────────────────────────────────────────┐
     │              3. WRITER                        │
     │                                               │
     │ - Recibe: strategy.md                         │
     │ - Redacta contenido completo en español       │
     │ - Mantiene voz auténtica del autor            │
     │ - Incluye ejemplos y experiencias reales      │
     │ - Genera contenido largo (base para adaptar)  │
     │                                               │
     │ Output: draft.md                              │
     └───────────────────┬─────────────────────────┘
                         │
                         ▼
     ┌─────────────────────────────────────────────┐
     │              4. ADAPTER                       │
     │                                               │
     │ - Recibe: draft.md                            │
     │ - Genera 3 versiones:                         │
     │                                               │
     │   LinkedIn:                                   │
     │   - Hook en primera línea                     │
     │   - Formato con saltos de línea               │
     │   - Máximo 3000 caracteres                    │
     │   - CTA al final                              │
     │                                               │
     │   Medium:                                     │
     │   - Artículo con subtítulos                   │
     │   - Intro + desarrollo + conclusión           │
     │   - 800-1500 palabras                         │
     │   - Incluye código/diagramas si aplica        │
     │                                               │
     │   Twitter/X:                                  │
     │   - Thread de 3-8 tweets                      │
     │   - Primer tweet como hook                    │
     │   - Cada tweet max 280 chars                  │
     │   - Último tweet con CTA                      │
     │                                               │
     │ Output: adapted-linkedin.md,                  │
     │         adapted-medium.md,                    │
     │         adapted-twitter.md                    │
     └───────────────────┬─────────────────────────┘
                         │
                         ▼
     ┌─────────────────────────────────────────────┐
     │              5. EDITOR                        │
     │                                               │
     │ - Recibe: los 3 archivos adaptados            │
     │ - Revisa tono y consistencia                  │
     │ - Corrige gramática y estilo                  │
     │ - Traduce cada versión a inglés               │
     │ - Genera versiones finales                    │
     │ - Sugiere fecha/hora de publicación           │
     │                                               │
     │ Output: 6 archivos finales + calendar.md      │
     └───────────────────┬─────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────────────┐
│                          OUTPUTS                                     │
│                                                                      │
│  output/                                                             │
│  ├── linkedin/                                                       │
│  │   ├── es/2026-02-15-scaling-teams.md    ← Listo para copiar      │
│  │   └── en/2026-02-15-scaling-teams.md    ← English version        │
│  ├── medium/                                                         │
│  │   ├── es/2026-02-15-scaling-teams.md                              │
│  │   └── en/2026-02-15-scaling-teams.md                              │
│  ├── twitter/                                                        │
│  │   ├── es/2026-02-15-scaling-teams.md                              │
│  │   └── en/2026-02-15-scaling-teams.md                              │
│  └── calendar/                                                       │
│      └── 2026-02-week-07.md                ← Sugerencia de schedule │
│                                                                      │
└─────────────────────────────────────────────────────────────────────┘
```

## Detalle de cada agente

### 1. Researcher

**Propósito:** Encontrar temas relevantes y trending en engineering leadership.

**Fuentes que monitorea:**
- HackerNews (top stories relacionadas con eng management)
- Pragmatic Engineer newsletter
- LeadDev
- InfoQ
- Engineering blogs de empresas (Stripe, Shopify, Netflix, etc.)
- Substack de engineering leaders

**Input:** Comando del usuario o ejecución programada
**Output:** `brief.md` con estructura:
```yaml
---
source: "URL o nombre de la fuente"
topic: "Tema principal"
relevance: high | medium
trending_score: 1-10
suggested_angles: ["ángulo 1", "ángulo 2"]
---
Resumen del tema y por qué es relevante para engineering leaders...
```

### 2. Strategist

**Propósito:** Convertir una idea cruda o brief en una estrategia de contenido.

**Input:** `brief.md` del researcher O archivo de `input/drafts/`
**Output:** `strategy.md` con estructura:
```yaml
---
topic: "Tema"
angle: "El ángulo específico que tomaremos"
target_audience: "Quién específicamente lee esto"
key_message: "El mensaje central en una frase"
cta: "Qué queremos que haga el lector"
tone: "informativo | reflexivo | provocador | tutorial"
hashtags: ["#EngineeringLeadership", "#Scaling"]
keywords: ["scaling teams", "engineering management"]
---
## Estructura propuesta
1. Hook / apertura
2. Problema / contexto
3. Insight / punto de vista
4. Ejemplo / evidencia
5. Takeaway / CTA
```

### 3. Writer

**Propósito:** Redactar el contenido principal en español.

**Input:** `strategy.md` del strategist
**Output:** `draft.md` - Contenido completo en español, formato largo (~1000-2000 palabras)

**Guías de estilo:**
- Voz en primera persona cuando comparte experiencias
- Tono directo, sin rodeos, sin jerga corporativa vacía
- Incluir datos o ejemplos concretos cuando sea posible
- Evitar: "en el mundo actual", "es importante mencionar", frases genéricas
- Preferir: anécdotas reales, números específicos, frameworks accionables

### 4. Adapter

**Propósito:** Transformar el contenido largo en versiones específicas por plataforma.

**Input:** `draft.md` del writer
**Output:** 3 archivos adaptados

**Reglas por plataforma:**

| Plataforma | Formato | Largo | Características |
|-----------|---------|-------|-----------------|
| LinkedIn | Post con saltos de línea | Max 3000 chars | Hook fuerte, emoji moderado, CTA, hashtags |
| Medium | Artículo con H2/H3 | 800-1500 palabras | Subtítulos, intro, código si aplica, conclusión |
| Twitter/X | Thread numerado | 3-8 tweets, 280 chars c/u | Hook viral, thread cohesivo, último tweet CTA |

### 5. Editor

**Propósito:** Pulir contenido y traducir.

**Input:** Los 3 archivos adaptados
**Output:** 6 archivos finales (3 en español + 3 en inglés) + sugerencia de calendario

**Responsabilidades:**
- Consistencia de tono a través de plataformas
- Corrección gramatical y de estilo
- Traducción natural (no literal) a inglés
- Verificar que los hooks funcionen en cada plataforma
- Sugerir mejor día/hora para publicar cada pieza

## Flujos alternativos

### Flujo rápido (solo mejorar borrador)
```
input/drafts/borrador.md → EDITOR → output/
```
Salta strategist, writer y adapter. Útil cuando ya tienes un post listo y solo necesitas pulirlo.

### Flujo de traducción
```
input/drafts/post-en-español.md → EDITOR (modo traducción) → output/en/
```
Solo traduce, no modifica el contenido original.

### Flujo de investigación
```
RESEARCHER → input/trending/
```
Solo genera briefs de temas trending. No produce contenido. Útil para acumular ideas.

## Datos compartidos entre agentes

Los agentes se comunican exclusivamente mediante archivos markdown con frontmatter YAML. Ver directorio `schemas/` para la estructura exacta de cada tipo de archivo.

El directorio `prompts/` contiene los templates de prompts base que cada agente usa internamente. Estos se referencian desde el `CLAUDE.md` de cada agente.
