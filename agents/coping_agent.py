"""应对策略 Agent"""
from agents.base import BaseAgent, AgentContext


class CopingAgent(BaseAgent):
    name = "coping"

    def process(self, context: AgentContext) -> AgentContext:
        if not context.top_category:
            return context

        category = context.top_category["category"]

        # Fetch coping strategies from database
        db = context.get_db()
        strategies = db.get_strategies_by_type(category)

        # Also try searching with broader matching
        if not strategies:
            strategies = db.get_all_strategies()

        context.coping_results = strategies

        return context
