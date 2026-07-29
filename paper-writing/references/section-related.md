# Related Works 写作框架

> Related Works 不是引用清单，是按假设分组的研究脉络梳理。

## 章节结构

```
2 Related Works
  2.1 {方法类别A}      ← 主题句 → 代表工作 → 局限 → 过渡
  2.2 {方法类别B}      ← 同上
  2.3 {方法类别C}      ← 同上
  ...
  2.N Research Gap     ← 固定末节，与 Introduction Part 2 一致
```

## 每节标准段落

每个小节按以下顺序写：

### 1. 主题句
一句话概括这类方法的核心思路：
```latex
{方法类别} methods address {问题} by {核心思路}.
```

### 2. 代表工作（3-5 篇）
按逻辑递进（不是按时间堆砌）介绍代表性工作：
```latex
[A] proposes {方法} to {做什么}. [B] extends this by
{改进}. [C] further improves {方面} through {机制}.
```

### 3. 局限
指出这类方法的共同局限：
```latex
However, these methods {局限}, because {根因}.
```

### 4. 过渡句
引出下一类方法：
```latex
To address this limitation, {下一类方法} takes a different
approach.
```

## Research Gap（末节，必选）

最后一节固定为 Research Gap，与 Introduction Part 2 **完全一致**，不能矛盾：

```latex
\subsection{Research Gap}

Despite the progress, a critical gap remains: {核心 gap}.
Specifically, existing methods {具体不足1}; moreover, they
{具体不足2}. Our work addresses this gap by {本文方法}.
```

## 分组原则

- 按**假设/思路**分组，不按作者或时间
- 每组代表一类解决思路
- 组与组之间有逻辑递进

**好的分组**（按思路）：
- 2.1 Concatenation-based aggregation
- 2.2 Weighted aggregation
- 2.3 Attention-based aggregation
- 2.4 Research Gap

**差的分组**（按时间/作者）：
- 2.1 Early methods (2018-2020)
- 2.2 Recent methods (2021-2023)

## 引用规范

- 每条引用必须有"核心工作"和"引用原因"注释
- 引用描述必须**准确反映论文内容**，不为了凑叙事而曲解
- 无法核验的标 `[待核实]`
- 不捏造引用

## 反 AI 痕迹自检

- ❌ 是不是按时间堆砌而不是按思路分组？→ 重新分组
- ❌ 是不是只列论文不分析局限？→ 每组补局限
- ❌ 引用描述是不是可能与原文不符？→ 核验，标 `[待核实]`
- ❌ Research Gap 是不是与 Introduction 矛盾？→ 统一
- ❌ 有没有 "has attracted increasing attention"？→ 删，换具体
- ❌ 有没有 "extensive research has been conducted"？→ 删

## 示例

```latex
\subsection{Evidence Aggregation in RAG}

Evidence aggregation methods determine how retrieved
documents are combined for generation. Early approaches
use simple concatenation [A], which feeds all documents
into the LLM context. [B] introduces weighted aggregation,
assigning scores based on retrieval relevance. [C] employs
cross-attention to let the LLM dynamically focus on
relevant passages. However, all three approaches assume
retrieved evidence is mutually consistent—they cannot
detect or resolve conflicts between documents.

\subsection{Research Gap}

Despite these advances, existing aggregation methods
treat all retrieved evidence as equally reliable regardless
of mutual consistency. On LegalBench, 23\% of queries
surface contradictory precedents, causing a 34\% accuracy
drop [X]. No prior work explicitly detects and resolves
evidence conflicts in RAG. Our work fills this gap by
proposing conflict-aware aggregation via entailment scoring.
```
