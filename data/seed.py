"""种子数据 — 初始化数据库"""
import json
from data.database import Database
from knowledge.patterns import PATTERNS
from knowledge.psychological import PSYCHOLOGY
from knowledge.legal_references import LAWS, EVIDENCE_GUIDE

PATTERN_ENTRIES = [
    {"category": p["category"], "pattern_text": kw, "keywords": ",".join(p["keywords"]),
     "real_intent": p["real_intent"], "severity": p["severity"]}
    for p in PATTERNS for kw in p["keywords"][:2]
]

CASES = [
    {"title": "程序员被持续贬低能力",
     "description": "张工在某互联网公司工作2年，技术能力一直得到同事认可。但直属领导周某每周都在周会上公开批评他'能力不行''代码质量太差'，私下谈话时说'除了我这里没人要你'。张工开始怀疑自己，出现失眠、焦虑症状。",
     "pua_types": "贬低打压,威胁恐吓", "analysis": "典型的贬低打压+威胁恐吓组合。领导通过持续否定张工的能力，制造依赖感，让他不敢离职。同时用'没人要你'制造恐惧。",
     "resolution": "张工开始录音保留证据，同时更新简历面试。拿到offer后提出离职，领导挽留，张工坚持离职。在新公司工作半年后自信心恢复。", "source": "知乎职场专栏"},
    {"title": "市场专员被威胁开除",
     "description": "李女士在公司工作3年，业绩中等。新来的市场总监经常说'不想干可以走''外面大把人排队'。她感到极度不安，即使生病也不敢请假。",
     "pua_types": "威胁恐吓", "analysis": "领导用替代威胁制造不安全感，让员工在恐惧中加倍工作。这是典型的职场PUA中的威胁恐吓模式。",
     "resolution": "李女士咨询了劳动仲裁部门，了解到公司不能随意开除员工。她开始收集证据（录音、聊天记录），同时和HR沟通了情况。HR介入后，总监行为有所收敛。", "source": "某劳动仲裁案例"},
    {"title": "设计师被当众羞辱",
     "description": "小王是UI设计师，领导在部门群里直接说'你设计的这是什么东西''你水平太差了'，甚至在全员大会上展示她的作品作为'反面案例'。小王每次开会前都心跳加速，产生了严重的自我怀疑。",
     "pua_types": "贬低打压", "analysis": "公开羞辱式PUA，这种做法的目的是彻底摧毁受害者的自信，使其丧失独立判断能力，变得更加顺从。",
     "resolution": "小王向HR投诉领导公开羞辱行为，HR进行了调查。同时她咨询了律师，了解到公开侮辱可能违反《治安管理处罚法》。最终公司对领导进行了警告处分。", "source": "某职场投诉平台"},
    {"title": "运营被情感勒索",
     "description": "赵某的直属领导经常说'我对你太失望了''我白培养你了''你辜负了我的期望'。赵某感到巨大愧疚感，即使工作量已经严重超负荷也不敢拒绝。",
     "pua_types": "情感勒索", "analysis": "情感勒索利用受害者的责任感和愧疚心进行控制。领导扮演'付出者'角色，让员工觉得不加班、不接受任务就是'忘恩负义'。",
     "resolution": "赵某在心理咨询师的帮助下认识到这是情感勒索。他开始设置工作边界，对不合理要求说'请发邮件确认优先级'。半年后，他跳槽到一家更健康的公司。", "source": "心理咨询案例"},
    {"title": "销售被比较打击",
     "description": "陈某是销售团队业绩中上的员工，但领导每天在群里发业绩排名，经常说'你看人家XX''同样的客户别人都能签下来'。陈某变得越来越焦虑，开始失眠。",
     "pua_types": "比较打击", "analysis": "通过持续的横向比较制造焦虑和不安全感。这种PUA手法的目标是让员工永远觉得自己不够好，从而加倍努力。",
     "resolution": "陈某和领导沟通了自己的工作节奏和方式，同时也私下向业绩好的同事学习经验。发现自己的客户资源确实不如别人后，他和领导谈了资源分配问题。", "source": "职场心理辅导案例"},
    {"title": "产品经理被信息封锁",
     "description": "林某是产品经理，领导经常说'这不是你该知道的''问那么多干嘛''上面决定的'。林某因为不了解公司战略方向，多次做出不符合公司规划的产品方案，被批评时又无法辩解。",
     "pua_types": "信息封锁", "analysis": "信息封锁是通过制造信息不对称来维持权力优势。受害者因为缺乏关键信息而无法做出正确判断，进而被持续否定。",
     "resolution": "林某开始通过正式渠道（邮件、周报）向领导申请信息支持，同时建立自己的行业信息网络。他发现公司确实存在管理问题后，选择了离职。", "source": "脉脉职场分享"},
    {"title": "测试工程师被甩锅",
     "description": "孙某是测试工程师，线上出了bug后，开发经理说是测试没测出来。领导不分青红皂白就在群里批评孙某'工作不负责'。孙某想解释流程问题，领导说'是你自己没做好，从自己身上找原因'。",
     "pua_types": "责任推卸", "analysis": "利用权力推卸责任，让下属成为替罪羊。受害者往往有口难辩，因为领导掌握了话语权。",
     "resolution": "孙某整理了完整的测试流程记录和bug发生前后的邮件往来，证明是开发跳过测试直接上线。他把证据提交给技术总监，最终澄清了责任。", "source": "某互联网公司真实事件"},
    {"title": "前端开发被要求无限加班",
     "description": "周某是前端开发，领导经常在周五下班前安排新需求，说'年轻人要多吃苦''加班是福报'。周某连续加班3个月后出现心悸、脱发等症状。",
     "pua_types": "过度要求", "analysis": "用'吃苦''福报'等词语美化压榨，让员工觉得拒绝加班就是不努力、不懂奉献。这种PUA手法在互联网行业尤为常见。",
     "resolution": "周某去医院检查后被诊断为过劳引起的神经衰弱。他提交了病假条和拒绝加班的邮件，并咨询了劳动监察部门。公司被约谈后整改了加班制度。", "source": "劳动监察典型案例"},
    {"title": "数据分析师被忽冷忽热",
     "description": "吴某的领导情绪极不稳定，今天当众表扬，明天就为小错误大发雷霆。领导还经常道歉'上次是我不对，我脾气不好'。吴某每天都战战兢兢，不知道领导今天是什么状态。",
     "pua_types": "忽冷忽热", "analysis": "情绪不稳定让下属处于持续的不确定状态。偶尔的善意会让受害者产生'他其实也挺好的'的认知失调，从而容忍更多伤害。",
     "resolution": "吴某学会了不把领导的情绪波动和个人价值挂钩。他保持稳定的工作节奏，对领导的情绪反应保持距离。同时开始寻找更稳定的工作环境。", "source": "职场心理咨询案例"},
    {"title": "行政被道德绑架",
     "description": "郑某是行政专员，领导经常安排超出职责范围的工作，还说'公司就是你的家''要有主人翁精神'。郑某不好意思拒绝，结果本职工作没做好反而被批评。",
     "pua_types": "过度要求,情感勒索", "analysis": "用'主人翁''家'等概念进行道德绑架，让员工对不合理要求失去判断力。这种手法模糊了工作和个人生活的边界。",
     "resolution": "郑某在朋友推荐下学习了职场边界课程。她开始用邮件确认工作优先级，合理拒绝超出职责范围的任务。虽然领导不满，但她的本职工作质量明显提升。", "source": "职场培训案例"},
    {"title": "财务被以考核相威胁",
     "description": "黄某是财务主管，领导在绩效评估时说'你的表现影响你的考核''考虑你的去留问题'。黄某为了保住工作，被迫承担了额外的税务工作且没有加班费。",
     "pua_types": "威胁恐吓", "analysis": "利用绩效考核制度作为威胁工具，让员工在恐惧中接受不合理的工作安排。属于制度性PUA。",
     "resolution": "黄某查阅了公司绩效制度，发现领导的威胁缺乏制度依据。她通过邮件向HR咨询考核标准，并将领导的威胁言论录音。HR介入后重新评估了她的绩效。", "source": "劳动法咨询案例"},
    {"title": "HR被PUA后出现抑郁",
     "description": "杨某是HR主管，领导经常说'你招的人都不行''你的工作毫无价值'。长期被否定后，杨某出现了严重的自我怀疑和抑郁症状，需要服用抗抑郁药物。",
     "pua_types": "贬低打压", "analysis": "当否定深入到一个人的核心价值层面时，会造成严重的心理创伤。这种伤害会迁移到生活的各个方面。",
     "resolution": "杨某在家人支持下辞去了工作，接受了系统的心理咨询和治疗。半年后她回顾这段经历时说'离开那个环境是最正确的决定'。", "source": "真实心理咨询案例"},
    {"title": "客服被公开贬低",
     "description": "马某是客服组长，部门经理在全员大会上公开说'你们客服部是最没技术含量的'。团队成员士气低落，马某作为组长也感到极度不被尊重。",
     "pua_types": "贬低打压", "analysis": "不仅针对个人，而是对整个团队进行贬低。这种PUA手法通过否定一个群体的价值来打击群体中的所有个体。",
     "resolution": "马某整理了客服部的业绩数据（客户满意度98%、解决问题率95%），向更高层领导汇报。高层了解了客服部的实际贡献后，对部门经理进行了约谈。", "source": "职场论坛分享"},
    {"title": "运维工程师背黑锅后被辞退",
     "description": "冯某是运维工程师，系统宕机后领导让他'承担全部责任'。冯某想说明是开发团队的代码问题导致的，但领导说'你每次都推卸责任'。最终冯某被以'能力不足'为由辞退。",
     "pua_types": "责任推卸,威胁恐吓", "analysis": "利用'每次''总是'等绝对化语言进行以偏概全的攻击，让受害者百口莫辩。最终借机辞退。",
     "resolution": "冯某申请了劳动仲裁，提供了系统日志和聊天记录证明宕机的真正原因。仲裁委员会认定公司违法解除劳动合同，判决公司支付赔偿金。", "source": "劳动仲裁案例"},
    {"title": "新媒体运营被PUA后裸辞",
     "description": "曹某是新媒体运营，领导每天在群里@她批评，还经常深夜发消息安排工作。曹某长期处于高压状态，最终在一天深夜提交了辞职信，裸辞后在家休养了3个月。",
     "pua_types": "过度要求,贬低打压", "analysis": "高强度PUA加上过度工作要求，导致受害者精神崩溃。裸辞看似是解脱，但可能会对职业发展造成影响。",
     "resolution": "曹某在休养期间接受了职业规划咨询。她认识到应该提前规划离职而不是冲动裸辞。休养后她找到了新的工作，并且学会了设置工作边界。", "source": "知乎热门话题"},
    {"title": "销售冠军被领导打压",
     "description": "刘某连续6个月是销售冠军，但领导不但不表扬，反而在各种场合贬低他'运气好而已''你的方法没有可持续性'。领导还把他开发的客户分配给其他人。",
     "pua_types": "贬低打压,比较打击", "analysis": "当下属表现太好威胁到领导的权威时，一些领导会通过打压来维持自己的地位。这是一种权力维护型PUA。",
     "resolution": "刘某带着自己的业绩数据越级汇报了情况，同时也通过猎头寻找新机会。拿到更好offer后离职，原公司因此损失了Top Sales。", "source": "猎头行业案例"},
    {"title": "实习生被持续PUA",
     "description": "研三学生何某在某大厂实习，导师经常说'你一个实习生有什么资格问''你能来我们公司是你的福气'。何某每天加班到凌晨，三个月后瘦了10斤。",
     "pua_types": "贬低打压,过度要求", "analysis": "利用实习生的弱势地位进行PUA。实习生因为想转正往往更加忍耐，这就给了某些人可乘之机。",
     "resolution": "何某和学校导师反映了情况，学校联系了公司HR。HR调查后更换了何某的导师。何某最终通过校招去了另一家公司。", "source": "校园招聘论坛"},
    {"title": "中层管理者也被PUA",
     "description": "部门总监陈某被CEO持续贬低'你这个总监当得还不如一个经理''你是我招过最差的总监'。陈某不敢在团队面前失去威信，只能独自承受。",
     "pua_types": "贬低打压,情感勒索", "analysis": "PUA不分层级，只要存在权力差就可能发生。中层管理者往往处于'上下夹击'的困境，更容易被PUA。",
     "resolution": "陈某通过EMBA同学介绍认识了CEO教练，在教练建议下他和CEO进行了一次坦诚的沟通。CEO意识到自己的管理问题后，调整了管理方式。", "source": "高管教练案例"},
    {"title": "竞业限制威胁",
     "description": "软件工程师罗某提出离职后，公司以竞业限制为由威胁他'你去竞对公司就等着吃官司'。罗某因此放弃了更好的offer，在一个不喜欢的岗位继续工作。",
     "pua_types": "威胁恐吓", "analysis": "利用竞业限制协议进行威胁，是职场PUA中的高级手段。很多员工不了解竞业限制的实际法律效力，因此被吓住。",
     "resolution": "罗某咨询了劳动法律师，了解到公司必须在竞业限制期间支付补偿金，且竞业范围必须合理。在律师协助下他与公司协商解除了竞业限制协议。", "source": "劳动法案例库"},
    {"title": "性别歧视+PUA",
     "description": "唐某是技术团队中唯一的女工程师，领导经常说'女生不适合做技术''你差不多就行了不要太拼'。团队讨论时也经常忽略她的发言。",
     "pua_types": "贬低打压", "analysis": "歧视性PUA，利用性别刻板印象进行打压。这种PUA不仅伤害个人，还强化了职场中的结构性不平等。",
     "resolution": "唐某用出色的项目业绩证明了自己的能力。在连续两个季度绩效A+后，领导的态度有所改变。她也参加了公司内部的女工程师社群，获得了支持。", "source": "科技行业女性论坛"},
]

