# 反 AI 痕迹规范（Anti Vibe Writing）

> 本文件是本 skill 的核心差异化组件。来自 Review_SKILL 的 Axis 12（Vibe Writing / AI-Slop Detection）。
> 这些信号不是"写完再查"的检查清单，而是**写作过程中必须实时规避的硬约束**。

## 十个 AI 痕迹信号及规避方法

### 信号 1 — 引言僵硬、动机不足

**AI 痕迹**：Introduction 只有一两段，开头僵硬、没有真正的动机铺垫。像是"任务很重要 → 现有方法不行 → 我们的方法好"的模板填空。

**规避方法**：
- Introduction 至少 4-5 段，遵循五部分结构（见 `section-introduction.md`）
- 开头从**具体应用场景或真实痛点**切入，不是"X is an important task in NLP"
- 每段段首句必须是实质信息，不是过渡句

**反面示例（AI 味）**：
> Text classification is a fundamental task in natural language processing. Recently, large language models have achieved significant progress. However, challenges remain.

**正面示例（人味）**：
> Retrieval-augmented generation (RAG) reduces hallucination by grounding LLM outputs in external documents, yet it fails when retrieved evidence conflicts. In legal QA, where 23% of queries surface contradictory precedents, this failure mode directly undermines deployment.

---

### 信号 2 — Method 是公式和符号的堆砌

**AI 痕迹**：Method 部分是一串未定义的符号和碎片化公式——短句后面跟一串方程，丑且没有解释。

**规避方法**：
- 每个公式前用**大白话说清做什么**，再给公式
- 每个公式后**解释所有变量**的含义
- 公式之间有逻辑过渡，不是孤立堆砌
- 符号在首次使用前定义，保持全文一致

**反面示例（AI 味）**：
> We define the loss as:
> $$\mathcal{L} = \alpha \mathcal{L}_1 + \beta \mathcal{L}_2 + \gamma \mathcal{L}_3$$
> We also use:
> $$\mathcal{L}_4 = \text{KL}(q||p)$$

**正面示例（人味）**：
> The total training objective combines a reconstruction term and a regularization term. Given the predicted distribution $q$ and target $p$, we compute:
> $$\mathcal{L} = \mathcal{L}_{\text{rec}} + \lambda \, \text{KL}(q \| p), \tag{1}$$
> where $\mathcal{L}_{\text{rec}}$ is the cross-entropy reconstruction loss (Section 3.2), $\text{KL}(q \| p)$ is the KL divergence regularizing $q$ toward the prior $p$, and $\lambda = 0.1$ controls the regularization strength.

---

### 信号 3 — 不必要的伪代码块

**AI 痕迹**：大量 Algorithm 伪代码块堆砌，把简单流程写成复杂伪代码。

**规避方法**：
- 只有当流程**复杂到文字说不清**时才用伪代码
- 简单流程用文字 + 公式描述
- 伪代码必须简洁，只展示核心步骤，不展示初始化等琐碎细节

---

### 信号 4 — 过度使用列表

**AI 痕迹**：到处用 bullet points，本该是递进的论述变成了平行的列表。

**规避方法**：
- 论证性内容用**段落**，不用列表
- 列表只用于：贡献列表、实验设置要点、真正的并列项
- 段落内用逻辑连接词（However, Therefore, In contrast）推进论证，不用 bullet

**反面示例（AI 味）**：
> Our method has several advantages:
> - It is efficient
> - It is robust
> - It is scalable

**正面示例（人味）**：
> Our method achieves efficiency through a single-pass encoding step, robustness through conflict-aware aggregation, and scalability through linear-time complexity in the number of retrieved documents.

---

### 信号 5 — 模块名冗长、缩写不一致、滥用加粗

**AI 痕迹**：模块名很长很花哨，缩写全文不一致，到处用 `\textbf{}` 强调。

**规避方法**：
- 模块名简短、有信息量，不堆形容词
- 缩写首次定义后全文统一
- `\textbf{}` 在正文中可强调首次引入的模块名、核心洞见、关键发现或核心分数。每段至多一处，优先短语或数字
- 不造不必要的缩写

