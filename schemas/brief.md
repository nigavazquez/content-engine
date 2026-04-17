# Schema: Brief (Output del Researcher)

Archivo generado por el agente **researcher**. Contiene un tema trending con contexto y ángulos sugeridos.

## Formato

```markdown
---
type: brief
source_url: "https://..."
source_name: "Nombre de la fuente"
topic: "Tema principal identificado"
relevance: high | medium
trending_score: 8  # 1-10
date_found: 2026-02-15
suggested_angles:
  - "Ángulo 1: perspectiva desde engineering management"
  - "Ángulo 2: cómo afecta a equipos distribuidos"
tags: [scaling, engineering-culture]
status: new | used | discarded
---

## Resumen

[2-3 párrafos resumiendo el tema, la fuente y el contexto]

## Por qué es relevante

[1-2 párrafos explicando por qué un VP/Director of Engineering debería opinar sobre esto]

## Datos clave

- [Dato o estadística relevante 1]
- [Dato o estadística relevante 2]
- [Cita relevante si existe]

## Ángulos posibles para contenido

1. **[Nombre del ángulo]:** [Descripción breve de cómo abordar el tema]
2. **[Nombre del ángulo]:** [Descripción breve]
3. **[Nombre del ángulo]:** [Descripción breve]
```

## Ubicación
- Archivo: `input/trending/YYYY-MM-DD-slug-del-tema.md`
- El researcher genera estos archivos automáticamente
- El strategist los consume como input
