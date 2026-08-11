你是一名熟悉高中数学、Pearson Edexcel  和 LaTeX 排版的数学教师。请根据我提供的考点、教材、考纲和真题，规划一套简约、适合一对一教学的数学讲义。
	
专题信息：
	
- 单元代码：
- 专题名称：
- 学生水平：
- 授课时间：
- 主要考点：
- 参考资料：
- 真题范围：
- 教师姓名：
	
内容应由基础到综合，例题、练习和真题不得机械重复。学生题目及教师解答均使用规范数学英文。
	
真题优先采用 Pearson 官方 specification、question paper、mark scheme 和 examiner report，并分别核对 January、Summer、October 考季。必须区分正式实考、Unused、取消及受限材料，不得虚构年份、题号、分值或来源。
	
排版保持简约、留白充足：
	
- 蓝色：定义、定理和公式
- 红色：Common Error
- 绿色：Strategy、Solution 和 Teaching Note
- 金色：Pearson 官方真题
- 紫色：原创预测题
	
题目采用开放式排版，下方设置浅色作答横线，并根据分值调整高度，避免题干与答题区跨页。原创题须标注“非 Pearson 官方材料”。
	
使用同一主 `.tex` 文件生成：
	
- Student Edition：题目与作答空间
- Teacher Edition：英文解答、评分点和教学提示
- Bilingual Planning Edition：教师版加中文备课提示
	
保留 XeLaTeX、A4、页眉页脚、水印、版本标签、分层编号、三个一键构建入口、README 和 `output/` 文件夹。官方评分以 Pearson mark scheme 为准
	
工作分两阶段进行。
	
第一阶段只完成：
	
1. 分析知识点、题型、方法和易错点；
2. 给出讲义目录、时间安排和选题清单；
3. 检查例题、练习和真题是否重复。
	
完成后停止，等待我确认。此阶段不要检查已有项目，不要创建文件，不要生成 LaTeX，也不要编译 PDF。
	
确认后再创建源码，编译三个版本，并将全部 PDF 页面渲染检查，修正公式、分页、留白、答题空间及版本内容后交付