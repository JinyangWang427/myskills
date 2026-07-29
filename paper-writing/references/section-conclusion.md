# Conclusion 写作框架

## 四步结构

```
1. 重述研究问题     ← 一句话回顾
2. 总结关键证据     ← 引用实验数字
3. 宏观影响         ← 对领域的意义
4. 局限性 + 未来工作 ← 具体而非泛泛
```

### Step 1 — 重述研究问题（1 句）

```latex
We presented {方法名}, which addresses {问题} by {核心机制}.
```

### Step 2 — 总结关键证据（1-2 句）

引用具体数字，不是泛泛而谈：

```latex
On {N} benchmarks, {方法名} improves accuracy by {X.X}--{Y.Y}\%
over strong baselines, recovering {Z}\% of the accuracy lost
to evidence conflicts.
```

### Step 3 — 宏观影响（1 句）

对领域的意义，不过度声称：

```latex
These results suggest that explicit conflict detection is a
necessary component of RAG systems in domains with
contradictory evidence.
```

### Step 4 — 局限性 + 未来工作（1-2 句）

**具体**的局限，不是"需要更多数据"这种废话：

```latex
Our approach detects conflicts via entailment scoring, which
may miss conflicts requiring domain-specific knowledge (e.g.,
legal precedent hierarchy). Future work could incorporate
domain-aware conflict resolution. Additionally, our method
adds 12ms latency per query; optimizing the entailment model
for inference speed remains open.
```

## 约束

- **3-5 句**（视会议要求）
- 不引入新信息
- 不引用新文献（Conclusion 通常不引文）
- 局限性要**诚实且具体**
- 未来工作要**可行动**，不是"explore more"

## 反 AI 痕迹自检

- ❌ 有没有 "In conclusion, we propose a novel framework"？→ 删 "novel"，直接陈述
- ❌ 局限性是不是 "needs more data/larger models" 这种废话？→ 改为具体局限
- ❌ 未来工作是不是 "explore more applications"？→ 改为具体方向
- ❌ 有没有 "comprehensive experiments demonstrate"？→ 删，换具体数字
- ❌ 有没有过度声称 "solves the problem of X"？→ 改为 "addresses"

## 示例

**反面（AI 味）**：
> In conclusion, we proposed a novel and comprehensive framework for evidence aggregation in RAG. Our extensive experiments demonstrate that our method significantly outperforms existing approaches. In the future, we plan to explore more applications and extend our method to other domains.

**正面（人味）**：
> We presented ConflictRAG, which detects evidence conflicts in retrieval-augmented generation via entailment scoring and resolves them through conflict-aware voting. On four benchmarks, ConflictRAG recovers 28% of the accuracy lost to evidence conflicts, with 12ms additional latency. These results indicate that explicit conflict detection benefits RAG in domains with contradictory evidence. A limitation is that entailment-based detection may miss conflicts requiring domain-specific knowledge, such as legal precedent hierarchy. Future work could incorporate domain-aware conflict resolution and optimize the entailment model for lower latency.
