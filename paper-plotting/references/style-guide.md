# 视觉风格规范

本文件规定论文所有图的统一视觉风格。同一篇论文内的所有图必须遵循此规范。

## 字体规范

| 元素 | 字体 | 字号 |
|------|------|------|
| 正文/标签 | Times New Roman（serif） | 8pt |
| 坐标轴标签 | Times New Roman | 8pt |
| 刻度数字 | Times New Roman | 7pt |
| 图例 | Times New Roman | 7pt |
| 图内标题（一般不用）| Times New Roman | 9pt |

matplotlib 设置：
```python
matplotlib.rcParams.update({
    'font.family': 'serif',
    'font.serif': ['Times New Roman', 'DejaVu Serif'],
    'font.size': 8,
    'axes.labelsize': 8,
    'xtick.labelsize': 7,
    'ytick.labelsize': 7,
    'legend.fontsize': 7,
})
```

若无 Times New Roman，用 DejaVu Serif 或 Computer Modern（LaTeX 风格）替代。

## 尺寸规范

| 类型 | 宽度 | 说明 |
|------|------|------|
| 单栏图 | 3.5 英寸（约 8.9cm） | 适合简单图，单列排版 |
| 双栏图 | 7.0 英寸（约 17.8cm） | 适合复杂图，跨双列排版 |
| 高度 | 自适应 | 一般 2.5-4.0 英寸，保持宽高比合理 |

matplotlib 设置：
```python
fig, ax = plt.subplots(figsize=(3.5, 2.5))  # 单栏
# 或
fig, ax = plt.subplots(figsize=(7.0, 3.0))  # 双栏
```

## 配色规范

### 标准配色方案

| 角色 | 颜色 | 色值 | 用途 |
|------|------|------|------|
| 本文方法 | 蓝 | `#2166AC` | 突出本文方法的数据系列 |
| Baseline | 红 | `#D6604D` | 对比基线 |
| 变体/消融 | 绿 | `#4DAC26` | 消融变体或辅助方法 |
| 参考/其他 | 灰 | `#999999` | 参考线、次要方法、背景 |

### 多系列扩展配色

当需要 5+ 个数据系列时，按顺序使用：
```python
COLORS = [
    '#2166AC',  # 蓝（本文）
    '#D6604D',  # 红（baseline）
    '#4DAC26',  # 绿（变体）
    '#999999',  # 灰（参考）
    '#B2182B',  # 深红
    '#2166AC',  # 蓝
    '#54278F',  # 紫
]
```

### 配色原则

1. **本文方法永远最醒目**：用蓝色 `#2166AC`，或加粗、加阴影
2. **Baseline 用对比色**：红色 `#D6604D`
3. **消融变体用中性色**：绿色或灰色
4. **避免高饱和度**：不用纯红 `#FF0000`、纯绿 `#00FF00`
5. **色盲友好**：避免仅靠红绿区分，加形状/线型辅助
6. **单色渐变**：热力图用 `Blues`、`Reds`、`YlOrRd`，不用彩虹色 `jet`

### 配色选择器

具体配色可参考 [HTML 颜色选择器](https://htmlcolorcodes.com/zh/yanse-xuanze-qi/)。
审美判断具有主观性，推荐结果仅供参考。

## 坐标轴规范

1. **去掉上轴和右轴**：
   ```python
   ax.spines['top'].set_visible(False)
   ax.spines['right'].set_visible(False)
   # 或在 rcParams 中全局设置
   ```

2. **网格线**：浅灰虚线，置于数据下方
   ```python
   ax.yaxis.grid(True, linestyle='--', alpha=0.3)
   ax.set_axisbelow(True)
   ```

3. **范围**：Y 轴范围不要从 0 开始（除非柱状图），留适当留白
   ```python
   ax.set_ylim(ymin - margin, ymax + margin)
   ```

4. **刻度**：疏密适中，数字简洁

## 误差棒与统计要素

| 要素 | 使用条件 | matplotlib |
|------|---------|------------|
| 误差棒 | 多次实验（≥3 seed）| `ax.errorbar(x, y, yerr=std)` 或 `yerr=` |
| 置信区域 | 训练曲线多 seed | `ax.fill_between(x, mean-std, mean+std, alpha=0.2)` |
| 显著性标记 | 对比实验 | `ax.annotate('**', ...)` 手动加星号 |
| 拟合曲线 | 散点图趋势 | `numpy.polyfit` + `ax.plot` |

**全文统一**：所有图的误差棒口径一致（均值±std 或 ±SEM），不能一张图用 std 一张用 SEM。

## 表格规范

1. **booktabs 风格**：无竖线，用 midrule 分组
2. **最优加粗**：按指标 ↑/↓ 加粗每列最优值
3. **次优下划线**：次优值下划线（可选）
4. **对齐**：数值右对齐，文本左对齐
5. **数字精度**：统一小数位数（通常 1-2 位）

模板允许时用 xcolor（table）给 Ours 行加浅色底。
```latex
\begin{table}[t]
\centering
\caption{...}
\label{tab:...}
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

## 输出格式

| 格式 | 用途 | 设置 |
|------|------|------|
| **SVG** | 矢量图，投稿首选 | `fig.savefig('fig.svg', format='svg')` |
| **PNG** | 预览，300dpi | `fig.savefig('fig.png', dpi=300)` |
| **PDF** | LaTeX 直接引用 | `fig.savefig('fig.pdf', format='pdf')` |

建议同时存 SVG + PNG。LaTeX 投稿可用 PDF。

```python
fig.savefig('figure.svg', format='svg', bbox_inches='tight')
fig.savefig('figure.png', format='png', dpi=300, bbox_inches='tight')
fig.savefig('figure.pdf', format='pdf', bbox_inches='tight')
```

## 图注规范

1. **第一句是结论**：图注不只是描述图的内容，第一句应点明这张图的结论
   - ✅ "Our method outperforms all baselines on three datasets."
   - ❌ "Comparison of methods on three datasets."

2. **自包含**：读者只看图注就能理解图（不需翻正文）
   - 解释每个缩写
   - 说明数据来源
   - 注明误差棒口径

3. **简洁**：不超过 3-4 句

## 架构图风格补充

架构图（AI 生成）的额外规范：

1. **扁平化矢量风格**：参考 DeepMind / OpenAI 论文
2. **纯白背景**：无纹理、无阴影
3. **淡色系**：柔和色调，深浅区分模块类型
4. **圆角矩形**：模块用圆角矩形，不用尖角
5. **箭头清晰**：数据流用箭头，可标注 shape（如 `[B, 256]`）
6. **英文标签**：模块名用英文，短而清晰
7. **禁止**：照片感、3D 阴影、杂乱线条、长句子
