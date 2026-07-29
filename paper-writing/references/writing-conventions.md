# 通用写作规范

> 适用于所有章节。来自 ResearchPilot 通用写作约束 + 反 AI 痕迹补充。

## 写作前准备

每次写作前必须完成：

1. **读取已有手稿**（若存在）：理解已写内容的结构、论点、术语
2. **提取核心信息**：从用户输入中确认
   - 解决的技术问题
   - 核心方法/pipeline
   - 主要贡献（3-5 条）
   - 关键实验数字
3. **确认写作思路**：展示本章规划，用户确认后再写

## 全局写作规范

### 1. 术语
- 首次出现写"全称 (ABBR)"，后续用缩写
- 全文缩写定义不重复
- 术语全文一致，不中途换词

### 2. 段落
- 每段只传达**一个核心信息**
- 段首句概括全段，读者只读段首句就能跟上逻辑
- 段落间用逻辑连接词推进，不用 bullet 代替论证

### 3. 数据
- 所有数字从用户输入取得
- 禁止捏造或估计
- 用户未提供的标 `[待补充：需要 X]`

### 4. Claim 支撑
- 每个主要论断必须有实验数据或文献支撑
- 无支撑的 claim 标 `[待补充：需要实验/引用支撑]`

### 5. 图表引用
- 图用 "Fig. N"，表用 "Table N"
- 全文统一格式
- 首次引用时给出图表的核心结论

### 6. 引用
- 用户提供的直接用
- 需补充的经 web_search 核验
- 无法确认标 `[待核实]`
- 不捏造引用
- 引用格式：

**Markdown**:
```markdown
[N] Author. "Title." *Venue*, Year.
> 核心工作：{一句话}
> 引用原因：{在哪个位置引用，为什么}
```

**LaTeX .bib**:
```bibtex
% [核心工作] {一句话}
% [引用原因] {位置}：{为什么}
@article{key, ...}
```

## 句式规范（反 AI 痕迹）

### 应该用
- 主动语态为主："We encode the input..." 而非 "The input is encoded..."
- 动词推进句子："Contrastive learning improves..." 而非 "It is worth noting that contrastive learning..."
- 具体数字替代修饰词："outperforms by 3.2%" 而非 "significantly outperforms"
- 简短直接的句子：一句一个信息

### 不应该用
- ❌ "It is worth noting that..." / "It should be noted that..."
- ❌ "not only... but also..."（除非真的需要强调双重性）
- ❌ "plays a crucial role" / "is of great importance"
- ❌ "in recent years" / "in the era of"（空洞时间感）
- ❌ "has attracted increasing attention" / "has gained popularity"
- ❌ 句中 "therefore" / "moreover" / "furthermore"（放句首或换句）
- ❌ 过多分号和破折号（每页 ≤ 1-2 次）
- ❌ "novel" / "significant" / "comprehensive" / "robust" / "elegant"（除非有证据）

## 贡献列表规范

- 每条只陈述**事实**，不用主观词
- 每条对应 Experiments 中的某个实验
- 通常 3-5 条
- 格式：动词开头

**反面**：
> - A novel framework for...
> - Significant improvements over...
> - Comprehensive experiments...

**正面**：
> - A conflict-aware aggregation module that reduces error rate by 12% on contradictory evidence.
> - A training strategy that requires 3x less data than the baseline.
> - Evaluation on 5 benchmarks showing consistent gains across 3 model architectures.

## 版本管理

写之前备份手稿：
```bash
cp paper.md paper_{mm-dd_hh-mm}.md
# 或
cp paper.tex paper_{mm-dd_hh-mm}.tex
```

写完后在文件头追加修改记录：
```markdown
<!--
修改时间：{mm-dd_hh-mm}
修改内容：{写了/改了哪个章节}
-->
```
