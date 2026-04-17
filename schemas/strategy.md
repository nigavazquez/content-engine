# Schema: Strategy (Output del Strategist)

Archivo generado por el agente **strategist**. Define la estrategia editorial para un contenido específico.

## Formato

```markdown
---
type: strategy
topic: "Tema del contenido"
angle: "El ángulo específico que tomaremos"
angle_type: contrarian | framework | story | lesson-learned | data-driven | curated
target_audience: "Engineering managers en empresas de 50-200 personas"
key_message: "El mensaje central en una frase"
cta: "Qué queremos que haga el lector"
tone: informativo | reflexivo | provocador | tutorial
source_input: "path/al/input/original.md"
hashtags:
  - "#EngineeringLeadership"
  - "#Scaling"
keywords:
  - "scaling teams"
  - "engineering management"
date_created: 2026-02-15
status: draft | approved
---

## Ángulo editorial

[1-2 párrafos explicando el ángulo elegido y por qué funciona]

## Audiencia target

- **Quién:** [Perfil específico del lector ideal]
- **Problema que tiene:** [Qué problema resuelve este contenido]
- **Nivel:** [Junior manager / Senior manager / Director / VP]

## Estructura propuesta

1. **Hook / Apertura:** [Descripción del hook. Ej: "Empezar con el dato de que el 60% de los managers..."]
2. **Contexto / Problema:** [Qué problema se plantea]
3. **Insight / Punto de vista:** [El core del contenido]
4. **Ejemplo / Evidencia:** [Qué ejemplo o dato concreto usar]
5. **Takeaway / CTA:** [Cómo cerrar y qué acción pedimos]

## Puntos clave a incluir

- [Punto 1]
- [Punto 2]
- [Punto 3]

## Puntos a evitar

- [Qué NO decir o enfocar]
- [Temas tangenciales que distraen]
```

## Ubicación
- El strategist genera este archivo como output
- El writer lo consume como input principal