**反面示例（AI 味）**：Adaptive Contextual Evidence Fusion Module (ACEFM)

**正面示例（人味）**：evidence fusion module

---

### 信号 6 — AI 味语言：分号、破折号、句中 "therefore"

**AI 痕迹**：
- 滥用分号（;）和破折号（—）连接句子
- GPT 偏好的句式：句中插入 "therefore", "moreover", "furthermore"
- "not only... but also..." 句式
- "It is worth noting that..." 开头

**规避方法**：
- 分号和破折号**每页不超过 1-2 次**
- "therefore/moreover/furthermore" 放句首，不放句中
- 不用 "It is worth noting that" / "It should be noted that"
- 用动词推进句子，不用连接词堆砌

**反面示例（AI 味）**：
> Our method leverages contrastive learning; therefore, it achieves better representation. Moreover, the framework—notably—integrates multi-scale features, which, furthermore, enhances robustness.

**正面示例（人味）**：
> Contrastive learning improves representation quality. Our framework integrates multi-scale features to enhance robustness across input resolutions.

---

### 信号 7 — 花哨副词和过度声称的形容词

**AI 痕迹**：
- 副词："elegantly", "seamlessly", "effectively", "theoretically", "significantly"
- 形容词："novel", "comprehensive", "robust", "universal", "general", "model-agnostic"
- 这些词没有证据支撑，只是修饰

**规避方法**：
- **删除所有无证据的副词和形容词**
- "novel" 只在确实首创时用，且要说清和什么不同
- "robust" 只在有鲁棒性实验时用
- "significant" 只在有显著性检验时用
- 让事实说话，不用修饰词夸大

**替换表**：

| AI 味 | 人味 |
|-------|------|
| significantly outperforms | outperforms by 3.2% |
| novel framework | framework |
| elegantly solves | solves |
| comprehensive experiments | experiments on 5 datasets |
| robust to noise | maintains 89% accuracy at 30% noise |
| model-agnostic | tested on BERT, T5, and LLaMA |

---

### 信号 8 — Method 里对比 baseline

**AI 痕迹**：在 Method 章节里就开始和 baseline 对比（"Unlike [X], our method..."）。

**规避方法**：
- Method 只描述自己的方法，**不提 baseline**
- 对比留到 Experiments
- Method 里的"技术优势"是说清为什么这个设计有效，不是说"比 X 好"

---

### 信号 9 — 重心偏移

**AI 痕迹**：突然把一个高级动机偏转到一个小细节上（LLM 被要求修补某个子需求，于是在正文中突出这个子需求）。

**规避方法**：
- 每段围绕**一个核心信息**展开
- 段落间的递进要有逻辑，不突然跳到无关细节
- 检查每段段首句，确认它们形成连贯的论证链

---

### 信号 10 — 幻觉引用 / 引用不匹配

**AI 痕迹**：Related Works 中的引用描述与被引论文的实际内容不符。这是**最致命**的信号。

**规避方法**：
- 用户提供的引用直接用
- 需要补充的引用**必须 web_search 核验**
- 无法核验的标 `[待核实]`，不编造
- 引用描述必须准确反映论文内容，不为了凑叙事而曲解

## 自检流程

每写完一段，执行以下自检：

```
□ 这段是否有信号 1-10 中的任何一个？
□ 删掉了所有无证据的副词和形容词？
□ 公式都解释了变量？
□ 没有在 Method 里对比 baseline？
□ 引用都是真实的？
□ 分号/破折号没有过多？
□ 没有用 "It is worth noting" 等 AI 套话？
```

发现问题立即修改，修改后再检查一遍。**不把 AI 痕迹留给用户查。**

## 整稿审阅

全文写完后，做一次完整的 Vibe Writing 扫描：

```
### Vibe Writing 整稿扫描报告

| 信号 | 检测结果 | 位置 | 处理 |
|------|---------|------|------|
| 1 引言僵硬 | ✅通过 / ❌发现 | {位置} | {已修复/需用户确认} |
| 2 公式堆砌 | ... | ... | ... |
| ... | ... | ... | ... |

总评：{N} 个信号通过，{M} 个已修复，{K} 个需用户确认。
```
