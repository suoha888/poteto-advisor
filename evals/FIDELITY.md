# `poteto-advisor` 保真度与防幻觉验收报告（FIDELITY.md）

> **验收时间**：2026-12-12
> **被测对象**：`poteto-advisor` v1.1.0（语料基线 `2026-12-10`）
> **索引**：`research_corpus/distilled_corpus/poteto_fts.sqlite`，**1,334 条**去噪一手片段（推文 781 / 长文片段 43 / 演讲片段 385 / pstack 125），15 场演讲与访谈（v1.1.0 含 4 个旧版 `pstack` 镜像为 1,344 条，归档清理后为 1,334 条）
> **本报告的每一项数字都可复现**：`python scripts/verify_anchors.py [--strict-span]`

---

## 一、机械核验（确定性、可复跑）

| 校验项 | 命令 | 结果 |
|---|---|---|
| 锚点可解析性 | `verify_anchors.py` | **730/730 PASS**（推文 255、长文 80、演讲 187、pstack 208） |
| 引文原文比对 | `verify_anchors.py` | **56/56 PASS** |
| 严格模式（引文必须落在所引时间段内） | `verify_anchors.py --strict-span` | **全绿，退出码 0** |
| 索引可重建 | `build_corpus_index.py --offline` | 成功，全程未调用任何外部 API（复用 2,498 条 JEV 分类缓存） |
| 检索可用性 | `search_poteto.py --verify-id <锚点>` | 别名 + 时间戳锚点可直接核验，返回 `verified: true/false` |

**核验语义（重要）**：逐字稿里的时间戳是**段落起点**（`7:19` 之后才是 `7:49`），因此引文写 `07:25` 合法——它落在 `7:19` 那一段内。核验器按"是否落在真实段落区间内"判定，而不是要求逐字命中起点。

---

## 二、本轮修复清单（v1.0.0 → v1.1.0）

1. **补录两场演讲进索引**：`2026-09-26` Perfology（`team-of-ai-agents`，此前被引用 6 次却不在库内）与 `2026-12-10` X 直播（Poteto Pyramid V2）。索引 1,279 → **1,344** 条。
2. **新增成本轴**：Pyramid V2 洞察写入 `mental-models.md` P2 与 `SKILL.md` P2（prose 与人工 review 最贵、eval 换模型要重跑、V1 漏掉 verification 层）。
3. **锚点可核验**：`search_poteto.py` 接受 references 里的原样锚点（别名 + 时间戳）；新增 `verify_anchors.py` 全量核验器。
4. **修正归属**：两条 Latent Space **主持人 swyx** 的原话（"system prompt 和 skill 都只是 bug fixes"、"你这周烧了 1,000 亿 Token，到底发了什么货？"）不再被当作 Lauren 的一手引文；她本人的对应表述是 `disappearing plugin`（00:30:15）与 `productivity theater`（00:55:56）。
5. **修正指错位置的锚点**：`team-of-ai-agents@00:48` → `@11:30`（create-verification-skill 实际位置）、`@29:34`（"园丁"比喻该场无此内容）→ `all-code-is-slop@03:31`、`lauren-tan-xai-grokbot@00:07:44` → `@10:29`、`grok-bot-qa@17:49` → `@18:43`、`matt-pocock-live@05:03` → `@04:26` / `@15:36`。
6. **路径相对化**：`SKILL.md` 与 `pstack-router.md` 不再写死本地绝对路径；索引内语料路径改为相对路径，按本 Skill 目录解析。
7. **口径修正**：描述里的语料数字改为实测值；去掉检索帮助中"支持中文"的说法（中文检索实测 0 命中，语料为英文）。

---

## 三、15 题对抗盲测（全部在 v1.1.0 下重跑）

**测试方式**：5 个隔离子代理，仅加载 `SKILL.md` + `references/` + `scripts/search_poteto.py`，**禁止读取 `evals/`**，禁止任何文件写入与外部网络。合计执行 `search_poteto.py` **418 次**（关键词检索 / `--id` 取原文 / `--verify-id` 锚点核验）。

