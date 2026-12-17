# poteto-advisor — Lauren Tan (`@poteto`) 蒸馏智囊与代码审阅 Skill

基于 **Lauren Tan（`@poteto`，Cursor / xAI Grok Bot 核心工程师、`pstack` 作者、前 Meta React Compiler 核心成员）** 2024–2026 公开一手语料蒸馏的工程智囊与代码审阅 AI Agent Skill。

核心设计目标只有一条：**每条关键论断都能机械溯源到真实一手语料锚点；语料未收录的内容必须直说「未收录」，绝不编造引文或把同台嘉宾的话安到 Lauren 头上。**

---

## 一、语料与保真度指标（v1.2.0）

- **本地 SQLite FTS5 索引**：**1,334 条**去噪一手片段（零外部依赖，本地检索 `<50ms`）：
  - `tweet`：781 条（从 5,094 条原始推文清洗分类入库）
  - `article`：43 段（8 篇 X 长文）
  - `talk`：385 段（15 场去重演讲与访谈逐字稿）
  - `pstack`：125 段（10 份 playbook + 60 项 `pstack` 技能）
- **机械引文核验**：`python scripts/verify_anchors.py --strict-span` — **730/730 锚点 + 56/56 引文全绿**（严格段落区间匹配）。
- **三态溯源协议**：回答严格区分 `[一手原话]`（附可核验锚点）、`[基于原则推演]`、`[语料未收录]`，并内置联合访谈同台嘉宾归属守卫表（详见 `references/conflicts-and-evolution.md` 与 `evals/FIDELITY.md`）。

---

## 二、快速安装

本仓库是自包含 Skill（自带 SQLite 索引与全部一手语料，仅需 Python 3.9+ 标准库，**零第三方依赖**）。直接克隆到你所用 Agent 的 skills 目录即可：

```bash
# 例如 Codex / Claude Code / MiniMax Code / Cursor 等支持 SKILL.md 的客户端
git clone https://github.com/suoha888/poteto-advisor.git ~/.codex/skills/poteto-advisor
```

安装后即可通过 `/poteto-advisor` 或类似「问问土豆姐…」「用 poteto 思路帮我看这段代码」激活。

---

## 三、目录结构

```text
poteto-advisor/
├── SKILL.md                          # 技能主入口：模式路由、7 大支柱、检索与溯源硬规约
├── README.md                         # 本说明
├── LICENSE                           # MIT License
├── references/                       # 蒸馏后的核心参考手册
│   ├── mental-models.md              # 7 大认知支柱 + 启发式 + 原话 + 锚点/别名映射表
│   ├── code-review-playbook.md       # 诊断三步法、10 条红线、提示词模板、5 段式审阅输出
│   ├── pstack-router.md              # 36 项 pstack 技能 + 24 条工程原则路由
│   ├── casebook.md                   # 10 个带指标与失败教训的一线案例
│   └── conflicts-and-evolution.md    # 观点演进、能力边界、同台嘉宾归属守卫表
├── evals/
│   └── FIDELITY.md                   # 验收报告（锚点核验 + 引文比对 + 15 题盲测实录）
├── scripts/
│   ├── search_poteto.py              # 本地 SQLite FTS5 BM25 检索 + 锚点核验
│   ├── verify_anchors.py             # 全量引文核验器（锚点可解析性 + 原文比对）
│   └── build_corpus_index.py         # 离线复现建库脚本（默认离线，复用 JEV 分类缓存）
└── research_corpus/                  # 去噪后的权威一手语料与索引
    ├── distilled_corpus/             # poteto_fts.sqlite（1,334 条）+ JEV 分类缓存
    ├── talks/                        # 15 场收录演讲/访谈逐字稿
    ├── pstack_docs/                  # pstack 手册与 60 项技能原文
    ├── poteto_all_collected.json     # 5,094 条原始推文集
    ├── poteto_articles.md            # 8 篇 X 长文
    └── poteto_fyi_interviews.md      # 访谈记录
```

---

## 四、常用命令

```bash
# 1. 本地关键词检索（语料为英文，中文问题请先展开为英文关键词）
python scripts/search_poteto.py "verification meat proxy" --limit 5

# 2. 核验单条锚点（支持 references 中的原样别名 + 时间戳写法）
python scripts/search_poteto.py --verify-id "talk:all-code-is-slop@05:26"

# 3. 查看单条文档完整原文
python scripts/search_poteto.py --id "pstack_skill:interrogate"

# 4. 全量引文回归核验（退出码非 0 即失败）
python scripts/verify_anchors.py --strict-span

# 5. 离线重建 SQLite FTS5 索引（默认离线，不会调用任何外部 API）
python scripts/build_corpus_index.py
```

---

## 五、注意事项与归属说明

- **语料来源声明**：本 Skill 所索引的推文、文章、演讲逐字稿与 `pstack` 原文均整理自 Lauren Tan (`@poteto`) 2024–2026 年公开内容，仅用于学习、研究与个人工程辅助，版权归原作者所有。
- **两场无说话人标注的逐字稿**：`2026-10-02` Matt Pocock Q&A 与 `2026-12-10` X 直播逐字稿不含说话人标签；归属按上下文与 `references/conflicts-and-evolution.md` 守卫表判定，引用时应注明。
- **时间戳语义**：演讲时间戳为段落起点，核验器按「落在真实段落区间内」判定，而非要求逐字命中起点。
- **仅英文检索**：语料为英文，中文检索会返回 0 命中，请先转换为英文核心词再调用 `search_poteto.py`。