LAW_ENTRIES = list(LAWS)

PSYCHOLOGY_ENTRIES = list(PSYCHOLOGY)

STRATEGIES = [
    {"pua_type": "贬低打压", "category": "即时应对", "content": "保持冷静，要求具体化：'请针对具体工作内容提出建议，我哪些地方可以改进？'",
     "example_dialogue": "领导：你能力不行\n你：请问您指的是哪个项目中的哪些具体问题？我想针对性改进。", "effectiveness": "高"},
    {"pua_type": "贬低打压", "category": "长期策略", "content": "建立客观的自我评价体系。定期记录自己的工作成果和同事的正面反馈，不依赖领导的评价来定义自己的价值。",
     "example_dialogue": "", "effectiveness": "高"},
    {"pua_type": "贬低打压", "category": "行动策略", "content": "保留每次贬低的记录（时间、地点、说话内容），如果涉及公开羞辱，可以向HR或更高层投诉。",
     "example_dialogue": "", "effectiveness": "中"},
    {"pua_type": "贬低打压", "category": "心理建设", "content": "区分'建设性批评'和'破坏性贬低'。前者针对具体问题，后者针对你这个人。不要把PUA当真。",
     "example_dialogue": "", "effectiveness": "高"},
    {"pua_type": "责任推卸", "category": "即时应对", "content": "用事实和证据说话：'关于这件事，我这边已经按照流程完成了X、Y、Z步骤，以下是相关记录。'",
     "example_dialogue": "领导：是你自己没做好\n你：这是我的工作记录，我已完成分配的部分。关于流程中A环节的分工，之前邮件没有明确，是否可以重新确认？", "effectiveness": "高"},
    {"pua_type": "责任推卸", "category": "长期策略", "content": "重要沟通尽量邮件留痕。每次分工、需求变更、决策都要有书面记录，避免事后被甩锅。",
     "example_dialogue": "", "effectiveness": "高"},
    {"pua_type": "责任推卸", "category": "行动策略", "content": "在项目开始前明确分工和责任矩阵，让所有人（包括领导）确认。",
     "example_dialogue": "", "effectiveness": "中"},
    {"pua_type": "情感勒索", "category": "即时应对", "content": "不上钩：'我理解您的期望，我会尽力完成分内工作。'保持专业，不陷入情感对话。",
     "example_dialogue": "领导：我对你太失望了\n你：我理解您的感受。关于这个项目，我们可以按制度流程来处理。", "effectiveness": "高"},
    {"pua_type": "情感勒索", "category": "长期策略", "content": "建立健康的心理边界。工作是契约关系，不是情感关系。不需要为领导的'失望'负责。",
     "example_dialogue": "", "effectiveness": "高"},
    {"pua_type": "情感勒索", "category": "心理建设", "content": "认清情感勒索的本质：对方是在利用你的责任心和愧疚感来控制你。这不是你的问题，是对方的问题。",
     "example_dialogue": "", "effectiveness": "高"},
    {"pua_type": "比较打击", "category": "即时应对", "content": "不参与比较：'我有自己的工作节奏和方式，我会对我的工作结果负责。'",
     "example_dialogue": "领导：你看人家XX做得多好\n你：每个人工作方式不同，我会按照我的节奏完成工作。", "effectiveness": "中"},
    {"pua_type": "比较打击", "category": "长期策略", "content": "关注自己的成长曲线，而不是横向比较。每个人的背景、资源、优势不同，比较没有意义。",
     "example_dialogue": "", "effectiveness": "高"},
    {"pua_type": "比较打击", "category": "行动策略", "content": "如果领导经常比较，可以反问：'我希望了解公司对我的具体期望和目标是什么，以便我更有方向地努力。'",
     "example_dialogue": "", "effectiveness": "中"},
    {"pua_type": "威胁恐吓", "category": "即时应对", "content": "保持镇定，不卑不亢：'好的，我尊重公司的决定。请在正式流程中通知我。'",
     "example_dialogue": "领导：不想干可以走\n你：我尊重公司的决定。如果有需要我配合的流程，请HR正式通知我。", "effectiveness": "高"},
    {"pua_type": "威胁恐吓", "category": "长期策略", "content": "了解劳动法。熟悉劳动合同、了解裁员赔偿标准、保留证据。同时更新简历，保持市场竞争力。",
     "example_dialogue": "", "effectiveness": "高"},
    {"pua_type": "威胁恐吓", "category": "行动策略", "content": "不要口头答应任何事。所有涉及岗位变动、考核、待遇的谈话，都要求书面通知。",
     "example_dialogue": "", "effectiveness": "高"},
    {"pua_type": "过度要求", "category": "即时应对", "content": "要求书面确认：'好的，请发邮件给我确认这个需求的优先级和时间节点。'",
     "example_dialogue": "领导：这周末把这个做完\n你：好的，请发邮件确认这个需求的优先级和时间节点，我会根据现有工作量排期。", "effectiveness": "高"},
    {"pua_type": "过度要求", "category": "长期策略", "content": "学会说'不'。用工作量和优先级说话：'我目前手头有A、B、C三个项目，请问这个新需求的优先级如何？'",
     "example_dialogue": "", "effectiveness": "高"},
    {"pua_type": "过度要求", "category": "行动策略", "content": "记录自己的工作时长和工作量。如果长期超负荷，可以凭记录向HR或劳动监察部门反映。",
     "example_dialogue": "", "effectiveness": "中"},
    {"pua_type": "信息封锁", "category": "即时应对", "content": "从合法合规角度争取信息：'为了完成工作目标，我需要了解相关信息，请通过正式渠道告知我。'",
     "example_dialogue": "领导：这不是你该知道的\n你：为了确保工作方向与公司一致，我希望能了解相关信息。如果涉及保密，请告知我可以了解的范围。", "effectiveness": "中"},
    {"pua_type": "信息封锁", "category": "长期策略", "content": "建立自己的信息网络。通过同事、行业交流、公司公开文档等多渠道获取信息。",
     "example_dialogue": "", "effectiveness": "中"},
    {"pua_type": "忽冷忽热", "category": "即时应对", "content": "保持情绪稳定，不因领导的情绪波动而影响自己的工作节奏。",
     "example_dialogue": "领导（发火后）：上次是我不对，我脾气不好\n你：没关系，我们继续推进工作吧。", "effectiveness": "中"},
    {"pua_type": "忽冷忽热", "category": "长期策略", "content": "不要被偶尔的善意迷惑。建立一个客观的评价体系，不被领导的情绪左右。如果长期如此，考虑换环境。",
     "example_dialogue": "", "effectiveness": "高"},
]

