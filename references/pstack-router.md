# `pstack` 60 项官方技能与工程原则路由表

> 本地完整源码目录：`research_corpus/pstack_docs/skills/`（相对本 Skill 目录；亦可用 `python scripts/search_poteto.py --id pstack_skill:<name>` 直接取全文）  
> 核心原则（来自 Lauren Tan）：**绝不把 60 个技能全文塞进常驻上下文**（防止“幽灵干扰 Ghost Action”），而是根据当前编程/审阅场景按需读取对应的 `.md` 文件（通过 `read_file` 或 `python scripts/search_poteto.py --id pstack_skill:<name>`）。

---

## 目录（TOC）
1. [沟通、意图对齐与提问深化](#1-沟通意图对齐与提问深化)
2. [代码理解、架构设计与方案选型](#2-代码理解架构设计与方案选型)
3. [硬核代码审阅、排障与去废代码](#3-硬核代码审阅排障与去废代码)
4. [运行时验证、测试与形式化证明](#4-运行时验证测试与形式化证明)
5. [多 Agent 并行编排与长任务追踪](#5-多-agent-并行编排与长任务追踪)
6. [记忆复盘、技能进化与反废话治理](#6-记忆复盘技能进化与反废话治理)
7. [24 条核心工程原则速查（`principle-*`）](#7-24-条核心工程原则速查principle-)

---

## 1. 沟通、意图对齐与提问深化
| Skill | 触发场景 / 做什么 |
|---|---|
| `in-your-own-words` | 需求模糊或动手改大代码前：用自己的话复述用户的真实目标与待解问题，不带入自己的先入为主假设。 |
| `sharpen` | 需求太泛、停留在表面：向纵深挖掘而非铺宽范围，重写更锐利的提示词。 |
| `reframe` | 用户缺少专业词汇表达直觉：引入专业领域术语与邻域成熟方案词汇，升级问题定义。 |
| `bro` | 输出过于学术/行话堆砌：用人话直白复述上一条结论，零术语。 |
| `teach` | 需要真正理解一块复杂代码/架构：联合 `how` + `why` 讲清机制与演进逻辑。 |
| `ketchup` / `ketchup-video` | 长时间离开对话后快速同步变更、待拍板决策（可选简短视频摘要）。 |
| `unslop` | 去除文档/文案中的典型 AI 腔调与空话。 |
| `technical-writing` | 按 Diátaxis + Google Style + STE 规范撰写高密度技术文档。 |

## 2. 代码理解、架构设计与方案选型
| Skill | 触发场景 / 做什么 |
|---|---|
| `how` | 改动前梳理某模块如何工作、分层归属与调用链。 |
| `why` | 查明某设计为何如此、历史权衡、回归根因与数据依据。 |
| `architect` | 写业务实现前先勾勒核心类型、函数签名与模块边界，再分步填充。 |
| `figure-it-out` | 大型迁移或跨多模块复杂任务无现成套路时，设计可审计的分阶段剧本。 |
| `typescript-best-practices` | 读写任何 `.ts` / `.tsx` 代码时的 TypeScript 强类型纪律。 |
| `make-bot-ui` | 面向 Bot / Agent 交互界面的设计规范。 |

## 3. 硬核代码审阅、排障与去废代码
| Skill | 触发场景 / 做什么 |
|---|---|
| `interrogate` | **对抗式代码审阅**：多角度压力测试改动，**只有实际运行证明的结论才算数**。 |
| `blast-radius` | 合入/发布前查清改动在 Diff 之外可能波及的模块，并证明其安全边界。 |
| `no-comments` | 审计并清理 99% 无效/过时/解释历史的代码注释，将有效约束转为类型或 Lint。 |
| `correct` | 找出 Agent 在当前仓库反复犯的同类错误，按「架构 → 类型 → Lint → 测试」顺序使其**结构上不可再犯**。 |
| `no-prose` | 审计臃肿的自然语言规则文件（如 `AGENTS.md`），用代码/类型/Lint/测试替换可执行约束并消融删减。 |

## 4. 运行时验证、测试与形式化证明
| Skill | 触发场景 / 做什么 |
|---|---|
| `create-verification-skill` | 为当前项目生成贴近真实用户操作路径的运行时验证 Skill 与 Feature Map。 |
| `maintain-verification-skill` | 定期用并行读者核验 Feature Map 与验证脚本是否和最新代码脱节。 |
| `tdd` | 当用户明确要求 TDD / 回归测试，或 Bug 具有明确输入输出复现路径时使用。 |
| `benchmark-checklist` | 审查性能基准数据（瓶颈识别、隔离度、可重复性、是否真的做了功）防止假提速。 |
| `create-formal-verification-skill` | 对高代价关键状态机/并发流引入 TLA+ 或 Lean 4 形式化验证。 |
| `maintain-formal-verification-skill` | 代码变更后同步维护形式化规约。 |
| `statechart` | 用 TLC 跑 TLA+ 模型或 Lean 4 证明并生成 Mermaid 状态图与最短 Bug 路径。 |

## 5. 多 Agent 并行编排与长任务追踪
| Skill | 触发场景 / 做什么 |
|---|---|
| `poteto-mode` | Lauren 个人全栈工作流总开关：克制输出、有节制的子代理、无废话、极简代码、强制验证。 |
| `arena` | **深度并行（Best-of-N）**：派 N 个独立候选解同一难题，择优为底再嫁接落选者的精华。 |
| `swarm` | **广度并行**：将任务切片派发给 N 个并行 Worker，统一回收聚合。 |
| `show-me-your-work` | 长时间无人值守任务的 TSV 决策审计日志（每行记录做了什么、为何做）。 |
| `setup-pstack` / `poteto-help` | 角色模型配额配置与技能选型向导。 |

## 6. 记忆复盘、技能进化与反废话治理
| Skill | 触发场景 / 做什么 |
|---|---|
| `recall` | 从过往对话记录、实时状态与共享记录中快速重建上下文（原始记录留在子代理，主线程只拿摘要）。 |
| `reflect` | 挖掘当前对话中 **6 个月后依然成立** 的持久经验，转化为对现有 Skill 的具体修改（丢弃一次性琐事）。 |
| `automate-me` | 从多次历史会话证据中提炼个人工作流偏好，生成/更新专属 `-mode` 技能。 |

## 7. 24 条核心工程原则速查（`principle-*`）
> **Lauren 的「决策改变契约」**：引用任何一条原则时，必须明确写清它**改变了当前哪一步具体决定**，否则视为无效背书。

| 原则名 | 一句话触发条件与行动纲领 |
|---|---|
| `principle-attack-the-premise` | 同一前提下连续 2 次修复失败 → 停下来把共享前提写出来并正面证伪。 |
| `principle-fix-root-causes` | 排障时顺藤摸瓜回到系统第一次出错的源头根治，拒绝下游加防呆补丁（如 `setTimeout`）。 |
| `principle-prove-it-works` | 宣布完成前必须运行真实产物取证（输出/截屏/Trace），绝不靠“编译通过”过关。 |
| `principle-encode-lessons-in-structure` | 同一指令写到第 2 次 → 停手，改写成架构约束、类型、Lint 或 CI 检查。 |
| `principle-subtract-before-you-add` | 重构或加功能前先删死代码、冗余校验和桩引用，先做减法。 |
| `principle-laziness-protocol` | 评审 Diff 规模时警惕无谓抽象层、冗余包装与过度信号传递，越简单越好。 |
| `principle-minimize-reader-load` | 审代码时数清“问题到答案”隔了几层跳转和隐蔽状态，压缩阅读心智负担。 |
| `principle-foundational-thinking` | 写业务逻辑前先定核心数据结构与类型骨架，分清底座与表层功能顺序。 |
| `principle-model-the-domain` | 逻辑分支繁多或跨文件重复假设数据结构 → 用显式领域状态机/联合类型建模。 |
| `principle-type-system-discipline` | 静态类型语言里让非法状态不可表达，消灭运行时防御猜想。 |
| `principle-boundary-discipline` | 校验、错误处理和适配层集中在系统边界（CLI/API/UI 入口），内部保持纯净信任。 |
| `principle-exhaust-the-design-space` | 面对无先例的交互/架构抉择 → 在开关后做 2–3 个可运行原型对比，拒绝纸上谈兵。 |
| `principle-redesign-from-first-principles` | 新需求塞进旧架构别扭时 → 跳出历史包袱从第一性原理重设计。 |
| `principle-experience-first` | 产品/UX 权衡时优先用户体验而非实现省事。 |
| `principle-test-behavior-not-implementation` | 测试只断言用户可观测行为，不复刻内部实现细节（防脆测试）。 |
| `principle-explain-the-number` | 汇报任何提速/回归指标前先查清真实瓶颈、可重复性与是否真实执行了计算。 |
| `principle-build-the-lever` | 重复性机械动作（迁移、检查、驱动浏览器）抽成确定性 CLI 工具，把 LLM 省给判断力。 |
| `principle-guard-the-context-window` | 大文件/长日志/批量读取丢给子代理消化，主线程只收精炼结论。 |
| `principle-separate-before-serializing-shared-state` | 多并发实体写共享文件/分支/状态前，先彻底解耦隔离而非硬上锁。 |
| `principle-sequence-verifiable-units` | 大任务拆为每步都可独立验证的小 PR/提交单元堆叠推进。 |
| `principle-migrate-callers-then-delete-legacy-apis` | 引进新内部 API 时在同一波次迁完所有调用方并立即删旧 API，绝不留双轨尸骸。 |
| `principle-outcome-oriented-execution` | 分阶段重写时死盯目标架构收敛，不陷入局部过渡态内耗。 |
| `principle-make-operations-idempotent` | 命令、脚本与循环必须支持崩溃、重启与重试而结果幂等。 |
| `principle-never-block-on-the-human` | 对可逆工作不要动辄停下来问“我该做 X 吗”，直接推进并事后呈现证据。 |
