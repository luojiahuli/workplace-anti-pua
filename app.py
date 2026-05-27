"""Gradio 主程序 — 职场反 PUA 智能助手"""
import json
import time
import gradio as gr

from data.database import Database
from data.seed import seed_database
from agents.base import AgentContext
from agents import AGENTS, run_analysis
from config import DB_PATH

# ── Init DB on startup ──
db = Database(DB_PATH)
db.connect()
# Seed if empty
if not db.get_all_patterns():
    seed_database(db)


def analyze_text(text: str, context: AgentContext) -> tuple:
    """Run full analysis pipeline and return all outputs"""
    context.input_text = text
    context.session_id = f"session_{int(time.time())}"
    context = run_analysis(context)

    top = context.top_category
    results = context.analysis_results

    category = top["category"] if top else "未识别到 PUA 模式"
    severity = f"{top['severity']}/10" if top else "-"
    intent = top["real_intent"] if top else "-"
    keywords = ", ".join(results[0]["matched_keywords"]) if results else "-"

    # Build detail report
    report = _build_report(context)

    # Psychology
    psy_text = _build_psychology_text(context)

    # Legal
    legal_text = _build_legal_text(context)

    # Coping
    coping_text = _build_coping_text(context)

    # Stress
    stress_text = context.stress_advice.get("advice", "暂无建议") if context.stress_advice else "暂无建议"

    return category, severity, intent, keywords, report, psy_text, legal_text, coping_text, stress_text, context


def _build_report(context: AgentContext) -> str:
    parts = []
    if context.analysis_results:
        parts.append("### 📝 话术分析\n")
        for r in context.analysis_results:
            parts.append(f"- **类型**: {r['category']}")
            parts.append(f"- **匹配**: {', '.join(r['matched_keywords'])}")
            parts.append(f"- **意图**: {r['real_intent']}")
            parts.append(f"- **严重程度**: {'⭐' * (r['severity'] // 2)}{'·' * (5 - r['severity'] // 2)} ({r['severity']}/10)")
            parts.append("")

    if context.legal_results:
        parts.append("### ⚖️ 涉及法律\n")
        for l in context.legal_results[:3]:
            parts.append(f"- **{l.get('name', '')}**: {l.get('explanation', '')}")

    return "\n".join(parts) if parts else "未检测到明显的 PUA 话术模式。"


def _build_psychology_text(context: AgentContext) -> str:
    if not context.psychology_results:
        return "暂未匹配到相关心理学理论。"
    parts = []
    for p in context.psychology_results:
        parts.append(f"### {p['theory_name']}")
        parts.append(f"{p['description']}")
        parts.append("")
        parts.append("**作用机制**:")
        parts.append(p.get("mechanisms", ""))
        parts.append("")
        parts.append(f"**参考**: {p.get('refs', '')}")
        parts.append("---")
    return "\n".join(parts)


def _build_legal_text(context: AgentContext) -> str:
    parts = []
    if context.legal_results:
        parts.append("### 相关法律条文\n")
        for l in context.legal_results:
            parts.append(f"- **{l.get('name', '')}**")
            parts.append(f"  - {l.get('explanation', '')}")
            parts.append(f"  - 适用场景: {l.get('applicable_situations', '')}")
            parts.append("")

    if context.evidence_guide:
        parts.append("\n### 📋 证据收集指南\n")
        parts.append(context.evidence_guide)

    return "\n".join(parts) if parts else "暂未匹配到相关法律条文。"


def _build_coping_text(context: AgentContext) -> str:
    if not context.coping_results:
        return "暂未匹配到应对策略。"
    parts = []
    for s in context.coping_results:
        parts.append(f"### {s['content']}")
        parts.append(f"- **类别**: {s.get('category', '')}")
        parts.append(f"- **有效性**: {s.get('effectiveness', '')}")
        if s.get("example_dialogue"):
            parts.append(f"- **示例对话**: {s['example_dialogue']}")
        parts.append("---")
    return "\n".join(parts)


def load_scenario(category: str, context: AgentContext) -> tuple:
    """Load a scenario for the simulation tab"""
    sim_agent = AGENTS["simulation"]
    scenario = sim_agent.load_scenario(context, category if category != "全部" else None)
    if not scenario:
        return "暂无情景", "", gr.Radio.update(choices=[], visible=False), "", context

    options = json.loads(scenario["options_json"])
    return scenario["title"], scenario["description"], gr.Radio.update(
        choices=[f"{i}. {opt}" for i, opt in enumerate(options)], visible=True, value=None
    ), "", context


