# data-analysis-skills：把数据文件变成会讲故事的分析报告

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![版本 v0.19.0](https://img.shields.io/badge/release-v0.19.0-blue)](https://github.com/cabbage2000-lab/data-analysis-skills/releases/tag/v0.19.0)
![host](https://img.shields.io/badge/host-Claude%20Code%20%7C%20Codex%20%7C%20WorkBuddy-grey)

[English](README.md) | **简体中文**

把 CSV、Excel、JSON 或 TSV 文件交给 [Claude Code](https://claude.com/claude-code)、[Codex CLI](https://developers.openai.com/codex/cli) 或 WorkBuddy。这个 **Agent Skill** 可以按行业分析数据，生成一份**单文件 HTML 交互式报告**。只想算一个指标时，直接在对话里就能得到答案。

<picture>
  <source media="(max-width: 640px)" srcset="docs/images/workflow-mobile-zh-CN.svg">
  <img src="docs/images/workflow-zh-CN.svg" alt="用 sales.csv 做一季度经营复盘，交互式 HTML 报告显示 3 月收入比 1 月增长 40%。只问月均收入，对话中直接得到 6,000。">
</picture>

用这份[销售示例数据](examples/smoke/sales.csv)试试图中的两种问法。

想看完整报告，可以下载 [SaaS 经营分析示例](examples/sample_report.html)，用浏览器打开。报告使用 36 个月的模拟订阅数据，需联网从 CDN 加载图表库。

---

## 支持哪些智能体

| 宿主 | 用户级安装位置 | 验证到什么程度 |
|------|----------------|----------------|
| **Claude Code** | `~/.claude/skills/data-analysis-skills` | 英文版曾执行 T1–T14。v0.19.0 待完成 T1–T20 全量验收 |
| **Codex CLI** | `~/.codex/skills/data-analysis-skills` | v0.19.0 通过 `codex exec` 零售和制造业冒烟，范围见[跨宿主验收清单](docs/跨宿主验收清单.md) |
| **WorkBuddy** | `~/.workbuddy/skills/data-analysis-skills` | 已适配：安装路径已实测就位，**作者已在 WorkBuddy 实测可加载、可运行**；[跨宿主验收清单](docs/跨宿主验收清单.md)的 S1–S5 逐项核对尚未回填 |
| 其它同构工具 | 该工具自己的 skills 目录 | 只要读 `SKILL.md` + frontmatter + 子目录资源就能加载，未逐一实测 |

完整报告的五阶段流程、统计纪律和六段式结构适用于各宿主。交互会话按需确认缺少的信息，结构化工具不可用时用编号文本并等回复。信息齐备时直接分析。非交互会话缺少必要确认时，输出标准探索性数据分析（EDA），并写明假设。

## 它能帮你做什么

- 「这是我们二季度的订单数据，给我一份分析报告」→ 一份按零售视角组织的完整叙事报告：GMV、客单价、复购、退货，每张图配解读，结论先行
- 「帮我看看 A/B 实验里 B 方案是不是真的更好」→ 直接给出严谨的统计结论（p 值、置信区间、前提检查），不强迫你走完整报告流程
- 「分析下我账号这三个月的笔记数据」→ 按自媒体视角解读互动率、完播、涨粉效率
- 「这份预算执行表帮我做个经营分析」→ 按财务 FP&A 视角分析收入、毛利、费用率、预算达成

## 安装

下列三种方式**任选一种**，避免重复加载。安装完成后**新开一个会话**即可使用。

### 方式 A：把下面这段话粘给你的智能体（最省事，不用敲命令）

**装到 Claude Code** 👇

```text
帮我安装 data-analysis-skills 数据分析 skill：

1. 把 https://github.com/cabbage2000-lab/data-analysis-skills 克隆到一个临时目录
2. 确保 ~/.claude/skills/ 存在（没有就创建），把仓库里的
   skills/data-analysis-skills 整个目录复制进去
   - 复制的是这一个目录本身，不要把整个 skills/ 套进去
   - 同名目录直接覆盖，这就是更新
   - 该目录下其他来源的 skill 一个都别动，千万不要清空目录
   - 目录里的 assets/ industries/ references/ evals/ 必须一起带上，缺任何一个都会断链
3. 删掉临时目录
4. 告诉我装到了哪里
```

**装到 Codex** 👇

```text
帮我安装 data-analysis-skills 数据分析 skill：

1. 把 https://github.com/cabbage2000-lab/data-analysis-skills 克隆到一个临时目录
2. 确保 ~/.codex/skills/ 存在（没有就创建），把仓库里的
   skills/data-analysis-skills 整个目录复制进去
   - 复制的是这一个目录本身，不要把整个 skills/ 套进去
   - 同名目录直接覆盖，这就是更新
   - 该目录下其他来源的 skill 一个都别动，千万不要清空目录
   - 目录里的 assets/ industries/ references/ evals/ 必须一起带上，缺任何一个都会断链
3. 删掉临时目录
4. 告诉我装到了哪里
```

**装到 WorkBuddy** 👇

```text
帮我安装 data-analysis-skills 数据分析 skill：

1. 把 https://github.com/cabbage2000-lab/data-analysis-skills 克隆到一个临时目录
2. 确保 ~/.workbuddy/skills/ 存在（没有就创建），把仓库里的
   skills/data-analysis-skills 整个目录复制进去
   - 复制的是这一个目录本身，别把整个 skills/ 目录整体套进去——WorkBuddy 会按
     目录层级给技能命名，多套一层技能名就变成 skills:data-analysis-skills 了
   - 同名目录直接覆盖，这就是更新
   - 该目录下其他来源的 skill 一个都别动，千万不要清空目录
   - 目录里的 assets/ industries/ references/ evals/ 必须一起带上，缺任何一个都会断链
3. 删掉临时目录
4. 告诉我装到了哪里
```

WorkBuddy 还可以在「技能」面板里核对是否装上。

### 方式 B：插件市场一键安装（Claude Code / Codex）

本仓库自身就是插件市场，好处是能用一条命令更新。

Claude Code——在会话里依次执行：

```text
/plugin marketplace add cabbage2000-lab/data-analysis-skills
/plugin install data-analysis-skills@data-analysis-marketplace
```

更新用 `/plugin update data-analysis-skills`。

Codex——在终端里执行：

```bash
codex plugin marketplace add cabbage2000-lab/data-analysis-skills
codex plugin add data-analysis-skills@data-analysis-marketplace
```

在 WorkBuddy 直接安装技能用方式 A。需要在专家市场分发时，可以[下载「数据分析报告助手」专家包](https://github.com/cabbage2000-lab/data-analysis-skills/releases/download/v0.19.0/cabbage-lab-data-analysis-expert-v0.19.0.zip)，也可以[从源码构建](packaging/workbuddy/RELEASE.md)。

方式 A 与方式 B 装的是同一套 skill，**别两种都装**——会出现两份、触发时重复。插件形态只改变它在宿主里的显示方式，不改变分析行为。

### 方式 C：克隆仓库 + 同步脚本（想改 skill 的人用这个）

```bash
git clone https://github.com/cabbage2000-lab/data-analysis-skills.git
cd data-analysis-skills

# 一条命令装进本机检测到的每一个宿主：
#   Claude Code 总装；Codex 仅当 ~/.codex/ 存在；WorkBuddy 仅当 ~/.workbuddy/ 存在
bash sync-to-user.sh
```

用环境变量可以覆盖一个宿主的目标目录，其余宿主仍按默认规则同步。脚本用 `rsync --delete` 镜像指定技能目录，请把变量指向该技能目录本身：

```bash
DATA_ANALYSIS_CLAUDE_SKILL=/your/path/data-analysis-skills bash sync-to-user.sh
DATA_ANALYSIS_CODEX_SKILL=/your/path/data-analysis-skills bash sync-to-user.sh
DATA_ANALYSIS_WORKBUDDY_SKILL=/your/path/data-analysis-skills bash sync-to-user.sh
```

请填写以 `skills/data-analysis-skills` 结尾的完整路径。将项目根目录或共用的 `skills` 目录作为镜像目标会危及其他文件。脚本先检查所有目标，非空目录必须已安装此技能。指向当前源码的链接会跳过，其他符号链接请在其对应的源码目录中更新。

以后想升级，`git pull` 后再跑一遍同一命令即可。

> **三个宿主的 skills 目录互不读取**——Codex 与 WorkBuddy 都不读 `~/.claude/skills/`，Claude Code 也不读 `~/.codex/skills/`。几个都用就各装一份。装错位置的表现是「skill 完全不出现，且没有任何报错」。
>
> **只想在单个项目里用？** 把用户级路径换成项目根目录下的项目级目录：Claude Code 用 `.claude/skills/`，Codex 用 `.agents/skills/`，**WorkBuddy 用 `.codebuddy/skills/`**——注意不是 `.workbuddy/`：它的用户级目录叫 `~/.workbuddy/`，项目级目录却沿用底层 CodeBuddy 内核的 `.codebuddy/`，这一处不对称写错了 skill 就一个都不出现。

## 怎么用

1. **给数据，说需求。** 在你的智能体里提供数据文件并表达分析诉求，例如：

   ```
   帮我分析这份销售数据：retail_orders.csv，给我一份报告
   ```

   不用背 skill 名字，说人话就会被匹配到；也可以显式点名 `data-analysis-skills`，两种等价。

2. **按需确认信息。** 行业、目标、受众、数据口径及适用的多源策略已明确时，直接分析。交互会话有未确认项时会提问并等待回复。多源输入先列出所有数据源，融合前确认关系策略和所需关联键。

3. **拿报告。** 它会依次完成数据理解 → 清洗 → 指标计算 → 分析 → 报告生成，最终交付一个 HTML 文件，用浏览器打开即可。

> **只想问个小问题？** 「帮我算下这两列的相关性」「B 组转化率显著更高吗」这类单点问题不会被强行拉去走完整流程——它会直接计算、直接回答，但统计上同样严谨。

## 你会得到一份什么样的报告

- **单个 HTML 文件**：双击打开、图表可交互（缩放、悬浮提示），可以直接发给同事（对方打开同样需要联网）
- **固定六段式、结论先行**：核心发现（3–5 条）→ 分析背景与目标 → 数据概况 → 深入分析（按行业主题分节）→ 结论与建议 → 附录·数据处理说明
- **每张图配一段解读**：图说明什么、意味着什么，而不是把图扔给你自己看
- **处理过程可追溯**：缺失值怎么处理的、异常值删没删，每个决策都记录在附录里
- **报告支持中文和英文**：中文提问得到中文报告。英文提问且数据为英文时，报告内容与界面均为英文

## 支持的行业与分析方法

技能会根据分析目标和每行数据代表的业务对象，从 13 个专业模板中选择一个。同一家工厂分析班次效率时用制造业模板，分析配送签收时用物流模板，看部门预算时用企业财务模板。

| 行业 | 适用场景 | 报告会关注什么 |
|------|----------|----------------|
| 零售 / 电商 | 电商平台、线上店铺、线下/全渠道零售 | GMV、客单价、复购率、退货率、品类结构 |
| 互联网 / SaaS | 订阅制软件、互联网产品、会员制服务 | MRR/ARR、留存、流失率、净收入留存 |
| 自媒体 / 内容创作 | 小红书、抖音、B站、公众号等账号运营 | 互动率、完播率、粉丝净增、涨粉效率 |
| 企业财务 / FP&A | 损益、费用、预算、现金流分析 | 收入增长、毛利率、费用率、预算达成 |
| 基金 | 基金产品的业绩与运营数据 | 净值收益、最大回撤、规模申赎、持有人结构 |
| 股票行情 | 个股与多股历史行情 | 复权涨跌幅、同期比较、回撤、量价和估值 |
| 金融 / 量化 | 组合持仓、策略回测或贷款快照 | 组合贡献、基准收益差与风险，或信贷逾期笔数与余额占比 |
| 制造业 | 工单、班次、设备停机与质检 | 设备综合效率（OEE）、良品率、时间损失、成本与交付 |
| 物流 / 供应链 | 运单轨迹、仓储与配送履约 | 到期准时率、逾期未签、配送时长与单均成本 |
| 医疗运营 | 医疗机构的门诊、住院数据 | 就诊人次、病床使用率、住院日和费用，仅限运营分析 |
| 房地产 | 房企项目销售与市场行情数据 | 签约去化、回款、市场量价趋势 |
| 建筑 | 建筑施工企业生产经营数据 | 项目产值进度、人材机成本、合同承接与回款 |
| 教育 / 培训 | 培训机构、在线教育平台 | 招生报名、续费留存、出勤完课、渠道获客 |
| 其他行业 | 以上都不沾边时自动走通用视角 | 规模、趋势、结构、分布，不硬套别的行业指标 |

遇到 A/B 测试、时间序列预测、因果推断、机器学习这类专门方法时，它会按需启用对应的方法模块，不需要你额外指定。多数据集输入（Excel 多 sheet、一次给多个文件、多结构 JSON）会先枚举全部数据源、和你确认关联策略，**绝不静默只读第一个 sheet**。

## 为什么结论值得信

这个 skill 带着「职业操守」工作，宁可少说，不会乱说：

- **不杜撰行业基准**。除非你提供基准数据或明确授权联网检索，否则它只做你数据内部的对比，绝不凭「记忆」报一个行业平均值。
- **相关 ≠ 因果**。没有经过因果方法验证，它不会说「A 带动了 B」，还会主动指出可能的混杂因素。
- **小样本不硬下结论**。样本不够时它会直说结论可信度有限——即使你说「老板今天就要结论」。
- **数据质量太差时先给诊断**。它会告诉你数据缺了什么、问题在哪、怎么补，而不是硬编一份看起来很完整的分析。

## 它不做什么

- 不搭建实时看板 / Dashboard 应用（产出是静态的单文件报告）
- 不做网页爬虫、不替你抓数据
- 不直连数据库——请先把数据导出成 CSV / Excel 等文件

## 常见问题

**装完了但它没反应？**
先确认三件事：① 装的位置是**你正在用的那个宿主**的 skills 目录（三家互不读取）；② 装的是 `data-analysis-skills` 这个目录本身，而不是外面套了一层 `skills/`；③ 装完**新开了一个会话**。WorkBuddy 可以在「技能」面板里直接看有没有。

**报告打开是空白的 / 图表不显示？**
图表库通过 CDN 加载。主备源都失败时，图表位置会显示提示，正文与表格仍可读。检查网络后重新打开报告。

**想要 PDF 或静态图片版本？**
明确提出即可（如「给我静态图」「导出 PDF」），它会改用静态图方案；报告右上角也有「导出 PDF」按钮。

**需要自己装 Python 环境或依赖包吗？**
分析在你的智能体里本地用 Python 执行，缺少 pandas 等依赖时它会自动尝试安装，安装失败也有降级方案，一般不需要你操心。

**它问我行业和目标，能跳过吗？**
明确行业、分析目标、受众、数据口径和适用的多源策略后，完整报告即可直通。只问一个明确的统计问题时会直接计算。

## 仓库结构

[架构图](docs/architecture.md)串起安装、数据分析和浏览器渲染。

```
skills/data-analysis-skills/      # 交付物本体（装到宿主里的就是这个目录）
  SKILL.md                       #   核心层：五阶段流程、门禁、统计纪律
  assets/report_template.html    #   单文件 HTML 报告模板（头部注释是数据契约）
  scripts/render_report.py       #   将报告 JSON 写入模板
  industries/                    #   13 个专业模板和 1 个通用模板
  references/                    #   方法模块 6 个（按需加载）
  evals/evals.json               #   评估场景定义（T1–T20）
examples/sample_report.html      # 示例产出：报告长什么样
.claude-plugin/ .codex-plugin/ .agents/   # 插件市场清单（方式 B 用）
sync-to-user.sh                  # 三宿主同步脚本（方式 C 用）
scripts/                         # 公开冒烟检查、评估输入准备
docs/                            # 架构、版本号规划、跨宿主验收清单
CHANGELOG.md                     # 版本变更记录
```

从仓库根目录运行 `python3 -B scripts/smoke_test.py` 检查报告生成和公开示例。用 `python3 -B scripts/prepare_evals.py --data-dir examples/smoke --id 17` 可展开制造业评估提示词。[跨宿主验收清单](docs/跨宿主验收清单.md)列出了 T15–T20 的公开合成数据和手工场景。完整 eval 数据和各轮记录保存在维护工作区。

## 许可协议

本项目以 [MIT 协议](LICENSE) 开源 © 2026 cabbage2000-lab。
