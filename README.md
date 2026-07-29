# myskills

科研全流程 skill 集合，覆盖论文阅读、评审、研究构思、实验设计、编码、绘图、写作。

## Skill 列表

| Skill | 位置 | 一句话介绍 |
|-------|------|-----------|
| paper-reading | `Read_SKILL.md` | 三层深度阅读顶会论文（技术流利度→第一性原理→文献树定位） |
| paper-review | `Review_SKILL.md` | 顶会 senior reviewer 视角审稿，13 轴审计 + Vibe Writing 检测 |
| research-pilot | `Auto-research/` | 基于上传资料的研究构思：阅读→分析→构思 idea→双视角验证→核心实验设计 |
| experiment-design | `Experiment_SKILL.md` | 把 idea 变成严谨实验方案：五层规格、claim-实验矩阵、消融计划、公平复现 |
| code-skill | `code-skill/` | 三模式编码助手（理解项目/功能开发/改进维护），单工作日志 + 审批门 |
| paper-plotting | `paper-plotting/` | 论文绘图：搜索调研→匹配参考链接→完成绘图（架构图 AI 生成 + 实验图 Python 代码） |
| paper-writing | `paper-writing/` | 英文论文写作：接收思路结果按章节展开，写作过程实时消除 AI 痕迹 |

## 简略说明

### paper-reading
单文件。三层阅读：第一层技术流利度（符号表+逐模块机制），第二层第一性原理拆解（Motivation/Novelty/Methods/Experiments/Downsides/Thinking 六模块），第三层文献树定位（分支更新+failure case 假设）。支持速读/精读/复现级/对比/批判五种模式。

### paper-review
单文件。扮演顶会 senior reviewer，默认拒绝立场。13 个审计轴覆盖选题、insight、novelty、方法、理论、实验、统计、图表、写作、定位、伦理、AI 痕迹检测、论文类型加权。产出结构化审稿报告含 1-5 分评分和 rebuttal 预测。

### research-pilot
多文件（`Auto-research/`）。接收用户上传的论文/笔记/代码，五阶段流水线：深度阅读→机会分析（gap/failure mode/洞察）→构思 idea（4 种思维框架收敛到 1 个）→双视角验证（作者加固+审稿人攻击+rebuttal 预判）→核心实验设计（最小证伪实验+oracle/boundary 测试）。产物为 `research-pilot-report.md`。

### experiment-design
单文件。四种模式：实验设计/Baseline 复现/实验调试/完整周期。核心是 claim-实验矩阵（每个 claim 映射到排除替代解释的受控实验）+ 五层实现规格（任务/数据/模型/学习/推理）+ 消融计划（隔离每个模块真实贡献）+ 公平复现协议（统一指标+对齐数据加载）。实验不 work 时通过 good/bad case 分析和第一性原理推理调试。

### code-skill
多文件（`code-skill/`）。三模式：Mode A 只读理解项目（架构图/数据流/模块职责）、Mode B 完整功能开发（PRD→脚手架→模块化→测试）、Mode C 最小修改改进（根因分析+兼容性检查）。每次任务产出单一 `WORKLOG.md`，审批门控制，不散落 meta 文件。三个模板按需加载。

### paper-plotting
多文件（`paper-plotting/`）。三步工作流：需求摄入→搜索调研（PaperGallery 搜索引擎 + ACL/EMNLP 优秀绘图库 + web_search）→完成绘图。架构图生成 AI prompt（中英文两版），实验图生成可运行 Python 代码（4 类模板）。内置 19 种图表推荐库、配色风格规范、图/表标题生成。

### paper-writing
多文件（`paper-writing/`）。接收研究思路/方法/实验结果，按章节展开为英文论文。核心差异化：写作过程中实时消除 AI 痕迹（10 个 Vibe Writing 信号作为硬约束，不是写完再查）。写作框架来自彭思达/Master-cai：Introduction 五部分结构、Method 三要素顺序、Experiments 三核心问题。覆盖 Abstract/Introduction/Method/Experiments/Related Works/Conclusion 全章节。

## 典型工作流

```
阅读论文 (paper-reading) → 评审/批判 (paper-review)
    → 构思研究 (research-pilot) → 设计实验 (experiment-design)
    → 编码实现 (code-skill) → 绘图 (paper-plotting) → 写论文 (paper-writing)
```
