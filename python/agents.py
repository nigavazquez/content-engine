"""
Content Engine - Definición de agentes para el Claude Agent SDK (Python)
Cada agente se define programáticamente con su prompt, tools y modelo.
"""

from claude_agent_sdk import AgentDefinition

from config import PROJECT_ROOT, load_prompt, load_schema


def _build_system_prompt(agent_name: str) -> str:
    """Construye el system prompt completo para un agente, incluyendo schemas relevantes."""

    prompts = {
        "content-researcher": {
            "prompt_files": ["researcher"],
            "schemas": ["brief"],
            "extra": "",
        },
        "content-strategist": {
            "prompt_files": ["strategist"],
            "schemas": ["strategy"],
            "extra": "",
        },
        "content-writer": {
            "prompt_files": ["writer"],
            "schemas": ["draft"],
            "extra": "",
        },
        "content-adapter": {
            "prompt_files": ["adapter-linkedin", "adapter-medium", "adapter-twitter"],
            "schemas": ["adapted-content"],
            "extra": "",
        },
        "content-editor": {
            "prompt_files": ["editor"],
            "schemas": ["final-content"],
            "extra": "",
        },
    }

    config = prompts[agent_name]
    parts = []

    # Agregar prompts
    for pf in config["prompt_files"]:
        parts.append(load_prompt(pf))

    # Agregar schemas relevantes
    for schema in config["schemas"]:
        parts.append(f"\n## Schema de output: {schema}\n")
        parts.append(load_schema(schema))

    # Agregar contexto del proyecto
    parts.append(f"\n## Directorio del proyecto\n{PROJECT_ROOT}\n")

    return "\n\n---\n\n".join(parts)


def get_agent_definitions() -> dict[str, AgentDefinition]:
    """Retorna las definiciones de todos los agentes para usar con el SDK."""
    return {
        "content-researcher": AgentDefinition(
            description="Busca trending topics y contenido relevante en engineering leadership",
            prompt=_build_system_prompt("content-researcher"),
            tools=["Read", "Write", "Glob", "Grep", "WebSearch", "WebFetch"],
            model="sonnet",
        ),
        "content-strategist": AgentDefinition(
            description="Convierte ideas o briefs en estrategias editoriales claras",
            prompt=_build_system_prompt("content-strategist"),
            tools=["Read", "Write", "Glob", "Grep"],
            model="sonnet",
        ),
        "content-writer": AgentDefinition(
            description="Redacta contenido de engineering leadership en español",
            prompt=_build_system_prompt("content-writer"),
            tools=["Read", "Write", "Glob", "Grep"],
            model="sonnet",
        ),
        "content-adapter": AgentDefinition(
            description="Adapta contenido a LinkedIn, Medium y Twitter/X",
            prompt=_build_system_prompt("content-adapter"),
            tools=["Read", "Write", "Glob", "Grep"],
            model="sonnet",
        ),
        "content-editor": AgentDefinition(
            description="Pule, revisa tono/gramática, traduce a inglés",
            prompt=_build_system_prompt("content-editor"),
            tools=["Read", "Write", "Glob", "Grep"],
            model="sonnet",
        ),
    }
