"""实战模拟 Agent"""
import json
from agents.base import BaseAgent, AgentContext


class SimulationAgent(BaseAgent):
    name = "simulation"

    def process(self, context: AgentContext) -> AgentContext:
        # Load a random scenario if none is set
        if context.scenario is None:
            db = context.get_db()
            scenarios = db.get_scenarios()
            if scenarios:
                import random
                context.scenario = random.choice(scenarios)

        return context

    def load_scenario(self, context: AgentContext, category: str = None) -> dict:
        db = context.get_db()
        scenarios = db.get_scenarios(category)
        if scenarios:
            import random
            context.scenario = random.choice(scenarios)
        return context.scenario

    def evaluate_answer(self, context: AgentContext, answer_index: int) -> dict:
        scenario = context.scenario
        if not scenario:
            return {"error": "请先选择情景"}

        correct = scenario["correct_answer"]
        options = json.loads(scenario["options_json"])
        is_correct = answer_index == correct

        levels = ["❌ 不建议", "⚠️ 需改进", "✅ 可接受", "🌟 最佳应对"]
        level = levels[answer_index] if answer_index < len(levels) else "未知"

        result = {
            "is_correct": is_correct,
            "correct_answer": correct,
            "correct_text": options[correct] if correct < len(options) else "",
            "your_answer": options[answer_index] if answer_index < len(options) else "",
            "your_level": level,
            "explanation": scenario.get("explanation", ""),
            "score": 100 if is_correct else (50 if answer_index == 1 else 0),
        }

        context.simulation_result = result
        return result
