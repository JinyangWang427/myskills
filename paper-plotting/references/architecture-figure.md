# 架构/流程图生成

## 适用场景

首页 Teaser、图形摘要、论文方法概览图、模型结构图、数据流图、pipeline 图。
这类图通过 AI 图像生成工具（如 nano banana）产出，本文件提供生成 prompt。

### Teaser / Graphical Abstract

复用下方 Prompt，按图的用途替换模块与数据流描述，少用文字：
- Teaser：现有局限 → 核心洞见 → 效果对比。
- Graphical Abstract：问题 → 方法 → 主要结果，单图概括全文。

## 生成前准备

在写 prompt 前，先完成：

1. **理解方法**：从用户提供的论文摘要/方法描述中提取：
   - 核心机制（一句话）
   - 模块组成（有哪些模块）
   - 数据流向（输入→各模块→输出）
   - 核心创新点（图要突出什么）

2. **确定布局**：基于搜索到的参考图，确定：
   - 整体流向（左→右 / 上→下 / 环形）
   - 模块分组（哪些模块聚在一起）
   - 突出重点（核心创新模块放在视觉中心）

3. **向用户确认设计方向**：
```
基于参考分析，我计划这样画你的架构图：

**布局**：{左到右数据流 / ...}
**模块**：{列出图中的模块及其位置}
**突出**：{核心创新模块用 {颜色/大小区分}}
**数据流**：{箭头方向和标注}

这个设计方向对吗？确认后我生成绘图 prompt。
```

## Prompt 生成

确认设计方向后，生成 AI 绘图 prompt。提供中英文两个版本（不同工具效果可能不同）。

### 中文版 Prompt

```markdown
# Role
你是一位世界顶尖的学术插画专家，专注于为计算机视觉与人工智能领域的顶级会议（如 CVPR, NeurIPS, ICLR）绘制高质量、直观且美观的论文架构图。

# Task
请阅读我提供的【论文方法描述】，首先深刻理解其核心机制、模块组成和数据流向。然后，基于你的理解，绘制{图类型}，突出{核心信息}。

# Visual Constraints
1. 风格基调：
   - 必须具备顶会论文风格：专业、干净、现代、极简主义。
   - 核心美学：采用扁平化矢量插画风格，线条简洁，参考 DeepMind 或 OpenAI 论文中的图表美学。
   - 拒绝卡通感、油画感或过度艺术化，保持严谨的学术图表美学。
   - 背景必须是纯白色，无任何纹理或阴影。

2. 色彩体系：
   - 严格使用淡色系或柔和色调。
   - 严禁使用过于鲜艳饱和的颜色（如大红大绿）或过于暗淡沉重的颜色。利用颜色的深浅变化来区分不同的模块类型。
   - 建议配色：{根据 style-guide.md 的配色规范，给出具体色值建议}

3. 内容与布局：
   - 将理解到的方法论转化为清晰的模块和数据流箭头。
   - 布局方向：{左到右 / 上到下 / 环形}
   - 模块安排：{列出每个模块的位置和大小关系}
   - 适当使用现代、简洁的矢量图标嵌入到模块中，以增强直观性。
   - 突出核心创新模块：{用什么方式突出——更大/不同颜色/加边框}

4. 文字规范：
   - 图中所有文字必须使用英文。
   - 你必须为方法论中提到的关键模块或方程式添加清晰易读的文本标签。
   - 严禁在图中出现长句子、描述性段落或复杂的公式。文字是用来说明模块身份的，不是用来解释原理的。
   - 建议标签：{列出需要在图中出现的英文标签}

5. 禁止事项：
   - 不允许使用逼真照片感。
   - 不允许杂乱的草图线条。
   - 不允许难以辨认的文本。
   - 不允许廉价的 3D 阴影瑕疵。

# Input Methodology
{用户提供的论文摘要 + 方法描述}
```

### 英文版 Prompt

（多人反馈 nano banana 用英文版效果更好，建议两个版本都尝试）

```markdown
You are an expert Scientific Illustrator for top-tier AI conferences (NeurIPS/CVPR/ICML).
Your task is to generate a professional {figure type} highlighting {key message} based on a research paper abstract and methodology.

**Abstract:**
{abstract}

**Methodology:**
{methodology}

**Visual Style Requirements:**
1.  **Style:** Flat vector illustration, clean lines, academic aesthetic. Similar to figures in DeepMind or OpenAI papers.
2.  **Layout:** {Left-to-Right / Top-to-Bottom / Circular}. Group related components logically.
    - Module arrangement: {具体布局描述}
3.  **Color Palette:** Professional pastel tones. White background.
    - Suggested colors: {具体色值}
    - Highlight the core novelty module with: {突出方式}
4.  **Text Rendering:** You MUST include legible text labels for key modules or equations mentioned in the methodology (e.g., "Encoder", "Loss", "Transformer").
    - Required labels: {列出标签}
5.  **Negative Constraints:** NO photorealistic photos, NO messy sketches, NO unreadable text, NO 3D shading artifacts.

**Generation Instruction:**
Highlight the core novelty. Ensure the connection logic makes sense.
```

## 交付

生成 prompt 后，交付给用户：

```
架构图绘图 prompt 已生成（中英文两版）。

### 使用方式
1. 复制 prompt 到 nano banana / 其他 AI 绘图工具
2. 建议先试英文版，效果不佳再试中文版
3. 生成后若需微调，告诉我哪里不满意，我调整 prompt

### 设计要点回顾
- 布局：{一句话}
- 突出：{一句话}
- 配色：{一句话}

### 图标题（附赠）
{调用 titles.md 生成的英文图标题}
```

## 常见调整

用户反馈不满意时，按以下方向调整 prompt：

| 用户反馈 | 调整方向 |
|---------|---------|
| "太复杂/太挤" | 减少模块数量，合并相关模块，增大留白 |
| "看不出核心创新" | 强化核心模块的视觉权重（更大/更亮/加边框）|
| "数据流不清晰" | 简化箭头，加数据 shape 标注，统一流向 |
| "风格不够学术" | 去掉图标，纯用矩形+箭头，参考 DeepMind 极简风 |
| "配色不好看" | 参考 style-guide.md 换配色方案 |
| "文字看不清" | 减少文字数量，增大字号，缩短标签 |
