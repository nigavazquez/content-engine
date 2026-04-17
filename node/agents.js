/**
 * Content Engine - Definición de agentes para el Claude Agent SDK (Node.js)
 * Cada agente se define programáticamente con su prompt, tools y modelo.
 */

import { loadPrompt, loadSchema, PROJECT_ROOT } from "./config.js";

/**
 * Construye el system prompt completo para un agente
 */
function buildSystemPrompt(agentName) {
  const configs = {
    "content-researcher": {
      promptFiles: ["researcher"],
      schemas: ["brief"],
    },
    "content-strategist": {
      promptFiles: ["strategist"],
      schemas: ["strategy"],
    },
    "content-writer": {
      promptFiles: ["writer"],
      schemas: ["draft"],
    },
    "content-adapter": {
      promptFiles: ["adapter-linkedin", "adapter-medium", "adapter-twitter"],
      schemas: ["adapted-content"],
    },
    "content-editor": {
      promptFiles: ["editor"],
      schemas: ["final-content"],
    },
  };

  const config = configs[agentName];
  const parts = [];

  // Agregar prompts
  for (const pf of config.promptFiles) {
    parts.push(loadPrompt(pf));
  }

  // Agregar schemas
  for (const schema of config.schemas) {
    parts.push(`\n## Schema de output: ${schema}\n`);
    parts.push(loadSchema(schema));
  }

  // Contexto del proyecto
  parts.push(`\n## Directorio del proyecto\n${PROJECT_ROOT}\n`);

  return parts.join("\n\n---\n\n");
}

/**
 * Retorna las definiciones de todos los agentes para usar con el SDK
 */
export function getAgentDefinitions() {
  return {
    "content-researcher": {
      description:
        "Busca trending topics y contenido relevante en engineering leadership",
      prompt: buildSystemPrompt("content-researcher"),
      tools: ["Read", "Write", "Glob", "Grep", "WebSearch", "WebFetch"],
      model: "sonnet",
    },
    "content-strategist": {
      description:
        "Convierte ideas o briefs en estrategias editoriales claras",
      prompt: buildSystemPrompt("content-strategist"),
      tools: ["Read", "Write", "Glob", "Grep"],
      model: "sonnet",
    },
    "content-writer": {
      description:
        "Redacta contenido de engineering leadership en español",
      prompt: buildSystemPrompt("content-writer"),
      tools: ["Read", "Write", "Glob", "Grep"],
      model: "sonnet",
    },
    "content-adapter": {
      description: "Adapta contenido a LinkedIn, Medium y Twitter/X",
      prompt: buildSystemPrompt("content-adapter"),
      tools: ["Read", "Write", "Glob", "Grep"],
      model: "sonnet",
    },
    "content-editor": {
      description: "Pule, revisa tono/gramática, traduce a inglés",
      prompt: buildSystemPrompt("content-editor"),
      tools: ["Read", "Write", "Glob", "Grep"],
      model: "sonnet",
    },
  };
}
