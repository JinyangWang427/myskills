# 实验结果图绘制（Python 代码）

## 适用场景

性能对比、消融实验、训练曲线、分布分析、混淆矩阵等。
这类图通过 Python 代码（matplotlib/seaborn）产出，必须可直接运行。

## 绘制流程

### 1. 确定图表类型

若用户未指定图表类型，先调用 `references/chart-types.md` 的推荐流程，确定最佳图表类型。

### 2. 确认数据与设计

```
基于你的实验数据，我计划这样画：

**图表类型**：{柱状图/折线图/热力图/...}
**选择理由**：{一句话：为什么这个类型最适合你的数据}
**X 轴**：{物理含义及单位}
**Y 轴**：{物理含义及单位}
**数据系列**：{列出每条线/每组柱代表什么}
**配色**：{主色+辅助色，参考 style-guide.md}
**统计要素**：{是否需要误差线/置信区间/显著性标记}

**预期效果**：{这张图应该让读者一眼看到什么结论}

确认后我生成完整代码。或需要调整？
```

### 3. 生成 Python 代码

代码必须满足：
- **可直接运行**：包含所有 import、数据（或数据加载代码）、样式设置、保存逻辑
- **风格统一**：遵循 `references/style-guide.md` 的字体/尺寸/配色规范
- **英文文字**：所有标题、标签、图例使用英文
- **可复现**：固定随机种子（如涉及随机），数据来源清晰
- **高分辨率输出**：保存为 SVG + PNG 300dpi

#### 代码模板骨架

```python
import matplotlib.pyplot as plt
import matplotlib
import numpy as np
import pandas as pd
# import seaborn as sns  # 如需

# ============ 全局样式设置 ============
matplotlib.rcParams.update({
    'font.family': 'serif',
    'font.serif': ['Times New Roman', 'DejaVu Serif'],
    'font.size': 8,
    'axes.labelsize': 8,
    'axes.titlesize': 9,
    'xtick.labelsize': 7,
    'ytick.labelsize': 7,
    'legend.fontsize': 7,
    'figure.dpi': 300,
    'savefig.dpi': 300,
    'savefig.bbox': 'tight',
    'axes.spines.top': False,   # 去掉上轴
    'axes.spines.right': False, # 去掉右轴
})

# ============ 配色 ============
COLOR_OURS = '#2166AC'      # 本文方法 蓝
COLOR_BASELINE = '#D6604D'  # baseline 红
COLOR_VARIANT = '#4DAC26'   # 变体 绿
COLOR_REF = '#999999'       # 参考 灰
COLORS = [COLOR_OURS, COLOR_BASELINE, COLOR_VARIANT, COLOR_REF]

# ============ 数据 ============
# {数据说明：来源、格式、含义}
# 若用户提供 CSV/Excel，在此加载：
# df = pd.read_csv('results.csv')
# 若数据量小，直接内联：
data = {
    # 'method': [val1, val2, ...],
}

# ============ 绘图 ============
fig, ax = plt.subplots(figsize=(3.5, 2.5))  # 单栏 3.5 英寸；双栏用 7.0

# {具体绘图代码}

ax.set_xlabel('{X轴标签}')
ax.set_ylabel('{Y轴标签}')
ax.set_title('{标题}')  # 通常论文图不在图内放标题，用图注
ax.legend(loc='{位置}', frameon=False)

# 保存
fig.savefig('output.{svg,png}', format='svg')  # 同时存 svg 和 png
fig.savefig('output.png', format='png', dpi=300)
plt.show()
```

### 4. 各类图表代码示例

#### 4.1 分组柱状图（SOTA 对比）

```python
import matplotlib.pyplot as plt
import numpy as np

# 样式设置（同上骨架，此处省略）

methods = ['Baseline', 'Method A', 'Method B', 'Ours']
datasets = ['Dataset 1', 'Dataset 2', 'Dataset 3']
# accuracy[method][dataset]
accuracy = np.array([
    [72.3, 68.5, 75.1],  # Baseline
    [74.1, 70.2, 76.8],  # Method A
    [73.9, 71.0, 77.2],  # Method B
    [76.5, 73.8, 79.4],  # Ours
])

x = np.arange(len(datasets))
width = 0.18
colors = ['#999999', '#4DAC26', '#D6604D', '#2166AC']

fig, ax = plt.subplots(figsize=(7.0, 2.8))
for i, (method, vals) in enumerate(zip(methods, accuracy)):
    offset = (i - len(methods)/2 + 0.5) * width
    bars = ax.bar(x + offset, vals, width, label=method, color=colors[i], edgecolor='white', linewidth=0.5)
    # 最优值加粗
    if method == 'Ours':
        for j, v in enumerate(vals):
            if v == max(accuracy[:, j]):
                ax.text(x[j] + offset, v + 0.3, f'{v:.1f}', ha='center', fontsize=6, fontweight='bold')

ax.set_ylabel('Accuracy (\\%)')
ax.set_xticks(x)
ax.set_xticklabels(datasets)
ax.legend(loc='lower right', frameon=False, ncol=2)
ax.set_ylim(60, 82)
ax.yaxis.grid(True, linestyle='--', alpha=0.3)
ax.set_axisbelow(True)

fig.savefig('sota_comparison.svg', format='svg')
fig.savefig('sota_comparison.png', dpi=300)
```

