# 搜索调研与参考匹配流程

## 搜索来源（按优先级使用）

### 来源 1 — PaperGallery 绘图搜索引擎

**地址**：https://longhz140516.github.io/PaperGallery/images/pipeline/

这是专门收录论文图的搜索引擎。使用方式：

1. 根据用户需求提取搜索关键词（英文）
2. 用 `web_fetch` 抓取搜索结果页面
3. 从结果中筛选与用户需求最匹配的图

关键词提取策略：
- 架构图：`{方法类型} architecture` / `{方法类型} pipeline` / `{方法类型} framework`
  - 例：`transformer architecture` / `diffusion model pipeline` / `retrieval augmented generation framework`
- 实验图：`{图表类型} {领域}` / `{分析类型} comparison`
  - 例：`ablation study bar chart` / `training loss curve` / `pareto frontier comparison`

若 PaperGallery 搜索无结果，尝试更宽泛的关键词或换来源。

### 来源 1b — [TopConf Gallery](https://topconf-paper-figure-gallery.cn/)（[仓库](https://github.com/qwdwqfwq/topconf-paper-figure-gallery)）

Teaser、图形摘要和方法总览优先查此库。按会议、年份、关键词筛选，附原论文和参考图链接，说明可借鉴的构图或配色。

### 来源 2 — 优秀论文绘图合集

**ACL 2025 优秀绘图**：https://github.com/Mondrian-He/awesome-acl-2025-artist?tab=readme-ov-file
**EMNLP 2025 优秀绘图**：https://github.com/Mondrian-He/awesome-emnlp-2025-artist

使用方式：
1. 用 `web_fetch` 抓取仓库 README
2. 浏览其中的论文图分类
3. 找到与用户需求同类型的图，提取链接

这些合集按论文分类，适合找"某一类方法的标准画法"。

### 来源 3 — web_search 通用搜索

当上述来源不够时，用 `web_search` 搜索：

- `{图表类型} best practices academic paper`
- `{方法类型} figure {会议名} {年份}`
- `matplotlib {图表类型} example academic`
- `how to draw {图表类型} for paper`

## 搜索流程

### 2.1 关键词提取

从用户需求中提取搜索关键词：

```
用户需求："{原始描述}"

提取的搜索关键词：
| # | 关键词（英文） | 目标来源 | 预期匹配 |
|---|--------------|---------|---------|
| 1 | {keyword} | PaperGallery | {期望找到什么} |
| 2 | {keyword} | awesome-acl | {...} |
| 3 | {keyword} | web_search | {...} |
```

### 2.2 执行搜索

并行搜索多个来源（使用 web_fetch 和 web_search）。

对每个来源：
1. 抓取结果页面
2. 提取图链接和描述
3. 初筛：去掉明显不相关的

### 2.3 筛选与排序

从所有搜索结果中筛选 Top 3-5 个最佳匹配。筛选标准：

| 标准 | 说明 |
|------|------|
| **相关性** | 参考图的内容/类型是否匹配用户需求 |
| **质量** | 图本身是否达到顶会水准（布局清晰、配色专业、信息密度适中）|
| **可借鉴性** | 用户能从这张图学到什么具体的东西（布局/配色/表达方式）|
| **可获得性** | 链接是否可访问 |

### 2.4 输出参考推荐

```
根据你的需求，我搜索到以下参考图：

### 最佳匹配
| # | 参考图描述 | 来源 | 链接 | 参考价值 |
|---|---------|------|------|---------|
| 1 | {一句话：这张图画了什么} | {来源} | {URL} | {具体可借鉴的点——布局/配色/表达} |
| 2 | ... | ... | ... | ... |
| 3 | ... | ... | ... | ... |

### 可借鉴的设计要点
1. **{要点}**：{从参考图中提炼——例"左到右的数据流布局，模块用圆角矩形，箭头标注数据 shape"}
2. **{要点}**：{...}
3. **{要点}**：{...}

### 建议的绘图方向
基于参考分析，建议你的图采用：
- 布局：{左到右 / 上到下 / 环形 / ...}
- 配色：{主色调 + 辅助色}
- 核心表达：{这张图要突出什么}

确认参考方向后，我开始绘图。或想看更多某一类的参考？
```

## 搜索失败处理

若所有来源都无满意结果：
1. 告知用户搜索结果有限
2. 基于通用学术绘图经验给出建议
3. 标注 `⚠️ [未找到直接参考，以下为通用建议]`
4. 仍可进入绘图步骤，但提示用户参考方向基于经验而非具体案例
