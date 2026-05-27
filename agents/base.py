"""Agent 基类 + Context"""
from dataclasses import dataclass, field
from typing import Optional
from data.database import Database
from config import DB_PATH


@dataclass
class AgentContext:
    """Shared context flowing through the agent pipeline"""
    input_text: str = ""                     # User input
    session_id: str = ""                     # Chat session ID

    # Analysis results
    analysis_results: list = field(default_factory=list)       # Pattern matches from analysis_agent
    top_category: Optional[dict] = None                        # Best matching PUA category

    # Psychology analysis
    psychology_results: list = field(default_factory=list)      # Psychology theories

    # Legal advice
    legal_results: list = field(default_factory=list)           # Matched laws
    evidence_guide: str = ""                                     # Evidence collection guide

    # Coping strategies
    coping_results: list = field(default_factory=list)           # Coping strategies

    # Stress relief
    stress_advice: dict = field(default_factory=dict)            # Stress relief advice

    # Simulation
    scenario: Optional[dict] = None                              # Current simulation scenario
    simulation_result: Optional[dict] = None                     # User's answer evaluation

    # System
    db: Optional[Database] = None                                # Database instance

    def get_db(self) -> Database:
        if self.db is None:
            self.db = Database(DB_PATH)
            self.db.connect()
        return self.db

    def to_dict(self) -> dict:
        return {
            "input_text": self.input_text,
            "analysis_results": self.analysis_results,
            "top_category": self.top_category,
            "psychology_results": self.psychology_results,
            "legal_results": self.legal_results,
            "evidence_guide": self.evidence_guide,
            "coping_results": self.coping_results,
            "stress_advice": self.stress_advice,
            "scenario": self.scenario,
            "simulation_result": self.simulation_result,
        }

    def to_report_text(self) -> str:
        lines = []
        lines.append(f"## 📝 话术分析\n{self._format_analysis()}")
        lines.append(f"\n## 🧠 心理分析\n{self._format_psychology()}")
        lines.append(f"\n## ⚖️ 法律建议\n{self._format_legal()}")
        lines.append(f"\n## 💪 应对策略\n{self._format_coping()}")
        lines.append(f"\n## 🧘 心理调节\n{self._format_stress()}")
        return "\n".join(lines)

    def _format_analysis(self) -> str:
        if not self.analysis_results:
            return "暂未分析到 PUA 话术模式。"
        lines = []
        for r in self.analysis_results:
            lines.append(f"- **{r['category']}**: 匹配关键词 {r['matched_keywords']}，严重程度 {r['severity']}/10")
            lines.append(f"  - 真实意图: {r['real_intent']}")
        return "\n".join(lines)

    def _format_psychology(self) -> str:
        if not self.psychology_results:
            return "暂未匹配到相关心理学理论。"
        lines = []
        for p in self.psychology_results:
            lines.append(f"- **{p.get('theory_name', '')}**: {p.get('description', '')[:100]}...")
        return "\n".join(lines)

    def _format_legal(self) -> str:
        if not self.legal_results:
            return "暂未匹配到相关法律条文。"
        lines = []
        for l in self.legal_results:
            lines.append(f"- **{l.get('name', '')}**: {l.get('explanation', '')}")
        return "\n".join(lines)

    def _format_coping(self) -> str:
        if not self.coping_results:
            return "暂未匹配到应对策略。"
        lines = []
        for s in self.coping_results:
            if s.get("example_dialogue"):
                lines.append(f"- **{s.get('content', '')}**")
                lines.append(f"  - 示例对话: {s['example_dialogue']}")
            else:
                lines.append(f"- **{s.get('content', '')}**")
        return "\n".join(lines)

    def _format_stress(self) -> str:
        if not self.stress_advice:
            return "暂未生成心理调节建议。"
        return self.stress_advice.get("advice", "暂无建议")


class BaseAgent:
    """Base class for all agents"""
    name: str = "base"

    def process(self, context: AgentContext) -> AgentContext:
        raise NotImplementedError
