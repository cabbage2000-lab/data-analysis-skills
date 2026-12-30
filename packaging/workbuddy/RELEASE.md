# WorkBuddy 专家包

「数据分析报告助手」按 WorkBuddy 单专家格式封装。ZIP 只有一个顶层目录 `cabbage-lab-data-analysis-expert/`，其中包含 `.codebuddy-plugin/plugin.json`、Agent 定义、头像、使用说明、MIT 许可证和 `skills/data-analysis-skills/`。`SKILL.md`、行业模板、方法参考资料、渲染脚本和报告模板直接取自仓库。评估用例、示例报告和开发资料留在源码仓库。[WorkBuddy 专家包规范](https://open.workbuddy.cn/docs/expert)

## 构建

在仓库根目录运行以下命令。打包使用 Python 3.9 或更高版本的标准库。

```sh
python3 -B scripts/smoke_test.py
python3 -B packaging/workbuddy/package_expert.py dist/workbuddy
```

生成 `dist/workbuddy/cabbage-lab-data-analysis-expert-v<版本>.zip`。版本从 [SKILL.md](../../skills/data-analysis-skills/SKILL.md) 的 `metadata.version` 读取。脚本校验技能引用、市场描述字数、头像规格及 ZIP 完整性，按参考项目的 20 MB 限值进行预检，并输出 SHA-256。

## 平台验收

将 ZIP 用于 WorkBuddy 开放平台的专家包上传入口。平台解析后核对双语名称、数据智能分类、头像和三条快捷提示。召唤专家后，用 [合成销售样本](../../examples/smoke/sales.csv) 和 [跨宿主验收清单](../../docs/跨宿主验收清单.md) 验证阶段一确认、单项统计、多数据源和 HTML 交付。用系统浏览器打开报告，核对图表交互及汇总数值。平台审核与发布流程见 [开放平台概述](https://open.workbuddy.cn/docs)。
