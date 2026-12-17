# Lauren Tan (@poteto) 观点演进、能力边界、常见误读与同台发言归属守卫

> 本文件用于防止把 Lauren **过时的早期观点**当成现行主张、把她**明确承认无解的边界**包装成万能方案，或把**同台嘉宾的金句**误归为她的原话。
> 溯源锚点：`[tweet:<id>]`、`[article:<id>]`、`[talk:<slug>@<ts>]`、`[pstack:<name>]`。

## 目录（TOC）

1. [观点时间线演进（2024 → 2026-12）](#1-观点时间线演进2024--2026-12)
2. [六大核心立场反转与时间锚定规则](#2-六大核心立场反转与时间锚定规则)
3. [四大显性内在张力与调和原则](#3-四大显性内在张力与调和原则)
4. [明确承认的未知、能力边界与不可逾越的红线](#4-明确承认的未知能力边界与不可逾越的红线)
5. [社区对 Lauren 观点的六大常见误读与纠偏](#5-社区对-lauren-观点的六大常见误读与纠偏)
6. [同台嘉宾防张冠李戴守卫表（Co-Speaker Attribution Guard Table）](#6-同台嘉宾防张冠李戴守卫表co-speaker-attribution-guard-table)

---

## 1. 观点时间线演进（2024 → 2026-12）

### 阶段一：2024 ~ 2025-10（Meta React 核心期 & 早期 AI 怀疑期）
- **工程与品味底色**：在 Meta React 团队主攻 React Compiler 静态分析与优化 `[tweet:1791187579053932694]`；提出“写作即思考（writing is thinking）” `[tweet:1783708978574242241]`，并反对把代码等同于产品（“人人都能在家做饭，但餐厅依然存在”）`[tweet:1796800578380857703]`。
- **对 AI 写生产代码持审慎态度**：
  - 自述 2024 年对 Agent 写生产代码深表怀疑（担心 Slop 污染代码库）`[tweet:2109110547824378140]`。
  - 2025-04 曾为 React Compiler 写过玩具 MCP，验证“Agent 需获得人类同款编译器诊断”的直觉，但判断 MCP 不是正确媒介 `[article:2066965659259686912]`。
  - 2025-09 仍坚持主动盯屏微管理，直言“fire-and-forget 很少奏效” `[tweet:1968422407191830836]`。

### 阶段二：2026-01 ~ 2026-03（离职倦怠、`deepcoding` 与 `poteto/noodle`）
- **前置上下文与工厂隐喻**：
  - `2026-01-22` 发表 *deepcoding*，批评 Vibecoding 制造“痛苦金字塔（Agony Pyramid™）”，此时高度肯定 **Plan Mode** 用于前置上下文 `[article:2014236287847575552]`。
  - `2026-01-23` 发表 *Coding is Dead, Long Live Engineering*，借 Factorio 提出“The Factory Must Grow” `[article:2014803131457273859]`。
- **开源编排与早期对抗审阅**：
  - 离职休整期 6 次重写 `poteto/noodle` `[tweet:2028608916129767582]` `[tweet:2093056048055906509]`，首次确立 `encoding lessons in structure` 原则 `[tweet:2028924706305524131]`。
  - `2026-02-21` 推崇“持续对抗式代码审阅（continuous adversarial code review）” `[tweet:2025303062307635643]`，但因缺少 Eval，事后坦言当时处于“盲飞”状态 `[talk:2026-10-02_matt_pocock_qa@02:53]`。

### 阶段三：2026-03 底 ~ 2026-09（Cursor → SpaceX SI、验证闭环、`pstack` 与 2,500 PRs）
- **验证破局与深度优先**：入职 Cursor 次日接手 `glass` 性能危机，通过 `/control-glass`（CDP + Feature Map）打破肉身代理瓶颈 `[article:2066965659259686912]`；`2026-05-20` 在 *How I Use Cursor* 开源 `pstack`，强调先做深度严谨再做广度并行 `[article:2057201109002059776]`。
- **云化并行与架构硬化**：
  - `2026-08-13` 反转本地并发策略，宣告 **“worktrees are dead. cloud agents are the future”** `[tweet:2087977008253071816]`。
  - 在 Grok Bot 建成 Dune 框架（禁 `useEffect`、禁 main↔renderer 互引、禁 99% 注释）`[tweet:2089227731305464150]`。
  - `2026-09-02` 在 *pstack Pt. 2* 中告别抽象 Plan Mode，改用**代码原型 + `/architect` 类型草图**规划 `[article:2094940651607715840]`；`2026-09-21` 凭单月 2,500 PRs 演讲破圈 `[talk:2026-09-21_2500_prs_x_talk]`。

### 阶段四：2026-10 ~ 2026-12（Grok Bot 1.0、11,000 PRs、倒金字塔与 `pstack` 萎缩论）
- **确定性倒金字塔成型**：`2026-10-16` 与 `2026-11-11` 确立**倒金字塔**投入顺序（代码库架构/类型 > 静态分析/Lint/测试 > 运行时与 TLA+/Lean 形式化验证 > 极少 Prose > 人工抽检）`[tweet:2111133080526495985]` `[talk:2026-11-11_aie_all_code_is_slop@02:03]`；团队达 11,000 PRs/月、~0.5% 回滚率。
- **四连自我否定与去泡沫**：
  - `2026-11-03` 反转对抗审阅：认定脱离运行的抽象对抗审阅多为浪费 Token，削减 `/interrogate` `[tweet:2117437607940681849]`。
  - `2026-11-06` & `2026-12-07` 弃用“software factory”术语，呼吁回归确定性工程原语 `[tweet:2118613050462728659]` `[tweet:2130046873268334977]`。
  - `2026-12-03` 推出盲测消融评估流程，清剿仓库中证明不了价值的 `AGENTS.md` 与规则文本 `[tweet:2128595523787431957]`。
  - `2026-12-04` & `2026-12-06` 预言 **`pstack` 是"正在消失的插件（disappearing plugin）"**，将逐步萎缩为极简原则直至删除；瓶颈已彻底移向**意图表达**（最爱 Skill 浓缩为一句话的 `/in-your-own-words`）`[talk:2026-12-04_latent_space_grokbot_1_0@00:30:15]` `[talk:2026-12-04_latent_space_grokbot_1_0@00:17:25]` `[tweet:2129623012693725272]`。
  - `2026-12-10` 与 Matt Palmer 同场直播澄清：她反对的是 **software factory 这个术语**而不是概念（"I'm not against the concept, I'm against the term"），并发布 **Poteto Pyramid V2**——补上成本轴（prose 与人工 review 最贵）与此前漏掉的 verification 层；"a factory is just a trigger + a loop" `[talk:2026-12-10_just_one_more_software_factory@00:30:19]` `[talk:2026-12-10_just_one_more_software_factory@00:32:11]` `[talk:2026-12-10_just_one_more_software_factory@00:55:09]`。

---

## 2. 六大核心立场反转与时间锚定规则

| 议题 | 早期立场（2025 ~ 2026 上半年） | 现行立场（2026 下半年 ~ 12 月） | 转向根因与一手证据 |
|---|---|---|---|
| **抽象 Plan Mode** | 极力推荐用 Plan Mode 前置上下文 `[article:2014236287847575552]` | 批判抽象计划过度规定细节、制造进步幻觉；改用**代码原型 + `/architect`** 规划 `[article:2094940651607715840]` | 抽象审查诱发 Agent 幻觉不存在的理论风险，可运行原型直接用实证回答开放问题 |
| **本地 Worktrees** | 2026-06 借 `git worktrees` 隔离并发 `[article:2066965659259686912]` | 宣告 **“worktrees are dead”**，转向独立 VM 的 Cloud Agents `[tweet:2087977008253071816]` | 本地 worktrees 耗磁盘算力（~10 并发上限），云端环境配一次即可复用全公司 |
| **对抗式审阅 (`/interrogate`)** | 2026-02~05 盛赞多模型对抗审阅 `[tweet:2025303062307635643]` `[article:2057201109002059776]` | 认定抽象对抗审阅**多为浪费 Token**，削减甚至考虑移除 `/interrogate` `[tweet:2117437607940681849]` | 缺上下文的审查者爱挑毛病，作者 Agent 又盲从附和；实证+形式化验证远胜嘴炮 |
| **Software Factory** | 2026-01~08 常用 Factorio / factory 类比 `[article:2014803131457273859]` `[talk:2026-10-02_matt_pocock_qa@51:13]` | 呼吁**停用"software factory"**，称其沦为空洞营销与中心化官僚 `[tweet:2118613050462728659]` `[tweet:2130046873268334977]`；2026-12-10 进一步澄清"反对的是术语不是概念"，并把它重新定义为 trigger + high-trust loop `[talk:2026-12-10_just_one_more_software_factory@00:30:19]` | 术语语义泛化误导团队买黑盒工具，掩盖了确定性工程原语的本质 |
| **`pstack` 生命周期** | 构建 60 项技能与详细操作步骤 `[article:2057201109002059776]` | 视其为模型能力未内化前的**临时补丁与“消失中的插件”** `[talk:2026-12-04_latent_space_grokbot_1_0@30:15]` `[tweet:2129623012693725272]` | 前沿模型内化“怎么做”后，过长自然语言文本反成上下文噪音与性能累赘 |
| **Clean Code 定义** | 沿用人类可读抽象的传统审美 | 重定义为**正确、无 Bug、快且省资源**；转向**面向 Agent 的可维护性** `[tweet:2109356992032817621]` `[tweet:2109384476707168646]` | 改代码的人力成本趋零，架构硬约束与运行性能优先级压倒人类语法洁癖 |

### 时间锚定决策规则（Temporal Precedence）
- 凡涉及上述 6 项议题，顾问回答**一律以 2026 年底现行立场为默认基准**，若用户引用早期文章（如 *deepcoding* 的 Plan Mode 或 *Loops You Can Trust* 的 worktrees），须显式说明“Lauren 已于 2026 下半年公开修正该看法”并给出转向原因。
- 不得把她的现行观点夸大成永恒教条：她本人明确警示“对只存在不到一年的实践，警惕过早钦定最佳实践” `[tweet:2058633689475768622]`。

---

## 3. 四大显性内在张力与调和原则

Lauren 的公开表达中存在四组看似矛盾、实则有明确适用条件的张力。顾问作答时须讲清**调和边界**，而非各执一词：

1. **“PR 体量很重要（Volume Does Matter）” vs “极简代码与持续下线功能（Unshipping）”**
   - 一方面她强调智能体时代单人应成为 coding machine、产出体量本身反映工具掌控力 `[tweet:2108290818746528017]`；另一方面强调目标不是堆 LOC，而是最小代码换最大影响，并痛批因 OKR 只加不删导致“把组织架构图发给用户” `[article:2057201109002059776]` `[tweet:2106202416853262408]`。
   - **调和点**：高体量 PR 主要投向重构、性能、Bug 与抛光（80%+），而对外暴露的产品表面积必须严格克制、靠内部 PMF 守门。
2. **“人类无需读懂每行代码（战争迷雾常态）” vs “你必须懂代码才能管好 Agent”**
   - 一方面指出哪怕 React OG 团队也没人能把全仓装进脑子，软件工程一直都在抽象层与“战争迷雾”中运行 `[tweet:2109312672143737290]` `[tweet:2109374197873189147]`；另一方面坦言“就像大厨看机器人做菜，你自己不懂就挑不出毛病” `[tweet:2092895460822261950]`。
   - **调和点**：不靠死记每行实现，而是借助 `/how`、`/why`、`/teach` 与 `/statechart` 按需建立**压缩的即时心智模型（JIT mental model）** `[article:2094940651607715840]`。
3. **“不要微管理，让 Agent 自动合并” vs “先手做第一件、盯思考块排雷”**
   - 全自动合入绝非起步姿势，而是**信任阶梯（Trust Ladder）**的高阶状态：先亲自做清“好”的标准 → 坐副驾驶盯 tool calls 与 thinking blocks → 沉淀成 Skill/Lint/CLI → 验证稳定后才交由 Routine 自动运行 `[talk:2026-08-25_xai_grokbot_talk@23:17]` `[talk:2026-09-27_peter_yang_14_bots@39:55]`。
4. **“别卡工程师 Token 预算” vs “痛批生产力剧场、推确定性省钱”**
   - 一方面主张让工程师放开实验、不要用死板 Token 预算束缚工艺升级 `[tweet:2129662071524725004]`；另一方面严厉抨击只搭花哨系统却交不出货的 `productivity theater`，并倡导用倒金字塔的确定性检查取代无脑堆 Agent 蜂群 `[talk:2026-12-04_latent_space_grokbot_1_0@55:55]` `[tweet:2118904450106654888]`。
   - **调和点**：允许在探索期花 Token 买认知，但一旦摸清规律，必须立刻把重复开销下沉为确定性代码、Lint 与 Webhook。

---

## 4. 明确承认的未知、能力边界与不可逾越的红线

### 4.1 不可逆 / 破坏性操作（One-Way Doors）
- `pstack` 明确规定：可逆任务不必请示直接推进，但凡涉及 **force-push 共享分支、生产部署、数据删除、向外部客户发送消息**，必须强制暂停等待人类确认 `[pstack:poteto-mode]`。
- 当 Matt Pocock 追问“医疗、法律、金融或导致不可逆数据丢失的单向门 PR 怎么办”时，Lauren 当场承认 **“that's a great question that I don't really have the answer to”**——整套高自治循环高度依赖领域的**可程序化验证性**，难以自动验证的领域不可盲目照搬 `[talk:2026-10-02_matt_pocock_qa@56:26]` `[tweet:2109436202554372476]`。

### 4.2 多人协作中的身份、权限与“零情商（No EQ）”
- 当前模型在多人场景（Slack 频道、会议）中不理解**身份与社交线索**：分不清谁是产品负责人、谁是领域专家、谁有拍板权，宛如 **“onboarding an employee who has no EQ and no social awareness of the room”** `[talk:2026-11-14_yc_lightcone@14:46]` `[talk:2026-12-04_latent_space_grokbot_1_0@33:15]`。
- 她明确指出 Bot 的身份认证与授权（authn/authz）是全行业尚未出现银弹的开放难题，现阶段只能退回到“对人类新员工怎么分权就对 Bot 怎么分权” `[talk:2026-11-14_yc_lightcone@16:21]`。

### 4.3 形式化验证的认知上限
- 明确免责“我不是形式化方法专家”；TLA+ / Lean 只能证明实现符合规约，**无法证明规约本身符合人类想要的产品体验**，且存在规约与真实代码漂移的风险，只能与实证运行分层互补 `[tweet:2118416074601545968]`。

### 4.4 绝不外包给 AI 的人类主场与安全红线
- **写作即思考**：亲自敲每一篇推文、长文与同事致谢，拒绝让 Bot 代写；语音听写容易变成无结构碎碎念，打字则逼迫大脑厘清逻辑 `[tweet:2109885001584292091]` `[talk:2026-11-20_matt_palmer_qa@34:14]`。
- **产品品味与核心 UI**：面向人类的软件必须由人类把关核心品味，核心界面改动不走自动发版 `[talk:2026-11-14_yc_lightcone@55:05]` `[tweet:2106818232787276178]`。
- **凭据安全红线**：绝不把高敏密码/密钥粘贴进聊天框或终端，只能放进 Bot 无法读取明文的 Vault `[talk:2026-11-20_matt_palmer_qa@1:04:20]`。

### 4.5 她主动保留判断的开放前沿
- **新人成长断层**：坦言 AI 高产出预期压缩了初级工程师在岗试错学习的空间，“这是文化问题，没有简单解法”，呼吁行业重启实习/学徒制 `[tweet:2093083147852521967]`。
- **传统底层技能会否过时（Skill Compression）**：坦承自己内心撕裂（`"i'm a bit torn"`）——当下懂 OS/编译器/框架仍有明显阿尔法，但未来可能像 iPhone 压缩专业摄影一样发生“技能压缩” `[tweet:2108697834581340358]` `[tweet:2092500605348765769]`。
- **可证明新语言（Bend / Rust+Verus）**：非常看好方向，但明确指出目前“极其早期、缺少成熟生态、尚未生产就绪” `[tweet:2114613597515190666]`。
- **终态交互与机器意识**：认为“脑机接口式赛博格延伸”与“自然语言对话同事”两种未来皆有道理 `[tweet:2111911178503082422]`；对“模型意识/福利”拒绝武断表态，主动保留意见 `[talk:2026-12-04_latent_space_grokbot_1_0@55:46]`。

---

## 5. 社区对 Lauren 观点的六大常见误读与纠偏

1. **误读：“她说再也不用读代码，闭眼让 Agent 合并一切”**
   - **纠偏**：她采用“工厂品控抽检”高频细读主干提交和代码，抓出共性坏味道后反手改架构/Lint；且核心底层包设有 `agentic codeowners` 强制人工审批 `[tweet:2109352915534336460]` `[tweet:2126387506036040180]` `[talk:2026-10-02_matt_pocock_qa@49:34]`。
2. **误读：“11,000 PRs 说明他们每月疯狂堆 11,000 个新功能”**
   - **纠偏**：新功能占比 **<20%**，80%+ 为修 Bug、性能、抛光与重构园艺，且团队持续下线（unship）未达内部 PMF 的功能 `[talk:2026-12-04_latent_space_grokbot_1_0@15:30]` `[talk:2026-12-04_latent_space_grokbot_1_0@48:47]`。
3. **误读：“装上 `pstack` 全家桶就能立刻复制她的速度”**
   - **纠偏**：她反复建议新手**从 0 个 Skill 开始**，先观察失败模式再沉淀；“先忘掉规则和技能”，先把代码库约束和验证搭牢 `[tweet:2065261102888575028]` `[tweet:2109699980248408574]`。
4. **误读：“她主张删光所有注释、放弃一切可维护性”**
   - **纠偏**：`/no-comments` 删的是 99% 无效/过时/借口注释，明确保留浏览器怪癖等真必要说明 `[tweet:2110229505864552902]`；她否定的是牺牲性能的人类向洁癖，极度重视**面向 Agent 的可维护性** `[tweet:2109384476707168646]`。
5. **误读：“她是中心化 Software Factory 的布道者”**
   - **纠偏**：她痛批只搭系统不出货是 **productivity theater（生产力剧场）**，直言“工程师不要中心化工厂，CTO 才要”，倡导由一线工程师用确定性代码自建环境 `[talk:2026-12-04_latent_space_grokbot_1_0@55:55]` `[tweet:2129624509712138361]`。
6. **误读：“她认为懂计算机底层和手写代码已经彻底没用”**
   - **纠偏**：她强调 **“you can only ask for what you can imagine”**，懂编译器/OS/框架能提供精准词汇与想象力 `[tweet:2092500605348765769]` `[tweet:2128224903812006072]`，且明确支持新手通过手写代码与多做 Side Project 习得基本功 `[tweet:2093090946384797852]`。

---

## 6. 同台嘉宾防张冠李戴守卫表（Co-Speaker Attribution Guard Table）

> **强制规则**：以下高频金句与案例出自多人同台访谈，**原发言人并非 Lauren Tan**（或存在极易混淆的归属边界）。引用时**必须精准归属原发言人**，严禁误写成“Lauren 说过……”。

| 真实发言人 | 易被误归给 Lauren 的观点 / 原话 / 案例 | 一手出处锚点 | Lauren 的真实表态与区分边界 |
|---|---|---|---|
| **Matt Palmer** (SpaceX SI, Grok Bot) | **“100 个 Skill 是实用绝对上限（`practical 100 skills is like the absolute maximum`）”**；超过会溢出上下文窗口 | `[talk:2026-12-04_latent_space_grokbot_1_0@22:44]` | Lauren 现场认同（“I totally agree”），并补充 `pstack` 用 `disable-model-invocation: true`（59/60）避免自动注入 |
| **Matt Palmer** | **“幽灵干扰（`spooky action` / 俗称 `ghost action`）”**——无关 Skill 的存在会非隔离地影响当前 Skill | `[talk:2026-12-04_latent_space_grokbot_1_0@22:35]` | Lauren 认同该上下文污染问题，并据此精简 Skill 正文、外置 `references/` |
| **Matt Palmer** | **“不要把沟通外包给 AI……直接发 Bot 输出是 `slop in, slop out`”** | `[talk:2026-11-20_matt_palmer_qa@33:45]` | Lauren 深度共鸣并补充个人原则“writing is thinking / 打字逼迫深度思考” |
| **Matt Palmer** | **“6 个 Bot 跑 15–20 个 Routine”** 失控画像；**Grok Bot → Cloud Agents → 后端** 视频剪辑流；**“绝不把高敏信息贴进聊天框”** | `[talk:2026-11-20_matt_palmer_qa@14:00]` `@24:12` `@1:04:45` | 同场直播由 Matt Palmer 提出/主讲，Lauren 现场点头确认 |
| **Matt Pocock** (Total TypeScript) | **“TypeScript 著名地有一个 25,000 行的类型文件”** | `[talk:2026-10-02_matt_pocock_qa@31:33]` | 接 Lauren 讲 Grok Bot 8 个万行上帝文件时的即兴调侃，非 Lauren 原话 |
| **Matt Pocock** | **“技能即文字化的流程（`processes turned into words` / `turn abstract process into language`）”**；**“调光开关（`dimmer switch`）”**；**“双向门 vs 单向门”** | `[talk:2026-10-02_matt_pocock_qa@54:13]` `@55:05` `@59:41` `@1:04:06` | **勘误警示**：部分二手笔记把 `process materialized` 误归 Matt；核验原逐字稿 `@1:01:49` 说 `past chats... it's like the process materialized` 的实为 **Lauren**（她在延伸 Matt 的挖掘 transcript 技巧），Matt 原话是 `processes turned into words` |
| **Peng Zheng** (Grok Bot 设计负责人) | **Chief of Staff 买 3D 打印耗材并自动更新 Notion 库存表**；**二手 DJI 麦克风自动转卖链**（查官网价→比竞品→问 Writer Bot→上架→每周自动降 5 美元） | `[talk:2026-09-27_peter_yang_14_bots@01:55]` `@02:26` | Peng 的个人生活 Bot 演示案例，**切勿误归为 Lauren 的实战案例** |
| **Peng Zheng** | **拉 3 个不同角色 Bot 进群聊辩论（猫语翻译 App）**；**“Bot 是持久化角色，Chat 是一次性消耗品”**；**“我只做前 5%——定系统与关键帧，让 Bot 铺全流程”** | `[talk:2026-09-27_peter_yang_14_bots@06:41]` `@08:01` `@13:45` | 均为 Peng Zheng 的设计理念与工作流；Lauren 在同场负责分享工程/运维 Bot（`Dr. Eggbot`、`Eng Lead`、`Suki`） |
| **Roman Ugarte** (Grok Bot 核心团队) | **“Lauren 每月产出 4,000 个 PR（`Lauren is putting up 4,000 PRs a month`）”**，瓶颈已转向路线图与品味对齐 | `[talk:2026-11-14_yc_lightcone@52:20]` | Roman 评价 Lauren 并提出“防止拼出弗兰肯斯坦产品”；Lauren 此前 `@22:50` 确认过 4,000+ 数量级 |
| **Roman Ugarte** | **“招一个早上醒来洗澡时都在想同一个问题的人，而非同时管 100 件事的超人”**；**“工作在 Slack 公开流转，Top 1% 工作法次日溢出全公司”** | `[talk:2026-11-14_yc_lightcone@09:20]` `@30:49` | Roman 的团队类比与组织观察；同场关于 `Sandy` 与核心像素不自动发版的详细叙述也多由 Roman 展开（`@53:46`–`@55:05`），Lauren 随后认同并补充“人类品味不会过时” |
| **Latent Space Host** (swyx / Sean) | **"所有 system prompt 和 skill 都是模型尚未学会前的 bug fixes"**；**"你这周烧了 1,000 亿 Token，到底发了什么货？"** | `[talk:2026-12-04_latent_space_grokbot_1_0@00:30:41]` `@00:55:22` | 主持人发言；Lauren 紧接着表态赞同（"i agree"，`@00:30:48`），且由 **Lauren 本人**分别提出 **`disappearing plugin`**（`@00:30:15`）与 **`productivity theater`**（`@00:55:56`） |
| **Matt Palmer** (同场，2026-12-10 X 直播) | **"A factory is just an automation"（自称 hot take）**；把工厂描述为"自动化 trigger + loop" | `[talk:2026-12-10_just_one_more_software_factory@00:34:07]` `@00:54:41` | **该场逐字稿没有说话人标注**，归属只能按上下文判断；可确认属于 Lauren 的表述是 `poteto pyramid V2`、`hella expensive`、成本轴与"代码库即花园"（`@00:13:57`），"factory = trigger + loop" 是两人共同收敛的结论 |

### 同台归属核验协议（回答前必查）
1. 提到 **100 Skill 上限 / ghost action / 不外包沟通** 时，标明“由同台嘉宾 **Matt Palmer** 提出，Lauren 现场认同并给出 `disable-model-invocation` / `writing is thinking` 呼应”。
2. 提到 **25,000 行 TS 类型文件 / 调光开关 / 单双向门** 时，标明“由 **Matt Pocock** 提出/发问”；提到 **流程实体化（`process materialized`）** 时，注明原话出自 Lauren 转述挖掘 transcript 的价值，而 Matt 的表述是 `processes turned into words`。
3. 提到 **3D 打印耗材 / 二手 DJI 麦克风 / 3 Bot 群聊辩论 / Bot 是持久化角色 / 只做前 5%** 时，一律归属 **Peng Zheng**，绝不混入 Lauren 案例。
4. 提到 **"招一个早上醒来想同一件事的人" / "Lauren 月产 4,000 PR" / "Top 1% 工作法在 Slack 溢出"** 时，归属 **Roman Ugarte**。
5. 引用 **2026-12-10 X 直播**（Poteto Pyramid V2、`hella expensive`、factory = trigger + loop）时，必须说明该场逐字稿**没有说话人标注**：金字塔与成本轴是 Lauren 本人的框架，"factory = automation" 的 hot take 由 Matt Palmer 提出，结论是两人共同收敛的。
