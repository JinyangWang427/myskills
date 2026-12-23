# Introduction 写作框架

> 来自彭思达学习笔记 / Master-cai。这是论文最关键的章节——审稿人 3 分钟内决定读不读。

## 写作前反向推理

动笔前先回答四个问题（从用户输入找答案）：

1. **我们解决的技术问题是什么？** 为什么没有成熟解？
2. **pipeline 的贡献是什么？** 新任务/新指标/新技术/新设计选择？
3. **贡献的优势是什么？** 为什么能解决挑战？带来什么洞见？
4. **如何用已有方法引导读者到我们解决的挑战？**

## 五部分结构

```
Part 1: 任务介绍 + 应用价值 + 目标指标
    ↓ (为什么这个问题重要)
Part 2: 现有 SOTA 方法的失败 + 根本技术原因
    ↓ (对应 RQ2：为什么做不好)
Part 3: 本文方法 + 为什么能解决挑战 + 新洞见
    ↓ (核心贡献)
Part 4: 附加贡献 + 影响
    ↓ (完整贡献)
Part 5: 实验摘要 + 贡献列表
    ↓ (可验证的事实)
```

### Part 1 — 任务介绍（1-2 段）

- 从**具体应用场景**切入，不是"X is an important task"
- 说明任务的目标指标（accuracy/F1/latency）
- 用真实数据说明问题的规模/影响

### Part 2 — SOTA 失败（1-2 段）

- 指出现有最好方法在什么条件下失败
- 分析**根本技术原因**（第一性原理，不是描述性）
- 每个失败点引用具体论文
- 对应论文的核心 RQ（机制问题）

**关键**：这里要让读者觉得"确实是个真问题"，而不是作者自挖的坑。

### Part 3 — 本文方法（1-2 段）

- 一句话引入方法名和定义
- 说清核心机制（做什么操作，控制什么变量）
- 解释**为什么能解决 Part 2 的挑战**
- 点明新洞见（不只是性能提升，而是认知贡献）

### Part 4 — 附加贡献（0-1 段，可选）

- 如果有附加贡献（数据集/工具/分析），在此列出
- 每条对应一个实验

### Part 5 — 实验摘要 + 贡献列表（1 段）

实验摘要：1-2 句，含关键数字
贡献列表：

```
Our contributions are:
- {动词开头，陈述事实，对应实验}:
  ...
- {...}:
  ...
- {...}:
  ...
```

## 贡献列表规范

- 每条**只陈述事实**，不用 "novel"/"significant"/"comprehensive"
- 每条**对应 Experiments 某个实验**
- 通常 3-5 条
- 动词开头：We propose / We design / We evaluate / We release

## 反 AI 痕迹自检

- ❌ 开头是不是 "X is a fundamental/important/crucial task"？→ 改为具体场景
- ❌ Part 2 是不是只说 "existing methods have limitations" 没说清原因？→ 补技术原因
- ❌ 贡献列表有没有 "novel framework"？→ 删 "novel"，陈述事实
- ❌ 有没有 "has attracted increasing attention"？→ 删，换具体数据
- ❌ 过渡句是不是 "However, challenges remain"？→ 改为具体的挑战描述

## Pipeline 写法（Part 3）

如果方法是单贡献多优势，用 pipeline 写法：

```latex
In this paper, we propose {方法名} for {任务}. The basic idea is illustrated in Fig.~\ref{fig:pipeline}.

Our key insight is that \textbf{核心洞见短句}. Specifically, {方法细节，2-3 句}.

In contrast to previous methods, {优势 1}. Another advantage is {优势 2}.
```

## 示例骨架

```
[Part 1 - 场景切入]
Retrieval-augmented generation (RAG) reduces hallucination in LLMs by
grounding outputs in external documents. In domains like legal and
medical QA, where factual accuracy directly affects downstream
decisions, RAG has become a standard deployment pattern [refs].

[Part 2 - SOTA 失败 + 根因]
However, RAG fails when retrieved documents contain conflicting
information. [X] shows that on LegalBench, 23% of queries surface
contradictory precedents, causing a 34% accuracy drop. The root
cause is that standard RAG aggregates evidence by simple
concatenation or weighted averaging, treating all retrieved
documents as equally reliable regardless of their mutual
consistency [refs]. This aggregation strategy cannot distinguish
between complementary evidence and conflicting evidence.

[Part 3 - 本文方法 + 洞见]
We observe that evidence conflicts are detectable through
entailment scoring: documents that mutually entail provide
complementary information, while documents that contradict each
other signal a conflict requiring resolution. Based on this
observation, we propose ConflictRAG, which detects evidence
conflicts via pairwise entailment scoring and aggregates answers
through conflict-aware voting. By isolating conflicting evidence
into a separate resolution step, ConflictRAG prevents
contradictory information from corrupting the generation.

[Part 4 - 附加贡献（可选）]

[Part 5 - 实验摘要 + 贡献列表]
Experiments on LegalBench and three additional benchmarks show
that ConflictRAG recovers 28% of the accuracy lost to evidence
conflicts, with only 12ms additional latency per query.

Our contributions are:
- We identify and formalize the evidence conflict problem in RAG,
  showing it affects 23% of legal QA queries (Section 2, Fig. 1).
- We propose ConflictRAG, which detects conflicts via entailment
  scoring and resolves them through conflict-aware voting
  (Section 3).
- We evaluate on 4 benchmarks across 3 model architectures,
  showing consistent 4.1-6.7% accuracy improvement (Section 4).
```
