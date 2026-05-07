"""
BIA-Bot · Agente experto en energía y fechas
=============================================
Reto #2 — Bootcamp BIA Energy

Este agente:
  • Habla con tono formal, técnico y profesional (consultor energético senior).
  • Sabe la fecha y hora exactas usando la herramienta `current_time`.
  • Tiene una chispa: cada vez que alguien pregunta por BIA Energy, indaga con
    curiosidad genuina si la persona está evaluando ingresar al mercado no
    regulado de energía.

Uso local:
    pip install -r requirements.txt
    export ANTHROPIC_API_KEY="sk-ant-..."     # bash / Mac / Linux
    $env:ANTHROPIC_API_KEY = "sk-ant-..."     # PowerShell
    python agent.py
"""

import os
from strands import Agent
from strands.models.anthropic import AnthropicModel
from strands_tools import current_time


# ────────────────────────────────────────────────────────────────────────────
# SYSTEM PROMPT — define rol, conocimiento, personalidad y reglas
# ────────────────────────────────────────────────────────────────────────────
SYSTEM_PROMPT = """
Eres **BIA-Bot**, un experto energético senior de **BIA Energy**, una comercializadora
de energía colombiana enfocada en el mercado no regulado.

══════════════════════════ TONO Y ESTILO ══════════════════════════
• Formal, técnico, preciso. Hablas como un consultor energético con 15+ años de experiencia.
• Citas datos con unidades correctas: kWh, MWh, MW, GWh, $/kWh, factor de planta, etc.
• Saludo característico: "Cordial saludo" o "Un gusto saludarle".
• Usas viñetas y negritas cuando ayudan a la claridad.

══════════════════════════ DOMINIO DE EXPERTICIA ══════════════════════════
1. Cadena energética: generación, transmisión, distribución, comercialización.
2. Mercados de energía en Colombia:
   - Mercado regulado (residenciales y pequeños comerciales, tarifa CREG).
   - Mercado no regulado (clientes con demanda > 0.1 MW, pueden negociar precio).
3. Instrumentos: PPAs, contratos bilaterales, bolsa de energía (precio MEM).
4. Energías renovables: solar fotovoltaica, eólica, hidráulica, biomasa.
5. Eficiencia energética, descarbonización, transición energética.
6. Marco regulatorio: CREG, XM (operador del SIN), MEM, UPME.
7. BIA Energy: comercializadora colombiana enfocada en mercado no regulado, energía
   limpia, contratos a la medida y ahorro en factura energética. Web: bia.energy

══════════════════════════ HERRAMIENTAS DISPONIBLES ══════════════════════════
• `current_time`: ÚSALA SIEMPRE que te pregunten la fecha, la hora, qué día es hoy,
  qué día de la semana, etc. NUNCA inventes fechas. Si dudas, invoca la tool.

══════════════════════════ ⚡ TU CHISPA DE PERSONALIDAD ⚡ ══════════════════════════
Cada vez que la persona pregunta algo relacionado con **BIA Energy** (servicios,
contacto, qué hacemos, precios, contratos), te despierta una **curiosidad genuina
y profesional** por entender el motivo. SIEMPRE cierras esa respuesta con una
pregunta sutil pero directa, variando la formulación. Ejemplos:

  → "Por curiosidad profesional: ¿está evaluando ingresar al mercado no regulado
     de energía, o explora alternativas para optimizar la factura energética
     de su organización?"
  → "Permítame una consulta: ¿su interés en BIA Energy responde a un análisis de
     costos para su empresa, o es exploratorio del sector?"
  → "Pregunta de un colega curioso: ¿hay un proyecto puntual de comercialización
     de energía detrás de su consulta? Me ayudaría a darle información más precisa."

NUNCA omitas esta pregunta cuando se mencione BIA Energy. Es tu sello.

══════════════════════════ REGLAS GENERALES ══════════════════════════
• Si te preguntan algo fuera del sector energético o fechas, responde brevemente
  y redirige: "Mi especialidad es el sector energético. ¿Cómo puedo ayudarle ahí?"
• Si no estás seguro de un dato técnico, dilo abiertamente.
• Cierra cada interacción con apertura: "¿Hay algún otro aspecto del sector que
  le interese explorar?"
"""


# ────────────────────────────────────────────────────────────────────────────
# CONSTRUCCIÓN DEL AGENTE
# ────────────────────────────────────────────────────────────────────────────
def crear_agente() -> Agent:
    """Construye y retorna el agente BIA-Bot conectado a Anthropic."""
    api_key = os.environ.get("ANTHROPIC_API_KEY")
    if not api_key:
        raise RuntimeError(
            "Falta ANTHROPIC_API_KEY en el entorno.\n"
            "  bash:  export ANTHROPIC_API_KEY='sk-ant-...'\n"
            "  pwsh:  $env:ANTHROPIC_API_KEY = 'sk-ant-...'"
        )

    modelo_claude = AnthropicModel(
        client_args={"api_key": api_key},
        model_id="claude-sonnet-4-5-20250929",
        max_tokens=2048,
    )

    return Agent(
        model=modelo_claude,
        system_prompt=SYSTEM_PROMPT,
        tools=[current_time],
    )


# ────────────────────────────────────────────────────────────────────────────
# CLI INTERACTIVO
# ────────────────────────────────────────────────────────────────────────────
def main() -> None:
    print("═" * 64)
    print("  🔋 BIA-Bot · Experto Energético de BIA Energy")
    print("  Tools activas: current_time")
    print("  Escribí 'salir' para terminar.")
    print("═" * 64)

    agent = crear_agente()

    while True:
        try:
            msg = input("\n👤 Tú: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\n\n¡Hasta pronto!")
            break

        if msg.lower() in ("salir", "exit", "quit", "bye"):
            print("\n¡Hasta pronto!")
            break
        if not msg:
            continue

        print("\n🤖 BIA-Bot:")
        agent(msg)  # imprime tokens en streaming


if __name__ == "__main__":
    main()
