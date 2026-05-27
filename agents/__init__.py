"""Agent registry"""
from agents.base import BaseAgent, AgentContext
from agents.analysis_agent import AnalysisAgent
from agents.psychology_agent import PsychologyAgent
from agents.legal_agent import LegalAgent
from agents.coping_agent import CopingAgent
from agents.stress_agent import StressAgent
from agents.simulation_agent import SimulationAgent

AGENTS = {
    "analysis": AnalysisAgent(),
    "psychology": PsychologyAgent(),
    "legal": LegalAgent(),
    "coping": CopingAgent(),
    "stress": StressAgent(),
    "simulation": SimulationAgent(),
}


def run_analysis(context: AgentContext) -> AgentContext:
    """Run the full analysis pipeline (analysis + psychology + legal + coping + stress)"""
    pipeline = ["analysis", "psychology", "legal", "coping", "stress"]
    for name in pipeline:
        agent = AGENTS.get(name)
        if agent:
            context = agent.process(context)
    return context