def evaluate_answer(answer_str: str, context: AgentContext) -> tuple:
    """Evaluate user's answer to a scenario"""
    if not answer_str or not context.scenario:
        return "请先选择情景并作答", context

    answer_index = int(answer_str.split(".")[0])
    sim_agent = AGENTS["simulation"]
    result = sim_agent.evaluate_answer(context, answer_index)

    score_text = f"**得分**: {result['score']}/100\n\n"
    score_text += f"**你的选择**: {result['your_answer']}\n\n"
    score_text += f"**最佳应对**: {result['correct_text']}\n\n"
    score_text += f"**解析**: {result['explanation']}"

    return score_text, context


def browse_theory(theory_name: str) -> str:
    """Browse a specific psychology theory"""
    from knowledge.psychological import PSYCHOLOGY
    for p in PSYCHOLOGY:
        if p["theory_name"] == theory_name:
            parts = [
                f"# {p['theory_name']}",
                f"{p['description']}",
                "",
                "## 作用机制",
                p.get("mechanisms", ""),
                "",
                "## 相关 PUA 模式",
                p.get("related_patterns", ""),
                "",
                "## 参考资料",
                p.get("refs", ""),
            ]
            return "\n".join(parts)
    return "未找到该理论"


def browse_law(law_name: str) -> str:
    """Browse a specific law"""
    from knowledge.legal_references import LAWS
    for l in LAWS:
        if l["name"] == law_name:
            parts = [
                f"# {l['name']}",
                f"**类别**: {l['category']}",
                "",
                "## 条文内容",
                l["content"],
                "",
                "## 解读",
                l.get("explanation", ""),
                "",
                "## 适用场景",
                l.get("applicable_situations", ""),
            ]
            return "\n".join(parts)
    return "未找到该法律条文"


# ── Available choices for dropdowns ──
from knowledge.psychological import PSYCHOLOGY
THEORY_CHOICES = [p["theory_name"] for p in PSYCHOLOGY]
from knowledge.legal_references import LAWS
LAW_CHOICES = [l["name"] for l in LAWS]
from knowledge.patterns import get_all_categories
CATEGORIES = ["全部"] + [c["name"] for c in get_all_categories()]


