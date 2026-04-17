"""
Content Engine - Configuración compartida para Python
Carga config.yaml y define los agentes programáticamente.
"""

import os
from pathlib import Path

import yaml
from dotenv import load_dotenv

# Rutas del proyecto
PROJECT_ROOT = Path(__file__).parent.parent
CONFIG_PATH = PROJECT_ROOT / "config" / "config.yaml"
ENV_PATH = PROJECT_ROOT / "config" / ".env"
INPUT_DIR = PROJECT_ROOT / "input"
OUTPUT_DIR = PROJECT_ROOT / "output"
PROMPTS_DIR = PROJECT_ROOT / "prompts"
SCHEMAS_DIR = PROJECT_ROOT / "schemas"

# Cargar variables de entorno
load_dotenv(ENV_PATH)


def load_config() -> dict:
    """Carga la configuración global desde config.yaml"""
    with open(CONFIG_PATH, "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def load_prompt(agent_name: str) -> str:
    """Carga el prompt de un agente desde prompts/"""
    prompt_file = PROMPTS_DIR / f"{agent_name}.md"
    if not prompt_file.exists():
        raise FileNotFoundError(f"Prompt no encontrado: {prompt_file}")
    return prompt_file.read_text(encoding="utf-8")


def load_schema(schema_name: str) -> str:
    """Carga un schema desde schemas/"""
    schema_file = SCHEMAS_DIR / f"{schema_name}.md"
    if not schema_file.exists():
        raise FileNotFoundError(f"Schema no encontrado: {schema_file}")
    return schema_file.read_text(encoding="utf-8")


# Definición de agentes con sus tools y prompts
AGENTS = {
    "content-researcher": {
        "description": "Busca trending topics y contenido relevante en engineering leadership",
        "tools": ["Read", "Write", "Glob", "Grep", "WebSearch", "WebFetch"],
        "model": "sonnet",
        "prompt_file": "researcher",
    },
    "content-strategist": {
        "description": "Convierte ideas, briefs o borradores en estrategias editoriales claras",
        "tools": ["Read", "Write", "Glob", "Grep"],
        "model": "sonnet",
        "prompt_file": "strategist",
    },
    "content-writer": {
        "description": "Redacta contenido de engineering leadership en español con voz auténtica",
        "tools": ["Read", "Write", "Glob", "Grep"],
        "model": "sonnet",
        "prompt_file": "writer",
    },
    "content-adapter": {
        "description": "Adapta contenido a LinkedIn, Medium y Twitter/X con formato específico",
        "tools": ["Read", "Write", "Glob", "Grep"],
        "model": "sonnet",
        "prompt_file": "adapter-linkedin",  # El agente lee los 3 prompts de adapter
    },
    "content-editor": {
        "description": "Pule contenido, revisa tono/gramática, traduce a inglés y sugiere calendario",
        "tools": ["Read", "Write", "Glob", "Grep"],
        "model": "sonnet",
        "prompt_file": "editor",
    },
}

# Orden del pipeline
PIPELINE_ORDER = [
    "content-researcher",
    "content-strategist",
    "content-writer",
    "content-adapter",
    "content-editor",
]

# Pipeline sin researcher (para notas propias)
PIPELINE_FROM_DRAFT = [
    "content-strategist",
    "content-writer",
    "content-adapter",
    "content-editor",
]
