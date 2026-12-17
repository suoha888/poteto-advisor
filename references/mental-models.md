# Lauren Tan (@poteto) 核心心智模型与七大正交认知支柱

> 本参考文档蒸馏自 Lauren Tan（`@poteto`，前 React 团队、现 Cursor / Grok Bot / SpaceX SI，`pstack` 作者）的一手高信号推文、全部 8 篇 X 长文、公开演讲/访谈与 `pstack` 原则体系。所有核心断言、决策启发式、关键机制与英文原话均附可追溯锚点，严格排除联席嘉宾（Matt Palmer、Matt Pocock、Peng Zheng、Roman Ugarte）观点混用。
>
> **锚点图例**：`[tweet:<id>]` X 原贴 · `[article:<id>]` X 长文 · `[talk:<slug>@<ts>]` 访谈/演讲时间戳 · `[pstack:<name>]` pstack 原则或技能。

## 目录

- [Pillar 1 — 意图、词汇与沟通是终极瓶颈 (`P1_INTENT_PROMPTING`)](#pillar-1--意图词汇与沟通是终极瓶颈-p1_intent_prompting)
- [Pillar 2 — 倒金字塔与环境工程 (`P2_ENV_CONSTRAINTS`)](#pillar-2--倒金字塔与环境工程-p2_env_constraints)
- [Pillar 3 — 验证优先闭环与证据高于感觉 (`P3_VERIFICATION`)](#pillar-3--验证优先闭环与证据高于感觉-p3_verification)
- [Pillar 4 — 代码原型胜过空想规划 (`P4_DESIGN_PROTOTYPE`)](#pillar-4--代码原型胜过空想规划-p4_design_prototype)
- [Pillar 5 — 信任阶梯、内外双环与并行编排 (`P5_AGENTS_ORCHESTRATION`)](#pillar-5--信任阶梯内外双环与并行编排-p5_agents_orchestration)
- [Pillar 6 — Skill 生命周期、上下文卫生与盲测消融 (`P6_SKILLS_EVALS`)](#pillar-6--skill-生命周期上下文卫生与盲测消融-p6_skills_evals)
- [Pillar 7 — 产品品味、内部吃狗粮与反“生产力表演” (`P7_TASTE_PRODUCT`)](#pillar-7--产品品味内部吃狗粮与反生产力表演-p7_taste_product)
- [跨支柱协同与原则转向速查](#跨支柱协同与原则转向速查)
- [一手锚点索引（8 篇长文与演讲 Slug 映射）](#一手锚点索引8-篇长文与演讲-slug-映射)

---

## Pillar 1 — 意图、词汇与沟通是终极瓶颈 (`P1_INTENT_PROMPTING`)

### 核心断言
- 前沿模型已经能写出比人类更好的代码，工程瓶颈已从“写代码”彻底转移到**清晰表达意图、掌握精确领域词汇，并用高信号上下文预热上下文窗口** `[talk:latent-space@00:17:24]` `[article:2094940651607715840]` `[article:2014236287847575552]`。
- **写作即思考（Writing is thinking）**——自然语言成了终极编程语言；绝不把思考外包给 Agent，且必须严格分清“目标（goal）”与“流程（process）” `[tweet:2097580035930751417]` `[tweet:2109885001584292091]` `[article:2122921713864171520]`。

### 关键机制：监督比你更聪明的协作者
- **前沿模型的两大顽疾**：（1）意图欠定义（under/poorly specified）；（2）缺乏高质量执行上下文 `[article:2094940651607715840]`。
- **`deepcoding`（倒置上下文流）**：与先甩粗略想法再反复返工的 vibecoding（Agony Pyramid™）相反，先通过 `/recall`（历史对话）、`/how`（运行时机制）、`/why`（Git/PR/Linear/Slack/Notion 历史动机）前置高信号上下文，避免 Agent 盲目 grep 吸进技术债噪音 `[article:2014236287847575552]` `[article:2094940651607715840]`。
- **高效 Prompt 的“五写两不写”** `[pstack:02-poteto-mode]`：
  - **写清**：目标、可判定通过/失败的完成标准、期望证据、已知线索、硬约束；
  - **不写**：具体实现步骤（the how，留给 Agent 发现更优解），以及初期自己的猜测（避免把排查带偏）。

### 决策启发式
- **当你面对模糊需求或嘈杂讨论串（如长 Slack 线程）时**
  - **做**：先用间接提示词让 Agent 用自己的话复述目标与底层问题，必要时先语音脑暴 10 分钟再让它复述对齐 `[article:2094940651607715840]` `[tweet:2104744961904394699]` `[tweet:2104745542828122358]` `[pstack:in-your-own-words]`；
  - **不要做**：一上来塞入自己的假设，把 Agent 锁进错误方向。
- **当你跨领域描述不出想要的效果（缺乏专业词汇）时**
  - **做**：直言“我缺乏词汇描述我想要的”，先跑 `/reframe` 补齐 8–12 个专家术语、再跑 `/sharpen` 锐化提示词 `[tweet:2119313621188849806]` `[tweet:2128224903812006072]` `[pstack:reframe]` `[pstack:sharpen]`；
  - **不要做**：用“做得更丝滑/更专业”这类空泛词硬凑。
- **当你习惯性要求“做个最小/最快补丁”时**
  - **做**：立刻刹停并评估根治方案，必要时允许更大范围的重构 `[tweet:2121646643124809848]` `[pstack:principle-fix-root-causes]`；
  - **不要做**：为了图快要求写 bandaid fix，因为下一个 Agent 会把这种权宜之计当作标准范式复制到全库。
- **当你要自动化一项工作时**
  - **做**：先定义终点业务目标（如增收、降本），再交代现有流程并邀请 Agent 反审流程是否可优化 `[article:2122921713864171520]`；
  - **不要做**：把“填表单/发邮件”等中间流程步骤错当成最终目标。
- **当你觉得提示词过于保守时**
  - **做**：刻意下达“带点妄想症（a little delusional）”的高标准目标，并在提示词里撒入 `empirical(ly)` 强制实证 `[tweet:2126754224843473374]` `[tweet:2127183911050690606]`；
  - **不要做**：拿人类手写时代的工时直觉自我设限。

### 高信号一手原话与出处
> "everyone spent ten years learning to code and it turns out the terminal skill was english composition. the machine will do anything you tell it. the only thing left between you and what you want is whether you can form a clear thought and put it into words" — `[tweet:2097580035930751417]`

> "learn new words. you can only ask for what you can imagine" — `[tweet:2128224903812006072]`（举例 `coyote time`, `hitstop`, `information scent`, `linearizability`, `vacuously true`）

> "your prompts should feel a little delusional • make this 100x faster • delete half the codebase without breaking anything • turn every bug we've ever fixed into a property test • find all implicit invariants, formally prove them or find counterexamples" — `[tweet:2126754224843473374]`

> "this has become one of my most used prompts recently: > restate in your own words what you think my goals are and what the problem i'm trying to solve is" — `[tweet:2104744961904394699]`

> "i still strongly believe that writing is thinking... knowing the right word incantations to get an agent to produce a desired goal almost feels like spellcasting." — `[tweet:2109885001584292091]`

> "the bottleneck has really become intent" — `[talk:latent-space@00:17:35]`（配 `[talk:grok-bot-qa@34:14]`：`"for me, writing is like a form of thinking"`）

### 关联 `pstack` 原则与技能
- **原则**：`[pstack:principle-attack-the-premise]` · `[pstack:principle-outcome-oriented-execution]` · `[pstack:principle-minimize-reader-load]`
- **技能**：`[pstack:in-your-own-words]` · `[pstack:sharpen]` · `[pstack:reframe]` · `[pstack:teach]` · `[pstack:how]` · `[pstack:why]` · `[pstack:recall]` · `[pstack:technical-writing]` · `[pstack:unslop]`

---

## Pillar 2 — 倒金字塔与环境工程 (`P2_ENV_CONSTRAINTS`)

### 核心断言
- **工程师的新核心工作是建设环境（Environment Engineering）**——用“倒金字塔”把绝大多数投入放在顶层确定性约束，让**最省力的路径就是唯一正确的路径（make the easy thing the right thing）** `[tweet:2111133080526495985]` `[talk:all-code-is-slop@02:03]` `[talk:matt-pocock-live@26:14]`。
- **代码库本身就是 Agent 的最强记忆（Your codebase is memory）**；代码提交已从滴水变成奔涌河流，唯有有机架构（organic architecture）与硬约束能驯服混沌，而散文规则与注释大多是易腐化的负资产 `[tweet:2109699980248408574]` `[tweet:2116191971714953262]` `[tweet:2128593148456898836]`。

### 关键机制：倒金字塔与七层确定性技术栈
- **倒金字塔（投入从多到少）** `[tweet:2111133080526495985]` `[talk:all-code-is-slop@02:03]`：
  1. **代码库与架构改良**：强类型、让非法状态不可表示、清晰模块边界、删除死代码与旧 API；
  2. **静态分析与自动化检查**：类型检查、定制 Lint（报错信息直接指示修根因 `[talk:all-code-is-slop@09:01]`）、依赖图边界、CI 门禁；
  3. **最小化散文**：Comments / Rules / `AGENTS.md` / Skills，只留给无法机械判定的极窄领域；
  4. **人类审查**：最不可扩展的兜底层，投入应最少。
- **七层确定性落地图谱** `[tweet:2130046873268334977]`：
  - `Codebase shape`（精炼类型、深度模块、AST codemods）→ `Static analysis`（自定义 Lint、导入边界、死代码检测）→ `Testing`（集成/E2E、Expect、属性/模糊/变异测试）→ `Formal methods`（TLA+、Lean、Z3）→ `Runtime`（不变量断言、确定性仿真、可观测性）→ `Feedback loop`（Hermetic CI、沙箱、Evals）→ `Agent judgment`（仅兜底极小切片）。
- **Poteto Pyramid V2：补上的成本轴（2026-12-10）** `[talk:2026-12-10_just_one_more_software_factory@00:32:11]`：
  - **金字塔这样画是为了省钱**：prose（rules / skills / `AGENTS.md`）与人工 review 是 agent loop 里**最贵的两层**；越往上（可机械判定的代码库与静态分析）越便宜，因为后者在 CI 里自动跑、不烧 Token `[talk:2026-12-10_just_one_more_software_factory@00:48:10]`。
  - **散文层的真实账单**：`AGENTS.md` 与所有 skill 的 description 会在每次会话开始时注入上下文；装上一千个 skill，等于每轮对话先烧掉一截上下文窗口 `[talk:2026-12-10_just_one_more_software_factory@00:47:04]` `[talk:2026-12-10_just_one_more_software_factory@00:47:48]`。
  - **想把规则做扎实就得持续跑 Eval**：规则或 skill 是否真的有用必须用 eval 验证，而且**每换一个模型就要重跑一遍**——这本身又是一笔 Token 开销 `[talk:2026-12-10_just_one_more_software_factory@00:50:29]` `[talk:2026-12-10_just_one_more_software_factory@00:51:27]`。
  - **人工 review 按工程师时薪计价**：年薪除以年工时，一次彻底 review 一小时的成本通常远高于一堆 Token `[talk:2026-12-10_just_one_more_software_factory@00:51:52]` `[talk:2026-12-10_just_one_more_software_factory@00:52:21]`。
  - **V1 漏掉的一层是 verification**：当 Agent 既能写对代码、又能自己验证（形式化或运行时），"找问题"这一步就不再需要人 `[talk:2026-12-10_just_one_more_software_factory@00:32:38]`。
  - **可迁移动作**：把"我又要写一条规则"改成"能不能把它变成脚本、模板生成器或 Lint"——确定性产物一次写好、反复零 Token 复用 `[talk:2026-12-10_just_one_more_software_factory@00:48:38]` `[talk:2026-12-10_just_one_more_software_factory@00:49:04]`。
- **实战样本（Dune 与文件命名）**：Grok Bot 内部 Electron 框架 Dune 禁用业务代码 `useEffect`、用依赖图与 Lint 严禁 `electron/main` 与 `electron/renderer` 互引、禁用 99% 注释；游戏项目用 `.hot.ts` 后缀把“热路径禁止堆分配”直接编码进路径与 Lint `[talk:all-code-is-slop@05:00]` `[talk:all-code-is-slop@06:10]` `[talk:all-code-is-slop@08:20]` `[tweet:2117043478140276847]`。

### 决策启发式
- **当你反复因同类错误纠正 Agent 时**
  - **做**：按价值从高到低固化：**(1) 架构/数据结构根除 → (2) Lint/类型/CI 拦截 → (3) Skill/规则 → (4) 人工 Review（ngmi）** `[tweet:2089067865098113024]` `[pstack:principle-encode-lessons-in-structure]` `[pstack:correct]`；
  - **不要做**：只往 `AGENTS.md` 或规则文档里堆叠自然语言提醒。
- **当某个 API 需要微妙判断才能用好（如 `useEffect`、`setTimeout` 补丁）时**
  - **做**：直接在框架层禁用，只通过受控高层原语间接暴露 `[talk:all-code-is-slop@05:26]` `[talk:all-code-is-slop@07:25]` `[tweet:2089227731305464150]`；
  - **不要做**：指望靠提示词或代码审查守住这条边界。
- **当 Agent 写下为 workaround 辩护的注释时**
  - **做**：用 `/no-comments` 清除并通过重命名、强类型或重构消除注释动因，并把禁令写成 Lint `[tweet:2110149626133438732]` `[tweet:2110214162400137637]` `[pstack:no-comments]`；
  - **不要做**：留着过期注释给后续 Agent 提供绕路借口。
- **当你开启 Greenfield 新项目时**
  - **做**：从第一天就立死硬约束（约定目录、强类型、自动注册）并把自己当成"园丁（gardener）"——代码库像花园一样需要持续除草，而不是事后补救 `[talk:all-code-is-slop@03:31]` `[talk:2026-12-10_just_one_more_software_factory@00:13:57]` `[talk:matt-pocock-live@26:14]` `[tweet:2090546476464451907]`；
  - **不要做**：先靠 vibe coding 长出 8 个万行 god files 再事后补救。
- **当团队为 Agent 时代选型技术栈时**
  - **做**：选"已知陷阱、生态无聊、类型强约束"的主流栈（如 Cursor 与 Grok Bot 从 Solid 迁回 React + 100% StyleX，避开类 React 框架的恐怖谷陷阱）`[tweet:2089227731305464150]` `[tweet:2091925411580232187]`；
  - **不要做**：仅按人类手写语法喜好给 Agent 选型埋坑。
- **当你在权衡"多写一条规则 / 多装一个 Skill"还是"多写一个脚本 / Lint"时**
  - **做**：默认选确定性实现——脚本、模板生成器、类型与 Lint 一次投入、后续零 Token 复用；只有无法机械判定的判断类规则才留在散文层，并给它配 eval `[talk:2026-12-10_just_one_more_software_factory@00:48:38]` `[talk:2026-12-10_just_one_more_software_factory@00:50:29]`；
  - **不要做**：把"装很多 skill"当成能力建设——每个 skill 的 description 都会常驻注入，规则越多每轮对话越贵 `[talk:2026-12-10_just_one_more_software_factory@00:47:48]`。

### 高信号一手原话与出处
> "this forms an inverse pyramid: you want most of your effort at the top, least at the bottom. codebase improvements are deterministic, making it more token efficient, and lets you sleep more soundly at night." — `[tweet:2111133080526495985]`

> "increasingly feel like most if not all of the unstructured text you have in your codebase is a liability ... much better to make it obvious in code so no text is needed" — `[tweet:2128593148456898836]`

> "your codebase is becoming organic architecture. agent contributions grow around the constraints and guardrails you’ve designed. ... make the easy thing the right thing." — `[tweet:2116191971714953262]`

> "one such lesson is that anything that requires nuance to use well often leads to slop" — `[talk:all-code-is-slop@05:26]`（配 `@08:20`：`"we decided to just ban 99% of comments"`）

> "I almost feel like the new job of the engineer is really to to spend time on the environment." — `[talk:matt-pocock-live@26:14]`

> "the shortest the shortest path is the best path." — `[talk:lauren-tan-xai-grokbot@00:46:48]`

> "the pyramid is drawn this way intentionally because prose, which is like rules and skills and human review are the most expensive parts of an agent loop." — `[talk:2026-12-10_just_one_more_software_factory@00:32:11]`

> "the thing that nobody tells you is that this is hella expensive" — `[talk:2026-12-10_just_one_more_software_factory@00:46:34]`

> "A factory is a trigger and a loop." — 同场与 Matt Palmer 共同收敛的结论（该场逐字稿**无说话人标注**，归属须按上下文判断） `[talk:2026-12-10_just_one_more_software_factory@00:55:09]`

### 关联 `pstack` 原则与技能
- **原则**：`[pstack:principle-encode-lessons-in-structure]` · `[pstack:principle-type-system-discipline]` · `[pstack:principle-boundary-discipline]` · `[pstack:principle-model-the-domain]` · `[pstack:principle-subtract-before-you-add]` · `[pstack:principle-migrate-callers-then-delete-legacy-apis]` · `[pstack:principle-redesign-from-first-principles]` · `[pstack:principle-foundational-thinking]`
- **技能**：`[pstack:correct]` · `[pstack:no-comments]` · `[pstack:architect]`

---

## Pillar 3 — 验证优先闭环与证据高于感觉 (`P3_VERIFICATION`)

### 核心断言
- **验证是 Agent 工程的决定性瓶颈（Limiting Step / Andy Grove 的三分钟煮蛋）与第一基础设施**——没有自我验证，你就沦为 Agent 与 Chrome DevTools 之间的“人肉代理（meat proxy）”，无法闭环更无法并行 `[article:2066965659259686912]` `[article:2094151284949688320]` `[talk:matt-pocock-live@05:03]`。
- **实证与形式化证据永远高于抽象评审**——单靠抽象代码对抗评审（adversarial review）大多是在浪费 Token，实战中可把高达 ~70% 的每日 Token 投入实证验证、属性测试与形式化模型检查 `[tweet:2117437607940681849]` `[talk:all-code-is-slop@12:05]` `[tweet:2118416074601545968]`。

### 关键机制：Build the Lever 与分层验证
- **验证技能 = Agent-friendly CLI + Feature Map** `[article:2094151284949688320]` `[tweet:2082874054483255805]`：
  - **CLI 6 条属性**：遵循 Ousterhout 深度模块哲学、破坏性操作带 `--dry-run`、子命令渐进披露、报错直接指明下一步怎么改、丰富 `--help`、返回机器可读 JSON；
  - **Feature Map（物化记忆）**：按用户视角记录全量功能入口、快捷键、a11y/DOM 选择器与踩坑点，每天用 `/maintain-verification-skill` 自动刷新。
- **形式化验证的务实定位**：Model Checking（TLA+/TLC）适合端到端状态机与并发（如跨端通知、游戏剧情），配 `/statechart` 可视化让人类核对“Spec 是否符合意图”，再与实证运行配对防 Spec 漂移；定理证明（Lean/Dafny）与有界模型检查（Kani/CBMC）各有 ROI 权衡，须与静态约束和实证测试分层叠加 `[tweet:2118416074601545968]` `[tweet:2111926622278521253]`。
- **最低价值阶段停线（Stop the Line）**：StyleX 首次 40 万行巨型 PR 虽在孤立状态下像素对齐，但吃狗粮暴露了大量 z-index 与全局样式冲突；改造成“每日迁移 1 个叶子组件 + 预检风险 + 三主题多态计算样式对比 + 录屏验收”，任何一环失败即停线 `[article:2066965659259686912]`。

### 决策启发式
- **当你刚开始用 Agent 提速时**
  - **做**：把最高优先级投入 `/create-verification-skill`（甚至值得为此选择更易调试的技术栈或自建 dev sidecar），先本地看清 Agent 怎么操控应用，再搬上云端全员共享 `[article:2094151284949688320]` `[talk:team-of-ai-agents@11:30]` `[talk:team-of-ai-agents@23:52]` `[pstack:principle-build-the-lever]`；
  - **不要做**：在没有验证闭环前就追逐代码生成速度，或让 Agent 每次重写一次性点击脚本。
- **当 Agent 汇报“修好了/性能提升 30%”时**
  - **做**：强制要求可核查产物（修复前/后录屏、截图、CPU trace、heap snapshot、真实数据记录、`/benchmark-checklist` 七问），合并后在 `main` 复测 `[article:2066965659259686912]` `[pstack:principle-prove-it-works]` `[pstack:principle-explain-the-number]`；
  - **不要做**：轻信编译通过、单元测试全绿或合情合理的文字解释。
- **当你用多轮 AI 抽象 Review 试图提升 PR 质量时**
  - **做**：缩减 `/interrogate` 这类脱离运行的抽象挑刺，把 Token 改投实证运行、Expect Tests、Property-based Testing（如 UI 的 Bombadil）与 TLA+/Lean `[tweet:2117437607940681849]` `[tweet:2117445316043825393]` `[talk:all-code-is-slop@11:35]`；
  - **不要做**：让零上下文的审稿 Agent 把作者 Agent 带进 YAGNI 与过度打磨陷阱。
- **当你评估自家代码库的 Agent 友好度时**
  - **做**：做一次 **TTR（Time to Fully Automated Rewrite）思想实验**，追问“为什么不敢信全自动重写版与原版行为一致”，直接补齐该验证缺口 `[tweet:2107913381751730352]`；
  - **不要做**：等到大规模重构或事故发生后才发现缺少端到端等价性校验。

### 高信号一手原话与出处
> "I was the meat proxy between my agent and Chrome DevTools." — `[talk:matt-pocock-live@04:26]`；"I think that the single most important skill that should be in your toolkit is verification" — `[talk:matt-pocock-live@15:36]`

> "you don't have a verification skill, you are the verifier, right? You you're the bottleneck." — `[talk:lauren-tan-xai-grokbot@10:29]`

> "maybe a hot take but i now consider adversarial reviews mostly a waste of tokens. far better to use those tokens on empirical combined with formal verification." — `[tweet:2117437607940681849]`

> "it cannot guarantee your code is bug free, only that it matches the spec under certain assumptions, and the specs come from what people want, not math. as long as we build software for humans, nothing can prove that your spec is right, only you can judge." — `[tweet:2118416074601545968]`

> "Artifacts, like screenshots or videos, beat a plausible sounding explanation which may be wrong." / "catch defects at the lowest value stage." — `[article:2066965659259686912]`

> 优质验证产物三标准：`(1) that the work is correct, (2) that it matches what you intended, and (3) is easier to review than reading the whole PR.` — `[tweet:2109436202554372476]`

### 关联 `pstack` 原则与技能
- **原则**：`[pstack:principle-prove-it-works]` · `[pstack:principle-fix-root-causes]` · `[pstack:principle-sequence-verifiable-units]` · `[pstack:principle-test-behavior-not-implementation]` · `[pstack:principle-explain-the-number]` · `[pstack:principle-build-the-lever]`
- **技能**：`[pstack:create-verification-skill]` · `[pstack:maintain-verification-skill]` · `[pstack:create-formal-verification-skill]` · `[pstack:statechart]` · `[pstack:benchmark-checklist]` · `[pstack:tdd]` · `[pstack:show-me-your-work]`

---

## Pillar 4 — 代码原型胜过空想规划 (`P4_DESIGN_PROTOTYPE`)

### 核心断言
- **用代码做规划（Prototyping is planning, but with code）**——传统 Plan Mode 往往过度细化实现细节却缺乏实证，长篇大论只带来“虚幻的进度感”，而抽象对抗审计划只会诱发 Agent 编造根本不会发生的理论边缘风险 `[article:2094940651607715840]`。
- **开一个 PR，而不是写一份 PRD（Open a PR not a PRD）**——把“we should / can we”从词汇表里删掉，用并行一次性原型与类型草图拿实证答案，发现架构错误立刻推倒重来 `[tweet:2077874001637151159]` `[tweet:2092649095269957895]` `[article:2094940651607715840]`。

### 关键机制：`/architect` 五阶段与 README 驱动开发
- **`/architect` 五阶段闭环** `[article:2094940651607715840]`：
  1. **Ground**：用 `/how` + `/why` 建立对现有归属与约束的准确心智模型；
  2. **Sketch**：跨不同模型家族并行产出候选设计包（调用侧用法、核心类型定义、公共函数签名与简明理由）；
  3. **Cross-judge & Synthesize**：由不同模型家族的裁判按严格 Rubric 交叉评分并综合最优方案；
  4. **Implement against sketch**：填充真实逻辑，若被迫新增意外参数或额外状态须立即暴露；
  5. **Scrap when wrong**：若多个无关调用点出现相同 workaround 或被迫用 `any`/强转，视为架构错误的实证，全部推倒重来。
- **README-Driven Development + Diátaxis**：设计共享库或框架时，先用 `/technical-writing`（严格区分 Tutorial / How-to / Reference / Explanation，叠加 `/unslop`）写一份给使用者的教程，倒推 API 与架构，同时给 Agent 明确验收靶心 `[article:2094940651607715840]`。

### 决策启发式
- **当你规划新功能或交互，容易陷入“接受第一个设计”或“反复修改纸面方案”时**
  - **做**：用 prototyping playbook 让多模型并行做 2–3 个一次性代码原型（UI 可放进简易切换器），驱动验证 CLI 实测耗时/布局并拍录屏对比 `[article:2094940651607715840]` `[tweet:2090180519766192437]` `[pstack:principle-exhaust-the-design-space]`；
  - **不要做**：在没有跑过代码前空转计划文档，或盲目接受 Agent 的第一稿。
- **当团队在聊天里反复争论“我们应不应该做 X”时**
  - **做**：直接用 Agent 做出可交互 Demo 或 PR 丢到群里看 `[tweet:2121417335055831368]` `[tweet:2077874001637151159]` `[tweet:2092649095269957895]`；
  - **不要做**：停留在口头辩论、会议排期或写冗长 PRD。
- **当跨周大项目确实需要战术执行清单时**
  - **做**：先用代码原型/架构草图收敛设计，再转为多阶段执行计划（每步绑定真实运行验证、拆成独立小 PR），临时提交仓库供多 Agent 协同，**完成后立刻删掉计划文件** `[article:2094940651607715840]`；
  - **不要做**：把过时计划文档永久留在代码库里误导后续 Agent。
- **当你觉得旧系统架构腐化、纠结“重写是不是太激进”时**
  - **做**：用 Agent 时代的低人力成本重算 ROI（Lauren 首个编排器从零重写 6 次化繁为简，Grok Bot 用 600+ PR 迁上新架构，Cursor 基于 Dune 仅 6 周从零重写到全功能对齐）`[tweet:2054657980705185933]` `[tweet:2093056048055906509]` `[tweet:2127474814063645003]` `[talk:lauren-tan-xai-grokbot@00:46:48]`；
  - **不要做**：死守前 AI 时代“绝不重写”的旧教条。

### 高信号一手原话与出处
> "Prototyping is planning, but with code. ... Plan Mode is often used as a way to convince yourself that the agent is going to do the right thing. But the reality is that abstract plans only give you the illusion of progress." — `[article:2094940651607715840]`

> "If the same workaround appears across unrelated call sites, or if the types require escape hatches like any or forced casts, that is empirical proof that the architecture is wrong." — `[article:2094940651607715840]`

> "don't ask if you should do the thing. do it, then come back with a demo or something tangible / you can just do things" — `[tweet:2121417335055831368]`

> "delete “we should” and “can we” from your vocab. build it and share a PR or prototype instead." — `[tweet:2077874001637151159]`

> "open a PR not a PRD" — `[tweet:2092649095269957895]`

> "i mainly plan through prototyping. get the agent to build a couple of throwaways with different models" — `[tweet:2090180519766192437]`

### 关联 `pstack` 原则与技能
- **原则**：`[pstack:principle-exhaust-the-design-space]` · `[pstack:principle-foundational-thinking]` · `[pstack:principle-redesign-from-first-principles]` · `[pstack:principle-laziness-protocol]` · `[pstack:principle-experience-first]`
- **技能**：`[pstack:architect]` · `[pstack:arena]` · `[pstack:technical-writing]` · `[pstack:poteto-mode]`

---

## Pillar 5 — 信任阶梯、内外双环与并行编排 (`P5_AGENTS_ORCHESTRATION`)

### 核心断言
- **想跑得快，先往深处走（Go deep first）**——信任必须按“观察 → 纠偏 → 固化 Skill → 才放权 Routine/自治”逐级爬坡；如果内环本身产出垃圾，自动化和盲目并行只会以更高成本制造更多垃圾 `[article:2057201109002059776]` `[talk:14-best-bots@39:55]` `[talk:all-code-is-slop@15:40]`。
- **用“外环收信号 + 内环云端执行 + 抽样修系统”突破单人带宽**：像《异星工厂》（Factorio）建产线、像米其林主厨管厨房——不再亲手炒每一盘菜，而是设计工位、培训团队、在出菜口抽检并修复失灵环节 `[article:2014803131457273859]` `[talk:matt-pocock-live@34:52]` `[talk:matt-pocock-live@49:34]` `[talk:replace-swe@20:47]`。

### 关键机制：内外双环、云端并行与管理杠杆
- **外环（First Mile）与内环（Last Mile）**：外环由 Grok Bot 接通 Slack / X / Linear / CRM / 邮件，实时捕获鲜活上下文（实践 Netflix 的“context, not control”），把 30 条零散报错汇总找共因；内环交由 Cursor Projects 协调器派生拥有独立 VM 的 Cloud Agents 执行、跑 10+ 便宜快模型 Fuzz Swarm 验证、达标后自动合并 `[talk:matt-pocock-live@34:52]` `[tweet:2107510472601985336]` `[tweet:2107527180263829827]`。
- **Grok Bot 三美德** `[tweet:2089918081762238973]`：**Laziness**（不惜费力搭建自动化以降低长期总能耗）、**Impatience**（不等“应不应该”，直接让 Bot 做 PR 或 Feature Flag）、**Hubris**（即便不是亲手所写，依然对最终结果负全责）。
- **多人协作（Multiplayer）身份难题**：模型目前缺乏“社交身份与权限直觉”，在 Slack 群里分不清谁是产品负责人、谁是路过实习生；工程解法是参照“如何给人类新员工配权限”，按角色与资历分层授权，随信任增长再放宽 `[talk:latent-space@00:33:15]` `[talk:rise-of-ai-coworkers@16:21]`。

### 决策启发式
- **当你准备跑多路并行 Agent 时**
  - **做**：用 **Cloud Agents（每路独立电脑、端口、浏览器与分支）** 取代本地 Git worktrees；先在单问题上做**纵深并行**（best-of-N、多路复现、10+ Grok 验证 Fuzz Swarm），建立信任后再横向铺开多个 Cursor Projects `[article:2094151284949688320]` `[tweet:2087977008253071816]` `[tweet:2048092593087721736]` `[pstack:principle-separate-before-serializing-shared-state]`；
  - **不要做**：在单 Agent 都信不过时盲开上百并发，或用本地 worktree 把磁盘和本机资源拖垮。
- **当你搭建个人/团队 Bot 阵容时**
  - **做**：先用**单个主力 Bot + 接齐 Connectors**跑通；需要扩容时把协调器定性为**只拆解派单监督、绝不亲自干重活**（`never do work on your own`），重活全派给用完即毁的 Cloud Agents 以保上下文洁净 `[tweet:2107830403549831186]` `[talk:grok-bot-qa@19:47]` `[talk:14-best-bots@25:39]` `[pstack:principle-guard-the-context-window]`；
  - **不要做**：陷入“一口气造几十个 Bot 管不过来”的中二曲线，或让主协调 Bot 自己把长任务写爆上下文。
- **当你为编排系统选择模型时**
  - **做**：实行**异构模型路由**——高推理模型（如 Fable / Opus）做协调器与跨模型评判，高性价比快模型（如 Grok 4.6 / Composer）做编码执行与大规模 Fuzz Swarm，把省下来的单任务成本换取更大并行容量 `[tweet:2093803749794042237]` `[tweet:2098645508122394643]` `[talk:replace-swe@25:58]`；
  - **不要做**：所有任务一律硬堆最贵前沿模型导致无法开验证 Swarm。
- **当你发现 Routine 账单飙升时**
  - **做**：优先把定时轮询改成**事件驱动 Webhook**；必须定时则频率不超过每小时一次，并把常驻 Routine 放进独立新 Bot 避开超长主对话的上下文膨胀 `[tweet:2091368467060662497]` `[tweet:2127826975704088770]` `[talk:grok-bot-qa@04:36]`；
  - **不要做**：在超长主聊天里挂每 5–15 分钟唤醒一次的空转定时任务。
- **当你每天面对海量 Agent PR 审不过来时**
  - **做**：每天按工厂 QC **抽样精读**，偶发瑕疵放过，反复出现的坏模式直接升级环境约束或 Skill；中低风险 PR 交由验证 Swarm + 风险分级自动合并，关键底层保留人类 Codeowners `[talk:matt-pocock-live@49:34]` `[tweet:2108283057581195413]` `[tweet:2126387506036040180]`；
  - **不要做**：试图逐行审查每一份 PR，或者只训斥单个 Agent 而不修环境。

### 高信号一手原话与出处
> "If you want to go fast, go deep first ... Naive parallelization just makes them write slop faster." — `[article:2057201109002059776]`

> "And if your inner coding loop uh produces slop, then automating that loop just produces more slop" — `[talk:all-code-is-slop@15:40]`

> "worktrees are dead. cloud agents are the future. ... spawn a verification /swarm of Grok 4.6 agents to "fuzz" every stack of PRs and you'll be able to let your agents merge their own work while you sleep!" — `[tweet:2087977008253071816]`

> "you also, you know, for scale, you cannot be tasting every single dish that comes out of your kitchen" — `[talk:matt-pocock-live@49:34]`（配 `[talk:replace-swe@20:47]`：`"I kind of think of my agents as sort of like uh like a kitchen, a Michelin kitchen"`）

> "/bro catch me up on everything since my last message, and if there are any action items for me give me enough context (exec summary) to make a call" — `[tweet:2109024196760305861]`（并行运行 16 个 Cursor Projects 时的最高频协调器提示词）

> "I didn't even look at Cursor for this project. We did it all in this Slack thread. It's got 200 messages" — `[talk:rise-of-ai-coworkers@25:09]`

### 关联 `pstack` 原则与技能
- **原则**：`[pstack:principle-guard-the-context-window]` · `[pstack:principle-never-block-on-the-human]` · `[pstack:principle-separate-before-serializing-shared-state]` · `[pstack:principle-make-operations-idempotent]`
- **技能**：`[pstack:swarm]` · `[pstack:07-overnight]` · `[pstack:figure-it-out]` · `[pstack:show-me-your-work]` · `[pstack:setup-pstack]` · `[pstack:automate-me]`

---

## Pillar 6 — Skill 生命周期、上下文卫生与盲测消融 (`P6_SKILLS_EVALS`)

### 核心断言
- **Skill 与系统提示词本质上只是模型尚未内化前的临时补丁**——`pstack` 是一个"正在消失的插件（disappearing plugin）"（Lauren 本人表述）；"system prompt 和 skill 都只是 bug fixes"这个说法由同场主持人 swyx 提出、Lauren 现场认同；随模型进化应持续瘦身删减，最终沉淀为极简原则（10–20 行）与显式多步工作流 `[talk:latent-space@00:30:15]` `[talk:latent-space@00:30:41]` `[tweet:2129623012693725272]` `[tweet:2110496830429839869]`。
- **人类读着顺眼的 Skill 未必对 Agent 有效，多余的非结构化文本反而会劣化模型表现**——必须严控上下文卫生（`O(steps)` 与 `O(context)`），并用**盲测消融实验（Blinded Ablation Eval）**证明每一段留存文字都配得上它的上下文窗口 `[talk:latent-space@00:25:44]` `[tweet:2027170454105182586]` `[tweet:2128595523787431957]`。

### 关键机制：4 步盲测消融协议与防漂移设计
- **仓库非结构化文本 4 步审计与盲测消融协议** `[tweet:2128595523787431957]`：
  1. **盘点分类（Inventory）**：列出所有 `AGENTS.md` / rules / skills / 架构文档及字节数，分为三类：复述代码或类型的（直接删）、可机械强制的（改写成 Lint/类型/测试后删散文）、不可约简的判断（精简候选）；
  2. **先削后固（Prune & Enforce）**：先把可机械检查的规则搬进 CI/Lint/测试；
  3. **三臂盲测消融（Blinded A/B/C Eval）**：选 1–2 个代表性真实任务与客观 Rubric，**事前注册删减门槛**（如大文本组中位数未领先 ≥2 分则删）；在干净提交上每组跑 3 次独立复现（A 全量 / B 仅领域 / C 极简 0-skill 基线）；**伪装目录名防止 Agent 识别评测**；审计 transcript 检查哪些文件压根没被打开；剥离分支/SHA 由**不同模型家族的裁判** + 自动化探针盲评 `[talk:team-of-ai-agents@17:47]` `[talk:latent-space@00:27:02]`；
  4. **按分定生死**：删除未过门槛的文本，把重复失败转成测试或 Lint，而非补写新散文。
- **上下文卫生与真值外移**：`pstack` 60 个技能里 59 个默认设置 `disable-model-invocation: true`（仅 `setup-pstack` 例外），正文精简、细节下沉到 `references/`，彻底避免无关描述挤占上下文；长期稳定行为写入 Git 仓库托管的 Skill，把规则从易漂移的对话窗口移到独立真值源 `[talk:latent-space@00:22:57]` `[talk:grok-bot-qa@17:49]`。

### 决策启发式
- **当你准备给新仓库配 Agent 技能包时**
  - **做**：**从 0 个 Skill、0 个插件、没有 `AGENTS.md` 起步**，先坐在“副驾位”观察工具调用、代码与 thinking blocks，只把反复出现的失败提炼成原则或 Skill `[tweet:2065261102888575028]` `[talk:lauren-tan-xai-grokbot@00:23:17]`；
  - **不要做**：照抄网上动辄几十个技能的巨型配置包。
- **当你发现 Skill 里塞满“我曾经遇过的 Bug 清单”时**
  - **做**：识别为过拟合，把能静态检查的转为 Lint，把剩下的抽象成 10–20 行的原则，并要求 Agent 引用原则时**必须写出该原则具体改变了哪个决策**（空喊口号等于没用）`[talk:latent-space@00:28:41]` `[pstack:08-principles]` `[tweet:2110496830429839869]`；
  - **不要做**：把 Skill 写成不断累加的流水账事故日志。
- **当你改动任何核心基础设施级 Skill 时**
  - **做**：像给代码写单元测试一样跑 Eval（必要时用 `/loop` 爬山到 10/10）并定期消融过期段落 `[talk:team-of-ai-agents@17:47]` `[tweet:2110415199962612120]`；
  - **不要做**：凭人类主观觉得“读起来更清晰”就直接上线。
- **当你纠结要不要锁定第三方 Skill 版本时**
  - **做**：仅对封装第三方专有 API（如 Google Sheets）的 Skill 做版本同步，工程方法类 Skill 应持续按自己工作流修改瘦身 `[tweet:2026029854832136206]` `[tweet:2026574730225127777]`；
  - **不要做**：把所有最佳实践 Skill 锁死在静态 `skills-lock.json` 里一成不变。

### 高信号一手原话与出处
> "all the system prompt stuff is just bug fixes, and all the skill stuff is just bug fixes because the model doesn't do it yet." — **同场主持人 swyx 的原话**，Lauren 紧接着表示认同（"i agree"）；Lauren 本人的对应表述是 "pstack will be the disappearing plugin" `[talk:latent-space@00:30:41]` `[talk:latent-space@00:30:15]`

> "i have said that pstack is a disappearing plugin / it will shrink more and more until there are none left / you can think of it as a temporary patch until the models naturally do these things on their on" — `[tweet:2129623012693725272]`

> "start with nothing. don’t download any plugins or skills. no AGENTS.md either. just prompt and observe the failure modes. codify them into skills when they repeat." — `[tweet:2065261102888575028]`

> "Audit all unstructured agent-facing text in this repo ... and replace as much of it as possible with executable code, types, lints, and tests. Then prove empirically what text actually earns its context window." — `[tweet:2128595523787431957]`

> "you've basically moved that out of the context window into its own truth" — `[talk:grok-bot-qa@18:43]`

> "perhaps one of the most durable parts of pstack are its engineering principles: very concise skills (~10-20 loc) that distill down good practices into its core." — `[tweet:2110496830429839869]`

### 关联 `pstack` 原则与技能
- **原则**：`[pstack:principle-encode-lessons-in-structure]` · `[pstack:principle-laziness-protocol]` · `[pstack:principle-subtract-before-you-add]` · `[pstack:08-principles]`
- **技能**：`[pstack:poteto-mode]`（含 eval playbook） · `[pstack:correct]` · `[pstack:reflect]` · `[pstack:poteto-help]` · `[pstack:automate-me]`

---

## Pillar 7 — 产品品味、内部吃狗粮与反“生产力表演” (`P7_TASTE_PRODUCT`)

### 核心断言
- **2026 年“好代码”的判准已回归运行时结果（正确、无 Bug、快且省资源），而“好产品”的终极防线依然是人类品味与用户共情**——人人都能在家做饭，但米其林餐厅依然存在；地板在抬高，天花板也在抬高 `[tweet:2109110547824378140]` `[tweet:1984403065571848511]` `[article:2103566873501835264]`。
- **坚决反对"生产力表演（Productivity Theater）"与营销化的"中心化软件工厂"**——唯一指标是"你这周交付了什么"，而非烧了多少 Token 或搭了多炫的流程；软件开发是座冰山，高产团队不到 20% 的 PR 用于新功能，80% 以上用于打磨、性能、修 Bug 与主动删功能 `[talk:latent-space@00:55:56]` `[talk:latent-space@00:15:30]` `[tweet:2118613050462728659]` `[tweet:2106202416853262408]`。

### 关键机制：好代码重定义、技能压缩与组织文化
- **好代码的三要素 vs 旧 Clean Code 执念**：在人类手写时代，“可维护性/抽象层”是为了降低人改代码的成本，往往以牺牲性能为代价；当 Agent 让改代码变得极廉价，真正决定价值的是运行时三要素——**correct、bug free、fast and cost efficient**（而面向 Agent 的可维护性则通过强约束环境来实现）`[tweet:2109110547824378140]` `[tweet:2109356992032817621]` `[tweet:2109384476707168646]`。
- **技能压缩（Skill Compression）与新能力坐标**：就像 iPhone 把过去昂贵专业设备垄断的影像创作普及给新一代创作者，Agent 正在压缩编码门槛；未来 SWE 面试可坍缩为两轮——**系统设计（能否清晰阐述工程架构）+ 带 Agent 现场构建真实项目（能否把意图变成高质量产出）** `[tweet:2108697834581340358]` `[tweet:2108689504811012135]`。
- **Owner 心态与“不外包思考”底线**：把 AI 当结对编程伙伴，而不是替自己思考的拐杖；像创始人一样端到端拥有用户体验，绝不沦为机械转发提示词的人肉代理 `[talk:team-of-ai-agents@00:00]` `[tweet:2093131976048022001]`。

### 决策启发式
- **当团队对核心交互或新功能举棋不定时**
  - **做**：藏进 **Feature Flag + 超出舒适区的长时间内部吃狗粮**：无内部 PMF 不发，半吊子内部 PMF 也不发，并持续 **unship（主动砍功能）** `[talk:rise-of-ai-coworkers@54:24]` `[talk:latent-space@00:48:47]` `[tweet:2106202416853262408]`；
  - **不要做**：因为 Agent 加功能便宜就在侧边栏塞满 OKR 驱动的组织架构图。
- **当你决定哪些工作该全自动、哪些该人工把关时**
  - **做**：把自动化产线对准**维护冰山水下部分**（Bug、性能、重构、可靠性），把**核心像素与产品方向**留给人类品味 `[talk:rise-of-ai-coworkers@55:05]` `[tweet:2115133011352240581]` `[tweet:2106818232787276178]`；
  - **不要做**：让全自动流水线替人类决定产品方向与核心交互。
- **当管理层想采购“中心化软件工厂”或对工程师卡死 Token 预算时**
  - **做**：明确反对并主张 **IC 驱动的确定性基建**，赋能小而精的顶尖工程师持续进化代码库约束与验证工具 `[tweet:2129624509712138361]` `[tweet:2129698467220197418]` `[tweet:2129662071524725004]` `[tweet:2090148228633399570]`；
  - **不要做**：把前 AI 时代的官僚审批流程包装成“软件工厂”强塞进 Agent 时代。
- **当你评价高产出（PR 吞吐）与“Slop”争议时**
  - **做**：以真实交付与硬指标评判——在回滚率稳定 ~0.5%、性能不降反升的前提下，高吞吐量正是工具掌控力的真实证明 `[talk:all-code-is-slop@14:21]` `[tweet:2108290818746528017]` `[tweet:2109674329856475523]`；
  - **不要做**：陷入不懂装懂刷 100 PR 的表演，或把“非我亲手所写”一律污名化为 slop。

### 高信号一手原话与出处
> "you have spent a hundred billion tokens this week. What did you ship?" — **同场主持人 swyx 的提问**；Lauren 的回应是提出 `productivity theater`（00:55:56） `[talk:latent-space@00:55:22]` `[talk:latent-space@00:55:56]`

> "we shipped 11,000 pull requests last month. That does not mean we have 11,000 new features." / "only maybe, like, less than 20% of those PRs go to new features" — `[talk:latent-space@00:15:30]`

> "the number of uh PRs that get reverted has actually gotten lower on a relative basis and it's steady at about half a percent" — `[talk:all-code-is-slop@14:21]`（配 `@16:44`：`"when you have solid foundations and good organic architecture, you can turn slop into gold"`）

> "AIs may write most of the code, but you still decide what ships. we should never lose our taste for quality software. ... everyone can cook at home but yet restaurants still exist. the floor is rising, but so is the ceiling. the best software will always be made by those who care." — `[tweet:1984403065571848511]`

> "I would rather have a small team of cracked engineers than a large one forced to use some centralized workflow defined by management / engineers don’t want a centralized factory, CTOs do" — `[tweet:2129624509712138361]`

> "this is even worse in the agentic era when the cost to add features has become so low. you can simply will a new feature into existence overnight and add another tab. but users will notice that you ship your org chart." — `[tweet:2106202416853262408]`

### 关联 `pstack` 原则与技能
- **原则**：`[pstack:principle-experience-first]` · `[pstack:principle-subtract-before-you-add]` · `[pstack:principle-laziness-protocol]` · `[pstack:principle-outcome-oriented-execution]`
- **技能**：`[pstack:poteto-mode]` · `[pstack:unslop]`

---

## 跨支柱协同与原则转向速查

七大支柱构成自底向上的复利闭环：**清晰意图（P1）→ 确定性环境防呆（P2）→ 实证与形式化自检（P3）→ 代码原型定架构（P4）→ 纵深信任后再云端并行（P5）→ 盲测消融瘦身 Skill（P6）→ 靠品味与吃狗粮决定交付（P7）** `[article:2094151284949688320]` `[article:2094940651607715840]` `[talk:all-code-is-slop@01:11]`。

### 七大支柱症状分诊表

| 你遇到的核心症状 | 归属支柱 | 第一优先级动作 |
| :--- | :--- | :--- |
| Agent 频频误解需求、产出偏题或总给权宜补丁 | P1 意图与词汇 | 先用 `/in-your-own-words` 复述对齐，再用 `/reframe` + `/sharpen` 补词汇 `[tweet:2104744961904394699]` `[tweet:2119313621188849806]` |
| 代码库越写越乱、旧 workaround 像杂草蔓延 | P2 倒金字塔与环境 | 停止往 `AGENTS.md` 叠字，用 `/correct` + `/no-comments` 把规矩固化成架构/类型/Lint `[tweet:2111133080526495985]` `[tweet:2110149626133438732]` |
| 花在人工验证/修 AI 返工上的时间超过省下的时间 | P3 验证优先闭环 | 建 `/create-verification-skill`（CLI + Feature Map），砍抽象评审改投实证与 TLA+ `[article:2094151284949688320]` `[tweet:2117437607940681849]` |
| 长篇 Plan 文档越改越复杂，却没人知道跑起来怎样 | P4 代码原型规划 | 弃纸面规划，用 prototyping playbook + `/architect` 跨模型做一次性原型与类型草图 `[article:2094940651607715840]` |
| 并发开多路 Agent 导致磁盘爆满、冲突频发或垃圾倍增 | P5 信任阶梯与编排 | 先在单问题纵深建信任，迁至 Cloud Agents + 协调器分层路由 + Webhook 控成本 `[article:2057201109002059776]` `[tweet:2087977008253071816]` |
| 装了几十个 Skill 和超长规则后，Agent 反而变笨 | P6 Skill 与盲测消融 | 全量开 `disable-model-invocation: true`，跑 4 步三臂盲测消融删掉负收益文本 `[tweet:2128595523787431957]` `[talk:latent-space@00:22:57]` |
| 团队狂卷 Token 消耗、PR 数量或堆叠 OKR 侧边栏 | P7 品味与反表演 | 问清“本周真实交付了什么”，核心界面靠 Feature Flag + 内部吃狗粮与主动 unship `[talk:latent-space@00:55:55]` `[tweet:2106202416853262408]` |

### `pstack` 原则转向速查

实战纠偏时无需长篇大论，直接报出 **`pstack` 原则名** 瞬间转向，并要求 Agent 在回复中写明该原则改变了哪个具体决策 `[pstack:08-principles]`：

| 你抓到 Agent 正在犯的错 | 直接报出的 `pstack` 原则名 | 所属支柱 |
| :--- | :--- | :--- |
| 往旧适配器上继续叠新适配器 | `use subtract before you add` `[pstack:principle-subtract-before-you-add]` | P2 / P7 |
| 仅凭构建通过就声称“修好了” | `apply prove it works` `[pstack:principle-prove-it-works]` | P3 |
| 连续两次修复失败仍在猜补丁 | `apply attack the premise` `[pstack:principle-attack-the-premise]` | P1 / P3 |
| 两个并行任务准备往同一分支写 | `separate before serializing shared state` `[pstack:principle-separate-before-serializing-shared-state]` | P5 |
| Agent 反复手动执行机械步骤 | `apply build the lever` `[pstack:principle-build-the-lever]` | P3 / P5 |
| 同类错误已人工纠正两次 | `apply encode lessons in structure`（配合 `/correct`）`[pstack:principle-encode-lessons-in-structure]` | P2 / P6 |
| 面对无先例需求只给单一方案 | `apply exhaust the design space` `[pstack:principle-exhaust-the-design-space]` | P4 |
| 未经核查就报出可疑性能数字 | `apply explain the number`（配合 `/benchmark-checklist`）`[pstack:principle-explain-the-number]` | P3 |
| 写了一堆耦合内部实现的脆测试 | `apply test behavior, not implementation` `[pstack:principle-test-behavior-not-implementation]` | P3 |
| 把主聊天窗口塞满海量批量读取日志 | `apply guard the context window` `[pstack:principle-guard-the-context-window]` | P5 / P6 |
| 迁移完新调用方却留着旧 API 兼容层 | `apply migrate callers then delete legacy apis` `[pstack:principle-migrate-callers-then-delete-legacy-apis]` | P2 |
| 在可逆小决定上停下来反复请示人类 | `apply never block on the human` `[pstack:principle-never-block-on-the-human]` | P5 |

---

## 一手锚点索引（8 篇长文与演讲 Slug 映射）

### 8 篇 X 长文 (`poteto_articles.md`)
- `[article:2122921713864171520]` — *Automate Anything with Grok Bot*（目标与流程分离、语音脑暴、自改进反馈闭环与触发器）
- `[article:2094940651607715840]` — *The Complete Guide to pstack Pt. 2*（间接提示词、`/teach`/`/how`/`/why`/`/recall`、README 驱动开发、原型规划与 `/architect`）
- `[article:2094151284949688320]` — *The Complete Guide to pstack Pt. 1*（验证即基础设施、Agent-friendly CLI、云端 Agent 并行、Feature Map 物化记忆）
- `[article:2103566873501835264]` — *Coding is dead, long live Coding*（手写语法消逝但建造者的丰饶时代开启）
- `[article:2057201109002059776]` — *How I Use Cursor*（多模型协同、先纵深后并行、Benny 维护流水线与信任先行）
- `[article:2066965659259686912]` — *Loops You Can Trust*（三分钟煮蛋瓶颈、管理杠杆、每环停线、StyleX 40 万行迁移教训）
- `[article:2014803131457273859]` — *Coding is Dead, Long Live Engineering*（Factorio 自动化工厂隐喻与上下文工程技能跃迁）
- `[article:2014236287847575552]` — *deepcoding*（倒置上下文流、前置高信号上下文以避开 vibecoding 痛苦金字塔）

### 公开演讲与访谈 Slug (`poteto_fyi_interviews.md`)
- `latent-space` — *Why AI Agents Are Turning Into Bots — Lauren Tan & Matt Palmer*
- `grok-bot-qa` — *Grok Bot Q&A with Lauren Tan*（Matt Palmer 主持）
- `all-code-is-slop` — *All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI*（单人主题演讲）
- `rise-of-ai-coworkers` — *The Rise Of AI Coworkers*（YC 播客，Lauren Tan & Roman Ugarte）
- `matt-pocock-live` — *LIVE: Poteto (creator of pstack) on shipping 1,000's of PR's a month at SpaceX*
- `14-best-bots` — *We Built Grok Bot. Here Are Our 14 Best Bots | Peng Zheng & Lauren Tan*
- `team-of-ai-agents` — *How a SpaceX AI Engineer Builds a Team of AI Agents*（Colin 主持）
- `lauren-tan-xai-grokbot` — *Lauren Tan XAi Grokbot*（Colin 主持，另一剪辑版）
- `replace-swe` — *Are Agents About to Replace Software Engineering? | Lauren Tan and Roshan Sadanani*
- `2026-12-10_just_one_more_software_factory` — *Just One More Software Factory Bro*（X 直播，Lauren Tan & Matt Palmer；**逐字稿无说话人标注**，引用须按上下文判断归属；本场带来 Poteto Pyramid V2 成本轴）

### 别名 → 索引库 Slug 映射（`search_poteto.py` 与 `verify_anchors.py` 共用）
> 文档里的 `talk:别名@时间戳` 形式锚点可以直接交给脚本核验，例如
> `python scripts/search_poteto.py --verify-id "talk:all-code-is-slop@05:26"`。
> 索引库里的 `doc_id` 形如 `talk:<slug>#pN`，脚本会自动把别名与时间戳解析到对应分片。

| 文档别名 | 索引库 slug |
|---|---|
| `latent-space` | `2026-12-04_latent_space_grokbot_1_0` |
| `grok-bot-qa` | `2026-11-20_matt_palmer_qa` |
| `all-code-is-slop` | `2026-11-11_aie_all_code_is_slop` |
| `rise-of-ai-coworkers` | `2026-11-14_yc_lightcone` |
| `matt-pocock-live` | `2026-10-02_matt_pocock_qa` |
| `14-best-bots` | `2026-09-27_peter_yang_14_bots` |
| `team-of-ai-agents` | `2026-09-26_perfology_team_of_ai_agents` |
| `lauren-tan-xai-grokbot` | `2026-08-25_xai_grokbot_talk` |
| `replace-swe` | `2026-08-13_mts_agents_replace_swe` |
| `2026-11-11_aie_code_all_code_is_slop` | `2026-11-11_aie_all_code_is_slop` |
| `2026-10-02_matt_pocock_live_interview` | `2026-10-02_matt_pocock_qa` |
| `2026-12-04_latent_space_why_bots` | `2026-12-04_latent_space_grokbot_1_0` |
| `2026-11-20_matt_palmer_grok_bot_qa` | `2026-11-20_matt_palmer_qa` |

> **时间戳口径**：逐字稿里的时间戳是**段落起点**（如 `7:19` 之后才是 `7:49`），所以引文写 `07:25` 是合法的——它落在 `7:19` 那一段内。核验器按"是否落在真实段落区间内"判定，而不是要求逐字命中起点。
