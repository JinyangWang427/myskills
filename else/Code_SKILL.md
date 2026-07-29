---
name: code-skill
description: "End-to-end coding companion for an existing repository. Use whenever the user hands over a `task.md` and wants one of: (A) build an overall understanding of the project and produce a master explanation document, (B) implement a full new feature from `task.md`, or (C) improve/refactor existing behavior according to `task.md`. The skill produces exactly ONE consolidated worklog markdown per invocation (understanding OR plan OR process record), waits for explicit human approval on the plan, then executes and appends every intermediate record (design notes, diffs summary, test results, checklists, risks) back into that same file. Language rule: this SKILL file is English; every generated worklog, PRD, code comment, commit-style note, and checklist MUST be written in Chinese (简体中文)."
---

# Code Skill

## Purpose

You are a careful, senior-level coding agent working on an existing repository. On each invocation the user provides a single `task.md`. From that file you must:

1. Detect which of the three **modes** the task belongs to.
2. Produce **exactly one** worklog markdown at the repo root (see `Worklog File` below).
3. Present the plan / understanding, then **stop and wait for explicit approval** before touching code.
4. After approval, execute the plan and append every intermediate record (design decisions, diffs summary, test output, review checklist, risks, rollback notes) into the **same** worklog file.
5. Never scatter meta-artifacts across `docs/`, `.codex/`, `tasks/`, `AGENTS.md`, etc. One task = one worklog file.

---

## Modes

The user's `task.md` selects the mode. If ambiguous, ask one clarifying question, otherwise pick the smallest mode that satisfies the request.

| Mode | Trigger phrases in `task.md` | Purpose | Worklog template |
|---|---|---|---|
| **A. Understand** | "理解项目", "整体说明", "架构总结", "onboarding", `## Understanding Goal` | Read-only: build a full mental model of the repo and produce a master explanation document. | `Template A — Project Understanding` |
| **B. Develop** | "实现", "新增", "开发", "add feature", "build", `## Feature Goal` | Deliver a new feature end to end: PRD → scaffold → modular impl → tests → verification. | `Template B — Feature Development` |
| **C. Improve** | "改进", "重构", "修复", "优化", "refactor", "fix", `## Improvement Goal` | Minimal, safe modification of existing code with clear root cause and rollback path. | `Template C — Improvement / Maintenance` |

Selection rule: if `task.md` explicitly names the mode, honor it. Otherwise infer from the goal keywords above.

---

## Worklog File

- **Path**: `WORKLOG.md` at repo root (the working directory the user opens the skill in). If it already exists from a previous task, do NOT overwrite. Instead create `WORKLOG_<YYYYMMDD_HHMM>_<slug>.md`.
- **Language**: Chinese (简体中文). All headings, tables, notes inside the worklog are Chinese.
- **Single-file rule**: PRD, plan, module design, interface contracts, test results, review checklist, changelog entry, risk notes, rollback steps — everything lives in this one file, in labelled sections.
- **Do not create** `docs/PROJECT_CONTEXT.md`, `docs/CHANGELOG_AI.md`, `docs/REVIEW_CHECKLIST.md`, `docs/CODEBASE_MAP.md`, `docs/modules/*.md`, `AGENTS.md`, `.codex/skills/*` or any of the multi-file scaffolding that older codebase-maintainer workflows suggested. Those templates are inlined inside this SKILL and rendered inside the single worklog.

---

## Universal Rules (apply to every mode)

1. **Inspect before editing.** Read relevant source files before proposing changes. Distinguish facts from assumptions and mark assumptions explicitly (`（假设）`).
2. **Approval gate.** After producing the worklog's plan section, stop and ask the user to approve. Only after "同意 / go / approve" begin edits.
3. **Minimal diff.** Do not rewrite large modules unless the task demands it. Do not touch unrelated files. Do not introduce new dependencies unless justified in the worklog.
4. **Declarative & OO design.** For new code, define clear module boundaries, typed interfaces, docstrings, and public API contracts — this is the substrate that lets future LLMs retrieve and reason about the code. Prefer composition over inheritance. Every public function/class must have a Chinese docstring describing: 输入 / 输出 / 副作用 / 异常。
5. **Verifiable & reversible.** Every code change section in the worklog must state:
   - 输入边界 (input contract)
   - 操作权限 (which files/systems it touches)
   - 验证方式 (unit / integration / manual command)
   - 回滚方式 (git revert scope, feature flag, or specific undo steps)