SCENARIOS = [
    {"title": "当众批评", "description": "领导在周会上当众说：'你能力不行，做的东西太差了。'你将如何回应？",
     "options": ["默默忍受，会后加倍努力证明自己", "当场反驳，列举自己的成绩", "平静地说：'请针对具体工作提出建议，我哪些地方可以改进？'", "愤怒地离开会议室"],
     "correct_answer": 2, "explanation": "选项C是最好的回应：既没有忍气吞声，也没有情绪化对抗。要求具体化建议既专业又有力，把对话拉回工作层面。",
     "category": "贬低打压"},
    {"title": "威胁开除", "description": "领导说：'不想干可以走，外面大把人排队。'你怎么回应？",
     "options": ["赶紧认错，表示会努力工作", "说'好的，我尊重公司的决定，请HR正式通知我'", "反驳说'你无权开除我'", "沉默，然后开始找下家"],
     "correct_answer": 1, "explanation": "选项B最得体：不卑不亢，表明尊重流程，同时暗示对方不按流程来就是违法的。既不失礼也维护了自己的权益。",
     "category": "威胁恐吓"},
    {"title": "情感勒索", "description": "领导叹气说：'我对你太失望了，我白培养你了。'应该怎么回应？",
     "options": ["感到愧疚，加班弥补", "说'我理解您的感受，我们可以按制度来处理'", "直接反驳'您没有培养过我'", "跟同事抱怨领导"],
     "correct_answer": 1, "explanation": "选项B最佳：不上情感勒索的钩。'按制度处理'把对话拉回专业层面，避免陷入情感纠缠。",
     "category": "情感勒索"},
    {"title": "比较打击", "description": "领导说：'你看人家XX，同样的工作别人做得比你好多了。'你怎么回应？",
     "options": ["承认自己不如别人", "说'我有自己的工作方式和节奏'，然后继续做好自己的工作", "反呛'那你让他做啊'", "开始模仿XX的工作方式"],
     "correct_answer": 1, "explanation": "选项B最理性：承认每个人有不同节奏，不参与无效比较，同时不卑不亢。",
     "category": "比较打击"},
    {"title": "过度加班", "description": "周五下班前，领导说：'这周末加个班，年轻人要多吃苦。'而你已经连续加班三周了。",
     "options": ["答应加班，不敢拒绝", "说'好的，请发邮件确认这个需求的优先级和时间节点'", "直接拒绝说'我不加'", "口头答应但周末不出现"],
     "correct_answer": 1, "explanation": "选项B最聪明：要求书面确认。如果需求真的紧急，领导会发邮件；如果只是随口一说，往往就会收回。既没有硬顶，也保留了证据。",
     "category": "过度要求"},
    {"title": "信息封锁", "description": "你问领导一个项目的背景信息，领导说：'这不是你该知道的，问那么多干嘛。'",
     "options": ["不再问了，自己猜", "说'为了完成工作目标，我希望能了解相关信息。如果涉及保密，请告知我可以了解的范围'", "向其他同事打听", "向更高层投诉"],
     "correct_answer": 1, "explanation": "选项B最佳：从工作角度争取信息，同时给对方台阶（'涉及保密'）。既坚持了需求，又保持了职业态度。",
     "category": "信息封锁"},
    {"title": "甩锅推责", "description": "项目出了问题，领导说：'是你自己没做好，从自己身上找原因。'但实际上流程和分工本来就不明确。",
     "options": ["认错并道歉", "拿出工作记录说：'这是我的工作记录，已完成分配的部分。关于分工问题，之前没有明确确认过。'", "说'不是我的问题'然后不说话了", "和领导吵架"],
     "correct_answer": 1, "explanation": "选项B用事实说话：拿出具体记录证明自己的部分已完成，同时客观指出分工不明确的问题。既不背锅也不激化矛盾。",
     "category": "责任推卸"},
    {"title": "公开羞辱", "description": "领导在公司大群里@你批评：'你的工作态度有问题，不负责。'实际上只是一个小失误。",
     "options": ["在群里道歉", "私聊领导和他说'这种情况请私下沟通，群内公开批评影响团队氛围'", "也在群里公开反驳", "截图发朋友圈抱怨"],
     "correct_answer": 1, "explanation": "选项B最佳：私聊指出问题，给领导留了面子。如果领导通情达理，会接受建议；如果不接受，你也留下了沟通记录作为后续证据。",
     "category": "贬低打压"},
    {"title": "背黑锅", "description": "系统出了严重故障，其实是开发团队的代码问题，但你的领导让你'承担团队责任'，写检讨。",
     "options": ["写检讨承认错误", "整理完整的故障分析报告，客观说明各环节的责任，提交给相关人员", "直接拒绝写检讨", "辞职"],
     "correct_answer": 1, "explanation": "选项B最专业：用事实和数据说话。一份完整的故障分析报告不仅澄清了责任，还体现了你的专业能力。",
     "category": "责任推卸"},
    {"title": "PUA后给甜头", "description": "领导上午当众批评了你，下午又私下说'上午我语气重了点，你别往心里去，我这是为你好'。你怎么看？",
     "options": ["很感动，觉得领导其实是为自己好", "保持警惕，认识到这是一种忽冷忽热的操控手段，继续做好自己的本职工作", "马上和领导和好如初", "记恨在心"],
     "correct_answer": 1, "explanation": "选项B最清醒：认识到这是典型的操控手段（先攻击再安抚），不因偶尔的善意而放松警惕。保持稳定的工作节奏。",
     "category": "忽冷忽热"},
    {"title": "道德绑架-公司是家", "description": "领导说'公司就是你的家，要有主人翁精神'，要求你周末参加团建活动。",
     "options": ["积极参加，不参加显得没有主人翁精神", "说'我很乐意参加团队活动，请发正式通知和安排'", "直接说不去", "去了但很不情愿"],
     "correct_answer": 1, "explanation": "选项B巧妙：不直接拒绝，但要求正式通知。很多'公司是家'式的口头要求经不起正式流程的检验。",
     "category": "过度要求"},
    {"title": "新人入职PUA", "description": "你刚入职一个月，领导说'你一个新人有什么资格提建议，先做好自己的事情'。你有一条很好的建议想提。",
     "options": ["再也不提建议了", "把建议写成文档，通过邮件发给领导，说'这是我的初步想法，请指正'", "直接找更高层提", "跟同事抱怨"],
     "correct_answer": 1, "explanation": "选项B既保持了积极性，又用更谦虚的方式表达。通过邮件发送也留下了你是主动贡献者的记录。",
     "category": "贬低打压"},
    {"title": "考核威胁", "description": "绩效评估时，领导说'你的表现很一般，考虑你的去留问题。'但你的KPI其实都达标了。",
     "options": ["恐惧，开始拼命表现", "说'请明确说明我的KPI哪些没有达标，以及改进的具体要求'", "直接反驳KPI数据", "开始找下家"],
     "correct_answer": 1, "explanation": "选项B用数据说话：要求明确具体的改进要求。如果领导说不出具体问题，说明威胁没有依据。这也为后续可能的仲裁保留了证据。",
     "category": "威胁恐吓"},
    {"title": "被抢功", "description": "你做的方案，领导在汇报时说是他做的，只字不提你的贡献。你怎么处理？",
     "options": ["忍了，领导开心就好", "在后续的项目文档和邮件中明确标注自己的贡献，同时在合适的场合展示自己的工作", "直接当众拆穿领导", "不再努力工作了"],
     "correct_answer": 1, "explanation": "选项B是最聪明的做法：不直接对抗，但通过正式渠道（文档、邮件、周报）客观记录和展示自己的贡献。长期来看，真正的能力藏不住。",
     "category": "责任推卸"},
    {"title": "不合理截止日期", "description": "领导给你安排了一个明显不合理的截止日期（正常需要一周，只给两天）。你怎么应对？",
     "options": ["熬夜赶工，接受这个deadline", "说'这个时间可能比较紧张，我可以先做一个初步方案。如果要完整交付，需要调整到X天。请确认优先级。'", "直接拒绝说做不完", "先答应下来，到时候延期"],
     "correct_answer": 1, "explanation": "选项B最专业：不直接拒绝，而是给出合理的替代方案和排期。让领导做选择题而不是判断题。",
     "category": "过度要求"},
    {"title": "质疑能力", "description": "领导说'你也就这样了，水平有限。'你其实刚完成了一个很成功的项目。",
     "options": ["怀疑自己是不是真的能力不行", "说'刚完成的XX项目取得了不错的成果，我会继续努力。请针对未来的工作给出具体建议。'", "列举自己所有成绩反驳", "心灰意冷"],
     "correct_answer": 1, "explanation": "选项B是用事实说话的最佳示范：先客观陈述已取得的成果，再把对话引向建设性的方向。不卑不亢，有理有据。",
     "category": "贬低打压"},
    {"title": "深夜安排工作", "description": "晚上11点，领导在工作群发消息安排明天一早要的方案。你怎么处理？",
     "options": ["当晚熬夜做出来", "明早回复：'收到，我今天白天会优先处理这个方案，预计X点前完成。'", "装作没看见", "在群里拒绝"],
     "correct_answer": 1, "explanation": "选项B既回应了领导，又暗示了'白天工作时间处理'的合理边界。深夜安排工作本身就不合理，不必配合。",
     "category": "过度要求"},
    {"title": "被边缘化", "description": "领导不让你参加重要的项目会议，说'你不需要参加，有需要会通知你。'但会议讨论的内容直接关系到你的工作。",
     "options": ["被动等待通知", "发邮件给领导：'为了对齐工作方向，我希望能参加相关会议。如果确实不合适，请告知会议结论和待办事项。'", "偷偷溜进去听", "不管了，反正没让我参加"],
     "correct_answer": 1, "explanation": "选项B既表达了参与的合理诉求，又给对方留了余地。如果领导仍拒绝，至少你有了正式请求的记录。",
     "category": "信息封锁"},
    {"title": "性别偏见", "description": "领导说'女生做技术不行，你差不多就行了'。你怎么回应？",
     "options": ["忍气吞声，证明自己", "说'我的工作成果会证明我的能力，请针对技术方案本身提建议'", "大哭大闹", "找HR投诉"],
     "correct_answer": 1, "explanation": "选项B最有力：不用情绪对抗，用工作成果说话。同时把话题引回专业层面，不让偏见主导对话。",
     "category": "贬低打压"},
    {"title": "同事甩锅", "description": "合作同事在领导面前说'这部分是XX（你）负责的，他没做好'，但实际上分工根本没有明确过。",
     "options": ["当场反驳说不是自己的责任", "说'关于这个项目的分工，我们之前没有明确确认过。我整理了以实际情况记录，大家看一下。'", "默默承担下来", "和同事私下吵架"],
     "correct_answer": 1, "explanation": "选项B用客观事实说话：不指责对方，但清楚说明分工不明确的事实。既澄清了自己，又指出了问题所在。",
     "category": "责任推卸"},
    {"title": "虚假承诺", "description": "领导承诺项目完成后给你晋升，但项目完成后却只字不提。你去问，他说'你要以大局为重，不要只盯着个人利益'。",
     "options": ["算了，领导可能有难处", "说'我理解公司有公司的考量。希望关于晋升能有明确的时间表和标准，让我有努力的方向。'", "跟领导吵架说他不守信用", "直接辞职"],
     "correct_answer": 1, "explanation": "选项B把模糊承诺转化为明确标准。要求具体的时间表和标准，让对方不能再用空头支票敷衍。",
     "category": "情感勒索"},
    {"title": "被当众比较绩效", "description": "领导在部门会议上公开所有人的绩效排名，你的排名靠后，领导说'今年绩效最差的要淘汰'。",
     "options": ["感到羞耻和恐惧", "会后找领导：'关于绩效改进，我希望有具体的计划和目标，而不是公开排名的方式'", "当场反驳绩效不公平", "辞职"],
     "correct_answer": 1, "explanation": "选项B既表达了对绩效改进的积极态度，又委婉地批评了公开排名的方式。私聊沟通给双方留了余地。",
     "category": "比较打击"},
    {"title": "不合理分工", "description": "领导把离职同事的工作全部交给你，没有加薪也没有调整title，说'能者多劳，我相信你的能力'。",
     "options": ["接受，更加努力工作", "说'我理解团队目前的困难。请确认新增工作的优先级，以及对我的职业发展和薪酬是否有相应调整？'", "直接拒绝做额外工作", "不情不愿地接下"],
     "correct_answer": 1, "explanation": "选项B认可了团队的需求，同时提出了合理诉求：优先级、职业发展、薪酬。这是职场谈判的正确方式。",
     "category": "过度要求"},
    {"title": "被PUA到想离职", "description": "你已经连续被领导PUA半年，感到身心俱疲。想离职但又担心简历不好看，也担心找不到更好的工作。应该怎么做？",
     "options": ["继续忍耐，骑驴找马", "裸辞调整心态", "开始更新简历、面试、同时保留PUA证据，做好仲裁准备", "和领导当面冲突"],
     "correct_answer": 2, "explanation": "选项C最理性：不要裸辞（影响谈判地位），也不要继续忍耐（损害身心健康）。一边面试一边保留证据，找好下家后可以谈判赔偿。",
     "category": "威胁恐吓"},
]


