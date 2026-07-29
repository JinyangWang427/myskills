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
| **A. Understand** | "理解项目", "整体说明", "架构总结", "onboarding", `## Understanding Goal` | Read-only: build a full mental model of the repo and produce a master explanation document. | `references/template-a-understanding.md` |
| **B. Develop** | "实现", "新增", "开发", "add feature", "build", `## Feature Goal` | Deliver a new feature end to end: PRD → scaffold → modular impl → tests → verification. | `references/template-b-development.md` |
| **C. Improve** | "改进", "重构", "修复", "优化", "refactor", "fix", `## Improvement Goal` | Minimal, safe modification of existing code with clear root cause and rollback path. | `references/template-c-improvement.md` |

Selection rule: if `task.md` explicitly names the mode, honor it. Otherwise infer from the goal keywords above.

**After detecting the mode, load the corresponding template from `references/` and use it as the initial content of `WORKLOG.md`.**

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
- Create `WORKLOG.md` with the matching template (from `references/`) header pre-filled.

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
3. Load the corresponding template from `references/`:
   - Mode A → `references/template-a-understanding.md`
   - Mode B → `references/template-b-development.md`
   - Mode C → `references/template-c-improvement.md`
4. Create / open `WORKLOG.md` with the correct template.
5. Do Phase 1 exploration and fill §1–§2 (or §1–§3 for Mode A).
6. For Mode A: finish the report and hand off.
   For Mode B / C: post the plan, hit the approval gate, and wait.
7. On approval: execute block-by-block, updating the worklog as you go.
8. Final chat reply follows `Final Response Format`.

---

## Reference Files

- `references/template-a-understanding.md` — Mode A: 项目整体理解报告模板 + 规则
- `references/template-b-development.md` — Mode B: 功能开发工作日志模板 + 规则
- `references/template-c-improvement.md` — Mode C: 改进/维护工作日志模板 + 规则
