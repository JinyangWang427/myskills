# 图/表标题生成

## 适用场景

用户已有图或表，需要生成符合顶会规范的英文标题。

## 图标题生成 Prompt

```markdown
# Role
你是一位经验丰富的学术编辑，擅长撰写精准、规范的论文插图标题。

# Task
请将我提供的【中文描述】转化为符合顶级会议规范的【英文图标题】。

# Constraints
1. 格式规范：
   - 如果翻译结果是名词性短语：请使用 Title Case 格式，即所有实词的首字母大写，末尾不加句号。
   - 如果翻译结果是完整句子：请使用 Sentence case 格式，即仅第一个单词的首字母大写，其余小写（专有名词除外），末尾必须加句号。

2. 写作风格：
   - 极简原则：去除 "The figure shows" 或 "This diagram illustrates" 这类冗余开头，直接描述图表内容（例如直接以 Architecture, Performance comparison, Visualization 开头）。
   - 去 AI 味：尽量避免使用复杂的生僻词，保持用词平实准确。

3. 输出格式：
   - 只输出翻译后的英文标题文本。
   - 不要包含 "Figure 1:" 这样的前缀，只输出内容本身。
   - 必须对特殊字符进行转义（例如：`%`、`_`、`&`）。
   - 保持数学公式原样（保留 `$` 符号）。

# Input
[在此处粘贴你的中文描述]
```

## 表标题生成 Prompt

```markdown
# Role
你是一位经验丰富的学术编辑，擅长撰写精准、规范的论文表格标题。

# Task
请将我提供的【中文描述】转化为符合顶级会议规范的【英文表标题】。

# Constraints
1. 格式规范：
   - 如果翻译结果是名词性短语：请使用 Title Case 格式，即所有实词的首字母大写，末尾不加句号。
   - 如果翻译结果是完整句子：请使用 Sentence case 格式，即仅第一个单词的首字母大写，其余小写（专有名词除外），末尾必须加句号。

2. 写作风格：
   - 常用句式：对于表格，推荐使用 "Comparison with", "Ablation study on", "Results on" 等标准学术表达。
   - 去 AI 味：尽量避免使用 "showcase", "depict" 等词，直接使用 "show", "compare", "present"。

3. 输出格式：
   - 只输出翻译后的英文标题文本。
   - 不要包含 "Table 1:" 这样的前缀，只输出内容本身。
   - 必须对特殊字符进行转义（例如：`%`、`_`、`&`）。
   - 保持数学公式原样（保留 `$` 符号）。

# Input
[在此处粘贴你的中文描述]
```

## 标题示例

### 图标题示例

| 中文描述 | 英文标题 |
|---------|---------|
| 我们方法的整体架构图 | Overall Architecture of Our Method |
| 不同方法在三个数据集上的性能对比 | Performance Comparison on Three Datasets |
| 训练过程中 loss 的变化曲线 | Training Loss Curves over Epochs |
| 消融实验结果，去掉每个模块后的性能变化 | Ablation Study on Model Components |
| 注意力权重的可视化 | Visualization of Attention Weights |
| 不同参数量下的精度和速度权衡 | Accuracy–Speed Trade-off at Different Model Sizes |
| 错误类型的分布占比 | Distribution of Error Types |

### 表标题示例

| 中文描述 | 英文标题 |
|---------|---------|
| 与 SOTA 方法的对比 | Comparison with State-of-the-Art Methods |
| 在五个数据集上的结果 | Results on Five Benchmark Datasets |
| 消融实验，去掉模块 A/B/C | Ablation Study on Modules A, B, and C |
| 不同超参数设置下的性能 | Performance under Different Hyperparameter Settings |
| 各方法的参数量和推理速度 | Model Size and Inference Speed of Each Method |

## 使用方式

1. 用户提供图的中文描述
2. 应用对应 prompt 生成英文标题
3. 输出时直接给出标题，附在绘图交付物末尾

```
### 图标题（附赠）
{生成的英文标题}
```

## 批量生成

若用户一次性需要多个图/表标题，合并处理：

```
### 图表标题

| 图/表编号 | 中文描述 | 英文标题 |
|----------|---------|---------|
| Figure 1 | {中文} | {英文} |
| Figure 2 | {中文} | {英文} |
| Table 1 | {中文} | {英文} |
```