def seed_database(db: Database):
    """Populate database with seed data"""
    conn = db.conn

    # Clear existing data
    for table in ["patterns", "cases", "laws", "psychology", "strategies", "scenarios"]:
        conn.execute(f"DELETE FROM {table}")

    # Seed patterns
    for p in PATTERN_ENTRIES:
        conn.execute(
            "INSERT INTO patterns (category, pattern_text, keywords, real_intent, severity) VALUES (?,?,?,?,?)",
            (p["category"], p["pattern_text"], p["keywords"], p["real_intent"], p["severity"]),
        )

    # Seed cases
    for c in CASES:
        conn.execute(
            "INSERT INTO cases (title, description, pua_types, analysis, resolution, source) VALUES (?,?,?,?,?,?)",
            (c["title"], c["description"], c["pua_types"], c["analysis"], c["resolution"], c["source"]),
        )

    # Seed laws
    for l in LAW_ENTRIES:
        conn.execute(
            "INSERT INTO laws (name, category, content, explanation, applicable_situations) VALUES (?,?,?,?,?)",
            (l["name"], l["category"], l["content"], l["explanation"], l["applicable_situations"]),
        )

    # Seed psychology
    for p in PSYCHOLOGY_ENTRIES:
        conn.execute(
            "INSERT INTO psychology (theory_name, description, mechanisms, related_patterns, refs) VALUES (?,?,?,?,?)",
            (p["theory_name"], p["description"], p["mechanisms"], p["related_patterns"], p["refs"]),
        )

    # Seed strategies
    for s in STRATEGIES:
        conn.execute(
            "INSERT INTO strategies (pua_type, category, content, example_dialogue, effectiveness) VALUES (?,?,?,?,?)",
            (s["pua_type"], s["category"], s["content"], s["example_dialogue"], s["effectiveness"]),
        )

    # Seed scenarios
    for s in SCENARIOS:
        conn.execute(
            "INSERT INTO scenarios (title, description, options_json, correct_answer, explanation, category) VALUES (?,?,?,?,?,?)",
            (s["title"], s["description"], json.dumps(s["options"], ensure_ascii=False), s["correct_answer"], s["explanation"], s["category"]),
        )

    conn.commit()
    print(f"Seeded: {len(PATTERN_ENTRIES)} patterns, {len(CASES)} cases, {len(LAW_ENTRIES)} laws, "
          f"{len(PSYCHOLOGY_ENTRIES)} psychology theories, {len(STRATEGIES)} strategies, {len(SCENARIOS)} scenarios")


if __name__ == "__main__":
    db = Database()
    db.connect()
    seed_database(db)
    db.close()
