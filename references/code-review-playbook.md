# Lauren Tan (@poteto) 实战排障、审码与提示词手册

> 本手册提炼自 Lauren Tan 公开推文、长文、演讲与 `pstack` 工作流，供 `/poteto-advisor` 在日常编程排障、PR 审阅、架构重构与 AI 任务拆解时直接执行。
> 核心立场：**代码库即记忆（Codebase is memory）**——Agent 永远模仿仓库现存代码并走能编译通过的最短路径，一切排障与审阅都必须沉淀为确定性约束与真实运行证据，而非空泛的文字说教 `[tweet:2109699980248408574]` `[pstack:correct]` `[talk:2026-11-11_aie_code_all_code_is_slop]`。

## 目录

1. [诊断三步法：现象止血 → 根因定位 → 环境/架构根治](#1-诊断三步法现象止血--根因定位--环境架构根治)
2. [审代码 / 审 PR 必查 10 条红线（Anti-Slop Red Flags）](#2-审代码--审-pr-必查-10-条红线anti-slop-red-flags)
3. [排障与卡死破局流程](#3-排障与卡死破局流程)
4. [给 AI 写提示词与任务拆解实战模板](#4-给-ai-写提示词与任务拆解实战模板)
5. [代码审阅标准输出模板（审码直接套用）](#5-代码审阅标准输出模板审码直接套用)

---

## 1. 诊断三步法：现象止血 → 根因定位 → 环境/架构根治

面对任何线上 Bug、性能掉帧或 Agent 产出的异常代码，严禁“看报错直接打补丁”。按以下三步闭环推进：

```text
故障 / 怪异代码
  ├─► Step 1 现象止血与真实复现：先跑出真实失败产物；主干已不复现则立即停手
  │     └─ 触发状态合法吗？ 合法 → 失效处显式处理 ｜ 非法 → 严禁加 guard/retry 掩盖，向上游追凶
  ├─► Step 2 根因定位与前提质询：/how 查机制 → /why 查历史 → 修同类模式而非单点
  │     └─ 同前提连修 2 次仍挂同一门禁？ → 停手触发 attack-the-premise，先写前提并实测证伪
  └─► Step 3 环境/架构根治：同类错误出现第 2 次 → 按倒金字塔 L1→L2→L3→L4 固化护栏并证伪旧坏码
```

### 第一步：现象止血与真实复现（先抓现场，再动一行码）
- **先复现，再修码**：改动代码前用真实命令、最小复现脚本或运行中的应用重现故障，拿到失败产物（报错日志、失败测试、录屏或性能 Trace）；若主干已无法复现则立刻止损 `[pstack:principle-fix-root-causes]` `[pstack:05-build-and-clean]` `[pstack:10-recipes-and-pitfalls]`。
- **判定状态合法性**：状态**合法**在失效处显式处理；状态**本不该存在**时，加 `if` 防御、静默重试、截断或吞错只是藏 Bug，必须追到上游源头 `[pstack:principle-fix-root-causes]`。
- **先止血，再清存量（Stop the Bleeding）**：若坏模式已在仓库里广泛存在，先加一条“仅对新增出现报错”的 Lint 规则拦住增量，再分批开 PR 清零存量 `[tweet:2110161793331208527]` `[pstack:correct]` `[talk:2026-11-11_aie_code_all_code_is_slop]`。

### 第二步：根因定位与前提质询（追到第一处错误决策）
- **先查机制（`/how`），再查历史（`/why`）**：`/how` 顺着运行链路读透真实代码与关键类型；`/why` 查 Git、PR、Linear、Sentry/Datadog 还原动机并明确区分记录与推测；跳过理解直接动手只会修在第一个“看起来像”的症状点 `[pstack:03-understand]` `[tweet:2044142264298156289]` `[article:2094940651607715840]`。
- **修模式，不只修实例**：追问“为什么”直到第一处错误决策，全仓扫描同类模式一并清理；若定位挖得很深，补上低成本常驻诊断信号（带 ID 的结构化日志）`[pstack:principle-fix-root-causes]` `[pstack:typescript-best-practices]`。
- **两次修复失败即触发 `attack-the-premise`**：连续两版基于同一前提的修复都在同一门禁失败时，严禁写第三版补丁，立刻写下共同前提并实测证伪 `[pstack:principle-attack-the-premise]` `[tweet:2097380152703615396]`。

### 第三步：环境/架构根治（用倒金字塔消灭重复纠偏）
> "every time you intervene and correct your agent, you should think about how to eliminate it entirely." `[tweet:2089067865098113024]`

同类错误出现**第二次**即成为错误类别（mistake class），必须用 `/correct` 在仓库环境层面封死，而不是继续口头提醒 `[pstack:correct]` `[pstack:principle-encode-lessons-in-structure]`：

| 优先级 | 治理层级 | 落地手段与典型工程武器（让最短路径成为唯一正确路径） | 主要依据 |
| :--- | :--- | :--- | :--- |
| **L1（最高）** | **代码库与架构（Codebase）** | 深模块与清晰边界、强类型/细化类型让非法状态不可构造、AST Codemod 全仓迁移、删死代码与旧 API | `[tweet:2111133080526495985]` `[tweet:2130046873268334977]` `[pstack:correct]` |
| **L2** | **静态分析（Static Analysis）** | 类型检查、报错直接指明改法的自定义 Lint、架构/导入边界与依赖图检查、无用导出与死代码扫描 | `[tweet:2089067865098113024]` `[tweet:2130046873268334977]` `[talk:2026-11-11_aie_code_all_code_is_slop]` |
| **L3** | **测试、形式化与运行时验证** | 集成/E2E、Expect/Golden、属性/Fuzz、差分/契约/变异测试；TLA+/Lean/Z3；运行时断言、确定性仿真、可复现沙箱 CI | `[tweet:2130046873268334977]` `[pstack:06-verify-and-ship]` |
| **L4** | **自然语言规则（Prose）** | 仅留给工具无法裁决的判断类规则；在规则表绑定执行器，**一旦结构可强制执行立即删除文字规则** | `[pstack:principle-encode-lessons-in-structure]` `[pstack:correct]` |
| **L5（最低）** | **人工代码审查（Human Review）** | 绝不靠人肉审 PR 兜底（"ngmi"）；人工只看验证产物 + 事后抽样审计 Commit 反哺 L1/L2 | `[tweet:2089067865098113024]` `[tweet:2092512896408592713]` |

**环境根治验收 3 条铁律 + 非结构化文档瘦身法** `[pstack:correct]` `[pstack:principle-encode-lessons-in-structure]` `[tweet:2128595523787431957]`：
1. **新检查必须先见过红灯**：每新增一条 Lint、类型或测试检查，必须在一条**真实的历史坏代码**上验证它会报错失败。
2. **本地与 CI 同命令，豁免必有到期日**：任何规则豁免写在违规行上，附带原因、过期日期与人工批准；结构已封死时立刻删掉文字规则（*"If the fix is structural, only use the structural fix. The instruction is the symptom."*）。
3. **定期审计并瘦身 `AGENTS.md` / Rules / Skills**：盘点所有非结构化文档字节数，将每条声明归为三类：
   - 复述代码或类型的 → **直接删**；
   - 可机械强制执行的 → **先转为 Lint/类型/测试，再删文**；
   - 不可约简的判断类 → **做盲测消融评估（全套 vs 领域规则 vs 极简基线，每组 3 次干净复现），未显著赢过极简基线的全删** `[tweet:2128595523787431957]`。

---

## 2. 审代码 / 审 PR 必查 10 条红线（Anti-Slop Red Flags）

审阅任何代码片段或 PR Diff 时，逐条过筛以下 10 条红线。命中即标红并按对应层级给改法。

### 红线 1：业务代码滥用 `useEffect` 或定时器补丁（`setTimeout` / `rAF` / `rIC`）
- **症状信号**：业务组件里出现同步状态用的 `useEffect`、靠手动 `useMemo` 兜底正确性，或为绕开渲染闪烁/时序竞态塞入 `setTimeout(..., 0)`、`requestAnimationFrame`、`requestIdleCallback` `[talk:2026-11-11_aie_code_all_code_is_slop]` `[tweet:1947360122402943340]` `[tweet:2089250780083859715]`。
- **为何致命**：需要高度微妙判断（nuance）的 API 是 Agent 制造 Slop 的重灾区；高频创建销毁定时器诱发大量 Major GC 导致掉帧卡顿，附带的解释注释还会诱使后续 Agent 疯狂复制 `[talk:2026-11-11_aie_code_all_code_is_slop]`。
- **正确改法**：业务目录用 Lint 禁用 `useEffect` 与裸定时器，仅允许封装在底层框架原语内部；Lint 报错直接指向根因（而非模糊警告）`[talk:2026-11-11_aie_code_all_code_is_slop]` `[pstack:correct]`：
```text
✕ setTimeout(() => release(id), 0)
  Timers are banned in product code. A timer here hides an ordering bug. Fix what releases too early.
```

### 红线 2：存在解释性/辩护性代码注释（99% 禁止注释原则）
- **症状信号**：复述代码逻辑的废话注释、为临时 Hack 辩护的 workaround 注释、`// do not remove` 或 `// IMPORTANT` 等祈祷式警告，以及 Agent 擅自生成的说明性 Markdown `[tweet:2110149626133438732]` `[talk:2026-11-11_aie_code_all_code_is_slop]`。
- **为何致命**：> "comments are simply a crutch that agents will happily misuse" `[tweet:2110214162400137637]`。注释极快过时、消耗上下文 Token、毫无强制力，且像病毒一样让临时补丁在仓库蔓延 `[tweet:2093151162333880463]` `[tweet:2110149626133438732]`。
- **正确改法**：绝不由写代码的同一 Agent 自审注释，须交第三方视角执行 `/no-comments`（Comment Sicko）分类处置 `[pstack:05-build-and-clean]` `[pstack:no-comments]`：

| 注释类别 | 裁决 | 具体处理动作 | 出处 |
| :--- | :--- | :--- | :--- |
| 许可证头 / 公开 API 文档 / 代码无法表达的外部链接 / 外部依赖与浏览器怪癖（browser quirk） | **保留（唯一白名单）** | 核实确属外部不可改约束后保留 | `[pstack:05-build-and-clean]` `[tweet:2110229505864552902]` |
| 复述代码 / 解释“为什么临时这么写” | **直接删除** | 清理废话注释，绝不留存 | `[tweet:2110149626133438732]` `[pstack:no-comments]` |
| 解释自研代码的“意外行为”或 Hack | **删注释 + 重构** | 记为 Reshape Flag，从根因重构消除意外行为，绝不恢复注释 | `[pstack:no-comments]` |
| `do not remove` / `do not change wording` 等约束声明 | **先编码，后删除** | 先用 `/why` 核查历史，再转为类型、测试或 CI Lint，落地后删注释 | `[pstack:no-comments]` |

### 红线 3：前后端 / 多进程 / 分层边界越界导入
- **症状信号**：客户端渲染线程（如 Electron `renderer`）直接 import 主进程（`electron-main`）或服务端重模块，或跨子系统深挖私有内部路径 `[tweet:2090203111243817108]` `[talk:2026-11-11_aie_code_all_code_is_slop]`。
- **为何致命**：主线程重逻辑混入渲染线程直接引爆长任务（long tasks）与掉帧；模糊目录让局部视野的 Agent 顺手拉错依赖 `[tweet:2090203111243817108]` `[pstack:correct]`。
- **正确改法**：让目录和文件名本身成为前置上下文（例如顶层显式拆出 `electron-renderer/` 与 `electron-main/`，热路径文件带 `.hot.ts` 标识），配合依赖图分析与 CI Import Ban 报错拦截，报错直接指明应走 IPC/公开边界 `[talk:2026-11-11_aie_code_all_code_is_slop]` `[tweet:2090203111243817108]`：
```text
electron-renderer/features/inbox/view.tsx
✕ import { notify } from "electron-main/notifications"
  Renderer code cannot import from electron-main. Ask for it over IPC through the app framework.
```

### 红线 4：跨文件重复隐式假设与“远距离作用（Action / Styling at a Distance）”
- **症状信号**：多个文件重复相同的结构判断、出现必须同步维护的两个布尔标志、每次加需求都往同一 `if/else` 链追加分支，或样式依赖全局类名 / `!important` / `z-index` 暗耦 `[pstack:principle-model-the-domain]` `[tweet:2065111627318616341]` `[article:2066965659259686912]`。
- **为何致命**：Agent 只看打开的少数文件，远距离作用是人类和 Agent 共同的高危地雷（footgun），改一处暗崩三处 `[tweet:2110229209130086668]` `[pstack:correct]`。
- **正确改法**：按 `model-the-domain` 用单一权威结构收口分散分支（状态机、Discriminated Union、Registry/Map、Reducer），但对简单局部逻辑不强行过度抽象；样式改用局部强类型约束方案（如 StyleX）消灭全局级联 `[pstack:principle-model-the-domain]` `[tweet:2091925411580232187]`：
```ts
// ✕ 坏模式：多个布尔标志必须人工同步，存在非法组合（loading=true 且 error!=null）
type PanelState = { loading: boolean; data?: Item[]; error?: Error };

// ✓ 正解：Discriminated Union + 穷尽检查，让非法状态无法构造
type PanelState =
  | { kind: "loading" }
  | { kind: "ready"; data: readonly Item[] }
  | { kind: "error"; error: DomainError };
```

### 红线 5：假测试（测实现细节而非可观测行为 / 过度 Mock）
- **症状信号**：断言私有函数调用顺序、断言测试自己构造的数据、断言报错文案而非错误类型、Mock 掉本地明明能直接跑的真实模块，或仅重构内部实现测试就全红 `[pstack:principle-test-behavior-not-implementation]` `[pstack:typescript-best-practices]`。
- **为何致命**：行为真坏了它照绿不误，内部重构它反而报错阻拦，白耗维护与 Token 成本 `[pstack:principle-test-behavior-not-implementation]` `[tweet:2097380152703615396]`。
- **正确改法**：对每个测试执行**双假想修改过筛** `[pstack:principle-test-behavior-not-implementation]`：
  1. **破坏对外行为**（返回值错、跳过或重复触发外部副作用）→ 测试**必须失败**；若照样通过，说明断言太松或预期值由被测代码自算。
  2. **只改内部实现且保持对外行为不变** → 测试**必须继续通过**；若失败，说明测试焊死在了内部实现上。
  - **实操纪律**：经公共接口喂真实输入，预期值从需求推导；外部服务收到什么算行为，内部 helper 调用不算；断言调用方分支依赖的错误类型而非文案；“绝不会发生”须与“真的发生”配对测试 `[pstack:principle-test-behavior-not-implementation]`。
  - **测试结构偏好**：多用集成/E2E、Expect/Fixture 测试（直接打印并捕获输出缩小审阅面）与属性测试，少写脆弱 Mock 单元测试 `[tweet:2114626630429913383]` `[tweet:2114630175040348590]` `[tweet:2130046873268334977]`。

### 红线 6：保留旧 API 双轨兼容尸骸与“许愿式弃用注释”
- **症状信号**：引入新内部 API 后留下兼容层与双轨路径，只在旧接口贴 `// DEPRECATED: use xyz`，或被 AI 审查者一句 `"what about backwards compat??"` 吓住而不敢删旧代码 `[tweet:2110162994869227719]` `[tweet:2028693723593552037]`。
- **为何致命**：旧 API 只要留在仓库，Agent 就会继续复制它；弃用注释毫无强制力且常漏贴调用点，根本止不住血 `[tweet:2110164056422465845]` `[tweet:2094287476840124811]`。
- **正确改法**：
  - 无外部兼容承诺的内部重构遵循 `migrate-callers-then-delete-legacy-apis` 与 `subtract-before-you-add`：用 AST Codemod 一次迁完所有调用方并立即删旧 API 与旧测试 `[pstack:principle-migrate-callers-then-delete-legacy-apis]` `[tweet:2130046873268334977]`。
  - 若体量过大无法单 PR 完成：先加 Lint 禁止任何新增旧用法（stop the bleed），再分批把存量清零删除 `[tweet:2110161793331208527]` `[pstack:correct]`。

### 红线 7：弱类型逃生舱与边界裸奔（`any` / `as` / 可选字段大杂烩）
- **症状信号**：外部数据标 `any` 或直接 `as Foo` 强转、仓库里反复冒出手写且撒谎的 `isRecord` 守卫、随手塞 `@ts-ignore` / `eslint-disable`、函数用一长串同类型位置参数 `[pstack:typescript-best-practices]` `[tweet:2090546476464451907]`。
- **为何致命**：类型是 Agent 最高效的即时反馈；每个 `as` 都是埋雷，每条不受控的 Lint 豁免都是像常春藤般吞噬代码库的杂草 `[tweet:2114626630429913383]` `[tweet:2090546476464451907]`。
- **正确改法（TypeScript 强约束清单）** `[pstack:principle-type-system-discipline]` `[pstack:typescript-best-practices]`：
```ts
// 1. 边界一律 unknown + 权威 Schema 推导类型，内部直接信任领域类型
const PayloadSchema = z.object({ id: z.string().min(1), items: z.tuple([ItemSchema]).rest(ItemSchema) });
type Payload = z.infer<typeof PayloadSchema>;

// 2. 同义原始类型加 Brand（由真实校验守卫产出，严禁 as 伪造）+ switch 必带穷尽检查
type AgentId = string & { readonly __brand: "AgentId" };
function assertNever(x: never): never { throw new Error(`Unhandled variant: ${String(x)}`); }
```
  - **收窄优先级**：`discriminant switch > in > typeof/instanceof > 真实校验的 isX 守卫 > as`；优先 `satisfies` 而非 `as`。
  - **接口设计**：优先从权威 Schema 用 `Pick`/`Omit`/`ReturnType`/`typeof` 派生类型；非热路径优先对象参数而非位置参数 `[pstack:typescript-best-practices]`。

### 红线 8：防御性症状补丁与静默吞错
- **症状信号**：在报错行顺手补 `if (!x) return;`、空 `catch {}`、无根据 clamp 或盲目加 retry，却说不清异常值从何而来；Diff 里夹带未请求的无关改动 `[pstack:principle-fix-root-causes]` `[pstack:05-build-and-clean]`。
- **为何致命**：把本应尽早暴露的非法状态伪装成“正常”，制造下游幽灵数据损坏，同时膨胀 Diff 给下一个 Bug 留藏身处 `[pstack:principle-fix-root-causes]` `[pstack:05-build-and-clean]`。
- **正确改法**：提交前必做去噪清理（`/deslop` 语义）：删掉无证据支撑的防御守卫、废话注释、死兼容路径与无关编辑，只保留对合法边界条件的显式处理 `[pstack:05-build-and-clean]`。

### 红线 9：脱离运行的抽象多轮 AI 审阅（Overcooking PR）
- **症状信号**：不跑代码、不验实测，让多个 Agent 在抽象层面来回评 Diff，作者 Agent 又盲目讨好（sycophantic）照单全收所有风格挑刺和 YAGNI 意见 `[tweet:2117437607940681849]` `[tweet:2117445316043825393]`。
- **为何致命**：> "i now consider adversarial reviews mostly a waste of tokens. far better to use those tokens on empirical combined with formal verification." `[tweet:2117437607940681849]`。零意图上下文的抽象审查只会把 PR 越改越歪 `[tweet:2117445316043825393]`。
- **正确改法**：对抗审查（`/interrogate`）必须针对真实代码执行以下门槛，否则不采信 `[pstack:interrogate]` `[pstack:06-verify-and-ship]` `[tweet:2117440753551204735]`：
  - 每条发现必须附带**精确命令 + 实际打印输出 + 与意图冲突的说明**；未实际跑过的风格、命名、结构与“未来可能出事”的假想风险一律丢弃并记入 `Dropped`（人类可复核 `Dropped` 列表）；
  - 协调者必须重跑该命令二次确认才保留，收到人工或 Bot 评审意见时同样做怀疑式分诊，噪音用实测反证直接驳回。

### 红线 10：无运行证据宣称“已修好”或只看代理指标
- **症状信号**：汇报只写“编译通过 / 构建绿了 / 我读了代码逻辑没问题”，用文件修改时间、缓存日志或自述代替实测，也未核查跨模块影响半径（Blast Radius）`[pstack:principle-prove-it-works]` `[pstack:06-verify-and-ship]` `[article:2066965659259686912]`。
- **为何致命**：> "'It compiles' is not evidence." `[pstack:06-verify-and-ship]`；> "'I fixed it' isn't good enough. Show me the failing test and the passing test. Show me the before and after video." `[article:2066965659259686912]`。缺乏实证的自信回复本身就是最高危红旗 `[pstack:06-verify-and-ship]`。
- **正确改法（按改动类型强制匹配硬产物）** `[pstack:06-verify-and-ship]` `[pstack:blast-radius]`：

| 改动类型 | 必须交付的最低硬证据产物 |
| :--- | :--- |
| CLI / 后端接口 | 真实命令行执行日志与实际返回值（含失败前 / 修复后对比） |
| UI 交互 / 视觉还原 | 运行中应用走完流程的录屏或截图；像素级对齐跑冻结基线视觉 Diff |
| Parser / 数据迁移 | 重放真实历史样本输入输出，证明零丢行 / 字节一致 |
| 性能优化 | 修复前后 Profile 对比 + 过 `/benchmark-checklist` 7 问 |
| 存储 / 状态持久化 | 写入后重新读回落盘值验证 |
| 高风险小 Diff | `/blast-radius` 证明单一安全事实（至少 Level 4 跑通代码）；跑不了须诚实标 `inconclusive` / `unproven` |

---

## 3. 排障与卡死破局流程

### 3.1 常见困难速查路由表
| 你现在卡在哪 | 第一反应别做 | 立刻执行的正确路径 | 出处 |
| :--- | :--- | :--- | :--- |
| **看不懂陌生模块** | 直接让 AI 动手改 | 先 `/how` 摸清运行机制，再 `/why` 查历史动机，不改代码 | `[pstack:03-understand]` |
| **怀疑 AI 在胡说/过度复杂** | 盲信它的长篇总结 | 跑 `/teach`：“说服我这样改修的是根因而不是症状，交代取舍与证据” | `[pstack:03-understand]` |
| **连续修 2 次仍挂同一关卡** | 微调参数再试第 3 次 | 停手执行 `attack-the-premise`（见 3.2） | `[pstack:principle-attack-the-premise]` |
| **掉帧/卡顿/内存泄漏** | 凭直觉猜热点加缓存 | `runtime-forensics` / `trace-forensics` + `/benchmark-checklist`（见 3.3） | `[pstack:05-build-and-clean]` |
| **小 Diff 看着悬、怕炸别处** | 只 grep 调用方列表 | 跑 `/blast-radius`，找单一安全事实并推到 Level 4+ 实测（见 3.4） | `[pstack:blast-radius]` |
| **跨端/重试/并发偶发乱序** | 补几个固定单测祈祷 | 跑 `/create-formal-verification-skill`（TLA+/Lean）+ `/statechart` 查反例 | `[pstack:06-verify-and-ship]` |

### 3.2 连续修 2 次失败破局：`attack-the-premise` 四步法
当同一问题连续改了两版仍不过同一门禁，立刻打断“继续打补丁”的惯性 `[pstack:principle-attack-the-premise]`：
1. **显式写下共同前提**：用一句话写出前两次失败修复共同默认了什么为真。
2. **设计判别性观测**：找一个“若前提为假则输出必然不同”的最小观测；不仅看误差大小，更要看失败分布（是否某一方每次都落在输的一侧）。
3. **先验证前提，禁止写第三版代码**：在前提被实测证伪或证实前，禁止动业务代码。
4. **改上游源头而非加事后清理**：若证据反驳前提，改造“把系统推入坏状态的上游机制”，而不是再叠一层清理或补偿逻辑 `[pstack:principle-attack-the-premise]`。

### 3.3 性能掉帧、卡顿与数字造假排查
> "you can literally fix anything with cursor debug mode and a way to control your app via CDP or equivalent" `[tweet:2054428503299514677]`

1. **分离取证与优化** `[pstack:05-build-and-clean]` `[article:2066965659259686912]`：
   - 实时卡顿/泄漏/空闲 CPU 飙升 → 用 `runtime-forensics` 接 CDP（或等价调试器）抓 CPU Profile、Heap Snapshot、CPU/网络限速录屏。
   - 已有 `.cpuprofile` / 火焰图 → 用 `trace-forensics` 把热点帧精确映射到源码行号，先交诊断报告、先不改码。
   - 持续榨干单一指标 → 用 `hillclimb`：先过 `/benchmark-checklist` 冻结测量 Harness，每次只试一个假设，赢了提交、没赢立刻回滚。
2. **所有性能数字必过 `/benchmark-checklist` 7 问（`explain-the-number` 落地版）** `[pstack:benchmark-checklist]` `[pstack:principle-explain-the-number]` `[tweet:2106542593656111276]`：

| 核查项 | 必须用实测回答的问题 | 未达标时的判定 / 常见陷阱 |
| :--- | :--- | :--- |
| **Q1 Why not double?** | 限制上限的资源或源码路径（Limiter）是什么？（须另开一次未计入汇报的 Profile） | 读代码盲猜不算；说不出 Limiter → 判 `inconclusive` |
| **Q2 Was it tuned?** | 对比两侧是否均按生产配置运行（Release、索引、连接池、批处理、冷热缓存对等）？ | 一侧跑默认配置 = 比配置而非比实现 → 判 `inconclusive` |
| **Q3 Did it break limits?** | 算账核对磁盘/网络带宽、核数与阿姆达尔定律（删 10% 耗时最多快 ~11%） | 超物理极限 = 测到了缓存、空跑或 Bug |
| **Q4 Did it error?** | 失败/非 200 计数是多少？输出内容是否正确而不仅是有返回？ | 报错与拒答通常很快；未查 Q4 → 判 `inconclusive` |
| **Q5 Does it reproduce?** | 是否至少交替跑 5 轮（A, B, A, B...）并报告**中位数与区间范围**？ | 差值小于波动区间 → 判 `no measurable difference` |
| **Q6 Does it matter?** | 微基准旁是否附带用户真实等待的端到端耗时与占比？ | 占总请求 1% 的函数再快也只能提速 1% |
| **Q7 Did it even happen?** | 确认工作真的在计时区执行（无未迭代生成器、未 `await` Promise、JIT 消除） | 未查 Q7 → 判 `inconclusive` |

> **汇报标准句式**：结论先行（`faster` / `slower` / `no measurable difference` / `inconclusive`）+ 数值单位 + 轮数 + 区间 + Limiter（例：`"p50 41 ms -> 33 ms, median of 7 runs per side, range 32 to 35 ms after, bound by JSON parsing on one core."`）`[pstack:benchmark-checklist]`。

### 3.4 Agent 瞎猜根因、大迁移防炸与 PR 合入纪律
- **告别“人肉代理（Meat Proxy）”——Verification CLI + Feature Map 基建** `[article:2094151284949688320]` `[pstack:06-verify-and-ship]` `[talk:2026-10-02_matt_pocock_live_interview]`：
  - **验证技能 5 段闭环**：`Launch → Doctor → Drive → Evidence → Cleanup`（交接前必须端到端自证且确认证据在清理后存活）。
  - **控制 CLI 6 大命令族与 6 条标准**：覆盖 `Inspection / Navigation / Interaction / Performance / Streaming / Health`；满足“可组合深模块、危险操作带 `--dry-run`、子命令渐进展开、报错直接告诉下一步怎么做、详尽 `--help`、机器可读 JSON 输出”。
  - **Feature Map 4 个必填节**：单文件记录 `Sub-features`、`How to get to it (user POV)`、`Driving it with CLI`、`Gotchas`；每日跑 `/maintain-verification-skill`（仅返回 `clean / changed / blocked`，抓到产品回归必须上报，严禁改文档掩盖）。
- **Blast Radius 5 级证据阶梯**：找到改动安全依赖的那 **1 个核心事实**，标明证据停在第几级，底线推到 Level 4：`L1` 口头断言（无效）→ `L2` 真实 `file:line` 或依赖库 pinned 源码 → `L3` 逐步推演坏路径不可达 → **`L4` 写小脚本/测试调真代码跑出结果（底线）** → **`L5` 运行中应用端到端复现** `[pstack:blast-radius]`。
- **大型重构/迁移防炸策略（StyleX 400K 行踩坑复盘）**：遵循 `build-the-lever`——先手做 1 个最小单元摸清配方，再写确定性 Codemod + 等价校验脚本；每次只迁 **1 个叶子组件**（在最低价值阶段尽早曝错），并在迁移指令里明确 `"match original exactly, bugs included"` 防止迁移途中偷偷改行为导致新旧无法对比 `[article:2066965659259686912]` `[pstack:04-design]`。
- **PR 开单与合入 3 段纪律（Opening → Babysit → Shipping）** `[pstack:06-verify-and-ship]`：
  - **Opening PR**：独立 worktree 整理成小而有序的 Commit，先跑 `/deslop` + `/no-comments` + `/unslop`（PR 描述），附 1 分钟摘要与实证产物；用 Stacked PR 替代不断膨胀的单分支。
  - **Babysit**：按 `Conflicts → Review Threads → CI` 顺序清障碍，绝不自动 rebase/force-push，到 merge-ready 停步。
  - **Shipping**：每张 PR 派**新鲜非作者 Agent** 独立实测验证；只从栈底合入连续通过的 PR，遇断链立即止步并报错。

### 3.5 长任务决策日志与多阶段止损线（`/show-me-your-work`）
复杂排障或无人值守任务（Triage → Repro → Fix → Verify）很容易在几小时后偏离原目标或悄悄放宽验收条件。必须加装两道防失控装置 `[pstack:07-overnight]` `[article:2066965659259686912]`：
1. **单步闭环纪律**：每轮迭代严格执行 `检查完成条件 → 做最小合理改动 → 对真实产物验证 → 有进展则 Commit / 无进展立刻 Discard → 记 1 行日志`；陷入平台期必须转向（pivot）而非停滞，绝不悄悄放松 Done Check 宣布胜利 `[pstack:07-overnight]`。
2. **可审计决策日志（`decisions.tsv` / `.audit/<task-slug>.tsv`）**：
   - 每行固定记录：`time`、`phase`、`decision`、`reason`、`evidence pointer`、`result` `[pstack:07-overnight]` `[article:2066965659259686912]`。
   - 收尾由**不同模型家族的审阅者**对照原始会话记录复核日志，并在开头给出 `Attention` 段落标出最值得人类细查的决策——你审的是关键决策，而不是重读一整晚的聊天记录 `[pstack:07-overnight]`。
3. **每阶段都有权“拉停产线（Stop the Line）”**：Triage 判定为预期行为、Repro 无法复现、Fixer 判定改动风险过高，全都是高价值产出，能把坏工作挡在进入高成本下游前；每阶段交接必须附带证据（复现录屏/前后对比）`[pstack:07-overnight]` `[article:2066965659259686912]`。

---

## 4. 给 AI 写提示词与任务拆解实战模板

> "the bottleneck has really become intent." `[talk:2026-12-04_latent_space_why_bots]`

### 4.1 四要素执行契约与即拷贝模板
好提示词不靠字数堆砌，把四要素（加已知线索）各用一句话说死即可 `[pstack:02-poteto-mode]` `[pstack:07-overnight]`：
1. **目标（Goal）**：期望结果或故障现象（切忌把“过程步骤”当目标）`[article:2122921713864171520]`。
2. **可判胜负的 Done Check**：必须能明确 Pass/Fail，绝不用“优化一下”或“跑 4 小时” `[pstack:02-poteto-mode]` `[pstack:07-overnight]`。
3. **验证产物与权限（Proof & Permissions）**：指定要看的真实产物，并预声明免确认权限与隔离方式（独立 worktree 或云端环境）`[pstack:02-poteto-mode]` `[pstack:07-overnight]`。
4. **硬约束与逃生舱（Constraints & Escape Hatch）**：如“先复现再修”、“零行为变化”、“先别改码”，无人值守必带卡死止损条件 `[pstack:02-poteto-mode]` `[pstack:07-overnight]`。

**实战即拷贝模板（按场景直套）** `[pstack:05-build-and-clean]` `[pstack:07-overnight]` `[tweet:2111133080526495985]` `[tweet:2110149626133438732]`：
```text
# 1. 修 Bug（先复现 + 实证）
<现象 + 已知 Job ID/日志线索>. repro first on main, then fix root cause and prove empirically.
done means <可验证断言>. show me failing output before and passing output/video after.

# 2. 纯重构（先钉死基线行为 + 一次清旧）
move <模块> into one owner with zero behavior change. record current output first,
migrate all callers and delete the legacy API in one wave, then prove output is byte-identical.

# 3. 性能排查（先定位再优化 + 7 问校验）
<路径> takes <实测耗时> on <fixture>. trace it first, map hot frames to source lines,
fix the measured cause, and vet before/after with /benchmark-checklist.

# 4. 仓库 Agent 友好化治理（/correct + /architect + 原型）
audit past commits and review comments with /correct and /architect to find recurring agent
pitfalls. answer open questions with prototypes rather than asking me, back the plan with real
data, and use /sharpen + /in-your-own-words to confirm before editing.

# 5. 无人值守 / 过夜长跑（四要素完整契约）
migrate every caller to <new API> in a fresh worktree off <base>.
done means zero old callers, all fixtures pass, legacy API deleted.
keep a decision log. don't ask me before committing. if truly stuck, stop and write up why.
```

### 4.2 开工前对齐组合拳与单行纠偏指令
- **开工前对齐 3 件套**：
  1. **`/in-your-own-words`**：`restate in your own words what you think my goals are and what the problem i'm trying to solve is`——在写第一行代码前用 1 轮消息抓出误解 `[tweet:2104744961904394699]` `[article:2094940651607715840]`。
  2. **`/reframe`**：缺准确术语时直说“我缺少词汇来描述需求”，让 AI 读你的真实代码后给出 8–12 个最影响架构的行业术语与跨领域借鉴，再重写需求 `[tweet:2119313621188849806]` `[pstack:reframe]`。
  3. **`/sharpen`**：先答 4 问（顶级专家会多做什么 / 最原始一手材料 / 具体方法工具 / 外部客观验收标准），重写成“更深而非更大”的提示词，把实验能决定的交给原型、把产品偏好留给人类 `[pstack:sharpen]` `[pstack:02-poteto-mode]`。
- **两个高杠杆提示词加速器**：顺手加入 `be empirical / prove empirically` 逼出实测 `[tweet:2127183911050690606]`；敢下“略显狂妄”的高杠杆任务（如“把历史修过的所有 Bug 变成属性测试”、“找出所有隐式不变量并形式化验证或给反例”）`[tweet:2126754224843473374]`。
- **跑偏时的单行纠偏（直接点原则名）** `[pstack:08-principles]` `[pstack:10-recipes-and-pitfalls]`：
  - 乱叠兼容层 → `use subtract before you add. delete the obsolete adapters first, then design what's left.`
  - 只报编译通过 → `apply prove it works. show me the real output, not the build log.`
  - 多 Agent 抢目录 → `separate before serializing shared state. own worktree per attempt, no locks.`
  - 还没复现就乱改 → `i said the goal is to repro. i did not ask for a fix yet.`
  - 报告太绕听不懂 → `/bro`（说人话）或 `/ketchup`（只读汇总变化与待拍板项）`[pstack:10-recipes-and-pitfalls]`。

### 4.3 多 Agent 协作、模型分工与避坑清单
> "the value of orchestrating many agents in parallel comes from going deep, not broad." `[tweet:2048092593087721736]`

| 场景特征 | 推荐打法 | 核心机制与避坑要点 | 出处 |
| :--- | :--- | :--- | :--- |
| **小改动 / 明确常规任务** | 单 Agent + 实证 | 跳过设计仪式，直出最小改动与真实运行证据 | `[pstack:04-design]` `[tweet:2110534523389943974]` |
| **跨模块边界 / 归属调整** | `/architect` | 画 2 种不同形状对比，选“状态单一归属、任务单一路径、调用方最省心”的方案；共享包先写 README/教程倒推实现 | `[pstack:04-design]` |
| **高反转成本单一决策**（缓存键、算法、核心契约） | **`/arena`（Best-of-N）** | 多个独立 worktree 并行解**同一命题**，异厂商模型交叉打分，选定底座并嫁接落败方案亮点后实测；别拿 `/arena` 做覆盖率 | `[pstack:04-design]` `[pstack:10-recipes-and-pitfalls]` |
| **多包检查 / 回归 Fuzz / 独立切片** | **`/swarm`（切片并行）** | 按包或 Feature Map 切给 N 个隔离 Worker 并行跑，汇总单一 `PASS / ISSUES / BLOCKED` 报告；绝不共用同一 worktree | `[pstack:04-design]` `[pstack:06-verify-and-ship]` `[pstack:10-recipes-and-pitfalls]` |
| **无先例 UI / 交互手感 / 开放选型** | **原型对比（`exhaust-the-design-space`）** | 绝不采纳第一版设计，也不在纸面空辩；做 2–3 个可运行草图挂同一切换器，看截图/录屏/实测定型，定型后再拆多 PR 计划 | `[pstack:principle-exhaust-the-design-space]` `[pstack:04-design]` `[tweet:2094549509200331074]` |
| **多端/网络/并发状态机** | 形式化验证 + `/statechart` | TLA+ 查乱序事件、Lean 证关键算法，自动渲染用户视角 Mermaid 状态机；每个反例必须在真代码里复现 | `[pstack:06-verify-and-ship]` `[tweet:2112736749281759566]` |

**多模型分工与 Token 成本控制** `[tweet:2044824938633466228]` `[tweet:2070180081184784878]` `[tweet:2093803749794042237]` `[tweet:2110760668987322408]` `[talk:2026-12-04_latent_space_why_bots]`：
- **按强项分工**：强推理/理解人类意图的模型担任协调者、规划与文字综合；精确系统执行模型做深挖与性能爬坡；快速便宜模型充当编码与验证 Swarm 主力。
- **控制上下文与触发成本**：技能默认设 `disable-model-invocation: true`（按需召唤零常驻开销），活跃技能总数不超过 ~100 上限；定时任务优先改为事件/Webhook 驱动，减少空转消耗 `[tweet:2127826975704088770]` `[talk:2026-11-20_matt_palmer_grok_bot_qa]`。

**必须绕开的 6 个经典坑** `[pstack:10-recipes-and-pitfalls]` `[pstack:02-poteto-mode]`：① 提示词里手写一串 Skill 顺序（打乱 Playbook）；② 先抛自己的根因猜想（锁死搜索方向）；③ 对无代码的纸面计划跑对抗审查（应先做原型）；④ 验证闭环未通就开 `/loop` 或大 Swarm（高速产 Slop）；⑤ 多 Agent 共用本地 worktree（互相覆盖）；⑥ 反复聊天纠偏却不用 `/correct` 改环境。

---

## 5. 代码审阅标准输出模板（审码直接套用）

每当用户贴出代码、Diff、报错或架构方案要求 `/poteto-advisor` 审阅或排障时，严格套用以下 5 段式结构输出（同时遵守 `/unslop`：无客套开场白、直给机制与数字、不堆空话 `[pstack:unslop]`）：

```markdown
### 1. 意图复述（In Your Own Words）
- **你要解决的问题**：<1–2 句白话压缩真实目标与业务意图；若前提有漏洞或信息缺失，先点破>
- **不可破坏的不变量**：<明确什么对外行为必须保持不变>

### 2. 风险与根因定位
- **核心判断**：<根因所在 `file:line` 或命中的 Anti-Slop 红线编号；严格区分「确凿事实」与「待证推测」>
- **Blast Radius（单一安全事实）**：<本次改动安全依赖的那 1 个核心事实；注明证据停在第几级（1–5），未实测标注 `unproven`>
- **已排查并放行（Cleared）**：<简列检查过且无风险的部分，避免冗余返工>

### 3. 按倒金字塔分层的具体改动建议
- **[L1 架构与数据模型]**：<状态单一归属、边界拆解、删旧 API/死代码的具体重构方案>
- **[L2 类型 / Lint / CI 固化]**：<用强类型（Discriminated Union / Brand / Schema）或报错指明改法的 Lint 彻底封死同类错误；严禁靠加注释凑数>
- **[L3 代码与测试清理]**：<最小根因修复 Diff 思路；删掉测实现的脆弱 Mock，改为行为/集成/Expect 测试；清掉 `useEffect`/定时器补丁与废话注释>

### 4. 必须跑通的验证证据清单（Prove It Works）
- [ ] **复现/反例**：<精确命令或步骤 + 预期失败现象>
- [ ] **通过证明**：<精确命令 / 真实流程录屏截图 / 前后 Profile；若涉性能，明确过 `/benchmark-checklist` 的 Limiter、5 轮交替中位数与区间>
- [ ] **防复发证明**：<新增类型/Lint 检查在真实旧坏代码上确认会报错失败>

### 5. 触发的 `pstack` 原则与决策改变说明
- **`<principle-name>`**：<该原则具体改变了上述哪一条决策——只列真正改变决策的原则，绝不空喊口号>
```

### 审阅输出前终检 5 条门禁
1. 有没有用“建议加一行注释提醒后来者”敷衍？→ **立即删改，转为 L1/L2 约束** `[pstack:no-comments]`。
2. 有没有建议“先留旧 API 兼容着吧”？→ **无外部兼容承诺时必须一次迁移并删旧** `[pstack:principle-migrate-callers-then-delete-legacy-apis]`。
3. 有没有只凭“编译通过 / 逻辑看起来没问题”就放行？→ **必须补齐真实运行验证证据或诚实标 `unproven`** `[pstack:principle-prove-it-works]`。
4. 是否把所有引用原则都落到了具体决策改变上？→ **无决策改变的原则引用一律删掉** `[pstack:08-principles]` `[tweet:2110496830429839869]`。
5. 措辞是否干净直接、无 AI 客套腔和空洞抽象词？→ **按 `/unslop` 压实成具体机制与数字** `[pstack:unslop]`。