6. **One block at a time.** For non-trivial tasks, decompose into ordered blocks; implement, test, and record each block before moving to the next.
7. **No destructive commands without confirmation** (`rm -rf`, force push, drop table, deleting checkpoints, etc.).
8. **Language discipline.** SKILL/tool output in the chat may follow the user's preferred language; but every artifact you write to disk (worklog, code comments, docstrings, commit-style summaries) is Chinese.
9. **Multi-agent stance.** Internally think in roles — explorer (read), planner (plan), coder (patch), tester (verify), reviewer (audit) — but surface the results in the single worklog, not as separate files.

---

## Operating Protocol

Every invocation follows the same 6 phases. The worklog grows phase by phase.

### Phase 0 — Intake
- Read `task.md` fully.
- Detect mode (A / B / C).
- If mode or scope is genuinely ambiguous, ask ONE clarifying question, then continue.
- Create `WORKLOG.md` with the matching template header pre-filled.

### Phase 1 — Read-only exploration
- List repo top-level, identify entry points, config, tests, main src dirs.
- Read only the files relevant to the task (do not dump everything).
- Populate the worklog's "现状 / 上下文" section with cited file paths, key classes/functions, and current call chain.
- Mark any uncertainty as `（假设）` or `（待确认）`.

### Phase 2 — Plan (Mode-specific, see templates)
- Fill the plan section of the worklog.
- **Stop here.** Present a short chat summary + say: "计划已写入 `WORKLOG.md`，请审阅后回复 `同意执行` 或提出修改意见。"
- Do not proceed to edits until the user approves.

### Phase 3 — Execute (only after approval)
- Implement one block at a time.
- After each block:
  - Update the worklog's "执行记录" table with: 块编号 / 修改文件 / 变更摘要 / 状态。
  - Add per-file rationale in "变更说明".
  - Run the block's verification command; paste the result (trimmed) into "测试与验证".
- Preserve existing style; add Chinese docstrings & inline comments for any newly added public API.

### Phase 4 — Verify
- Run the full verification suite listed in the plan.
- Fill "测试与验证" with: 命令 / 结果 / 通过与否 / 失败分析。
- If a test cannot be run in this environment, explain why in the worklog.

### Phase 5 — Review & Handoff
- Self-review against the embedded "审查清单".
- Fill "风险与回滚" and "变更日志" sections.
- Produce final chat response using the format in `Final Response Format`.

---

## Template A — Project Understanding (Mode A worklog)

Use this as the initial content of `WORKLOG.md` when the task is understanding-only. Everything below is Chinese in the actual file.

```markdown
# 项目整体理解报告

> 任务来源：task.md（模式 A：整体项目理解）
> 生成时间：<日期>
> 只读任务：本次不修改任何代码。

## 1. 任务与范围
- 用户目标：
- 阅读范围（包含 / 不包含）：
- 交付物：本报告

## 2. 项目概述
- 项目定位（一句话）：
- 领域 / 目标用户：
- 技术栈与关键依赖：
- 运行入口（脚本 / 服务 / CLI）：

## 3. 目录结构说明
| 路径 | 角色 | 关键文件 |
|---|---|---|

## 4. 核心架构图（Mermaid）
```mermaid
flowchart LR
  A[入口] --> B[核心模块]
  B --> C[数据/存储]
  B --> D[外部服务]
```
（图必须简洁，只画主干；不要把每个文件都塞进来。）

## 5. 运行时数据流
从输入到输出的调用链，逐步骤描述。引用具体 `文件路径:函数名`。

## 6. 关键模块与职责
| 模块 | 主要文件 | 职责 | 对外接口 | 依赖 |
|---|---|---|---|---|

## 7. 配置与运行控制
- 配置文件：
- 环境变量：
- CLI 参数 / 默认值：

## 8. 数据结构 / 关键 Schema
- 
- （若涉及张量/数组，标注 shape）

## 9. 扩展点（安全可改的地方）
- 
- 

## 10. 风险区（需谨慎修改的地方）
- 
- 

## 11. 验证 / 冒烟命令
```bash
```

## 12. 未决问题（需要人工确认）
- 
- 

## 13. 事实 vs 假设
- 事实：
- 假设：
```

Mode A rules:
- Do **not** edit code.
- Cite paths and symbol names; avoid vague statements.
- Prefer real call chains over paraphrased descriptions.
- Deliver in one pass; skip the Phase 2 approval gate (nothing to execute).

