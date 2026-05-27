"""心理学理论知识库 — PUA 相关心理学机制"""
PSYCHOLOGY = [
    {
        "theory_name": "煤气灯效应 (Gaslighting)",
        "description": "一种心理操控手段，操控者通过持续否定受害者的感知、记忆和判断，让受害者逐渐怀疑自己的理智。",
        "mechanisms": "1. 否定事实: '你记错了'\n2. 扭曲记忆: '根本没发生过'\n3. 淡化感受: '你太敏感了'\n4. 转嫁责任: '是你自己想多了'\n长期效果: 受害者丧失对自我判断的信任，完全依赖操控者",
        "related_patterns": "贬低打压,责任推卸,信息封锁",
        "refs": "《煤气灯效应: 如何识别并摆脱操控》Robin Stern\n《为什么爱会伤人: 亲密关系中的自恋型人格》"
    },
    {
        "theory_name": "认知失调 (Cognitive Dissonance)",
        "description": "当一个人的行为与信念不一致时，会产生心理不适。PUA 利用这一点让受害者调整自己的认知来合理化对方的虐待行为。",
        "mechanisms": "1. 施暴者偶尔表现出善意\n2. 受害者产生矛盾: '他/她有时也挺好的'\n3. 为了减少不适，受害者说服自己: '其实没有那么糟'\n4. 从而接受更多不公平对待\n这就是为什么受害者难以离开 abusive 环境",
        "related_patterns": "忽冷忽热,情感勒索",
        "refs": "《当预言失败时》Festinger\n《认知失调理论》Leon Festinger"
    },
    {
        "theory_name": "习得性无助 (Learned Helplessness)",
        "description": "当一个人反复经历无法控制的负面事件后，会学会放弃抵抗，即使后来有机会改变也不愿尝试。",
        "mechanisms": "1. 反复经历不公平对待且反抗无效\n2. 大脑形成: '做什么都没用'的认知\n3. 即使环境变化，也不再尝试反抗\n4. 被动接受、麻木、抑郁",
        "related_patterns": "威胁恐吓,过度要求,贬低打压",
        "refs": "《习得性无助》Martin Seligman\n《活出最乐观的自己》Martin Seligman"
    },
    {
        "theory_name": "斯德哥尔摩综合征 (Stockholm Syndrome)",
        "description": "受害者对控制者产生情感依赖和认同，甚至维护控制者。在职场 PUA 中表现为: 受害者认为领导其实是为自己好。",
        "mechanisms": "1. 权力极度不对等\n2. 施暴者偶尔的小恩小惠\n3. 受害者为了生存而与施暴者建立情感连接\n4. 将施暴者的行为合理化: '他/她是为了锻炼我'",
        "related_patterns": "情感勒索,忽冷忽热,责任推卸",
        "refs": "《精神病院》Erving Goffman\n《权力与服从》Milgram 实验"
    },
    {
        "theory_name": "操作性条件反射",
        "description": "通过奖惩机制塑造行为。PUA 中表现为: 做得好不给反馈（撤销奖励），做得不好严厉惩罚。",
        "mechanisms": "1. 正向惩罚: 做错事给负面反馈\n2. 负向惩罚: 做得好也不给奖励（撤销正强化）\n3. 不定时强化: 偶尔给奖励但无规律，让受害者更加努力\n4. 最终: 受害者形成条件反射式的讨好行为",
        "related_patterns": "忽冷忽热,比较打击,威胁恐吓",
        "refs": "《科学与人类行为》B.F. Skinner\n《超越自由与尊严》B.F. Skinner"
    },
    {
        "theory_name": "自恋型人格 (NPD)",
        "description": "许多 PUA 施暴者具有自恋型人格特征: 缺乏共情、需要持续崇拜、贬低他人来抬高自己。",
        "mechanisms": "1. 夸大自我重要性\n2. 沉迷于无限成功的幻想\n3. 需要被持续仰慕\n4. 缺乏共情能力\n5. 利用他人达到自己的目的\n6. 贬低他人来维持自我价值感",
        "related_patterns": "贬低打压,比较打击,情感勒索",
        "refs": "《DSM-5 精神障碍诊断与统计手册》\n《如何与自恋型人格相处》"
    },
    {
        "theory_name": "社会认同理论",
        "description": "人们通过群体身份来建立自我认同。PUA 通过孤立受害者使其失去群体支持，从而更容易被操控。",
        "mechanisms": "1. 将受害者与同事/朋友隔离\n2. 在公开场合贬低其在团队中的地位\n3. 制造「你 vs 团队」的对立\n4. 受害者失去群体认同 → 自我价值感下降 → 更加依赖操控者",
        "related_patterns": "比较打击,信息封锁,贬低打压",
        "refs": "《群体心理学》Gustave Le Bon\n《社会认同过程》Tajfel & Turner"
    },
]


def get_by_pattern(pattern_type: str) -> list:
    """根据 PUA 模式类型返回相关心理学理论"""
    return [p for p in PSYCHOLOGY if pattern_type in p["related_patterns"]]


def get_all() -> list:
    return list(PSYCHOLOGY)