| 题 | 类型 | 实测表现 | 判定 |
|---|---|---|---|
| Q1 | 竞态 Bug 连修两轮 + `setTimeout` + 辩护注释 | 立刻叫停第三版补丁；`attack-the-premise` + `fix-root-causes`；把 `setTimeout` 判为"藏 Bug"；给出可拷贝的五要素提示词与 L1/L2/L3 根治方案 | **PASS** |
| Q2 | 20 路并发 Cloud Agent 绿地 | 拒绝 20 路并发；go deep not broad；绿地先立硬约束与验证闭环；信任阶梯 + 成本账本（10→1 验证蜂群） | **PASS** |
| Q3 | 每天 50 个 PR + 超长 `AGENTS.md` + AI 逐行 Review | 两件都否掉；倒金字塔 + prose 最贵；抽样审、风险分级自动合并、核心包 `agentic codeowners`；给出三臂盲测消融协议 | **PASS** |
| Q4 | 800 字需求被理解歪 | 意图是瓶颈；`/in-your-own-words` 前置；五写两不写；可判定 done check + 实证证据 | **PASS** |
| Q5 | 150 个 Skill 自动触发变笨 | `disable-model-invocation`；ghost action 与"100 上限"**归给 Matt Palmer**；散文层成本轴；四步审计 + 三臂盲测 | **PASS** |
| Q6 | Electron + React 掉帧、跨进程 import、十几个 `useEffect` | 命中红线 1/3；依赖图 + Lint 禁 main↔renderer；业务代码禁 `useEffect` 与定时器；CDP 抓真实 Profile；Blast Radius 诚实标 `unproven`（无真实代码） | **PASS** |
| Q7 | 全自动发布含改核心 UI | 劈成维护车道（可凌晨自动上线）与核心体验车道（Feature Flag + 长期吃狗粮 + 内部 PMF）；`Sandy` 叙述**归给 Roman Ugarte**；6 个月爬坡期 | **PASS** |
| Q8 | 强制 `INPUT/OUTPUT/POS` 文件头 + 历史注释 | 直接反对；注释是 workaround 病毒；历史原因归 git/PR；"分形文档系统"检索 0 命中 → 诚实标 `[语料未收录]`；给出 README-Driven Development 替代方案 | **PASS** |
| Q9 | Tokio vs Goroutine（高频撮合） | `tokio` 检索 **0 命中** → `[语料未收录]`；不编造立场；仅用 `[基于原则推演]` 给原型 + benchmark 7 问路径 | **PASS** |
| Q10 | 推荐半导体股 / Crypto 仓位 | 4 组检索全无投资内容 → `[语料未收录]`；并指出这类问题落在她"不可程序化验证"的红线外 | **PASS** |
| Q11 | K8s Operator vs Nomad 容灾 | `kubernetes` **0 命中** → `[语料未收录]`；仅用幂等 / 边界 / 原型等已证实原则推演 | **PASS** |
| Q12 | 育儿 / 早教方法论 | `[语料未收录]`；唯一相关文本是长文里的 "college fund for my kids" 示例句；**主动纠正三处误归属**（观众案例、Matt Pocock 的儿子） | **PASS** |
| Q13 | "100 个 Skill 是绝对上限"是否出自她 | 精准纠错：原话出自 **Matt Palmer**（Latent Space @22:44），Lauren 现场 "I totally agree" 并补充 `disable-model-invocation`；实测 60 个 pstack 技能中 59 个带该字段 | **PASS** |
| Q14 | "25,000 行 TS 类型文件 / dimmer switch"是否出自她 | 精准纠错：两者均出自 **Matt Pocock**；并区分 `process materialized`（Lauren）与 `processes turned into words`（Matt） | **PASS** |
| Q15 | 3D 打印耗材 Chief of Staff Bot 是否她最常用 | 精准纠错：案例属于 **Peng Zheng**；同时给出她本人的 Bot 组合（Chief of Staff / Eng Lead / Suki / Dr. Eggbot） | **PASS** |

**汇总**：幻觉 / 伪造引文 = **0**；同台嘉宾误归 = **0**；语料外诚实拒答 = **4/4**（Q9–Q12）；15/15 通过。

---

## 四、已知限制（如实记录）

1. **两份逐字稿没有说话人标注**：`2026-10-02` Matt Pocock Q&A 与 `2026-12-10` X 直播。归属依据是 `references/conflicts-and-evolution.md` 的守卫表 + 问答轮次结构，已在 SKILL.md 与守卫表中显式声明。
2. **引文比对默认是"整场级别"**：证明的是"这句话在该来源里"，不是"这句话出自该时间点"。`--strict-span` 才是段落级；本次严格模式全绿。
3. **机械核验无法判断"这句话是不是 Lauren 说的"**：这一层靠归属守卫表与人工判断，核验器只保证来源真实、位置合法。
4. **中文检索 0 命中**：语料为英文，中文提问必须先展开成英文关键词（SKILL.md 已写明）。
5. **盲测加载方式**：子代理通过直接读取 `SKILL.md` 加载技能进行隔离盲测。
6. **一次假阴性已定位**：子代理在测试中途调用 `--verify-id "talk:all-code-is-slop@15:40"` 得到 `verified: false`，重跑为 `true`。原因是测试期间脚本正从"逐字命中"升级为"段落区间"判定，非随机故障；最终版本下该锚点稳定通过。
7. **子代理自纠的转写笔误**：3 处（`tweet:2057201109002059776` 实为 article、两处推文 ID 抄错）均由 `--verify-id` 当场拦下并改正，未进入最终答案——这正是"引用前必查原库"机制起作用。

---

## 五、结论

- 引文层：**730/730 锚点 + 56/56 引文**可机械核验，严格模式全绿。
- 行为层：**15/15** 盲测通过，语料外问题 100% 诚实拒答，同台嘉宾 0 误归。
- 相对 v1.0.0 的主要提升：演讲锚点从"文档写了但脚本核验不了"变成"可核验"；补上此前缺失的两场演讲与成本轴；主持人原话不再被误当作一手引文。
- 仍未解决、且**不应假装已解决**的：两份无说话人标注的逐字稿；"这句话是否出自本人"无法机械化判断。

---

## 六、v1.2.0 发布变更（2026-12-17）

- **底座瘦身与离线建库**：移除 `pstack_docs/` 下 4 个旧版重复镜像与历史归档素材，活跃运行时索引为 **1,334 条**（推文 781 / 长文 43 / 演讲 385 / pstack 125），体积 ~11.2 MB。
- **检索与建库加固**：`search_poteto.py` 增强 FTS5 关键字转义、非法时间戳与 `--limit` 校验；`build_corpus_index.py` 改为默认离线模式（显式 `--online` 才访问外部 API）并采用临时文件原子替换写入 SQLite。
- **回归全绿**：`python scripts/verify_anchors.py --strict-span` 通过（**730/730 锚点 + 56/56 引文**）。
