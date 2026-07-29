# Abstract 写作框架

## 写作前准备

从用户输入中回答四个问题：
1. **技术问题**：解决什么问题？为什么没有成熟解？
2. **技术贡献**：pipeline 的贡献是什么（新任务/新指标/新技术/新设计）？
3. **方法为何有效**：贡献的优势？为什么能解决挑战？带来什么洞见？
4. **实验结果**：关键数字

## 三种模板

### V1 — Challenge → Contribution（单贡献多优势）

```
{任务背景，1句}. {挑战，1句}. In this paper, we propose {方法名}, a {一句话定义} for {任务}. The basic idea is {核心思路，1句}. Specifically, {方法细节，1-2句}. {优势1}. {优势2}. Experimental results on {数据集} demonstrate that {方法名} {结果数字}.
```

### V2 — Challenge → Insight → Contribution（带洞见）

```
{任务背景，1句}. {挑战，1句}. We observe that {关键洞见——failure mode/可控变量}. Based on this observation, we propose {方法名}, which {一句话做什么}. Specifically, {方法细节，1-2句}. {为什么有效}. Experimental results on {数据集} show {结果数字}.
```

### V3 — 多贡献

```
{任务背景，1句}. {挑战，1句}. We propose {方法名}, which {贡献1+优势，1句}. {方法名} also {贡献2+优势，1句}. Specifically, {方法概述，1句}. Experimental results on {数据集} demonstrate {结果数字}.
```

## 约束

- **150-250 词**（视会议要求）
- **Result 句必须含真实数字**（从用户输入取，缺失标 `[待补充]`）
- **不用主观词**（novel/significant/comprehensive）
- **不引用文献**（Abstract 不引文）
- **一句话一个信息**，不堆砌

## 反 AI 痕迹自检

写完后检查：
- ❌ 开头是不是 "X is an important/fundamental/crucial task"？→ 改为具体场景
- ❌ 有没有 "significantly outperforms"？→ 改为具体数字
- ❌ 有没有 "novel framework"？→ 删 "novel"
- ❌ 有没有分号过多？→ 拆句

## 示例

**反面（AI 味）**：
> Text classification is a fundamental task in NLP. Despite significant progress, existing methods suffer from limited robustness. In this paper, we propose a novel framework, RobustClass, that significantly improves classification accuracy. Our comprehensive experiments demonstrate that RobustClass achieves state-of-the-art performance.

**正面（人味）**：
> Retrieval-augmented generation (RAG) grounds LLM outputs in external documents but fails when evidence conflicts. We observe that 23% of legal QA queries surface contradictory precedents, causing a 34% accuracy drop. We propose ConflictRAG, which detects evidence conflicts via entailment scoring and aggregates answers through conflict-aware voting. ConflictRAG recovers 28% of the lost accuracy on LegalBench while adding only 12ms latency per query. On three additional benchmarks, it improves accuracy by 4.1-6.7% over strong RAG baselines.