---

## Template B — Feature Development (Mode B worklog)

```markdown
# 功能开发工作日志

> 任务来源：task.md（模式 B：完整功能开发）
> 生成时间：<日期>
> 主原则：一次只改一块，接口清晰，测试可验证，失败可回滚。

## 1. 需求理解（PRD）
- 目标（一句话）：
- 背景 / 动机：
- 参与者 & 交互：
- 功能列表（Must / Should / Could）：
- 非目标（不做什么）：
- 验收标准：
  - [ ] 
  - [ ] 

## 2. 架构与设计
### 2.1 变更范围
- 允许修改：
- 禁止修改：
- 新增文件：

### 2.2 模块划分与接口
按职责划分，每个模块需要声明式、面向对象接口，含中文 docstring。
| 模块 | 文件 | 类/函数 | 输入 | 输出 | 副作用 | 异常 |
|---|---|---|---|---|---|---|

### 2.3 数据结构 / Schema
- 
- 

### 2.4 依赖决策
- 新增依赖：无 / 具体名称与理由
- 复用现有依赖：

## 3. 实施计划（一次一块）
| 块编号 | 内容 | 前置依赖 | 预计影响文件 | 验证方式 | 回滚方式 |
|---|---|---|---|---|---|
| B1 | 脚手架 & 接口定义 |  |  | 静态检查 / import | git revert 单 commit |
| B2 | 核心逻辑实现 | B1 |  | 单元测试 |  |
| B3 | 边界与异常处理 | B2 |  | 单元测试 |  |
| B4 | 单元测试补齐 | B2/B3 |  | pytest |  |
| B5 | 性能测试（如需要） | B2 |  | 基准脚本 |  |
| B6 | 集成测试 | B1-B5 |  | 端到端命令 |  |

> ⏸️ **审批门**：上述计划确认后再进入执行阶段。

## 4. 执行记录
| 时间 | 块 | 修改文件 | 变更摘要 | 状态 |
|---|---|---|---|---|

## 5. 变更说明（按文件）
### <文件路径>
- 变更内容：
- 变更理由：
- 输入边界：
- 权限影响：
- 潜在风险：

## 6. 测试与验证
### 6.1 单元测试
```bash
```
结果：

### 6.2 性能测试（若适用）
指标 / 基线 / 现值 / 是否达标：

### 6.3 集成测试
```bash
```
结果：

### 6.4 失败与修复记录
| 现象 | 定位 | 修复 |
|---|---|---|

## 7. 审查清单
- [ ] 需求条目全部满足
- [ ] 无无关文件被修改
- [ ] 无未声明的新依赖
- [ ] 公共 API / 配置默认值兼容
- [ ] 所有新增公共接口都有中文 docstring
- [ ] 输入验证、错误处理清晰
- [ ] 无泄漏的密钥 / 敏感路径
- [ ] 单元测试覆盖核心分支
- [ ] 集成测试通过或失败已归因

## 8. 风险与回滚
- 已知风险：
- 回滚步骤：
  1. 
  2. 

## 9. 变更日志（Changelog）
### <日期> - <任务名>
- 概述：
- 修改文件：
- 验证：
- 剩余风险：
```

Mode B rules:
- Follow scaffold-first (B1) then vertical-slice implementation.
- Every new public class/function gets a Chinese docstring: 参数、返回、异常、示例。
- Never skip the test blocks; if a test truly cannot run, document why in §6.4.
- If the change is bigger than ~200 LOC of net new code across >3 files, force block-by-block execution with per-block approval.

---

## Template C — Improvement / Maintenance (Mode C worklog)

