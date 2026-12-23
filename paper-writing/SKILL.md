---
name: paper-writing
description: "综合英文论文写作 skill：接收用户的研究思路/方法/实验结果，按章节展开为顶会风格英文论文。融合 ResearchPilot 写作框架（五部分 Introduction、三要素 Method、三问 Experiments）和 Review_SKILL 的 Vibe Writing 检测——写作过程中实时消除 AI 痕迹。覆盖 Abstract / Introduction / Method / Experiments / Related Works / Conclusion 全章节。所有论文正文使用英文，与用户交流使用中文。"
version: 1.0.0
---

# Paper Writing —— 综合英文论文写作 Skill

## 概述

接收用户当前的研究思路/方法描述/实验结果，按章节展开为可投稿的英文论文。

**核心差异化**：不是写完再查 AI 痕迹，而是**写作过程中实时规避**。内置 Review_SKILL 的 Vibe Writing 检测信号作为写作硬约束，从源头杜绝 AI 味。

**语言规则**：论文正文一律英文（顶会规范）；与用户交流使用中文。

## 输入与产出

### 输入

用户提供以下任一或组合：
- 研究思路 / 核心想法（中文或英文）
- 方法描述（模块、pipeline、公式）
- 实验数据（指标、对比、消融）
- 相关工作信息
- 已有草稿片段

### 产出

英文论文章节，写入 `paper.md`（或 `paper.tex`）。支持逐章写作或全文一次性展开。

## 写作流程

### Step 0 — 需求摄入

理解用户要写什么，确认写作范围：

```
我已理解你的写作需求：

| 项目 | 内容 |
|------|------|
| 写作范围 | {哪些章节：Abstract/Intro/Method/Exp/Related/Conclusion/全文} |
| 输入材料 | {用户提供了什么} |
| 核心贡献 | {一句话：这篇论文的核心 claim} |
| 目标会议 | {CVPR/NeurIPS/ICML/ACL/其他} |
| 格式 | {Markdown / LaTeX} |
| 已有内容 | {手稿中已有哪些章节} |

确认后我开始写作。或需要补充什么信息？
```

### Step 1 — 写作前准备

每次写作前必须完成（参考 ResearchPilot 通用约束）：

1. **读取已有手稿**（若存在）：避免章节割裂
2. **确认核心信息**：从用户输入中提取
   - 解决的技术问题是什么？
   - 核心方法/pipeline 是什么？
   - 主要贡献是什么（3-5 条，只陈述事实）？
   - 实验结果有哪些关键数字？
3. **向用户确认写作思路**：展示本章写作规划，等确认后再写

```
准备写 {章节名}。

**本章写作思路**：
{每个段落写什么，从哪到哪}

**拟引用文献**：{列表}

**图表**：{本章图表及其支持的论点}。正文建议 3–6 张图（Teaser、方法总览、核心模块、实验分析等），表格按需，不限数量。

确认后开始写作。
```

### Step 2 — 章节写作

按章节调用对应的写作框架。**写作过程中实时应用反 AI 痕迹约束**（见 `references/anti-ai-slop.md`）。

| 章节 | 写作框架 | 参考文件 |
|------|---------|---------|
| Abstract | 三种模板选一，Result 句含真实数字 | `references/section-abstract.md` |
| Introduction | 五部分结构 + 反向推理四问 | `references/section-introduction.md` |
| Method | 三要素顺序（设计→动机→优势）| `references/section-method.md` |
| Experiments | 三核心问题 + 四小节 | `references/section-experiments.md` |
| Related Works | 主题句→代表工作→局限→过渡，末节 Research Gap | `references/section-related.md` |
| Conclusion | 四步：重述→证据→影响→局限+未来 | `references/section-conclusion.md` |

### Step 3 — 反 AI 痕迹自检

每写完一段，立即用 `references/anti-ai-slop.md` 的 10 个信号自检。发现问题立即修改，不留给用户查。

### Step 4 — 交付与迭代

```
{章节名} 已写完（见 paper.md）。

**写作要点**：
- 结构：{一句话}
- 核心论证：{一句话}
- 反 AI 痕迹自检：{通过/已修复 N 处}

需要修改哪里？或继续写下一章？
```

## 操作模式

1. **逐章写作（默认）**：用户指定一个章节，写完确认再写下一章
2. **全文展开**：一次性写完全部章节（适合用户输入完整、只需展开的情况）
3. **单章修改**：用户已有草稿，只修改某一章节
4. **反 AI 痕迹审查**：用户已有全文，只做 AI 痕迹检测和消除

默认行为：逐章写作。

## 推荐写作顺序

来自彭思达学习笔记 / Master-cai 的推荐顺序：

```
Method → Experiments → Abstract → Introduction → Related Works → Conclusion
```

先写最确定的（Method/Experiments），再写需要统领全局的（Abstract/Introduction），最后收尾。

## 确认卡片

每个章节输出开头显示当前状态：

```
━━━━━━━━━━ 写作状态 ━━━━━━━━━━
已写章节：{列表}
当前章节：{正在写的章节}
核心贡献：{一句话}
目标会议：{会议}
格式：{md/tex}
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

## 全局硬性约束

1. **英文正文**：论文正文一律英文。与用户交流用中文。
2. **反 AI 痕迹是硬约束**：写作过程中实时应用 `references/anti-ai-slop.md` 的 10 个信号，不是写完再查。
3. **数据必须真实**：所有数字从用户输入中取得，禁止捏造。用户未提供的标注 `[待补充：需要 X 数据]`。
4. **不捏造引用**：引用必须真实存在。用户提供的直接用；需要补充的经 web_search 核验，无法确认标 `[待核实]`。
5. **每段一个信息**：段首句概括全段，一段只传达一个核心信息。
6. **术语首次写全称**：首次出现写"全称 (ABBR)"，后续用缩写。全文一致。
7. **claim 必须有支撑**：每个主要论断必须有实验数据或文献支撑。
8. **写作思路确认**：每章动笔前展示思路，用户确认后再写。

## 命令

```
/paper-writing [写作需求]
```

示例：
- `/paper-writing 帮我写 Method，方法是一个基于对比学习的检索增强框架`
- `/paper-writing 全文展开，思路和实验数据在 research-notes.md`
- `/paper-writing 修改 Introduction，当前版本太像 AI 写的`
- `/paper-writing 反 AI 痕迹审查，手稿在 paper.md`

## 参考文件

- 反 AI 痕迹规范：`references/anti-ai-slop.md`
- 通用写作规范：`references/writing-conventions.md`
- Abstract 写作：`references/section-abstract.md`
- Introduction 写作：`references/section-introduction.md`
- Method 写作：`references/section-method.md`
- Experiments 写作：`references/section-experiments.md`
- Related Works 写作：`references/section-related.md`
- Conclusion 写作：`references/section-conclusion.md`

## 反模式（不要做这些）

- 写完一段不管 AI 痕迹。每段写完必须自检。
- 用 "we propose an elegant method that significantly outperforms..." 这种 AI 味句式。
- Method 里堆公式不解释变量。每个公式后必须解释所有变量。
- Introduction 里用 "however, there remains a challenge" 这种模板化过渡。
- 贡献列表用 "novel"/"significant"/"comprehensive" 等主观词。只陈述事实。
- 在 Method 里对比 baseline。对比留到 Experiments。
- 捏造引用或数据。不确定的标注 `[待核实]` 或 `[待补充]`。
- 忽略用户已有手稿的术语和风格。新写内容必须与已有内容一致。
