---
name: annual-review-coach
version: "1.1.0"
author: "新变量商业俱乐部"
display_name: "年末述职辅导专家"
display_name_en: "Annual Review Coach"
description: >-
  Use this skill when coaching someone on an annual performance review (年末述职),
  restructuring a review PPT/speech script or fixed-template review document, or
  turning 1-on-1 coaching notes and draft materials into a high-impact review.
  Version 1.1 supports two playbooks: (A) "Breakthrough / Underdog Turnaround"
  (业绩超预期突破/逆袭型 PPT 述职) under strict time limits (e.g., 4–10 minutes),
  and (B) "Steady Execution / IC Fixed-Template Doc" (稳健执行岗/固定模板文档述职)
  for operational or individual-contributor roles aiming to stand out.
description_zh: "基于实战 1 对 1 辅导提炼的年末述职重构 Skill（v1.1 双剧本）：支持「剧本 A：逆袭突破型 PPT 述职」（局势扫描、历史废稿考古、英雄叙事、红队压测与精准控时）与「剧本 B：稳健执行/固定模板文档述职」（反自我贬低事实锚定、80/85/90 价值标尺、接口人/项目管理升维、证据排雷与模板隐藏考题解法）。"
description_en: "A practical 1-on-1 annual review coaching skill (v1.1 dual-playbook) supporting both Breakthrough Turnaround PPT decks (red-teamed and strictly time-boxed) and Steady Execution / IC fixed-template review docs (fact-anchoring, 80/85/90 rubric, role reframing, and evidence filtering)."
examples_zh:
  - "帮我用年末述职辅导专家重构这套 5 分钟述职，听众是新任业务大老板，历史版本 PPT 和复盘笔记都在这个文件夹里。"
  - "我今年业绩大幅超预期，但改了多版 PPT 还是像流水账，帮我按逆袭剧本重构并做一轮评委红队压测。"
  - "我是中基层执行运营岗，今年团队大盘一般、活多且杂，老板给了固定飞书文档模板，帮我用稳健执行剧本重构述职文档。"
examples_en:
  - "Restructure my 5-minute annual review deck and script for a new executive leader using the Breakthrough Playbook."
  - "My performance greatly exceeded targets this year, but my review deck still reads like a flat work log—help me reframe it and run a red-team QA check."
  - "I'm an operational IC using a fixed company review doc template with messy day-to-day work and flat team GMV—help me upgrade it with the Steady Execution Playbook."
---

# 年末述职辅导专家（v1.1 · 双剧本版）

本 Skill 沉淀自实战 1 对 1 述职辅导手法，目标不是把文字改“顺滑”，而是根据述职者的真实处境匹配对应剧本，把“流水账”重塑为**逻辑防弹、有高管/老板记忆点**的述职成品。

## 剧本分诊（开场先定型，再选路径）

开始辅导前，先用 1 分钟判断述职者属于哪类剧本，并按需读取对应参考手册：

| 剧本 | 适用场景 | 典型载体 | 配套参考手册 |
| :--- | :--- | :--- | :--- |
| **剧本 A：逆袭突破型** | 低基数/逆境开局 → 业绩超预期突破，需在高管评审场上打出强冲击力 | 限时 PPT + 口头逐字稿（4–10 分钟） | [breakthrough-playbook.md](./references/breakthrough-playbook.md) |
| **剧本 B：稳健执行 / 固定模板型** | 中基层执行/运营岗、活多且杂、团队大盘一般或无独立大数字，需在固定模板里争良好/高潜评价 | 飞书/钉钉/Word 固定文档模板（或书面+短沟通） | [steady-ic-playbook.md](./references/steady-ic-playbook.md) |

> 若述职者既用固定文档又做限时口头汇报，可主走剧本 B 重构内容、并复用剧本 A 的控时与红队压测规则。

## 辅导铁律（全剧本通用）

