"""话术分析 Agent"""
from agents.base import BaseAgent, AgentContext
from knowledge.patterns import classify_text, get_top_category


class AnalysisAgent(BaseAgent):
    name = "analysis"

    def process(self, context: AgentContext) -> AgentContext:
        if not context.input_text.strip():
            return context

        text = context.input_text
        results = classify_text(text)

        if results:
            context.analysis_results = results
            context.top_category = results[0]

            # Save to chat history
            db = context.get_db()
            db.save_chat(context.session_id, "agent", f"分析结果: {results[0]['category']}", "analysis")
        else:
            context.analysis_results = []
            context.top_category = None

        return context
