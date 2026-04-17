/**
 * Content Engine - Pipeline de orquestación (Node.js)
 *
 * Ejecuta el pipeline completo o agentes individuales usando el Claude Agent SDK.
 *
 * Uso:
 *   # Pipeline completo desde una idea
 *   node pipeline.js --flow draft --input input/drafts/mi-idea.md
 *
 *   # Solo buscar trending topics
 *   node pipeline.js --flow research
 *
 *   # Solo mejorar un borrador
 *   node pipeline.js --flow improve --input input/drafts/mi-borrador.md
 *
 *   # Solo traducir
 *   node pipeline.js --flow translate --input input/drafts/post-final-es.md
 *
 *   # Ejecutar un agente individual
 *   node pipeline.js --agent content-researcher --prompt "Busca trending topics"
 *
 *   # Con npm scripts
 *   npm run research
 *   npm run draft -- input/drafts/mi-idea.md
 */

import { parseArgs } from "node:util";
import { query } from "@anthropic-ai/claude-agent-sdk";
import { getAgentDefinitions } from "./agents.js";
import { PROJECT_ROOT, PIPELINE_FROM_DRAFT } from "./config.js";

// ─────────────────────────────────────────────
// Ejecutar un agente individual
// ─────────────────────────────────────────────
async function runAgent(agentName, prompt) {
  const agents = getAgentDefinitions();

  console.log(`\n${"=".repeat(60)}`);
  console.log(`  Ejecutando: ${agentName}`);
  console.log(`  Prompt: ${prompt.slice(0, 80)}...`);
  console.log(`${"=".repeat(60)}\n`);

  for await (const message of query({
    prompt: `Usa el subagent ${agentName}: ${prompt}`,
    options: {
      allowedTools: [
        "Read",
        "Write",
        "Glob",
        "Grep",
        "WebSearch",
        "WebFetch",
        "Task",
      ],
      agents,
      cwd: PROJECT_ROOT,
      permissionMode: "acceptEdits",
    },
  })) {
    // Log de texto del asistente
    if (message.type === "assistant" && message.message?.content) {
      for (const block of message.message.content) {
        if ("text" in block) {
          console.log(block.text);
        }
      }
    }

    // Resultado final
    if (message.type === "result") {
      console.log(`\n✅ ${agentName} completado`);
      if (message.total_cost_usd) {
        console.log(`   Costo: $${message.total_cost_usd.toFixed(4)}`);
      }
    }
  }
}

// ─────────────────────────────────────────────
// Flujos predefinidos
// ─────────────────────────────────────────────
async function flowResearch() {
  await runAgent(
    "content-researcher",
    "Busca trending topics de esta semana en engineering leadership. " +
      "Guarda los briefs en input/trending/"
  );
}

async function flowFromDraft(inputPath) {
  const prompts = {
    "content-strategist": `Analiza y crea estrategia para el draft en ${inputPath}`,
    "content-writer":
      "Redacta el contenido basado en la estrategia generada por el strategist",
    "content-adapter":
      "Adapta el contenido generado por el writer a LinkedIn, Medium y Twitter/X",
    "content-editor":
      "Revisa, pule y traduce a inglés el contenido adaptado. Genera calendario.",
  };

  for (const agentName of PIPELINE_FROM_DRAFT) {
    await runAgent(agentName, prompts[agentName]);
  }

  console.log(`\n${"=".repeat(60)}`);
  console.log("  ✅ Pipeline completo. Revisa output/");
  console.log(`${"=".repeat(60)}`);
}

async function flowFull() {
  await flowResearch();

  const prompts = {
    "content-strategist":
      "Analiza el brief más reciente en input/trending/ y crea una estrategia",
    "content-writer": "Redacta el contenido basado en la estrategia generada",
    "content-adapter": "Adapta el contenido a LinkedIn, Medium y Twitter/X",
    "content-editor": "Revisa, pule y traduce a inglés. Genera calendario.",
  };

  for (const agentName of PIPELINE_FROM_DRAFT) {
    await runAgent(agentName, prompts[agentName]);
  }

  console.log(`\n${"=".repeat(60)}`);
  console.log("  ✅ Pipeline completo. Revisa output/");
  console.log(`${"=".repeat(60)}`);
}

async function flowImprove(inputPath) {
  await runAgent(
    "content-editor",
    `Mejora la redacción y tono de ${inputPath}. ` +
      "No cambies el mensaje, solo mejora estilo y gramática."
  );
}

async function flowTranslate(inputPath) {
  await runAgent(
    "content-editor",
    `Traduce ${inputPath} a inglés de forma natural (no literal). ` +
      "Mantén el tono y estilo del original."
  );
}

// ─────────────────────────────────────────────
// CLI
// ─────────────────────────────────────────────
function printHelp() {
  console.log(`
Content Engine - Pipeline de contenido para engineering leadership

Flujos:
  --flow research                              Busca trending topics
  --flow draft    --input <path>               Pipeline desde nota propia
  --flow full                                  Pipeline completo con research
  --flow improve  --input <path>               Mejora un borrador existente
  --flow translate --input <path>              Traduce a inglés

Agente individual:
  --agent <nombre> --prompt "instrucción"

Ejemplos:
  node pipeline.js --flow draft --input input/drafts/mi-idea.md
  node pipeline.js --flow research
  node pipeline.js --agent content-writer --prompt "Redacta sobre scaling teams"
  `);
}

async function main() {
  const { values } = parseArgs({
    options: {
      flow: { type: "string" },
      input: { type: "string" },
      agent: { type: "string" },
      prompt: { type: "string" },
      help: { type: "boolean", short: "h" },
    },
  });

  if (values.help || (!values.flow && !values.agent)) {
    printHelp();
    process.exit(0);
  }

  // Validaciones
  if (values.agent && !values.prompt) {
    console.error("Error: --agent requiere --prompt");
    process.exit(1);
  }

  if (["draft", "improve", "translate"].includes(values.flow) && !values.input) {
    console.error(`Error: --flow ${values.flow} requiere --input`);
    process.exit(1);
  }

  // Ejecutar
  if (values.agent) {
    await runAgent(values.agent, values.prompt);
  } else {
    switch (values.flow) {
      case "research":
        await flowResearch();
        break;
      case "draft":
        await flowFromDraft(values.input);
        break;
      case "full":
        await flowFull();
        break;
      case "improve":
        await flowImprove(values.input);
        break;
      case "translate":
        await flowTranslate(values.input);
        break;
      default:
        console.error(`Flujo desconocido: ${values.flow}`);
        printHelp();
        process.exit(1);
    }
  }
}

main().catch((err) => {
  console.error("Error:", err.message);
  process.exit(1);
});