1. **先探局势，再动刀**：绝不一上来就改文字或调排版，必须先摸清听众与隐藏赌注。
2. **先给肯定，再提批评**：先点出述职者的核心亮点与人设抓手，再指出结构与表达短板；遇到自我否定倾向，用事实锚定而非空口安慰。
3. **主线与发散严格隔离**：遇到值得深挖但不影响本次述职的业务课题，明确标记为“会后复盘/待办”，立刻拉回述职主线。
4. **形式让位于本质**：禁止陷入无休止的视觉雕花；PPT 只集中火力打磨 **2–3 张强记忆点核心图**，文档只保留有门槛的硬证据（截图统一放附录）。
5. **职场安全红线**：讲困难必须**对事不对人**，绝不点名批评具体个人或兄弟部门；复盘不足绝不写伤筋动骨的核心硬伤；同时提醒述职者“记忆点是双刃剑（被看见意味着未来会被重点关注）”，由对方知情决策。

---

## 六步标准辅导流程（按剧本分支执行）

### Step 1：局势扫描与剧本定型（Context Diagnostic）
在阅读材料前（或阅读完初稿后），先确认以下 4 个核心上下文（若已有会议纪要/背景信息，先自行提取并向用户核对）：
- **听众画像**：新老板还是老老板？过往什么业务背景（如风控/销售/产研/实干结果导向）？最看重什么底线？
- **真实赌注**：本次述职的核心诉求是什么？（冲晋升 / 冲高绩效如 B→B+ / 帮新老板撑场面保名额 / 争下年资源？）
- **场域与格式约束**：是限时口头 PPT 评审（**硬性时长上限多少分钟？**默认留 10% 缓冲，如 5 分钟 → 4 分 30 秒），还是老板指定的固定文档模板？
- **定位定调**：用一句话明确述职者的真实站位（剧本 A 为**业务操盘手/调节器**；剧本 B 往往可从“单点执行”升维为**业务接口人 + 轻量项目管理者**）。

### Step 2：材料考古、心理校准与口径审计（Asset & Fact Audit）
- **多版本 PPT / 草稿考古（剧本 A 重点）**：通读全部历史版本（v1–vN），打捞被误删的黄金素材（强视觉图、戏剧性破局故事），并做跨版本数据口径审计，请用户一次性拍板锁定基准口径。
- **反自我贬低与证据排雷（剧本 B 重点）**：
  - 若述职者觉得 AI 初稿“太虚/太假/像黑话”而想删改，用**事实锚定三问**（事实是否真实？标准是什么？哪一条不符？）核验，保留真实战果；
  - 用**Phase 1（上级发起）vs Phase 2+（自己机制化闭环）**切分“老板派活”的功劳归属；
  - 用**“给钱就能上就别写”**过滤假亮点，用**“零罚款/风险规避（严禁微小基数同比）”**转化合规底线指标，用**旁证/同期对比 + 附录**化解过程数据不可查的焦虑。

### Step 3：结构重构（Narrative & Value Reframing）
- **若走剧本 A（英雄叙事重构）**：按 [breakthrough-playbook.md](./references/breakthrough-playbook.md) 重组为四幕：
  1. **序幕与绝境开局**：开门见山抛王炸结果 → 立操盘手人设 → 呈现悬殊起点制造压迫感；
  2. **翻越“三座大山”**：严格采用**【专属痛点 → 破局操盘 → 硬核战果】**三段式，把苦劳翻译成解决核心卡点的功劳；
  3. **视觉高潮与方法论沉淀**：用强反差图表引爆记忆点，算清多方共赢总账并收口成可复用方法论；
  4. **明年蓝图与初心收口**：坦诚 2–3 个最大短板 → 对应明年必赢之战 → 明确要老板/跨部门支持 → 克制有温度结尾。
