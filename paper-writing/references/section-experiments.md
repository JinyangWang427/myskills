# Experiments 写作框架

> 来自彭思达学习笔记 / Master-cai。Experiments 要回答三个核心问题。

## 三个核心问题

| 问题 | 对应实验 |
|------|---------|
| 本文方法是否优于强 baseline？ | 主实验 |
| 哪些模块/设计选择带来了提升？ | 消融实验 |
| 方法的泛化能力如何？ | 附加实验 |

## 章节结构

```
4 Experiments
  4.1 Experimental Setup     ← 数据集/baseline/指标/实现细节
  4.2 Main Results            ← 主实验 + 文字分析 + 原因解释
  4.3 Ablation Study          ← 每个变体说明 w/o 什么
  4.4 Further Analysis        ← 参数敏感性/效率对比/可视化/边界测试
```

### 4.1 Experimental Setup

包含：
- **数据集**：名称、规模、划分方式、统计量
- **Baselines**：选取理由（为什么选这些，每个代表哪类方法）
- **Metrics**：指标名称、公式、选择理由
- **Implementation Details**：模型配置、训练超参、硬件

### 4.2 Main Results

- 结果表格（最优加粗，次优下划线）
- **含具体数字的文字分析**：可加粗关键发现或核心分数，二选一
- **原因解释**：为什么好？哪个机制起了作用？

```latex
Table~1 compares our method with {N} baselines on {M} datasets.
{方法名} outperforms the best baseline by \textbf{X.X\%} on {数据集A}
and {Y.Y}\% on {数据集B}. The gain is larger on {数据集B}
because {原因——对应方法的某个机制}.
```

### 4.3 Ablation Study

- 每个变体说明 "w/o {模块}" 或 "replace {模块} with {替代}"
- 说明每个组件的必要性
- 控制变量：只变一个模块

```latex
Table~2 shows the ablation results. Removing {模块A} decreases
accuracy by {X.X}\%, confirming that {模块A的作用}. Replacing
{模块B} with {替代方案} drops performance by {Y.Y}\%,
indicating that {为什么原设计更好}.
```

### 4.4 Further Analysis

选 1-3 项：
- **参数敏感性**：关键超参的影响曲线
- **效率对比**：延迟/吞吐/显存
- **可视化**：注意力图/特征分布/案例
- **边界测试**：在什么条件下方法失效

## 数据规范

- 所有数字从用户输入取得
- 禁止捏造
- 用户未提供的标 `[待补充：需要 X 实验]`
- 表格用 booktabs，无竖线，按 ↑/↓ 判优。模板允许时可用 xcolor（table）给 Ours 行加浅色底

## 反 AI 痕迹自检

- ❌ 是不是只说 "our method outperforms" 没有具体数字？→ 补数字
- ❌ 是不是没有解释原因？→ 补 "because {机制}"
- ❌ baseline 选取是不是没说理由？→ 补 "representing {哪类方法}"
- ❌ 有没有 "comprehensive experiments"？→ 删 "comprehensive"
- ❌ 消融是不是只说 "remove A → drop" 没说为什么？→ 补机制解释
- ❌ 有没有在实验部分过度声称 "state-of-the-art" 而无对比依据？→ 要么补对比，要么删声称

## 表格示例

```latex
\begin{table}[t]
\centering
\caption{Comparison on {N} datasets. Best in \textbf{bold},
second best \underline{underlined}.}
\label{tab:main}
\begin{tabular}{lrrr}
\toprule
Method & Acc.$\uparrow$ & F1$\uparrow$ & Error$\downarrow$ \\
\midrule
Baseline A & 72.3 & 68.5 & 12.5 \\
Baseline B & \underline{74.1} & 70.2 & \textbf{9.1} \\
Baseline C & 73.9 & \underline{71.0} & 10.3 \\
\midrule
\rowcolor{blue!6}
\textbf{Ours} & \textbf{76.5} & \textbf{73.8} & \underline{9.5} \\
\bottomrule
\end{tabular}
\end{table}
```

## 文字分析示例

**反面（AI 味）**：
> As shown in Table 1, our method significantly outperforms all baselines on all datasets, demonstrating the effectiveness of our comprehensive approach.

**正面（人味）**：
> Table 1 shows that our method outperforms the strongest baseline by 2.4% on Dataset A and 2.8% on Dataset B. The larger gain on Dataset B is expected: Dataset B contains 31% more conflicting evidence cases, and our conflict-aware aggregation directly targets this failure mode. On Dataset C, the gain is smaller (2.2%), likely because Dataset C has fewer conflicts—our conflict detection module has less to correct.