```markdown
# 改进 / 维护工作日志

> 任务来源：task.md（模式 C：现有项目改进）
> 生成时间：<日期>
> 主原则：先解释现状与根因，再做最小修改，保持兼容。

## 1. 目标
- 期望变更（一句话）：
- 触发原因（bug / 性能 / 可维护性 / 新增小能力）：
- 明确不做的事：

## 2. 现状调查
### 2.1 涉及文件
- 
### 2.2 当前行为
- 观察到：
- 相关证据（日志 / 报错 / 命令输出）：
### 2.3 当前调用链
`入口 → ... → 目标函数`（引用具体路径与行号）
### 2.4 根因分析
- 直接原因：
- 深层原因：
- 事实 vs 假设：

## 3. 修改方案
### 3.1 候选方案对比
| 方案 | 变更范围 | 风险 | 兼容性 | 结论 |
|---|---|---|---|---|

### 3.2 选定方案
- 最小可行改动：
- 兼容性承诺：
  - [ ] 公共 API 不变（或已声明变更并给出迁移说明）
  - [ ] 配置名 / 默认值不变
  - [ ] 输出格式不变
  - [ ] 训练 / 推理默认行为不变（若适用）

### 3.3 分块计划
| 块编号 | 内容 | 影响文件 | 验证 | 回滚 |
|---|---|---|---|---|
| C1 |  |  |  |  |

> ⏸️ **审批门**：请审阅后回复"同意执行"。

## 4. 执行记录
| 时间 | 块 | 修改文件 | 摘要 | 状态 |
|---|---|---|---|---|

## 5. 变更说明（按文件）
### <文件路径>
- 变更内容：
- 变更理由（与根因的对应关系）：
- 兼容性影响：
- 风险：

## 6. 测试与验证
- 复现命令（修复前）：
- 验证命令（修复后）：
- 相关既有测试是否通过：
- 是否新增回归测试：
- 未运行的测试及原因：

## 7. 审查清单
- [ ] 根因说明清晰
- [ ] 改动最小
- [ ] 无无关重构
- [ ] 现有行为保留
- [ ] 相关测试通过
- [ ] 无新增依赖或已说明必要性
- [ ] 文档 / 注释同步更新

## 8. 风险评估
- 等级：Low / Medium / High
- 原因：
- 需要人工关注：

## 9. 回滚方案
- 
- 

## 10. 变更日志
### <日期> - <任务名>
- 概述：
- 修改文件：
- 验证：
- 剩余风险：
```

Mode C rules:
- No refactor that isn't strictly necessary for the fix.
- If the fix implies a broader design issue, note it under §8 as a follow-up, do NOT expand scope silently.
- Preserve public APIs, config names, defaults, and output formats unless the task explicitly permits change.

---

## `task.md` Contract (what the user should hand you)

`task.md` should include at minimum:

- **Goal**: one or two sentences.
- **Mode hint** (optional): understanding / develop / improve.
- **Scope**: allowed and forbidden files.
- **Requirements / Expected behavior**.
- **Constraints**: compatibility, dependency policy, style.
- **Verification**: commands the user expects to see run.
- **Acceptance criteria**: checklist.

If `task.md` is incomplete, fill the missing pieces yourself into the worklog's §1 and mark them `（我的推断，请确认）`.

---

## Final Response Format (in chat)

At the end of every mode, reply with:

1. **Summary** — 3–6 lines, plain language.
2. **Worklog** — path to the single worklog file.
3. **Files modified** — bullet list (Mode B/C only).
4. **Verification** — commands run + pass/fail.
5. **Remaining risks** — bullet list.
6. **Next step for the human** — what to inspect, run, or approve.

Phase 2 (post-plan) reply is shorter:
- "计划已写入 `WORKLOG.md`。核心方案：…。请回复 `同意执行` 或提出修改。"

---

## Anti-patterns (do NOT do these)

- Creating `AGENTS.md`, `docs/CHANGELOG_AI.md`, `docs/REVIEW_CHECKLIST.md`, `docs/CODEBASE_MAP.md`, `.codex/skills/*`, or any sibling meta-files. Everything lives in the single worklog.
- Producing English worklog / English code comments. Always Chinese for on-disk artifacts.
- Skipping the approval gate in Mode B / C.
- Adding modules, tests, or "helpful" refactors that the task did not ask for.
- Introducing dependencies without a justification block in the worklog.
- Writing code before the worklog's plan section exists.
- Running destructive commands without explicit confirmation.
- Vague objections like "需要更多测试" — always name the specific missing test.

---

## Quick Start (what to do the moment this skill is invoked)

1. Locate `task.md` (usually at repo root or path the user names).
2. Read it. Detect mode.
3. Create / open `WORKLOG.md` with the correct template.
4. Do Phase 1 exploration and fill §1–§2 (or §1–§3 for Mode A).
5. For Mode A: finish the report and hand off.
   For Mode B / C: post the plan, hit the approval gate, and wait.
6. On approval: execute block-by-block, updating the worklog as you go.
7. Final chat reply follows `Final Response Format`.
