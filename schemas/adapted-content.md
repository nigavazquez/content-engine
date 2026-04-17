# Schema: Adapted Content (Output del Adapter)

Archivos generados por el agente **adapter**. Contenido adaptado a cada plataforma.

## Formato - LinkedIn

```markdown
---
type: adapted
platform: linkedin
language: es
char_count: 2500
source_draft: "path/a/draft.md"
date_created: 2026-02-15
status: draft
hashtags:
  - "#EngineeringLeadership"
  - "#Scaling"
---

[Hook - primera línea visible]

[Contenido del post con saltos de línea]

[CTA]

#Hashtag1 #Hashtag2 #Hashtag3
```

## Formato - Medium

```markdown
---
type: adapted
platform: medium
language: es
word_count: 1000
source_draft: "path/a/draft.md"
date_created: 2026-02-15
status: draft
meta_description: "Descripción SEO de 155 caracteres"
suggested_tags:
  - "Engineering Management"
  - "Leadership"
---

# Título del artículo

Subtítulo descriptivo

---

[Contenido con H2, H3, listas, code blocks si aplica]

---

*[Bio del autor]*
```

## Formato - Twitter/X

```markdown
---
type: adapted
platform: twitter
language: es
tweet_count: 5
source_draft: "path/a/draft.md"
date_created: 2026-02-15
status: draft
---

**Tweet 1/5:**
[Contenido del tweet - max 280 chars] 🧵

**Tweet 2/5:**
[Contenido]

**Tweet 3/5:**
[Contenido]

**Tweet 4/5:**
[Contenido]

**Tweet 5/5:**
[CTA y cierre]
```

## Ubicación
- El adapter genera 3 archivos por cada draft procesado
- Los archivos quedan disponibles para el editor
