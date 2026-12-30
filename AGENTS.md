# data-analysis-skills 项目指引

仓库级开发约定统一维护在本文件。项目交付面向 Claude Code、Codex CLI 和 WorkBuddy 的数据分析技能，安装、分析、生成报告和专家打包的关系见[架构图](docs/architecture.md)。

Before coding or reviewing changes, read and follow the [Coding Standards](docs/coding-standards.md).

## 修改入口

- [SKILL.md](skills/data-analysis-skills/SKILL.md) 管理任务分流、五阶段流程、阶段一确认条件和统计纪律。单项统计问题可以直接回答，两条路径遵守相同的统计纪律。
- [行业模板](skills/data-analysis-skills/industries/)只调整分析重点和叙事。新增模板时在 `SKILL.md` 的「按需加载」表中注册，保留 `general.md` 兜底。具体方法和可视化规则放入[参考资料](skills/data-analysis-skills/references/)。
- [报告模板](skills/data-analysis-skills/assets/report_template.html)头部定义数据契约，正文定义六段式结构和交互。[渲染脚本](skills/data-analysis-skills/scripts/render_report.py)负责序列化并写入单文件 HTML。
- 安装和使用方式变化时同步更新英文 [README.md](README.md) 和中文 [README.zh-CN.md](README.zh-CN.md)。

## 修改技能行为

1. 在维护者工作区，先对照 `requirements/` 下的需求文档，以正文版本为准。需求变更同步记录到附录，新增行业时更新第 11 节。内部需求、设计稿和评估工作区按 `.gitignore` 保留在本地。
2. 使用 `skill-creator` 做对照评估。先在不加载技能时复现问题，再修改指令，加载技能重跑同一场景。按需求第 13 节维护[评估用例](skills/data-analysis-skills/evals/evals.json)。修改 `description` 时另测触发准确率。
3. `description` 只写触发条件与适用边界。技能正文、行业模板和方法说明使用中文。保留资源路径、JSON 字段名、代码和通用行业缩写。
4. 任务清单和结构化提问工具均为可选增强。没有对应工具时使用纯文本，仍需遵守阶段一确认和等待规则。非交互模式按 `SKILL.md` 的降级条件处理。

## 修改报告

- 保留唯一的 `__REPORT_DATA_JSON__` 占位符。ECharts 的 `option` 使用纯 JSON，格式化使用字符串模板。修改数据结构时同步更新模板头部契约和相关断言。
- 锁定 ECharts、Grid.js、Tailwind 及 typography 插件版本。换源或升级前实测可达性，并验证主源失败、全部来源不可用时的图表提示和静态表格。
- 模板改动后按[示例重建说明](examples/README.md)重新生成 `examples/sample_report.html`。维护者本地有 `skills/data-analysis-workspace/` 时，同时运行其中的 `validate_template.py`，按需用 `check_report_html.py` 检查评估报告。

## 验证

在仓库根目录按改动范围运行。安装回归依赖 Bash 和 rsync，模板交互测试使用 Node.js。

```bash
python3 -B scripts/smoke_test.py
python3 -B -m unittest discover -s tests -v
node --test tests/report.test.cjs
```

- 用 `python3 -B scripts/smoke_test.py --report <报告路径>` 检查生成的 HTML。用 `python3 -B scripts/prepare_evals.py --data-dir <数据目录>` 展开评估提示词。
- 本地评估工作区仅在调整样本时用 `generate_test_data.py` 重新生成测试数据。按轮次保存加载和未加载技能的评估结果。
- 按[跨宿主验收清单](docs/跨宿主验收清单.md)在实际宿主重放适用的 S1–S8 和 T1–T14，记录技能版本、宿主版本、会话模式和观察结果。区分本地检查与实际会话验收，旧版基线只代表当时受测的版本。

## 同步与发布

- 以仓库中的 `skills/data-analysis-skills/` 为修改源。需要更新本机安装时运行 `bash sync-to-user.sh`，随后新开会话。脚本使用 `rsync --delete`，覆盖路径必须指向单个技能目录。测试使用临时 `HOME`。
- 项目级安装目录分别为 Claude Code 的 `.claude/skills/`、Codex 的 `.agents/skills/` 和 WorkBuddy 的 `.codebuddy/skills/`。WorkBuddy 用户级目录是 `~/.workbuddy/skills/`。
- 发版前按[版本说明](docs/versioning.md)对齐技能的 `metadata.version` 与三份插件清单。WorkBuddy 专家包单独构建，技能或专家配置更新后按[构建与验收说明](packaging/workbuddy/RELEASE.md)重建并验证 ZIP。