# ══════════════════════════════════════════
#  Gradio UI
# ══════════════════════════════════════════
with gr.Blocks(title="职场反 PUA 智能助手") as demo:
    gr.Markdown("# 🛡️ 职场反 PUA 智能助手")
    gr.Markdown("识别职场 PUA 话术 · 提供心理分析 · 法律建议 · 应对策略 · 心理调节 · 实战模拟")

    # Shared state
    state = gr.State(AgentContext())

    with gr.Tabs():
        # ═══════════════════════  Tab 1: 话术分析  ═══════════════════════
        with gr.Tab("📝 话术分析"):
            gr.Markdown("### 输入你听到的话术，AI 帮你识别背后的 PUA 模式")
            with gr.Row():
                with gr.Column(scale=3):
                    input_text = gr.Textbox(label="输入话术", placeholder="例如: '你能力不行，除了我这里没人要你'", lines=3)
                    with gr.Row():
                        analyze_btn = gr.Button("🔍 分析", variant="primary", size="sm")
                        clear_btn = gr.Button("🗑️ 清空", size="sm")
                with gr.Column(scale=2):
                    category_out = gr.Textbox(label="🏷️ PUA 类型", interactive=False)
                    severity_out = gr.Textbox(label="⚠️ 严重程度", interactive=False)
            with gr.Row():
                intent_out = gr.Textbox(label="🎯 真实意图", interactive=False, lines=2)
                keywords_out = gr.Textbox(label="🔑 匹配关键词", interactive=False, lines=2)
            detail_report = gr.Markdown(label="📊 详细分析报告")

        # ═══════════════════════  Tab 2: 心理分析  ═══════════════════════
        with gr.Tab("🧠 心理分析"):
            gr.Markdown("### 从心理学角度理解 PUA 机制，识别操控手法")
            psy_text = gr.Markdown("点击「话术分析」按钮后，这里将显示相关的心理学分析。")
            gr.Markdown("---")
            gr.Markdown("### 📚 心理学理论库浏览")
            theory_selector = gr.Dropdown(choices=THEORY_CHOICES, label="选择理论", value=THEORY_CHOICES[0] if THEORY_CHOICES else None)
            theory_content = gr.Markdown()

        # ═══════════════════════  Tab 3: 法律建议  ═══════════════════════
        with gr.Tab("⚖️ 法律建议"):
            gr.Markdown("### 了解你的法律权利，学会用法律保护自己")
            legal_text = gr.Markdown("点击「话术分析」按钮后，这里将显示相关法律建议。\n\n你也可以浏览下方法律条文库。")
            gr.Markdown("---")
            gr.Markdown("### 📚 法律条文库浏览")
            law_selector = gr.Dropdown(choices=LAW_CHOICES, label="选择法律条文", value=LAW_CHOICES[0] if LAW_CHOICES else None)
            law_content = gr.Markdown()

        # ═══════════════════════  Tab 4: 应对策略  ═══════════════════════
        with gr.Tab("💪 应对策略"):
            gr.Markdown("### 具体话术应对和行动策略，帮你摆脱 PUA 困境")
            coping_text = gr.Markdown("点击「话术分析」按钮后，这里将显示针对性的应对策略。")

        # ═══════════════════════  Tab 5: 心理调节  ═══════════════════════
        with gr.Tab("🧘 心理调节"):
            gr.Markdown("### 心理调节和压力缓解建议，照顾好自己")
            stress_text = gr.Markdown("点击「话术分析」按钮后，这里将显示心理调节建议。")

        # ═══════════════════════  Tab 6: 实战模拟  ═══════════════════════
        with gr.Tab("🎮 实战模拟"):
            gr.Markdown("### 通过情景测试提升你的应对能力")
            with gr.Row():
                with gr.Column(scale=1):
                    cat_selector = gr.Dropdown(choices=CATEGORIES, label="选择类型", value="全部")
                    new_scenario_btn = gr.Button("🎲 随机情景", variant="primary")
                with gr.Column(scale=3):
                    scenario_title = gr.Markdown("点击「随机情景」开始")
                    scenario_desc = gr.Textbox(label="情景描述", lines=4, interactive=False)
                    answer_radio = gr.Radio(choices=[], label="你的选择", visible=False)
                    with gr.Row():
                        submit_btn = gr.Button("✅ 提交答案", variant="secondary", size="sm")
                        next_btn = gr.Button("🎲 下一题", size="sm")
                    sim_result = gr.Markdown("")

    # ═══════════════════════  Event handlers  ═══════════════════════

    # Tab 1: Analyze
    analyze_btn.click(
        fn=analyze_text,
        inputs=[input_text, state],
        outputs=[category_out, severity_out, intent_out, keywords_out, detail_report,
                 psy_text, legal_text, coping_text, stress_text, state],
    )

    clear_btn.click(
        fn=lambda: ("", "", "", "", "等待分析...", "点击「话术分析」按钮后，这里将显示相关的心理学分析。",
                    "点击「话术分析」按钮后，这里将显示相关法律建议。", "点击「话术分析」按钮后，这里将显示针对性的应对策略。",
                    "点击「话术分析」按钮后，这里将显示心理调节建议。", AgentContext()),
        inputs=[],
        outputs=[input_text, category_out, severity_out, intent_out, detail_report,
                 psy_text, legal_text, coping_text, stress_text, state],
    )

    # Tab 2: Theory browser
    theory_selector.change(fn=browse_theory, inputs=theory_selector, outputs=theory_content)
    demo.load(fn=lambda t: browse_theory(t) if t else "", inputs=theory_selector, outputs=theory_content)

    # Tab 3: Law browser
    law_selector.change(fn=browse_law, inputs=law_selector, outputs=law_content)
    demo.load(fn=lambda l: browse_law(l) if l else "", inputs=law_selector, outputs=law_content)

    # Tab 6: Simulation
    new_scenario_btn.click(
        fn=load_scenario,
        inputs=[cat_selector, state],
        outputs=[scenario_title, scenario_desc, answer_radio, sim_result, state],
    )
    next_btn.click(
        fn=load_scenario,
        inputs=[cat_selector, state],
        outputs=[scenario_title, scenario_desc, answer_radio, sim_result, state],
    )

    submit_btn.click(
        fn=evaluate_answer,
        inputs=[answer_radio, state],
        outputs=[sim_result, state],
    )


if __name__ == "__main__":
    demo.launch()
