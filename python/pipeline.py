"""
Content Engine - Pipeline de orquestación (Python)

Ejecuta el pipeline completo o agentes individuales usando el Claude Agent SDK.

Uso:
    # Pipeline completo desde una idea
    python pipeline.py --flow draft --input input/drafts/mi-idea.md

    # Solo buscar trending topics
    python pipeline.py --flow research

    # Solo mejorar un borrador
    python pipeline.py --flow improve --input input/drafts/mi-borrador.md

    # Solo traducir
    python pipeline.py --flow translate --input input/drafts/post-final-es.md

    # Ejecutar un agente individual
    python pipeline.py --agent content-researcher --prompt "Busca trending topics de esta semana"
"""

import argparse
import asyncio
import sys
from datetime import datetime

from claude_agent_sdk import (
    AssistantMessage,
    ClaudeAgentOptions,
    ResultMessage,
    query,
)

from agents import get_agent_definitions
from config import PIPELINE_FROM_DRAFT, PIPELINE_ORDER, PROJECT_ROOT


# ─────────────────────────────────────────────
# Ejecutar un agente individual
# ─────────────────────────────────────────────
async def run_agent(agent_name: str, prompt: str) -> None:
    """Ejecuta un subagent individual."""
    agents = get_agent_definitions()

    print(f"\n{'='*60}")
    print(f"  Ejecutando: {agent_name}")
    print(f"  Prompt: {prompt[:80]}...")
    print(f"{'='*60}\n")

    async for message in query(
        prompt=f"Usa el subagent {agent_name}: {prompt}",
        options=ClaudeAgentOptions(
            allowed_tools=["Read", "Write", "Glob", "Grep", "WebSearch", "WebFetch", "Task"],
            agents=agents,
            cwd=str(PROJECT_ROOT),
            permission_mode="acceptEdits",
        ),
    ):
        if isinstance(message, AssistantMessage):
            for block in message.content:
                if hasattr(block, "text"):
                    print(block.text)
        elif isinstance(message, ResultMessage):
            print(f"\n✅ {agent_name} completado")
            if hasattr(message, "total_cost_usd"):
                print(f"   Costo: ${message.total_cost_usd:.4f}")


# ─────────────────────────────────────────────
# Flujos predefinidos
# ─────────────────────────────────────────────
async def flow_research() -> None:
    """Flujo: buscar trending topics."""
    await run_agent(
        "content-researcher",
        "Busca trending topics de esta semana en engineering leadership. "
        "Guarda los briefs en input/trending/",
    )


async def flow_from_draft(input_path: str) -> None:
    """Flujo completo: nota propia → strategist → writer → adapter → editor."""
    prompts = {
        "content-strategist": f"Analiza y crea estrategia para el draft en {input_path}",
        "content-writer": "Redacta el contenido basado en la estrategia generada por el strategist",
        "content-adapter": "Adapta el contenido generado por el writer a LinkedIn, Medium y Twitter/X",
        "content-editor": "Revisa, pule y traduce a inglés el contenido adaptado. Genera calendario de publicación.",
    }

    for agent_name in PIPELINE_FROM_DRAFT:
        await run_agent(agent_name, prompts[agent_name])

    print(f"\n{'='*60}")
    print(f"  ✅ Pipeline completo. Revisa output/")
    print(f"{'='*60}")


async def flow_full(input_path: str | None = None) -> None:
    """Flujo completo: research → strategist → writer → adapter → editor."""
    await flow_research()
    # Después de research, continúa con el pipeline desde el brief más reciente
    prompts = {
        "content-strategist": "Analiza el brief más reciente en input/trending/ y crea una estrategia",
        "content-writer": "Redacta el contenido basado en la estrategia generada",
        "content-adapter": "Adapta el contenido a LinkedIn, Medium y Twitter/X",
        "content-editor": "Revisa, pule y traduce a inglés. Genera calendario.",
    }

    for agent_name in PIPELINE_FROM_DRAFT:
        await run_agent(agent_name, prompts[agent_name])

    print(f"\n{'='*60}")
    print(f"  ✅ Pipeline completo. Revisa output/")
    print(f"{'='*60}")


async def flow_improve(input_path: str) -> None:
    """Flujo rápido: mejorar un borrador existente."""
    await run_agent(
        "content-editor",
        f"Mejora la redacción y tono de {input_path}. "
        "No cambies el mensaje, solo mejora estilo y gramática.",
    )


async def flow_translate(input_path: str) -> None:
    """Flujo rápido: solo traducir a inglés."""
    await run_agent(
        "content-editor",
        f"Traduce {input_path} a inglés de forma natural (no literal). "
        "Mantén el tono y estilo del original.",
    )


# ─────────────────────────────────────────────
# CLI
# ─────────────────────────────────────────────
def main():
    parser = argparse.ArgumentParser(
        description="Content Engine - Pipeline de contenido para engineering leadership",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Flujos disponibles:
  research    Busca trending topics en engineering leadership
  draft       Pipeline completo desde una nota propia
  full        Pipeline completo incluyendo research
  improve     Mejora un borrador existente (tono, redacción)
  translate   Traduce un contenido a inglés

Ejemplos:
  python pipeline.py --flow draft --input input/drafts/mi-idea.md
  python pipeline.py --flow research
  python pipeline.py --flow improve --input input/drafts/borrador.md
  python pipeline.py --agent content-writer --prompt "Redacta sobre scaling teams"
        """,
    )

    parser.add_argument(
        "--flow",
        choices=["research", "draft", "full", "improve", "translate"],
        help="Flujo predefinido a ejecutar",
    )
    parser.add_argument(
        "--input",
        type=str,
        help="Path al archivo de input (relativo a la raíz del proyecto)",
    )
    parser.add_argument(
        "--agent",
        type=str,
        help="Nombre del agente a ejecutar individualmente",
    )
    parser.add_argument(
        "--prompt",
        type=str,
        help="Prompt para el agente individual",
    )

    args = parser.parse_args()

    # Validaciones
    if not args.flow and not args.agent:
        parser.print_help()
        sys.exit(1)

    if args.agent and not args.prompt:
        print("Error: --agent requiere --prompt")
        sys.exit(1)

    if args.flow in ("draft", "improve", "translate") and not args.input:
        print(f"Error: --flow {args.flow} requiere --input")
        sys.exit(1)

    # Ejecutar
    if args.agent:
        asyncio.run(run_agent(args.agent, args.prompt))
    elif args.flow == "research":
        asyncio.run(flow_research())
    elif args.flow == "draft":
        asyncio.run(flow_from_draft(args.input))
    elif args.flow == "full":
        asyncio.run(flow_full(args.input))
    elif args.flow == "improve":
        asyncio.run(flow_improve(args.input))
    elif args.flow == "translate":
        asyncio.run(flow_translate(args.input))


if __name__ == "__main__":
    main()