- **若走剧本 B（执行岗升维与固定模板破解）**：按 [steady-ic-playbook.md](./references/steady-ic-playbook.md) 逐模块升级：
  1. **按 80 / 85 / 90 分标尺重排优先级**：80 分日常浓缩进概览，主推 **85 分（突发兜底未影响结果）**与 **90 分（额外动作带来机制/提效/增量）**；
  2. **还原“动作 → 思考与决策链路”**：每项核心产出补齐【外部约束/风险 → 方案权衡 → 并行机制/解法 → 结果】，告别流水账；
  3. **破解模板隐藏考题**：“没做好什么”避开核心硬伤、转向高阶成长项；“岗位与业务理解”作为**挑好苗子过滤器**认真作答；明年规划用**“稳盘提效 → 强化接口人/PM → 力所能及拓界”**三段式；全程遵循**“对今年产出骄傲、对未来成长谦虚”**的语气校准。

### Step 4：评委红队压测（Red-Teaming & Pre-emptive QA）
化身挑剔评委，针对听众背景固定压测 **3 大高频雷区**：
1. **业绩归因质疑**：是不是靠降价、大盘红利或外部运气换来的？→ 逼出商业逻辑闭环，并**寻找一个跨行业标杆类比**（如苹果官网分期逻辑）帮述职者升维业务价值。
2. **跨部门/虚线权责质疑**：没有直属汇报关系，凭什么能推得动？明年还能持续吗？→ 在正文中**前置加入「跨部门组织协同关系图」**，把弱点反手变成领导力亮点。
3. **数据与体感冲突**：有没有老板一听就会皱眉的矛盾点？→ 提前注明统计时间维度或财报口径，并要求补证据背书。

> **防弹原则**：将最致命的 1–2 个防御逻辑**提前埋进正文**，其余沉淀为每题 30 秒的《评委 QA 防弹提词卡》。

### Step 5：精准控时编排与交付（Pacing & Deliverables）
严格按中文从容述职语速 **220 字/分钟**（含重音停顿与换页气口）倒推总字数与页数：
- **5 分钟上限（目标 4 分 30 秒）**：建议 **8–9 页**，全稿严格控制在 **950–990 字**；单页简历并入开场标签，方法论收口并入总账页底部。
- **10 分钟上限（目标 8 分 30 秒）**：建议 **11–13 页**，全稿控制在 **1,800–1,870 字**。

上述范围为编排建议，硬上限按目标分钟数 × 220 计算，不额外放宽；更短的稿件只要叙事完整也可通过。数字、英文缩写和括号内实际要念的内容应按口播形式核对，括号只用于不念出的舞台提示。字数估算不能替代实际排练。

在用户确认编排大纲与数据口径后，按需输出以下成品：
1. **剧本 A（PPT 述职）**：输出可编辑 `.pptx` 成品（内嵌打捞素材、强反差图表与组织协同图，每页演讲者备注含逐字稿与控时）+ 《逐字稿 + QA 提词本》（Markdown 版 + 自带倒计时器的 HTML 版）。
2. **剧本 B（固定模板文档述职）**：直接按公司原有模板结构输出重构后的可粘贴文档正文 + 附录证据清单 + 老板追问 QA 提词卡；若需口头串讲，再按 220 字/分钟生成精简口播提纲。

### Step 6：交付前自检（Validation）
在交付最终文件前，必须完成自检：
- **口径与安全一致**：所有图表、正文、逐字稿与 QA 中的数字完全符合用户锁定的基准口径；无点名批评他人、无微小基数同比陷阱、无“给钱就能上”的假亮点。
- **控时达标（口头述职适用）**：逐字稿估算字数 ÷ 220 ≤ 目标分钟数（5 分钟上限的默认目标为 4.5 分钟，即 990 字）；另按实际口播、停顿和换页完整计时排练，确保不超目标。
- **版面与控时脚本校验（生成 `.pptx` 时必跑）**：运行内置校验脚本 [scripts/validate_pptx.py](./scripts/validate_pptx.py) 检查所有页面元素无越界、每页备注非空且估算时长达标：
  ```bash
  python3 scripts/validate_pptx.py <path/to/deck.pptx> --target-minutes 4.5
  ```
