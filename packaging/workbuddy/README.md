# 数据分析报告助手

面向 WorkBuddy 桌面端的行业数据分析专家，内置 [data-analysis-skills](skills/data-analysis-skills/SKILL.md)。上传 CSV、Excel（.xlsx / .xls）、JSON 或 TSV，可做经营复盘、探索性分析、A/B 实验评估与趋势分析。单项统计问题可以直接计算。完整报告交付单文件 HTML，包含核心发现、图表解读和数据处理记录。

在本机任务中授权数据所在目录，或直接在任务中添加附件。生成的 HTML 可在系统浏览器打开，交互图表和表格需要浏览器连接报告使用的 CDN。

| 用途 | Python 依赖 |
| --- | --- |
| CSV、TSV、JSON 的常规分析 | `pandas` |
| Excel | `pandas`，按文件格式选 `.xlsx` 的 `openpyxl` 或 `.xls` 的 `xlrd` |
| 统计检验、时间序列预测、机器学习 | 按任务选用 `scipy`、`statsmodels`、`scikit-learn` |
| 从报告 JSON 生成 HTML | Python 3 标准库 |

分析依赖安装在当前任务使用的 Python 环境中，按任务选择。依赖不可用时遵循技能的降级流程。
