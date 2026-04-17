# Schema: Final Content (Output del Editor)

Archivos finales generados por el agente **editor**. Listos para copiar y publicar.

## Formato

```markdown
---
type: final
title: "Título del post"
platform: linkedin | medium | twitter
language: es | en
original: "path/al/adapted-content.md"  # si es traducción
status: ready
date_created: 2026-02-15
suggested_publish_date: 2026-02-18
suggested_publish_time: "08:00"
suggested_publish_timezone: "America/Argentina/Buenos_Aires"
tags: [engineering-leadership, scaling]
---

[Contenido final listo para copiar y pegar en la plataforma]
```

## Archivos generados por contenido

Para cada pieza de contenido procesada, el editor genera:

```
output/
├── linkedin/
│   ├── es/YYYY-MM-DD-slug.md    ← Post LinkedIn en español
│   └── en/YYYY-MM-DD-slug.md    ← Post LinkedIn en inglés
├── medium/
│   ├── es/YYYY-MM-DD-slug.md    ← Artículo Medium en español
│   └── en/YYYY-MM-DD-slug.md    ← Artículo Medium en inglés
├── twitter/
│   ├── es/YYYY-MM-DD-slug.md    ← Thread Twitter en español
│   └── en/YYYY-MM-DD-slug.md    ← Thread Twitter en inglés
└── calendar/
    └── YYYY-MM-week-NN.md       ← Sugerencia de programación
```

## Formato del calendario

```markdown
---
type: calendar
week: "2026-W07"
---

## Semana del 15 al 21 de febrero 2026

| Día | Hora | Plataforma | Contenido | Idioma |
|-----|------|-----------|-----------|--------|
| Mar 18 | 08:00 | LinkedIn | scaling-teams | es |
| Mar 18 | 14:00 | Medium | scaling-teams | es |
| Mié 19 | 09:00 | Twitter | scaling-teams | es |
| Jue 20 | 08:00 | LinkedIn | scaling-teams | en |
| Jue 20 | 14:00 | Medium | scaling-teams | en |
| Vie 21 | 09:00 | Twitter | scaling-teams | en |

### Notas
- Publicar español primero, inglés 2-3 días después
- LinkedIn y Medium en horarios de oficina
- Twitter puede ser más flexible
```
