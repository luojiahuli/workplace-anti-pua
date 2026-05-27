"""PUA 话术模式库 — 识别关键词 + 类别映射"""
import re

PATTERNS = [
    # ── 贬低打压 ──
    {
        "category": "贬低打压",
        "keywords": ["能力不行", "能力有问题", "水平太差", "不适合这个岗位",
                     "除了我这里没人要你", "你也就这样了", "你不行", "你很差",
                     "你能力不足", "你不够格", "你达不到要求", "对你很失望",
                     "你让我很失望", "你太让我失望了", "你不适合", "你没这个本事"],
        "real_intent": "制造依赖感 — 通过否定你的能力让你觉得自己一无是处，只能依赖这个平台",
        "severity": 7,
    },
    {
        "category": "贬低打压",
        "keywords": ["你没有价值", "你毫无贡献", "你拖后腿", "你是累赘",
                     "你在团队里最差", "你拉低了整体水平"],
        "real_intent": "摧毁自我价值感 — 让你觉得自己不配待在这里，从而接受更苛刻的条件",
        "severity": 8,
    },
    # ── 责任推卸 ──
    {
        "category": "责任推卸",
        "keywords": ["是你自己没做好", "是你自己的问题", "你自己想想原因",
                     "从自己身上找原因", "你为什么不", "你自己看着办",
                     "我都是为了你好", "我是为你好", "你误会我了",
                     "我是想帮你", "你不领情"],
        "real_intent": "逃避责任 + 道德绑架 — 把自己的责任转嫁给你，同时以「为你好」包装让你无法反驳",
        "severity": 6,
    },
    {
        "category": "责任推卸",
        "keywords": ["你怎么又", "你每次都", "你从来不", "你总是",
                     "你永远都", "你从来没有"],
        "real_intent": "以偏概全 — 用「总是/从不」等绝对化词语放大你的错误，让你陷入自我怀疑",
        "severity": 5,
    },
    # ── 情感勒索 ──
    {
        "category": "情感勒索",
        "keywords": ["我对你太失望了", "你太让我寒心了", "我白培养你了",
                     "我对你寄予厚望", "你辜负了我的期望", "你太自私了",
                     "你只考虑自己", "你有没有想过团队"],
        "real_intent": "情绪控制 — 利用你的愧疚感来控制你的行为，让你为了「不让对方失望」而服从",
        "severity": 7,
    },
    {
        "category": "情感勒索",
        "keywords": ["你不信任我", "你怀疑我", "你不尊重我", "你没良心",
                     "你忘恩负义", "你不知好歹"],
        "real_intent": "道德绑架 — 通过指控你「不信任/不尊重」来让你放弃理性判断，盲目服从",
        "severity": 6,
    },
    # ── 比较打击 ──
    {
        "category": "比较打击",
        "keywords": ["你看人家", "你看别人", "别人都能", "你看看XXX",
                     "人家做得比你好", "你跟人家学学", "同样的工作别人"],
        "real_intent": "制造焦虑和不安全感 — 通过横向比较让你产生「我不够好」的焦虑，从而加倍努力",
        "severity": 5,
    },
    {
        "category": "比较打击",
        "keywords": ["新人都比你好", "实习生都比你强", "不如你的人都"],
        "real_intent": "彻底否定 — 用「比你差的人都比你强」来否定你的基本能力，摧毁自信心",
        "severity": 8,
    },
    # ── 威胁恐吓 ──
    {
        "category": "威胁恐吓",
        "keywords": ["不想干可以走", "外面大把人排队", "你不干有的是人干",
                     "随时可以找人替代你", "你的位置很多人盯着",
                     "你不做有人做", "别以为非你不可"],
        "real_intent": "制造不安全感 — 让你觉得自己是随时可被替换的，从而接受不合理要求",
        "severity": 8,
    },
    {
        "category": "威胁恐吓",
        "keywords": ["影响你的考核", "影响你的晋升", "考虑你的去留",
                     "重新评估你的岗位", "考虑你的试用期"],
        "real_intent": "威胁职业安全 — 用绩效考核等制度性手段威胁你，制造恐惧感",
        "severity": 7,
    },
    # ── 过度要求 ──
    {
        "category": "过度要求",
        "keywords": ["年轻人要多吃苦", "加班是福报", "要懂得奉献",
                     "不要计较得失", "要有主人翁精神",
                     "公司就是你的家", "要把公司当成家"],
        "real_intent": "道德美化压榨 — 用「吃苦/奉献/福报」等词语美化不合理的工作要求",
        "severity": 6,
    },
    {
        "category": "过度要求",
        "keywords": ["这点事都做不好", "这么简单都不会", "这有什么难的",
                     "你应该自己搞定", "不要什么都要我教"],
        "real_intent": "否定努力 + 拒绝支持 — 贬低你的付出，同时拒绝提供必要的指导和支持",
        "severity": 6,
    },
    # ── 信息封锁 ──
    {
        "category": "信息封锁",
        "keywords": ["这不是你该知道的", "问那么多干嘛", "不该问的别问",
                     "知道太多对你不好", "你不需要知道",
                     "上面决定的", "公司规定"],
        "real_intent": "信息不对称控制 — 通过封锁信息让你处于被动地位，无法做出独立判断",
        "severity": 5,
    },
    {
        "category": "信息封锁",
        "keywords": ["别管别人", "管好你自己", "少管闲事", "跟你没关系"],
        "real_intent": "隔离 — 阻止你了解更多信息，让你孤立无援",
        "severity": 5,
    },
    # ── 忽冷忽热 ──
    {
        "category": "忽冷忽热",
        "keywords": ["上次是我不对", "我脾气不好", "我说话直",
                     "我也是为你好才说", "你别往心里去"],
        "real_intent": "情绪不稳定 — 先攻击再道歉，让你处于不确定状态，降低你的心理防线",
        "severity": 4,
    },
]


def classify_text(text: str) -> list:
    """对输入文本进行 PUA 模式匹配，返回匹配结果列表"""
    results = []
    for p in PATTERNS:
        matched = [kw for kw in p["keywords"] if kw in text]
        if matched:
            results.append({
                "category": p["category"],
                "matched_keywords": matched,
                "real_intent": p["real_intent"],
                "severity": p["severity"],
                "match_count": len(matched),
            })
    results.sort(key=lambda x: x["match_count"], reverse=True)
    return results


def get_top_category(text: str) -> dict | None:
    """返回最匹配的 PUA 类别"""
    results = classify_text(text)
    return results[0] if results else None


def get_all_categories() -> list:
    """返回所有 PUA 类别及其关键词示例"""
    seen = {}
    for p in PATTERNS:
        if p["category"] not in seen:
            seen[p["category"]] = {
                "name": p["category"],
                "examples": p["keywords"][:3],
                "severity": p["severity"],
            }
    return list(seen.values())
