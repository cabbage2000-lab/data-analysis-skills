# data-analysis-skills：把数据文件变成会讲故事的分析报告

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
![status](https://img.shields.io/badge/status-v0.18-blue)
![host](https://img.shields.io/badge/host-Claude%20Code%20%7C%20Codex%20%7C%20WorkBuddy-grey)

[English](README.md) | **简体中文**

这是一个用于数据分析的 **Agent Skill**——同一套包能装进 [Claude Code](https://claude.com/claude-code)、[Codex CLI](https://developers.openai.com/codex/cli)、WorkBuddy 等多种编程智能体，不绑定单一工具。把数据文件（CSV / Excel / JSON / TSV）丢给它，说一句「帮我分析」，它会像一位懂你行业的数据分析师那样工作：先和你确认业务背景，再完成清洗与分析，最后交付一份**单文件 HTML 交互式报告**——不是孤立的图表和数字，而是有洞察、有结论、能直接拿去汇报的数据故事。

**先看效果**：用浏览器打开 [`examples/sample_report.html`](examples/sample_report.html)——一份真实生成的 SaaS 经营分析报告（36 个月订阅数据，测试数据非真实客户）。需联网，图表库经 CDN 加载。

---

## 支持哪些智能体

| 宿主 | 用户级安装位置 | 验证到什么程度 |
|------|----------------|----------------|
| **Claude Code** | `~/.claude/skills/data-analysis-skills` | 英文版曾执行 T1–T14。v0.18.3 中文版尚未重跑全量 eval |
| **Codex CLI** | `~/.codex/skills/data-analysis-skills` | v0.9 跑过交互式和 `codex exec` 冒烟。当前版行为见[跨宿主验收清单](docs/跨宿主验收清单.md) |
| **WorkBuddy** | `~/.workbuddy/skills/data-analysis-skills` | 已适配：安装路径已实测就位，**作者已在 WorkBuddy 实测可加载、可运行**；[跨宿主验收清单](docs/跨宿主验收清单.md)的 S1–S5 逐项核对尚未回填 |
| 其它同构工具 | 该工具自己的 skills 目录 | 只要读 `SKILL.md` + frontmatter + 子目录资源就能加载，未逐一实测 |

完整报告的五阶段流程、统计纪律和六段式结构适用于各宿主。交互会话按需确认缺少的信息，结构化工具不可用时用编号文本并等回复。信息齐备时直接分析。非交互会话缺少必要确认时，输出标准探索性数据分析（EDA），并写明假设。

## 它能帮你做什么

- 「这是我们二季度的订单数据，给我一份分析报告」→ 一份按零售视角组织的完整叙事报告：GMV、客单价、复购、退货，每张图配解读，结论先行
- 「帮我看看 A/B 实验里 B 方案是不是真的更好」→ 直接给出严谨的统计结论（p 值、置信区间、前提检查），不强迫你走完整报告流程
- 「分析下我账号这三个月的笔记数据」→ 按自媒体视角解读互动率、完播、涨粉效率
- 「这份预算执行表帮我做个经营分析」→ 按财务 FP&A 视角分析收入、毛利、费用率、预算达成

## 安装

四种装法任选其一。**装完要新开一个会话**才会加载——已经开着的会话看不到新 skill。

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

在 WorkBuddy 直接安装技能用方式 A。需要在专家市场分发时，按 [WorkBuddy 专家包构建说明](packaging/workbuddy/RELEASE.md) 生成「数据分析报告助手」ZIP。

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

以后想升级，`git pull` 后再跑一遍同一命令即可。

> **三个宿主的 skills 目录互不读取**——Codex 与 WorkBuddy 都不读 `~/.claude/skills/`，Claude Code 也不读 `~/.codex/skills/`。几个都用就各装一份。装错位置的表现是「skill 完全不出现，且没有任何报错」。
>
> **只想在单个项目里用？** 把用户级路径换成项目根目录下的项目级目录：Claude Code 用 `.claude/skills/`，Codex 用 `.agents/skills/`，**WorkBuddy 用 `.codebuddy/skills/`**——注意不是 `.workbuddy/`：它的用户级目录叫 `~/.workbuddy/`，项目级目录却沿用底层 CodeBuddy 内核的 `.codebuddy/`，这一处不对称写错了 skill 就一个都不出现。

### 方式 D：从 SkillHub 安装或升级

[SkillHub](https://skillhub.cn) 上的包名是 `@user_6733bad6/data-analysis-skills`。保留 `--namespace user_6733bad6` 以选中这个包。下例安装到 Claude Code，需要 `skillhub` 和 `rsync`。装到其他宿主时，按上面的安装位置替换 `skills_dir`。

```bash
(
  set -eu
  skills_dir="$HOME/.claude/skills"
  dest="$skills_dir/data-analysis-skills"
  stage="$(mktemp -d)"
  trap 'rm -rf "$stage"' EXIT

  skillhub install data-analysis-skills --namespace user_6733bad6 --dir "$stage"
  package="$stage/@user_6733bad6/data-analysis-skills"
  if [ ! -f "$package/SKILL.md" ] || [ ! -f "$package/assets/report_template.html" ] || [ -L "$dest" ]; then
    printf '%s\n' "Incomplete SkillHub package or symlink destination: $dest" >&2
    exit 1
  fi

  mkdir -p "$dest"
  rsync -a --checksum --delete "$package/" "$dest/"
)
```

升级时重跑同一段。下载先落到临时目录，再同步到宿主可发现的技能目录。同步会清理该技能目录内已从新版移除的文件，已有的符号链接安装请通过其指向的源码更新。

四种方式装的是同一套 skill，**只挑一种**，避免重复加载。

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

| 行业 | 适用场景 | 报告会关注什么 |
|------|----------|----------------|
| 零售 / 电商 | 电商平台、线上店铺、线下/全渠道零售 | GMV、客单价、复购率、退货率、品类结构 |
| 互联网 / SaaS | 订阅制软件、互联网产品、会员制服务 | MRR/ARR、留存、流失率、净收入留存 |
| 自媒体 / 内容创作 | 小红书、抖音、B站、公众号等账号运营 | 互动率、完播率、粉丝净增、涨粉效率 |
| 企业财务 / FP&A | 损益、费用、预算、现金流分析 | 收入增长、毛利率、费用率、预算达成 |
| 基金 | 基金产品的业绩与运营数据 | 净值收益、最大回撤、规模申赎、持有人结构 |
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
  industries/                    #   行业模版 9 个（按需加载）
  references/                    #   方法模块 6 个（按需加载）
  evals/evals.json               #   评估场景定义（T1–T14）
examples/sample_report.html      # 示例产出：报告长什么样
.claude-plugin/ .codex-plugin/ .agents/   # 插件市场清单（方式 B 用）
sync-to-user.sh                  # 三宿主同步脚本（方式 C 用）
scripts/                         # 公开冒烟检查、评估输入准备
docs/                            # 架构、版本号规划、跨宿主验收清单
CHANGELOG.md                     # 版本变更记录
```

从仓库根目录运行 `python3 -B scripts/smoke_test.py` 检查报告生成和公开示例。[跨宿主验收清单](docs/跨宿主验收清单.md)提供合成数据、手工场景和样本路径配置。完整 eval 数据和各轮记录保存在维护工作区。

## 许可协议

本项目以 [MIT 协议](LICENSE) 开源 © 2026 cabbage2000-lab。
