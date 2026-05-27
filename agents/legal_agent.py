"""法律建议 Agent"""
from agents.base import BaseAgent, AgentContext
from knowledge.legal_references import get_laws, EVIDENCE_GUIDE


class LegalAgent(BaseAgent):
    name = "legal"

    def process(self, context: AgentContext) -> AgentContext:
        if not context.top_category:
            return context

        category = context.top_category["category"]
        laws = get_laws(category) if category else []

        context.legal_results = laws if laws else []
        context.evidence_guide = EVIDENCE_GUIDE

        return context
