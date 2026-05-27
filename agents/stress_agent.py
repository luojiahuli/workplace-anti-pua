"""心理调节 Agent"""
from agents.base import BaseAgent, AgentContext

STRESS_ADVICE = {
    "贬低打压": {
        "immediate": "当被贬低时，做三次深呼吸。记住：这是对方的问题，不是你的问题。你的价值不取决于某个人的评价。",
        "short_term": "每天写下三件自己做得很好的事，重建自我认同。找到信任的朋友或家人倾诉。",
        "long_term": "考虑寻求专业心理咨询（如简单心理、壹心理等平台）。建立健康的自我评价体系，不要依赖单一来源的评价。",
        "books": ["《煤气灯效应》Robin Stern", "《被讨厌的勇气》岸见一郎", "《终身成长》Carol Dweck"],
        "hotlines": ["全国24小时心理危机干预热线: 010-82951332", "简单心理: 简单心理APP"],
    },
    "威胁恐吓": {
        "immediate": "不要在被威胁时做任何决定。告诉自己：我有选择，我不是无能为力的。",
        "short_term": "更新简历，了解市场行情。知道自己的市场价值会大大降低恐惧感。",
        "long_term": "储备3-6个月的生活费作为'Fuck You Money'。持续学习，保持职业竞争力。",
        "books": ["《反脆弱》Nassim Taleb", "《财务自由之路》博多·舍费尔"],
        "hotlines": ["劳动保障咨询热线: 12333"],
    },
    "情感勒索": {
        "immediate": "暂停反应，说'让我想想'。情感勒索只有在即时反应时才有效。",
        "short_term": "练习说'不'，从小事开始。设置明确的工作边界。",
        "long_term": "学习非暴力沟通（NVC）。理解工作本质是契约关系，不是情感关系。",
        "books": ["《非暴力沟通》Marshall Rosenberg", "《界限》Henry Cloud"],
        "hotlines": [],
    },
    "比较打击": {
        "immediate": "停止比较。提醒自己：每个人的起点、资源和节奏都不同。",
        "short_term": "关注自己的进步而非他人的表现。用昨天的自己作为比较对象。",
        "long_term": "培养'足够好'的心态。完美主义是焦虑的温床。",
        "books": ["《幸福的陷阱》Russ Harris", "《自我关怀的力量》Kristin Neff"],
        "hotlines": [],
    },
    "过度要求": {
        "immediate": "不要当场答应。用'我确认一下时间安排'争取思考时间。",
        "short_term": "记录所有工作时间。当工作量明显超负荷时，用数据说话。",
        "long_term": "学会项目管理和优先级管理。合理安排工作，避免被动响应。",
        "books": ["《深度工作》Cal Newport", "《搞定》David Allen"],
        "hotlines": ["劳动保障咨询热线: 12333"],
    },
    "信息封锁": {
        "immediate": "深呼吸，接受'信息不对称是常态'这一事实。",
        "short_term": "建立自己的信息网络。通过同事、行业交流、公开文档获取信息。",
        "long_term": "提升自己的不可替代性。当你足够重要时，信息会自动流向你。",
        "books": ["《影响力》Robert Cialdini", "《权力》Jeffrey Pfeffer"],
        "hotlines": [],
    },
    "忽冷忽热": {
        "immediate": "不要被偶尔的善意迷惑。保持情绪稳定，不因他人的情绪波动而波动。",
        "short_term": "建立客观的自我评价标准，不依赖领导的情绪反馈。",
        "long_term": "识别这种模式后，考虑是否值得长期待在这样不稳定的环境中。",
        "books": ["《情绪急救》Guy Winch", "《安静》Susan Cain"],
        "hotlines": [],
    },
    "default": {
        "immediate": "做五次深呼吸，告诉自己：先照顾好自己。",
        "short_term": "找信任的人聊一聊，不要独自承受。",
        "long_term": "建立健康的生活方式：规律运动、充足睡眠、健康饮食。",
        "books": ["《也许你该找个人聊聊》Lori Gottlieb", "《蛤蟆先生去看心理医生》Robert de Board"],
        "hotlines": ["全国24小时心理危机干预热线: 010-82951332"],
    },
}


class StressAgent(BaseAgent):
    name = "stress"

    def process(self, context: AgentContext) -> AgentContext:
        category = context.top_category["category"] if context.top_category else "default"
        advice = STRESS_ADVICE.get(category) or STRESS_ADVICE["default"]

        context.stress_advice = {
            "category": category,
            "advice": self._format_advice(advice),
            "immediate": advice.get("immediate", ""),
            "short_term": advice.get("short_term", ""),
            "long_term": advice.get("long_term", ""),
            "books": advice.get("books", []),
            "hotlines": advice.get("hotlines", []),
        }

        return context

    def _format_advice(self, advice: dict) -> str:
        parts = []
        if advice.get("immediate"):
            parts.append(f"**即时缓解**: {advice['immediate']}")
        if advice.get("short_term"):
            parts.append(f"**短期建设**: {advice['short_term']}")
        if advice.get("long_term"):
            parts.append(f"**长期策略**: {advice['long_term']}")
        if advice.get("books"):
            parts.append(f"**推荐阅读**: {' | '.join(advice['books'])}")
        if advice.get("hotlines"):
            parts.append(f"**求助热线**: {' | '.join(advice['hotlines'])}")
        return "\n\n".join(parts)
