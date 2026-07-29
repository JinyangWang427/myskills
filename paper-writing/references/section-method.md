# Method 写作框架

> 来自彭思达学习笔记 / Master-cai。Method 要让读者能复现你的方法。

## 写作前三问

每个模块动笔前回答：

1. **这个模块如何运作？** （从用户的方法描述/代码中读取）
2. **为什么需要这个模块？** （对应哪个研究问题的瓶颈）
3. **为什么这个模块有效？** （理论直觉或先验证据）

## 章节结构

```
3 Method
  3.1 Overview          ← 一段话 + pipeline 图引用
  3.2 {模块A}           ← 三要素顺序
  3.3 {模块B}           ← 三要素顺序
  3.4 {模块C}           ← 三要素顺序
  3.5 Training Objective ← 损失函数定义 + 为什么选这个 loss
```

### Overview（3.1）

包含：
1. 1-2 句任务设定（输入是什么，输出是什么）
2. 1-2 句核心贡献（方法做什么）
3. 指向 pipeline 图（Fig. N）
4. 告诉读者 3.2/3.3/3.4 各讲什么

```latex
Given {输入}, our goal is to {目标}. {方法名} {一句话做什么}.
Fig.~\ref{fig:pipeline} overviews the framework. Section 3.2
describes {模块A}. Section 3.3 introduces {模块B}. Section 3.4
details {模块C}.
```

## 三要素顺序（每个模块小节）

每个模块按以下顺序写：

### 要素 1 — 模块设计

- 描述数据结构 / 网络结构 / 表示方式
- 描述前向过程：`Given [input], we first ... then ... finally ...`
- 结尾说明输出及用途

句式骨架：
```
We represent ... with ...
Given [input], we first ... then ... finally ...
This produces [output], which is used for ...
```

### 要素 2 — 设计动机

- 为什么需要这个模块
- 问题驱动："因为问题 X 存在，我们设计模块 Y"
- 对应论文的核心 RQ

句式骨架：
```
A remaining challenge is ...
However, [existing approach] fails when ...
To address this, we ...
```

### 要素 3 — 技术优势

- 为什么这个设计比替代方案好
- 可测量时给出具体优势

### 注意

三要素的**顺序可以灵活**。常见两种：
- 设计 → 动机 → 优势（先说做什么，再说为什么）
- 动机 → 设计 → 优势（先说为什么，再说做什么）

当模块的动机不直观时，用"动机 → 设计 → 优势"。
当模块的设计本身是核心创新时，用"设计 → 动机 → 优势"。

## 公式规范

- 公式前用大白话说清做什么
- 公式后解释**所有变量**含义
- 公式编号
- 符号在首次使用前定义

```latex
We compute the attention weight as:
\begin{equation}
    \alpha_{i} = \frac{\exp(\mathbf{q} \cdot \mathbf{k}_i)}
                      {\sum_{j=1}^{N} \exp(\mathbf{q} \cdot \mathbf{k}_j)},
    \label{eq:attention}
\end{equation}
where $\mathbf{q}$ is the query vector, $\mathbf{k}_i$ is the
$i$-th key vector, and $N$ is the number of keys.
```

## 反 AI 痕迹自检

- ❌ 公式后没有解释变量？→ 补变量说明
- ❌ 模块名是不是 "Adaptive Contextual Evidence Fusion Module"？→ 缩短为 "evidence fusion module"
- ❌ 有没有在 Method 里对比 baseline（"Unlike [X], our method..."）？→ 删，留到 Experiments
- ❌ 有没有 "elegantly"/"seamlessly" 等副词？→ 删
- ❌ 公式是不是堆砌没有过渡？→ 补逻辑过渡
- ❌ 有没有不必要的伪代码块？→ 改为文字+公式
- ❌ "\textbf{}" 是不是用太多？→ 只在首次引入模块名时用

## 示例（三要素完整）

来自 Neural Body：

```latex
\subsection{Structured Latent Codes}

% 模块设计（数据结构）
To control the spatial locations of latent codes with the
human pose, we anchor these latent codes to a deformable
human body model (SMPL) [38]. SMPL is a skinned vertex-based
model, defined as a function of shape parameters, pose
parameters, and a rigid transformation. We define a set of
latent codes $Z = \{z_1, ..., z_{6890}\}$ on vertices of the
SMPL model. For frame $t$, SMPL parameters $S_t$ are
estimated from multi-view images. The spatial locations of
the latent codes are transformed based on $S_t$ for density
and color regression. Fig.~3 shows an example.

% 技术优势
Anchoring codes to a deformable model enables us to represent
a dynamic human. With this representation, we establish a
latent variable model that maps the same set of latent codes
to implicit fields at different frames, integrating
observations across time.
```
