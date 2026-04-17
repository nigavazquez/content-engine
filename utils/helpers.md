# Utilidades compartidas - Content Engine

## Convenciones de nombres de archivos

### Formato estándar
```
YYYY-MM-DD-slug-del-tema.md
```

### Reglas para el slug
- Minúsculas
- Palabras separadas por guiones
- Sin caracteres especiales ni acentos
- Máximo 5 palabras
- Ejemplo: `2026-02-15-scaling-engineering-teams.md`

## Frontmatter estándar

Todos los archivos del pipeline usan frontmatter YAML. Campos comunes:

```yaml
---
type: brief | strategy | draft | adapted | final
title: "Título del contenido"
language: es | en
date_created: YYYY-MM-DD
status: draft | review | ready | published
tags: [tag1, tag2]
---
```

## Estados del contenido

```
new → draft → review → ready → published
 │                        │
 └── discarded            └── archived
```

| Estado | Significado |
|--------|-------------|
| new | Recién creado por researcher |
| draft | En proceso de escritura/adaptación |
| review | Listo para revisión del autor |
| ready | Aprobado, listo para publicar |
| published | Ya publicado en la plataforma |
| discarded | Descartado, no se publicará |
| archived | Publicado y archivado |

## Conteo de caracteres por plataforma

| Plataforma | Límite | Cómo contar |
|-----------|--------|-------------|
| LinkedIn | 3000 chars | Incluye espacios y saltos de línea |
| Medium | 800-1500 palabras | Conteo de palabras del body (sin frontmatter) |
| Twitter/X | 280 chars por tweet | Cada tweet individual, URLs cuentan como 23 chars |

## Estructura de hashtags

### LinkedIn
- Máximo 5 hashtags
- Al final del post
- Mezclar: 2 amplios (#Leadership, #Engineering) + 3 específicos (#ScalingTeams, #DevProductivity)

### Medium
- 5 tags (de la lista de Medium)
- Sin # en Medium, son tags de categoría

### Twitter/X
- No usar hashtags en threads
- Solo si es un tweet individual, máximo 2

## Calendario de publicación

### Orden recomendado de publicación para un mismo contenido:
1. **LinkedIn (español)** - Día 1, horario de oficina
2. **Medium (español)** - Día 1 o 2
3. **Twitter (español)** - Día 1 o 2
4. **LinkedIn (inglés)** - Día 3-4
5. **Medium (inglés)** - Día 3-4
6. **Twitter (inglés)** - Día 3-4

### Notas
- No publicar español e inglés el mismo día en la misma plataforma
- LinkedIn performa mejor martes a jueves 8-10am
- Twitter puede funcionar cualquier día
- Medium performa bien los fines de semana también