#### 4.2 带置信区域的折线图（训练曲线）

```python
import matplotlib.pyplot as plt
import numpy as np

# 样式设置（同上）

epochs = np.arange(1, 101)
# 模拟 3 个 seed 的训练 loss
seeds = 3
loss_baseline = np.array([np.exp(-e/30) * 0.8 + 0.2 + np.random.randn()*0.02 for e in epochs for _ in range(seeds)]).reshape(100, seeds)
loss_ours = np.array([np.exp(-e/20) * 0.7 + 0.15 + np.random.randn()*0.02 for e in epochs for _ in range(seeds)]).reshape(100, seeds)

fig, ax = plt.subplots(figsize=(3.5, 2.5))

for data, color, label in [
    (loss_baseline, '#D6604D', 'Baseline'),
    (loss_ours, '#2166AC', 'Ours'),
]:
    mean = data.mean(axis=1)
    std = data.std(axis=1)
    ax.plot(epochs, mean, color=color, label=label, linewidth=1.2)
    ax.fill_between(epochs, mean - std, mean + std, color=color, alpha=0.2)

ax.set_xlabel('Epoch')
ax.set_ylabel('Training Loss')
ax.legend(frameon=False, loc='upper right')
ax.yaxis.grid(True, linestyle='--', alpha=0.3)
ax.set_axisbelow(True)

fig.savefig('training_curve.svg', format='svg')
fig.savefig('training_curve.png', dpi=300)
```

#### 4.3 热力图（混淆矩阵 / 多模型多任务对比）

```python
import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns

# 样式设置（同上）

methods = ['Baseline', 'Method A', 'Ours']
tasks = ['Task 1', 'Task 2', 'Task 3', 'Task 4', 'Task 5']
# performance[method][task]
data = np.array([
    [72, 68, 75, 80, 65],
    [74, 70, 77, 82, 68],
    [78, 74, 81, 85, 72],
])

fig, ax = plt.subplots(figsize=(3.5, 2.5))
sns.heatmap(data, annot=True, fmt='d', cmap='Blues',
            xticklabels=tasks, yticklabels=methods,
            ax=ax, cbar_kws={'label': 'Accuracy (\\%)'},
            linewidths=0.5, linecolor='white')
ax.set_xlabel('Task')
ax.set_ylabel('Method')

fig.savefig('heatmap.svg', format='svg')
fig.savefig('heatmap.png', dpi=300)
```

#### 4.4 消融实验柱状图

```python
import matplotlib.pyplot as plt
import numpy as np

# 样式设置（同上）

variants = ['Full Model', 'w/o Module A', 'w/o Module B', 'w/o Module C', 'Baseline']
scores = [79.4, 76.1, 77.8, 75.2, 72.3]
colors = ['#2166AC'] + ['#4DAC26']*3 + ['#D6604D']

fig, ax = plt.subplots(figsize=(3.5, 2.5))
bars = ax.barh(variants, scores, color=colors, edgecolor='white', height=0.6)
ax.set_xlabel('Accuracy (\\%)')
ax.set_xlim(70, 82)

# 标注数值
for bar, score in zip(bars, scores):
    ax.text(bar.get_width() + 0.2, bar.get_y() + bar.get_height()/2,
            f'{score:.1f}', va='center', fontsize=7)

ax.invert_yaxis()  # Full Model 在顶部
ax.xaxis.grid(True, linestyle='--', alpha=0.3)
ax.set_axisbelow(True)

fig.savefig('ablation.svg', format='svg')
fig.savefig('ablation.png', dpi=300)
```

### 5. 交付

```
实验图代码已生成。

### 使用方式
1. 确保安装依赖：`pip install matplotlib numpy pandas seaborn`
2. 将你的数据替换代码中的 `data` 部分（或准备 CSV 让代码加载）
3. 运行：`python plot.py`
4. 输出：`{文件名}.svg` + `{文件名}.png`

### 代码说明
- 图表类型：{一句话}
- 数据系列：{一句话}
- 配色：本文方法蓝 `#2166AC`，baseline 红 `#D6604D`
- 尺寸：{单栏 3.5 英寸 / 双栏 7.0 英寸}

### 图标题（附赠）
{调用 titles.md 生成的英文图标题}

### 运行后若需调整
告诉我哪里不满意（配色/尺寸/数据展示方式），我改代码。
```

## 常见调整

| 用户反馈 | 调整方式 |
|---------|---------|
| "数字看不清" | 加数据标签 `ax.text()`，增大字号 |
| "柱子太挤" | 减少分组数，或改横向条形图 `barh` |
| "配色不好看" | 参考 style-guide.md 换配色 |
| "想要误差线" | 加 `ax.errorbar()` 或 `yerr=` 参数 |
| "图太大/太小" | 调 `figsize`，单栏 3.5，双栏 7.0 |
| "想去掉网格" | 删 `ax.grid()` 或设 `alpha=0` |
| "想加显著性标记" | 用 `ax.annotate()` 画星号标注 |
