/**
 * Content Engine - Configuración compartida para Node.js
 * Carga config.yaml y define los agentes programáticamente.
 */

import { readFileSync } from "fs";
import { join, dirname } from "path";
import { fileURLToPath } from "url";
import yaml from "js-yaml";
import dotenv from "dotenv";

// Rutas del proyecto
const __filename = fileURLToPath(import.meta.url);
const __dirname = dirname(__filename);

export const PROJECT_ROOT = join(__dirname, "..");
export const CONFIG_PATH = join(PROJECT_ROOT, "config", "config.yaml");
export const ENV_PATH = join(PROJECT_ROOT, "config", ".env");
export const INPUT_DIR = join(PROJECT_ROOT, "input");
export const OUTPUT_DIR = join(PROJECT_ROOT, "output");
export const PROMPTS_DIR = join(PROJECT_ROOT, "prompts");
export const SCHEMAS_DIR = join(PROJECT_ROOT, "schemas");

// Cargar variables de entorno
dotenv.config({ path: ENV_PATH });

/**
 * Carga la configuración global desde config.yaml
 */
export function loadConfig() {
  const content = readFileSync(CONFIG_PATH, "utf-8");
  return yaml.load(content);
}

/**
 * Carga el prompt de un agente desde prompts/
 */
export function loadPrompt(agentName) {
  const promptFile = join(PROMPTS_DIR, `${agentName}.md`);
  return readFileSync(promptFile, "utf-8");
}

/**
 * Carga un schema desde schemas/
 */
export function loadSchema(schemaName) {
  const schemaFile = join(SCHEMAS_DIR, `${schemaName}.md`);
  return readFileSync(schemaFile, "utf-8");
}

// Orden del pipeline
export const PIPELINE_ORDER = [
  "content-researcher",
  "content-strategist",
  "content-writer",
  "content-adapter",
  "content-editor",
];

// Pipeline sin researcher (para notas propias)
export const PIPELINE_FROM_DRAFT = [
  "content-strategist",
  "content-writer",
  "content-adapter",
  "content-editor",
];
