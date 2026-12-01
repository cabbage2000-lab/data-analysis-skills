# 示例产出

`sample_report.html` —— 这个 skill 交付的报告长什么样，看这一份就够了。

- **内容**：一份真实生成的 SaaS 经营分析报告（36 个月订阅数据：MRR 增长引擎拆解、留存与流失、试用转化漏斗、收入质量），数据由 `generate_test_data.py` 以固定种子 42 生成，不含任何真实客户数据。
- **形态**：单个 HTML 文件，用浏览器直接打开。**需联网**——ECharts / Tailwind / Grid.js 经 CDN 引入（固定版本，选国内可达源）。
- **模板**：用[当前报告模板](../skills/data-analysis-skills/assets/report_template.html)渲染。包含六段式内容、图表解读、处理说明和浏览器打印入口。

从仓库根目录运行以下命令。它们复用示例内嵌的数据重建 HTML，并核对示例与模板同步。重建旧报告时，旧图表中的 `NaN` 和无穷值会作为缺失点写成 JSON 的 `null`。

```bash
python3 -B skills/data-analysis-skills/scripts/render_report.py --from-report examples/sample_report.html examples/sample_report.html
python3 -B scripts/smoke_test.py
```
