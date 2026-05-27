"""心理学分析 Agent"""
from agents.base import BaseAgent, AgentContext
from knowledge.psychological import get_by_pattern, get_all


class PsychologyAgent(BaseAgent):
    name = "psychology"

    def process(self, context: AgentContext) -> AgentContext:
        if not context.top_category:
            return context

        category = context.top_category["category"]
        theories = get_by_pattern(category)

        if not theories:
            context.psychology_results = get_all()[:3]
        else:
            context.psychology_results = theories

        return context
