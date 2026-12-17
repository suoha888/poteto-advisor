# Lauren Tan (@poteto) 实战案例集（Casebook）

> 本文件汇编 Lauren Tan 在 Meta、Cursor 与 SpaceX SI（Grok Bot）期间经一手语料核验的真实工程案例、核心指标、前置条件与失败教训。
> **核心纪律**：绝不樱桃采摘。每个高产出数字都必须与前置投入、适用边界及翻车记录成对呈现。
> 溯源锚点：`[tweet:<id>]`、`[article:<id>]`、`[talk:<slug>@<ts>]`、`[pstack:<name>]`。

## 目录（TOC）

0. [全案例指标与边界速查总表](#0-全案例指标与边界速查总表)
1. [案例 1：`poteto/noodle` 倦怠期 Side Project 与“盲飞”教训](#1-案例-1potetonoodle-倦怠期-side-project-与盲飞教训)
2. [案例 2：Cursor Agents Window (`glass`) 性能危机与 `/control-glass` 破局](#2-案例-2cursor-agents-window-glass-性能危机与-control-glass-破局)
3. [案例 3：StyleX 40 万行巨型 PR 翻车与单组件渐进迁移](#3-案例-3stylex-40-万行巨型-pr-翻车与单组件渐进迁移)
4. [案例 4：Grok Bot“8 个万行上帝文件” → Dune 框架与确定性护栏](#4-案例-4grok-bot8-个万行上帝文件--dune-框架与确定性护栏)
5. [案例 5：2,500 → 4,000（个人）与 11,000 PRs/月（团队）的真实拆解](#5-案例-52500--4000个人与-11000-prs月团队的真实拆解)
6. [案例 6：200 条 Slack 消息零开 Cursor 端到端交付功能](#6-案例-6200-条-slack-消息零开-cursor-端到端交付功能)
7. [案例 7：Grok Bot 7 周上线、Benny/Sandy 维护流水线 vs 核心像素红线](#7-案例-7grok-bot-7-周上线bennysandy-维护流水线-vs-核心像素红线)
8. [案例 8：Dr. Eggbot 元审计器与 Eng Lead Bot 四层委派链](#8-案例-8dr-eggbot-元审计器与-eng-lead-bot-四层委派链)
9. [案例 9：Token 成本账本（70% 验证开销、10→1 调优与事件驱动）](#9-案例-9token-成本账本70-验证开销101-调优与事件驱动)
10. [案例 10：Dune 架构复利验证（4 天游戏 1,150 PRs & Cursor 6 周重写）](#10-案例-10dune-架构复利验证4-天游戏-1150-prs--cursor-6-周重写)

---

## 0. 全案例指标与边界速查总表

| # | 案例 | 核心量化指标 | 关键机制 | 核心 Caveat / 失败教训 |
|---|---|---|---|---|
| 1 | `poteto/noodle` | 从零重写 6 次 | `skills`+`brain`+结构编码 | 缺乏 Eval 量化，“flying blind”一度弃用 |
| 2 | Cursor `glass` 性能 | Electron 4GB 崩溃线 → 99% React | `/control-glass` + CDP + Feature Map | 早期无 Feature Map 瞎猜；worktrees 撞单机上限 |
| 3 | StyleX 大迁移 | 400K 行 PR；CSS 30K→6K 行 | 确定性样式比对 → 每日 1 组件 | 像素全绿仍爆 `z-index`/`!important` 回归 |
| 4 | Grok Bot → Dune | 8 个万行上帝文件；600+ PR 重构 | 禁 `useEffect`/互引/99% 注释 | 核心包仍需人工审批；规约与代码同步难 |
| 5 | PR 吞吐演进 | 个人 2.5K→4K；团队 11K / ~0.5% 回滚 | 倒金字塔确定性 + 验证蜂群 | **新功能 <20%**；爬坡 6 个月；实验室无限 Token |
| 6 | 200 条 Slack 交付 | 200 消息 / 0 开 Cursor / 0 读 diff | Bot 唤起云端 VM + 视频/截图产物 | 绝非一夜建成，强依赖预置 `pstack` 与 CI 护栏 |
| 7 | Grok Bot & Sandy | 7 周上线；日吞数千反馈；凌晨 3 点发 | Benny 停线 + Sandy/sandcastle 维护 | **仅限维护**；核心 UI 像素必须长期内测求 PMF |
| 8 | Eggbot & Eng Lead | ~12 个个人 Bot；四层委派链 | 元审计抓高频 Routine；硬编码委派 | Bot 数量呈“中二曲线”，新手只应从 1 个起步 |
| 9 | Token 成本账本 | ~70% 日耗在验证；Harness 省 7–15% | 10→1 缩放；大小模型分层；Webhook | 内循环产 Slop 时自动化只会加速烧钱 |
| 10 | 游戏 & Cursor 重写 | 4 天 ~1,150 PRs；Cursor 6 周重写 | `.hot.ts` 禁分配 + TLA+ + Dune 复用 | 高速仍需人类品味对齐（`/sharpen` 补专业词汇） |

---

## 1. 案例 1：`poteto/noodle` 倦怠期 Side Project 与“盲飞”教训

### 背景与痛点
- 2026-01 ~ 2026-03，离开 Meta React 团队后因倦怠休整一个月，转而启动个人 Side Project，并被终端多 Agent 编排热潮吸引 `[talk:2026-10-02_matt_pocock_qa@01:44]`。
- 很快发现自己每天花费大量时间**微管理单个 Agent**，于是尝试把个人编码习惯和原则抽成 Skill 与长期记忆库 `[talk:2026-10-02_matt_pocock_qa@02:19]`。

### 关键动作与产出
- 开源 `poteto/noodle`：包含 `skills` 与 `brain` 目录、落盘在 `.noodle` 的透明状态文件，以及作为调度器的 Agent `[tweet:2028608916129767582]` `[tweet:2028622852325605766]`。
- 受 React 团队原语组合文化影响，从零**重写 6 次**，每版都更简练 `[tweet:2093056048055906509]`。
- 摸索出 `/reflect` + `/ruminate` + `/meditate` 经验沉淀循环，并首次写下核心原则 `encoding lessons in structure`（不能指望 Agent 记住，必须落进代码或 Lint）`[tweet:2027489010550247465]` `[tweet:2028924706305524131]`。

### 失败记录与边界（Caveat）
- **完全缺乏量化度量**：Lauren 坦承当时无法评估任何一个 Skill 到底帮了忙还是帮了倒忙，纯粹在 **“flying blind and changing things mid-air”（盲飞并空中换零件）** `[talk:2026-10-02_matt_pocock_qa@02:53]`。
- **一度弃用**：刚入职 Cursor 时她甚至放弃了这套个人 Skill，直到真刀真枪排障才意识到其中“验证与严谨度”内核不可替代，最终演化为带 Eval 剧本的 `pstack` `[talk:2026-10-02_matt_pocock_qa@04:57]`。
- **可迁移启发**：不要迷信“写得顺眼的 Skill”；没有 Eval 对照实验，迭代 Skill 本质上就是盲飞。

---

## 2. 案例 2：Cursor Agents Window (`glass`) 性能危机与 `/control-glass` 破局

### 背景与痛点
- 2026-03 底入职 Cursor 第二天，主管紧急求助：即将发布的 Agents Window（代号 `glass`）严重卡顿，内存高到经常在完成一次 Trace 前就触碰 Electron **4GB 内存上限**崩溃 `[article:2066965659259686912]`。
- 初期完全靠人工看 Flame Graph 与 Heap Snapshot；把截图丢给 Agent 只换来“听起来很自信、实则瞎猜”的废话，她自嘲成了 **“Agent 与 Chrome DevTools 之间的肉身代理（meat proxy）”** `[talk:2026-10-02_matt_pocock_qa@04:26]`。

### 关键动作与产出
- **打通运行时验证 (`/control-glass`)**：给 Agent 人类同款 Chrome DevTools Protocol (CDP) 工具，自主启动 dev build、点击输入、查无障碍树、截屏录屏、限流 CPU/网络并抓 CPU Profile 与 Heap Snapshot `[article:2066965659259686912]`。
- **补齐 Feature Map + 确定性 CLI**：光有控制能力不够，Agent 找不到左侧边栏与标签页入口；补充用户视角的 Feature Map（入口、快捷键、DOM 选择器）并把机械动作固化为可测试 CLI 后，连“一张截图 + 三个问号”的糊涂 Bug 报告也能复现 `[talk:2026-08-25_xai_grokbot_talk@13:20]` `[article:2094151284949688320]`。
- **根治架构与框架冲突**：
  - 查出 Agent 在 Cursor 中狂写 `setTimeout` / `requestAnimationFrame` / `requestIdleCallback` 修补 VS Code 命令式与 React 声明式的冲突，导致大量定时器频繁创建销毁引发严重 GC 卡顿 `[talk:2026-11-11_aie_all_code_is_slop@07:25]`。
  - 发现 Solid 等类 React 响应式框架对 Agent 产生“恐怖谷效应”（极易意外追踪扇出），推动 Cursor Agents Window **99% 迁回 React + 100% StyleX** `[tweet:2089227731305464150]`。

### 失败记录与边界（Caveat）
- **能跑通 ≠ 好代码**：初期通过 `git worktrees` 解决本地并发抢端口问题后，吞吐确实上去，但产出的多是需人工返工丢弃的低质代码 `[article:2066965659259686912]`。
- **本地并行撞天花板**：worktrees 极占磁盘和本机算力（单机顶多 ~10 并发），到 2026-08 她明确放弃 worktrees，全面转向独立 VM 的 **Cloud Agents** `[tweet:2087977008253071816]` `[article:2094151284949688320]`。
- **可迁移启发**：验证是决定整个环路吞吐的“三分钟鸡蛋（limiting step）”；只要人类还在充当调试工具的肉身代理，并行化就无从谈起。

---

## 3. 案例 3：StyleX 40 万行巨型 PR 翻车与单组件渐进迁移

### 背景与量化产出
- 2026-06，将共享 UI 组件库从 SCSS 整体迁移到 StyleX `[article:2066965659259686912]`。
- 单个巨型 PR 接近 **400K 行**（含大量生成的验证产物）；构建出的 CSS 从 **30,000+ 行**锐减至约 **6,000 行**；确定性脚本比对旧 SCSS 与新 StyleX 的计算样式均达到像素级一致（pixel-perfect parity）`[article:2066965659259686912]`。

### 真实翻车（Failure）
- 自动化校验全绿后进入内部 Dogfooding，依然爆出潜藏在全局样式“远距离作用（styling at a distance）”里的 **`z-index` 层叠错乱、全局 class 外部消费者失效、以及 `!important` 优先级打架**。
- **PR 体积过大导致每发现一处回归，定位和修复代价都极其惨痛** `[article:2066965659259686912]`。

### 止损改造
- 把血泪教训编码进下一代自动化流水线：改为**每天只迁移 1 个叶子组件**。
- 动工前先扫描动态类名拼接、关系选择器、层叠上下文等危险信号并盘点全仓依赖；迁移时覆盖 light/dark/high-contrast 主题及 `hover/focus/active/disabled` 全状态截图录屏，由独立 Agent 核验，**任何校验不过立刻停线（在最低价值阶段暴露缺陷）** `[article:2066965659259686912]`。
- **可迁移启发**：大迁移必须遵循 `Build the Lever`（手做第一件摸清配方 → 写确定性 codemod 与校验脚本 → 小步单组件堆叠），切忌一次性大爆炸合入。

---

## 4. 案例 4：Grok Bot“8 个万行上帝文件” → Dune 框架与确定性护栏

### 背景与痛点
- Grok Bot 最初几个原型版本由约 **8 个上帝文件（god files）** 拼成，每个至少 **10,000+ 行** `[talk:2026-10-02_matt_pocock_qa@30:57]`。
- 团队高速扩张且大量非工程师同步提交 PR，Lauren 在不停机情况下用 **600+ 个 PR** 将代码库在线重构为内部桌面框架 **Dune**（定位为“面向 Electron 的内部 Next.js”）`[talk:2026-08-25_xai_grokbot_talk@46:48]` `[article:2094151284949688320]`。

### 核心硬约束设计（“把正确的事变成最省事的路”）
- **目录结构承载上下文**：一特性一目录 + 自动注册发现，彻底切断“往上帝文件追加代码”的捷径 `[talk:2026-10-02_matt_pocock_qa@29:40]`。
- **封禁高门槛 API**：产品代码全面禁止 React `useEffect`（仅允许存在于 Dune 底层封装中），整类问题退出 Code Review `[talk:2026-11-11_aie_all_code_is_slop@05:26]`。
- **进程边界硬隔离**：顶层 `electron/main` 与 `electron/renderer` 由依赖图分析器 + Lint 禁止互引，防止主线程长任务拖垮渲染帧率 `[talk:2026-11-11_aie_all_code_is_slop@06:10]`。
- **封禁 99% 代码注释**：注释迅速过时、无法强制执行，且沦为 Agent 给临时补丁找借口的逃生舱；Lint 报错直接要求根治源头 `[talk:2026-11-11_aie_all_code_is_slop@08:20]` `[tweet:2110149626133438732]`。
- **缓冲队列取代逐个打补丁**：扫描 React 坑点时先追加到汇总文档缓冲，隔两天集中看清共性根因再一次性修架构（而非见一个修一个）；面对突发 30 个 Issue 也交由协调者打包找共同根因 `[talk:2026-10-02_matt_pocock_qa@34:52]` `[talk:2026-10-02_matt_pocock_qa@47:45]`。

### 边界与局限（Caveat）
- **核心区仍需人工把关**：底层核心包与基建配置了 `agentic codeowners`，**必须经人类审批才能合并** `[tweet:2126387506036040180]`。
- **形式化验证并非银弹**：团队用 TLA+ 修复跨桌面/iOS/Android 通知重复轰炸 Bug `[tweet:2119607908338168214]`、用 Lean 验证基于 `pretext` 的自研虚拟列表无闪烁 `[tweet:2091006122597789876]` `[talk:2026-11-11_aie_all_code_is_slop@10:50]`、用 Bombadil 做 UI 属性测试；但她强调这只是多层防线之一，且**代码与规约保持同步依然困难** `[tweet:2130051332526489634]`。

---

## 5. 案例 5：2,500 → 4,000（个人）与 11,000 PRs/月（团队）的真实拆解

### 增长轨迹与硬指标
- **2026-08**：个人单月 **1,000 PRs**（下月 12 日已近 800 个）；统计自 7 月 20 日起 2,174 个 PR，中位数 **`+177 / -29` 行**、均值 **`+746 / -394` 行** `[tweet:2090147276434112518]` `[talk:2026-08-25_xai_grokbot_talk@00:05:20]`。
- **2026-09**：X 爆款演讲（4.77M 浏览）披露个人单月 **2,500 PRs** `[talk:2026-09-21_2500_prs_x_talk]`。
- **2026-10 ~ 11**：个人达 **3,000–4,000 PRs/月**（AIE 演讲自述 3,000，YC 访谈 Roman 提及并获确认 4,000）；Grok Bot 团队单月 **11,000 PRs**，**227 位贡献者**（含工程师、设计师、PM 及路过贡献者），约**每日发布 1 个稳定版**；单日需关注同事 PR 从 2024 的 3 个升至 ~300 个 `[talk:2026-11-11_aie_all_code_is_slop@03:34]` `[talk:2026-11-11_aie_all_code_is_slop@13:39]` `[talk:2026-11-14_yc_lightcone@22:35]`。
- **质量与性能**：PR 回滚率相对下降并稳定在 **~0.5%**；启动、开新对话、切对话速度均快于首发版 `[talk:2026-11-11_aie_all_code_is_slop@14:21]`。

### 必须附带的三大 Caveat（反神话）
1. **新功能不足 20%**：11,000 PRs 绝不是 11,000 个新功能——**`<20%` 是新功能**，80%+ 是修 Bug、性能、可靠性、UI 抛光与代码库“园艺重构”；团队同时也在频繁下线功能（unshipping）`[talk:2026-12-04_latent_space_grokbot_1_0@15:30]` `[talk:2026-12-04_latent_space_grokbot_1_0@48:47]`。
2. **前置爬坡期长达 6 个月**：从盯屏到自动合入花了约 6 个月，第一次夜间开启自动合入时“非常害怕睡醒背锅” `[talk:2026-11-11_aie_all_code_is_slop@01:20]` `[talk:2026-10-02_matt_pocock_qa@53:38]`。
3. **算力条件特殊**：她明确承认自己身处提供**近乎无限 Token 的 AI 实验室**，以探路者姿态探索未来形态，不可忽略成本前提盲目照搬 `[talk:2026-11-14_yc_lightcone@50:52]`。

---

## 6. 案例 6：200 条 Slack 消息零开 Cursor 端到端交付功能

### 执行过程
- 在公开 Slack 频道把一条 X 视频链接丢给同事 Samantha 和自己的 Bot `Potato`，询问支持该特性需要什么 `[talk:2026-11-14_yc_lightcone@22:56]`。
- `Potato` 唤起自带独立 VM 的 Cursor Cloud Agent，在云端运行 Grok Bot 真机原型，不断传回操作视频与截图。
- Lauren、Samantha 与另一位 PM 在**同一条 200 消息的 Slack 线程**内完成多轮讨论、定稿并自动合并；Lauren 全程**未打开 Cursor，未逐行读 PR diff**，只评审验证产物（视频/截图）`[talk:2026-11-14_yc_lightcone@25:09]`。

### 前置条件与边界（Caveat）
- Lauren 当场强调这**不可能一夜达成**：前提是仓库已内置 `pstack`（内部称 `lauren-mode`）、成熟验证 Skill 与强硬 CI/Lint 护栏；把过去花在人工 Code Review 的时间前置编码进了静态分析与工具链 `[talk:2026-11-14_yc_lightcone@26:00]`。
- **可迁移启发**：当验证产物足够直观且底座护栏足够硬时，代码评审可以从“逐行看 diff”收缩为“看运行证据 + 抽检提交史”。

---

## 7. 案例 7：Grok Bot 7 周上线、Benny/Sandy 维护流水线 vs 核心像素红线

### 产品速度与三级维护自动化
- **7 周上线**：Grok Bot 作为内部孵化项目，从第一行代码到发布仅用 **7 周** `[talk:2026-11-14_yc_lightcone@00:28]`（Latent Space 主持人开场口径：9 月周活 40 万、10 月付费周活 80 万 `[talk:2026-12-04_latent_space_grokbot_1_0@01:08]`）。
- **`Benny`（早期原型）**：基于 Cursor Automations 搭建的 `分诊 → 复现（命中坏态两次并录屏）→ 修复` 流水线，直接催生了 Grok Bot 的产品形态；其核心设计是**每个阶段都有权停线（stop the line）**，防止劣质工单流向昂贵下游 `[article:2066965659259686912]` `[talk:2026-08-13_mts_agents_replace_swe@11:43]`。
- **`Sandy` 客户反馈流水线**：每天吞吐产品内、客服渠道与 X 上的**数千条用户反馈**；明确小 Bug 自动复现、修复、合并并在**凌晨 3 点无人值守上线** `[talk:2026-11-14_yc_lightcone@53:46]`。
- **`sandcastle` + `poteto` 发布 QA 蜂群**：发版时 `sandcastle` 私信各贡献者确认阻塞，拉起 **10+ 个 Grok 4.7 xhigh 代理**（定向测试 + “混沌猴”随机点击）Fuzz 整包，命中高优 Bug 自动 `@poteto` 拉起 Cursor Project 修复甚至 cherry-pick `[tweet:2107527180263829827]`。

### 绝不逾越的红线（Caveat）
- **自动化只做维护，绝不自动改核心界面**：核心像素改动一律藏在 **Feature Flag** 后做长期内部 Dogfooding（“留得比让人舒服的时间更长”），**没有内部 PMF 不发，一半内部 PMF 也不发** `[talk:2026-11-14_yc_lightcone@54:24]` `[talk:2026-11-14_yc_lightcone@55:05]`。

---

## 8. 案例 8：Dr. Eggbot 元审计器与 Eng Lead Bot 四层委派链

### 架构实践
- **`Dr. Eggbot`（造 Bot 的 Bot）**：按 Lauren 的工程标准设计新 Bot，并定期跑 Routine **审计全部 Bot 与聊天记录**——找出反复犯错点，建议补 Skill、拆分 Bot 或砍掉过密 Routine（抓出每 10 分钟唤醒一次的配额黑洞）`[talk:2026-09-27_peter_yang_14_bots@18:09]` `[article:2122921713864171520]`。
- **`Eng Lead Bot` 四层委派链**：在描述里硬编码 **“never do work on your own, always delegate to those four bots”**，构成 `Chief of Staff → Eng Lead → 4 Engineer Bots → Cursor Cloud Agents` 清晰分层，保持协调者上下文洁净 `[talk:2026-09-27_peter_yang_14_bots@25:39]`。
- **`Suki/Tuki` 商旅订票与人工闸门**：在企业 Navan 自主规划多段国际机酒（Orange County → Denver → London → Amsterdam → 返程），但**付款前必须暂停等 Lauren 确认**，防止订错红眼航班或坏座位 `[talk:2026-09-27_peter_yang_14_bots@21:40]`。

### 边界提醒（Caveat）
- Bot 数量存在**“中二曲线（chuunibyou curve）”**（0 → 过多管不过来 → 回归工具化）；Lauren 虽有 ~10–15 个（~12 个）Bot，但建议新手**先只用一个主 Bot**，只为高频重复问题建常驻 Bot `[talk:2026-11-20_matt_palmer_qa@09:31]` `[talk:2026-11-20_matt_palmer_qa@19:47]` `[tweet:2107830403549831186]`。

---

## 9. 案例 9：Token 成本账本（70% 验证开销、10→1 调优与事件驱动）

### 真实开销分布
- 引述同事 Cindy 数据并印证自身体感：**每日约 70% 的 Token 消耗在验证上** `[talk:2026-11-11_aie_all_code_is_slop@12:05]`。
- 如果内循环本身在产 Slop，外层自动化只会把 Slop 放大并烧光预算 `[talk:2026-11-11_aie_all_code_is_slop@15:40]`。

### 四条已验证降本杠杆
1. **缩放验证蜂群**：Full Autopilot 极度烧钱，成本敏感时直接把 **10 个验证 Agent 调低为 1 个**，且仅对复杂任务启用 `/poteto-mode` `[talk:2026-10-02_matt_pocock_qa@52:44]` `[tweet:2110534523389943974]`。
2. **大小模型分层**：通过 `/setup-pstack` 让旗舰模型（Fable / Opus）做协调者，批量写码和 Fuzz 验证交给快且便宜的模型（Grok 4.5/4.6、Composer、Muse）`[tweet:2082556871358251345]` `[tweet:2098822394471432312]`（Cursor Bench 3.2.2：Grok 4.6 xhigh 70.8% 均价 2.81 美元/任务 vs Fable 5 Max 70.5% 均价 17.32 美元/任务 `[talk:2026-08-13_mts_agents_replace_swe@25:58]`）。
3. **砍高频轮询、转 Webhook**：15 分钟 Routine 一天唤醒近百次；定时任务最低按**小时级**起，优先用 **Webhook 事件触发**，避免把巨型 CSV/文档直接塞进上下文 `[tweet:2091368467060662497]` `[talk:2026-11-20_matt_palmer_qa@04:36]` `[talk:2026-11-20_matt_palmer_qa@13:24]`（Harness 侧优化当周也使同套餐用量提升 7%、Routine 最高省 15%）。
4. **把重复检查推入确定性代码**：一次建 Skill/Lint/CLI 的 Token 成本，换取后续零 Token 复用 `[tweet:2119607350453776677]` `[tweet:2130046873268334977]`。

---

## 10. 案例 10：Dune 架构复利验证（4 天游戏 1,150 PRs & Cursor 6 周重写）

### 案例 A：4 天自研 3D 网页小游戏（极客压力测试）
- **规模与硬指标**：2026-11 初作为 Side Project 启动 **4 天**即合入 **~1,150 PRs**；可在 X 帖子 245px 小卡片至全屏运行，中端手机跑 **500 敌人稳定 60fps**，首包体积卡死预算门禁（**~124KB gzipped**），支持 10 种语言 `[tweet:2117043478140276847]`。
- **确定性约束落地**：每帧热路径文件强制命名 `.hot.ts`，Lint 禁止一切堆分配（禁对象字面量、闭包、`new`）消除 GC 抖动；全系统确定性可回放以防排行榜作弊；每个子系统配独立 TLA+ 形式化验证 Skill；无头 Bot 跑难度存活率平衡；Lint 禁注释 `[tweet:2117043478140276847]`。
- **跨领域意图补齐**：零音乐制作经验下，通过直言“我缺乏专业词汇” + `/sharpen` + `/in-your-own-words`，最终生成基于自定义 AudioWorklet 芯片实时合成（无音频文件）、按场景无断层切换主旋律的配乐 `[tweet:2119313621188849806]`。

### 案例 B：Cursor 客户端 6 周从零重写
- **规模与复利**：2026-11 底披露，同事 `@paulr_co` 先用 Cursor Projects 蜂群跑出概念验证，随后团队直接复用 Grok Bot 的 **Dune 底座**与多人协作 Projects，从立项到功能对齐并高度抛光仅耗时约 **6 周** `[tweet:2127474814063645003]`。
- **边界与启发（Caveat）**：高速重写之所以未烂尾，完全建立在“先有 Dune 强约束底座 + 已有完整参照产品”之上；若在无护栏绿地直接放飞，只会复现早期 8 个万行上帝文件的灾难。
