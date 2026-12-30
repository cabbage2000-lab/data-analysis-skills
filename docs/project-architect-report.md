<!-- project-architect-skills sha256=8b61b59ad559f62366992bb2d8a9289d0dcd947387b9a2fa1f1133adf59649c3 -->

# 项目治理报告

最终工作区复检（安装、发布、验证与项目指引、装载、分析和报告生成、技能包、示例与发布产物、报告渲染与三宿主同步脚本、WorkBuddy 专家包构建脚本、HTML 报告模板与公开验收、三宿主同步与升级、WorkBuddy 专家包构建与校验）。已修复 8 项，上轮修复仍通过 9 项，待确认 2 项，可选优化 1 项。
覆盖尚不完整的入口　三宿主同步与升级、WorkBuddy 专家包构建与校验。

| 入口 | 问题或用例 | 当前状态 | 来源 | 实测 |
| --- | --- | --- | --- | --- |
| 三宿主同步与升级 | 公开安装可重复升级 | 通过 | 上轮修复仍通过 | 三种隔离宿主的首装与重复升级通过，19 个文件均与源码一致，相邻技能未变。项目级路径与 [Codex 技能说明](https://developers.openai.com/codex/skills/) 一致。 |
| HTML 报告模板与公开验收 | 合法报告文本的 JSON 注入 | 通过 | 上轮修复仍通过 | 普通 HTML 标记、U+2028 和 U+2029 的 JSON 往返一致，内联脚本通过 Node 语法检查。浏览器标题保留原文且未创建 em 元素。 |
| HTML 报告模板与公开验收 | 英中报告界面语言一致 | 通过 | 上轮修复仍通过 | Chrome 159 在 1500 与 390 像素宽度均显示中文示例和英文报告，英文目录、页码、搜索、优先级、打印入口与 lang 正确。 |
| HTML 报告模板与公开验收 | 图表依赖失败可诊断 | 通过 | 上轮修复仍通过 | 临时缓存锁版依赖，主源失败后两库均恢复，全部阻断时显示两条图表提示，保留 20 和 21 行。Node 中每库最多两次请求，迟到的主源没有覆盖备源。 |
| 安装、发布、验证与项目指引 | 当前版本验收可重放 | 通过 | 上轮修复仍通过 | 最终副本的公开冒烟、独立报告检查和 quick_validate.py 校验通过。14 条用例都可展开，缺少输入退出 1。项目声明版本保持 0.18.3。 |
| 安装、发布、验证与项目指引 | 完整报告门禁例外一致 | 通过 | 上轮修复仍通过 | 按规则重新核对 S1、S6、S7 和 S8，分别应停等、直接分析、确认多源关系、声明假设并按通用框架处理。未将规则核对计作真实宿主会话。 |
| 报告渲染与三宿主同步脚本 | 报告初始化职责可独立验证 | 通过 | 上轮修复仍通过 | initReport 仍为 19 个有效行。中英报告重放，20 行静态、21 行分页 15 加 6，金额升序、搜索、目录跳转、一次键盘打印、默认 24 与显式 35 像素均通过。 |
| 技能包、示例与发布产物 | 公开示例与模板同源 | 通过 | 上轮修复仍通过 | 当前示例及旧报告转换后重建均与最终示例逐字节相同，旧数据只有四个非有限值替换成 null。中文示例在两种视口均有 5 条发现、7 张图。 |
| 装载、分析和报告生成 | Skill 安装到报告渲染的架构图 | 通过 | 上轮修复仍通过 | 已核对 A、B、C 三条安装途径、任务分流、分析到 HTML 及浏览器回退关系。两份 README 与架构页 15 处相对链接可达。 |
| 三宿主同步与升级 | 三宿主现场验收 | 待确认 | 本次待验证 | 本机 Codex 和 WorkBuddy 目录中同版本内容与当前源码不同，Claude 默认用户级位置未见该技能。三宿主未逐项跑完当前工作区的适用 S1–S8 和 T1–T14。 |
| 报告渲染与三宿主同步脚本 | 同步目录边界 | 已修复 | 上轮漏检 | 初检　三个危险目标均退出 0，并删除仅存在于目标的测试文件。脚本注释把项目目录写成覆盖参数。收尾　指向当前源码的链接跳过，指向另一份副本的链接返回 1，独有文件保留。项目根、技能父目录和其他技能均被拒绝，其他宿主没有提前同步。上轮初检实测　5bf5c55 的工作区签名与上轮初检一致。链接目标和误设的父目录均丢失合成标记文件。 |
| HTML 报告模板与公开验收 | 叙事段首小数保真 | 已修复 | 上轮漏检 | 初检　Chrome 在线依赖回放和断网均把四个段落变成 4%、8%、5K、6% 的列表项。Node 也将 0.85 元显示为 85 元。收尾　Chrome 四处正文完整显示 12.4%、0.8%、3.5K 和 15.6%，Node 也保留 0.85 元。补测 123.45% 与 987.65 元之间连续 11 项的中英编号，列表结构、年份及示例重建均通过。上轮初检实测　在签名匹配的 5bf5c55 调用原 mdBlock，同样得到列表项 4%。 |
| 三宿主同步与升级 | 同步内容完整性与等长升级 | 已修复 | 来源待确认 | 初检　方式 C 成功退出但保留 0.18.2。缺少当前渲染器时仍返回成功并清除了旧脚本。收尾　方式 C 更新到 0.18.3，缺少入口声明的渲染器时返回 1，旧文件保留。直接使用模板的历史包仍可安装。中断修正后重试，三处各 19 个文件均匹配。 |
| 安装、发布、验证与项目指引 | 双语安装说明与宿主路径 | 已修复 | 来源待确认 | 初检　初版双语示例切换宿主时，四次模拟升级将新文件放入同名子目录，原有安装未更新。收尾　双语 README、架构图和发版指引均已按现有安装方式更新。Claude Code、Codex 和 WorkBuddy 在隔离目录首装和升级后均只有一层技能名。 |
| HTML 报告模板与公开验收 | 公开报告结构与样本校验 | 已修复 | 来源待确认 | 初检　残缺报告仍显示 PASS，测试数据月度反转时仍通过，夹具固定为 5000、6000、7000。缺图表解读和空发现则会报错。收尾　缺背景、概况、结论、图表 option 或错误图表类型，以及合成月收入反转均被拒绝。正常样本、无图但有分析正文的报告、旧样例迁移、14 条提示路径通过。 |
| HTML 报告模板与公开验收 | 行业不明时的交互用例判定 | 已修复 | 来源待确认 | 初检　输出的两条文字断言允许首轮仅宣布通用分析。按规则静态对照，这个反例违反 S3。没有据此推断真实宿主已经跳过确认。收尾　单独展开 T5 与全量结果一致，其他 13 项未变。独立判读三条固定响应，交互时直接分析不通过，给足选项并等待、无法交互时声明假设并做标准 EDA 均通过。 |
| WorkBuddy 专家包构建与校验 | 损坏头像不覆盖有效专家包 | 已修复 | 本次首次覆盖该入口 | 初检　截断头像仍保留签名及宽高，构建退出 0，把 346055 字节正常包替换成 67467 字节的坏包。原图本身正常。收尾　24 字节头像、缺结尾块、缺数据块、校验值损坏均非零退出，先前有效 ZIP 字节未变。错误宽度同样被拒绝，恢复原图后重建结果一致。 |
| 装载、分析和报告生成 | 专家分发和浏览器边界图 | 已修复 | 来源待确认 | 初检　图中缺专家包及 Agent。当前本地 Mermaid 把正文放在 Python 分区，移动跨区连线后归属正确。收尾　Mermaid 本地预览共 26 个节点、28 条连线、3 个分区。核对节点边界，Agent 在专家包区、Skill 在宿主区、正文在浏览器区。清单指向包内 Agent 和技能，两个引用均可达。 |
| WorkBuddy 专家包构建与校验 | WorkBuddy 平台验收 | 待确认 | 本次待验证 | 完成本地专家 ZIP 构建、解包和生成报告。没有向 WorkBuddy 平台上传，线上解析、召唤和交付待验证。 |

维护导读独立复验通过（四处正文的数字和 11 个列表项完整。两种错误都触发 Node 断言，恢复后 Node 与 Python 冒烟通过）。

## 初检结果

| 质检项 | 是否通过 | 说明 |
| --- | --- | --- |
| 必要文档 | ❌ 未通过 | 双语安装示例中，切换宿主时可能重复追加技能目录。 入口　安装、发布、验证与项目指引 |
| 架构图 | ❌ 未通过 | 新增专家包的构建和加载路径缺失，正文节点在本地预览中错入 Python 分区。 入口　装载、分析和报告生成 |
| 目录结构 | ✅ 通过 | 重建的 HTML 与示例逐字节一致。专家 ZIP 共 23 项，其中 18 项技能资源与源码一致。 入口　技能包、示例与发布产物 |
| 代码异味 | ❌ 未通过 | 同步脚本注释会把读者引到项目根。等长升级可能保留旧版，样本趋势反转仍通过冒烟。 入口　报告渲染与三宿主同步脚本、WorkBuddy 专家包构建脚本 |
| 行为验证 | ❌ 未通过 | 同步误删、段首小数失真、残缺报告误通过、T5 交互断言过宽、截断头像覆盖有效包。真实宿主和平台验收未完成。 入口　HTML 报告模板与公开验收 核对范围：三宿主同步与升级（部分已查）、WorkBuddy 专家包构建与校验（部分已查） |

## 初检取证说明

以下五类检查保留 9390e6b 的初检证据和当时的行号。按维护者最新确认的分发范围，本文已移除不再使用的渠道和对应检查。安装、版本元数据及构建结果按当前工作区重验。修改后的入口与复验方法见文末维护导读。

## 必要文档

**项目规模**　中等项目（独立维护单元 2 个，自维护文件 31 个）

**规模依据**　git ls-files 共 45 项。Skill 与独立构建发布的 WorkBuddy 专家包共 2 个单元。计入 19 个技能文件、4 份插件清单、3 份专家构建与配置文件、2 个公共验证脚本、2 份测试数据和同步脚本。

**本轮检查重点**　对照安装、双语说明、验证与发布，沿分析到报告渲染、三宿主同步及专家包构建检查。

**检查结果**　发现问题

**项目资料完整性**　已核对本轮相关资料

### 已查范围

- 检索根目录、隐藏的项目指引和插件配置、docs、examples、scripts、skills 及 packaging/workbuddy。阅读双语 README、变更与版本说明、架构指引、验收表、示例说明和专家包手册，对照插件清单、Skill 正文、报告契约、用例与脚本。
- 用 `git check-ignore -v` 核实 `.gitignore:16,19–20,23,34` 的边界。项目私有指引和内部资料仅在本地核对，构建产物在临时副本生成。
- 从提交 9390e6b 的 Git 归档重放公开验收、三宿主文件同步和 WorkBuddy 专家构建。未改动真实宿主或上传专家包。宿主问答仅核对规则及验收信号。

### 按文档类别检查

#### 产品文档

| 内容 | 状态 | 当前结论 | 核对依据 |
| --- | --- | --- | --- |
| 项目用途 | 范围内未发现 | 读者可按输入类型和问题选择单项统计或完整分析，并用 SaaS 示例预览单文件 HTML 报告。 | README.md:9–11、README.zh-CN.md:26–31、examples/README.md:3–7、packaging/workbuddy/README.md:3–5 |
| 主要流程与业务规则 | 范围内未发现 | 按上轮四种输入核对规则。S1 缺信息时停等，S6 单源信息齐备时直接分析，S7 多源未明确关系时确认策略和必要的键，S8 无法交互时说明假设并做探索性分析。关系未确认的源分别处理。 | README.md:24、README.zh-CN.md:177、docs/跨宿主验收清单.md:35–42、skills/data-analysis-skills/SKILL.md:51–56、skills/data-analysis-skills/references/data-sources.md:11 |

#### 技术文档

| 内容 | 状态 | 当前结论 | 核对依据 |
| --- | --- | --- | --- |
| 启动或最小使用示例 | 发现问题 | 切换宿主时有示例重复追加技能名。中英说明各在 Codex 和 WorkBuddy 的临时目录复现，原安装没有更新。 | README.md:19–21、README.zh-CN.md:19–21、sync-to-user.sh:37–39 |
| 必要配置 | 范围内未发现 | 同步脚本给出了三宿主默认路径与环境变量作用范围。专家包手册按文件格式列出 Excel 读取依赖，Skill 给出依赖安装失败时的处理方式。 | README.zh-CN.md:120–137、sync-to-user.sh:37–39,78–92、packaging/workbuddy/README.md:7–14、skills/data-analysis-skills/SKILL.md:146 |
| API 说明 | 范围内未发现 | 模板开头给出 JSON 字段及图表、表格约束，可视化手册说明 UTF-8 输入和 HTML 输出。按示例调用 `--from-report` 重建文件，前后字节相同。 | skills/data-analysis-skills/assets/report_template.html:6–34、skills/data-analysis-skills/references/visualization.md:89–95、skills/data-analysis-skills/scripts/render_report.py:45–57、examples/README.md:9–14 |
| Claude Code 项目指引 | 不适用 | 提交记录可见开发使用证据。根指引已在本地核实，按仓库私有约定免查公开交付。 | 提交 d63a25f 的协作记录、.gitignore:15–16、`git check-ignore -v -- CLAUDE.md` 命中根指引 |
| Codex 项目指引 | 不适用 | 检索了仓库根、子目录、隐藏配置与提交记录。可核实的用途是插件分发和兼容性验收，未见项目要求开发时采用该工具的约定。 | README.md:20,104–109、.agents/plugins/marketplace.json:6–16、docs/跨宿主验收清单.md:10,42 |
| WorkBuddy 项目指引 | 不适用 | 核对根目录、子目录、隐藏配置和发布说明。专家 Agent 定义随 ZIP 交付，未见项目采用该工具开展开发的约定。 | packaging/workbuddy/agent.md:3–9、packaging/workbuddy/RELEASE.md:3–18、packaging/workbuddy/package_expert.py:58–79 |

#### 架构文档

| 内容 | 状态 | 当前结论 | 核对依据 |
| --- | --- | --- | --- |
| 模块职责与依赖 | 范围内未发现 | 维护表把安装、流程和渲染任务分别指向脚本、指令和契约。新增专家包另有构建说明，可核实哪些 Skill 文件会进入 ZIP，哪些留在仓库。 | docs/architecture.md:44–50、README.md:111,240–260、packaging/workbuddy/RELEASE.md:3–14、packaging/workbuddy/package_expert.py:21–43 |
| 架构决策记录（ADR） | 范围内未发现 | 变更记录说明报告与分析分离、改用固定版本 CDN 的运行前提和验收影响。 | CHANGELOG.md:197–214、docs/architecture.md:50、docs/versioning.md:19–26 |

#### 测试文档

| 内容 | 状态 | 当前结论 | 核对依据 |
| --- | --- | --- | --- |
| 验证改动的方法 | 范围内未发现 | 干净归档的冒烟检查、示例结构检查及重建均通过。六行合成数据共 18,000 元、180 笔订单。用 15 个占位文件验证 14 个用例的 16 处路径及 `--id 1`，缺文件时退出 1 并指出文件名。验收表和版本记录区分旧英文测试与中文版本待测情况。未执行完整宿主评估。 | docs/跨宿主验收清单.md:5–27,31–56、scripts/smoke_test.py:45–90、scripts/prepare_evals.py:14–34、CHANGELOG.md:25–34、skills/data-analysis-skills/evals/evals.json:3–12,119–129 |

#### 部署文档

| 内容 | 状态 | 当前结论 | 核对依据 |
| --- | --- | --- | --- |
| 部署说明 | 范围内未发现 | 四处版本均为 0.18.3。三处隔离同步与技能源目录一致。按发布说明连续构建两次，专家 ZIP 均为 23 个文件、346,055 字节，SHA-256 相同。包内三处手册和 Agent 引用可解析，18 个技能文件与仓库一致。包内渲染器可重建相同示例。平台解析、审核和真实宿主加载留待现场验证。 | docs/versioning.md:145–157、packaging/workbuddy/RELEASE.md:3–18、packaging/workbuddy/package_expert.py:46–107、[WorkBuddy 专家规范的字段说明及头像要求](https://open.workbuddy.cn/docs/expert)、[开放平台审核流程](https://open.workbuddy.cn/docs) |

### 文档冗余

| 状态 | 对照内容与维护影响 | 核对依据 | 合并建议 |
| --- | --- | --- | --- |
| 范围内未发现 | 中英文 README 服务不同读者，历史路线图保留原版本范围。当前摘要仍提及 S1–S5，完整验收表已到 S8。摘要未排除新增场景，可在后续更新时改为链接当前适用场景。 | README.md:21、README.zh-CN.md:21、docs/versioning.md:56,85、docs/跨宿主验收清单.md:35–42 | — |

### 文档分类与导航

| 状态 | 查找经过与维护影响 | 核对依据 | 整理建议 |
| --- | --- | --- | --- |
| 范围内未发现 | 从两份 README 的 WorkBuddy 市场说明都可直接到专家包构建命令，再沿平台验收段找到合成样本与现行验收清单。核对上述公开手册及发布记录共 46 处仓库内链接，未发现失效的目标。 | README.md:111、README.zh-CN.md:110、packaging/workbuddy/RELEASE.md:7–18、docs/跨宿主验收清单.md:29–46 | — |

### 建议补写

#### 技术文档

- **启动或最小使用示例**　更新两份 README，说明不同宿主的安装目录、技能名和项目路径。验证路径只有一层技能名。

### 专项核对

本轮选定 1 项检查范围，完整核对 1 项。

| 检查项 | 模块或入口 | 核对情况 | 原因 |
| --- | --- | --- | --- |
| 必要文档 | 安装、发布、验证与项目指引 | 已查 |  |

## 架构图

**检查结果**　发现问题。实现视图与当前实现不符，差异见图件对照。

**资料完整性**　已核对本轮相关资料

**适用性**　需要。安装位置、专家包构建、技能分流、本地渲染与浏览器加载分属不同入口，交接时需要说明修改资源后哪些包要重建。（README.zh-CN.md:110、packaging/workbuddy/RELEASE.md:3–18、skills/data-analysis-skills/SKILL.md:25–32、90–99）

### 已查范围

- 核对两份 README、docs/、插件清单、同步脚本、WorkBuddy 专家包、Skill 入口与资源、渲染脚本、HTML 模板和公开样例。已用 git check-ignore -v 核实 .gitignore 第 16、19–23、34 行的边界，未将本地私有资料列为公开交付缺口。
- 重放安装路径、两条分析分支、JSON 与浏览器 CDN 的架构用例。临时构建并解包 WorkBuddy 专家 ZIP，用包内脚本重建公开示例，在隔离浏览器中预览原图并核对报告的降级行为。宿主实机安装与市场发布另属行为验收。

### 图件对照

| 图件位置 | 类型 | 核对内容 | 结果 | 说明 | 核对依据 |
| --- | --- | --- | --- | --- | --- |
| skills/data-analysis-skills/SKILL.md:16–21 | 实现视图 | 分析流程按需读取行业和方法资料，再生成单文件报告 | 一致 | 入口引用的 17 个资源均存在。单项统计直接答复，完整分析按阶段一确认规则继续，行业资料只影响分析与叙事。 | skills/data-analysis-skills/SKILL.md:25–32、40–56、90–99、109–129、skills/data-analysis-skills/references/visualization.md:89–95 |
| docs/architecture.md:3–48 | 实现视图 | 安装方式与三宿主加载路径 | 一致 | 两份 README 均链接本图，图下 11 个相对链接及相应锚点可达。本地 Mermaid 显示 23 个节点、25 条连线和两个分区。复制与同步 走技能目录，插件市场仅连 Claude Code 和 Codex。 | README.md:242、README.zh-CN.md:33–165、241、.claude-plugin/marketplace.json:13、.agents/plugins/marketplace.json:9–12、.codex-plugin/plugin.json:20、sync-to-user.sh:34–39、69–91 |
| docs/architecture.md:3–48 | 实现视图 | 本地任务分流、JSON 注入与浏览器依赖 | 一致 | 本地渲染器按模板生成 HTML。用包内渲染器重建公开示例与原件逐字节相同。在临时副本禁用网络资源后，浏览器尝试请求 Tailwind 和两处 ECharts，出现 7 条图表提示，7 行小表仍可见且没有请求 Grid.js。模板仅对超过 20 行的表请求 Grid.js，主备失败后重建静态表。 | skills/data-analysis-skills/scripts/render_report.py:9–11、28–55、skills/data-analysis-skills/assets/report_template.html:51–62、555、619、736–758、813–885、scripts/smoke_test.py:45–49 |
| docs/architecture.md:3–48 | 实现视图 | WorkBuddy 专家包从构建到调用内置技能的路径 | 缺少关键关系 | README 已列独立专家市场分发入口。图中 WorkBuddy 仅从技能目录接入。实测 ZIP 共 23 项，清单绑定 Agent 和内置技能，Agent 的两条相对引用均可用，18 个技能运行文件与仓库一致，未含 evals。 | README.md:111、README.zh-CN.md:110、docs/architecture.md:5–20、46、packaging/workbuddy/RELEASE.md:3–18、packaging/workbuddy/package_expert.py:21–43、58–87、packaging/workbuddy/agent.md:5–9 |
| docs/architecture.md:3–48 | 实现视图 | 正文和目录归属读者浏览器 | 与实现不符 | 图源先在 Local 内引用 Report，后在 Reader 声明。实测本地 Mermaid 将正文节点放在 Local 内。正文和目录由浏览器的 initReport 生成。在临时副本将跨区连线移到两个分区之后，正文节点归入 Reader，25 条连线全部保留。 | docs/architecture.md:29–41、50、skills/data-analysis-skills/scripts/render_report.py:31–42、skills/data-analysis-skills/assets/report_template.html:863–885 |

### 建议修订

**维护影响**　按图排查 WorkBuddy 专家加载问题时，维护者可能只检查用户技能目录，漏查 ZIP 内清单、Agent 和技能副本。当前预览还会让人误判正文由哪个环境生成。

**修订位置**　在 docs/architecture.md 现有 Mermaid 图及维护任务表补全专家分发路径，调整跨区连线。

- 核对有效安装路径。另画 package_expert.py 构建 ZIP、清单注册 Agent 和技能、WorkBuddy 专家调用包内技能的路径，链接 packaging/workbuddy/RELEASE.md。依据 packaging/workbuddy/package_expert.py:58–87 和 packaging/workbuddy/agent.md:5–9。
- 将 docs/architecture.md:31 的跨区连线放到两个分区定义之后。预览确认 Report 位于 Reader，原有分支和浏览器依赖仍可从图中追踪。依据 skills/data-analysis-skills/assets/report_template.html:863–885。

### 专项核对

本轮选定 1 项检查范围，完整核对 1 项。

| 检查项 | 模块或入口 | 核对情况 | 原因 |
| --- | --- | --- | --- |
| 架构图 | 装载、分析和报告生成 | 已查 |  |

## 目录结构

**检查结果**　范围内未发现

### 已查范围

- 核对提交 9390e6b 的 Git 归档、插件清单、技能资源、公开验证入口、示例及本地 WorkBuddy 归档。用 git check-ignore -v 确认项目私有资料和构建目录的边界，见 .gitignore:16–23、34。
- 在临时副本重放上轮示例用例、运行公开冒烟并重建 WorkBuddy 专家包。

### 路径对照

| 实际路径 | 预期归属 | 结论 | 对照说明 | 核对依据 |
| --- | --- | --- | --- | --- |
| skills/data-analysis-skills/ | skills/data-analysis-skills/ | 符合约定 | 明确约定。两个市场条目指向仓库根目录，插件名与技能目录名一致，四处版本均为 0.18.3。入口引用的 17 项资源齐备，含 9 份行业模板、6 份方法资料、渲染器和模板。 | .agents/plugins/marketplace.json:8–11、.codex-plugin/plugin.json:20、.claude-plugin/marketplace.json:9–13、README.zh-CN.md:244–254、skills/data-analysis-skills/SKILL.md:93、113–127、docs/versioning.md:145–156 |
| scripts/smoke_test.py、scripts/prepare_evals.py | scripts/ | 符合约定 | 明确约定。公开入口按脚本路径定位渲染器、示例、两份 CSV 和 evals/evals.json。冒烟检查通过。用 15 个占位文件核对总表和逐条选择，14 个用例的 16 处输入路径均可展开。真实数据上的断言需在宿主执行。 | README.md:245–260、scripts/smoke_test.py:12–18、45–90、scripts/prepare_evals.py:10–34、docs/跨宿主验收清单.md:48–55 |
| packaging/workbuddy/ | packaging/workbuddy/ 和 dist/workbuddy/ | 符合约定 | 明确约定。打包脚本读取同目录配置和仓库内技能，在忽略目录输出 ZIP。Agent 与随包说明的相对链接均在解包位置指向技能入口或渲染器。 | packaging/workbuddy/RELEASE.md:3–14、packaging/workbuddy/package_expert.py:13–29、58–89、packaging/workbuddy/agent.md:5–9、.gitignore:34 |

### 修改源与生成产物同步

**范围内未发现**

- 修改源　skills/data-analysis-skills/assets/report_template.html、scripts/render_report.py（技能目录内）和示例内嵌 JSON
- 交付产物　examples/sample_report.html
- 实际消费者　从双语 README 打开示例的浏览器
- 生成与核对操作　在副本用 --from-report 输出另一份 HTML，分别比较完整文件和还原占位符后的模板，再运行 --report 检查。
- 预期内容　重建后只在数据占位处替换 JSON，保留 5 条发现与 7 张图。
- 实际观察　重建件与示例逐字节相同，还原占位符后与模板相同。Chrome 实测显示 5 条发现与 7 张图。
- 核对依据　examples/README.md:7–14、skills/data-analysis-skills/scripts/render_report.py:28–55、scripts/smoke_test.py:45–49

**范围内未发现**

- 修改源　packaging/workbuddy/、skills/data-analysis-skills/ 与 LICENSE
- 交付产物　dist/workbuddy/cabbage-lab-data-analysis-expert-v0.18.3.zip
- 实际消费者　WorkBuddy 专家包内的插件清单、Agent 和报告渲染器
- 生成与核对操作　在 Git 归档中按发布说明用 Python 3.11.9 构建，比较工作区原包与 SHA256SUMS.txt，解包后用随包脚本重建示例。
- 预期内容　单一顶层目录，包含 18 项技能文件和 5 项专家包文件，排除评估用例、示例和开发资料。
- 实际观察　23 个文件，共 346,055 字节。重建件与原包逐字节相同，校验值匹配，随包渲染器重建示例一致。同目录另有旧名称 ZIP，其清单和 Agent 名称不同，发布说明和校验文件均指向带 cabbage-lab 前缀的包。
- 核对依据　packaging/workbuddy/RELEASE.md:3–14、packaging/workbuddy/package_expert.py:21–43、58–107、.gitignore:34

### 专项核对

本轮选定 1 项检查范围，完整核对 1 项。

| 检查项 | 模块或入口 | 核对情况 | 原因 |
| --- | --- | --- | --- |
| 目录结构 | 技能包、示例与发布产物 | 已查 |  |

## 代码异味

**检查结果**　发现问题

### 已查范围

- 报告模板 skills/data-analysis-skills/assets/report_template.html 的 83 个 JavaScript 函数（含回调）、sync-to-user.sh 及中英文安装示例、技能的 scripts/render_report.py 和仓库 scripts/ 下两个公开验证脚本的 10 个 Python 函数。排除生成的示例和第三方库源码。
- Node 24.13.0 内置 Acorn 8.15.0 与 Python AST 逐函数统计。有效行取函数体词法记号起始行，排除空行、注释及内嵌函数体。分支、循环、三元和异常处理计决策，else if 同层。试点阈值为 40 行、4 层、4 个布尔项、8 个决策点。Shell 逐句核对，bash -n 通过。
- 上轮「报告初始化职责可独立验证」重放通过。Node 用模拟 DOM、图表与表格库核对中英文样本，Chrome 159 验证实际交互。中文 5 条发现和 7 图，英文 20 行静态、21 行分页为 15 和 6 行，数字升序前两项为 $100 和 $200。主题首色 #006ba6，柱宽默认 24 px、显式 35 px。目录跳转、单次打印和依赖失败后保留全表均符合预期。

### 方法级检查

| 异味 | 状态 | 核对口径与结论 |
| --- | --- | --- |
| 长方法 | 发现问题 | 唯一超过 40 行的方法是公开验证入口 smoke，共 42 行。模板最长为 registerChartTheme 的 24 行，initReport 仍为 19 行（863–883），sync_host 共 17 个物理行。 |
| 深层嵌套 | 范围内未发现 | 模板 mdBlock 在 492–497 行经过遍历、识别列表、检查类型，共 3 层。prepare_evals 与 sync_host 各至多 2 层。 |
| 多段嵌套逻辑 | 范围内未发现 | 有序和无序列表在同一行的识别互斥。图表、表格和目录已独立调用。同步与验证函数中均未见同一路径上两个独立的嵌套区间。 |
| 复杂条件表达式 | 范围内未发现 | 模板 804 行的面积样式判断最多 3 项。Python 和同步脚本分别最多 2 项。 |
| 复杂方法 | 范围内未发现 | mdBlock 的循环与条件共 7 点，initReport 仅 1 点。prepare_evals 5 点，sync_host 2 点。 |

### 方法级治理候选

- **scripts/smoke_test.py:45–90 `smoke`**　调整合成销售样本时，维护者须同步修改月度图和解读。三个月收入从递增改为递减后，公开验证仍可能通过。当前仓库样本与图值一致。
  - **长方法**　42 个有效行涵盖示例重建、CSV 校验、手填报告、命令行往返和 14 条提示词展开。临时副本中把 S1 一月的收入和订单改为 5000 和 50，三月改为 2200 和 22。月收入变为 7000、6000、5000，总收入和订单仍为 18000 与 180。冒烟退出 0，生成的图仍为 5000、6000、7000，解读仍称逐月上涨。只改一月时总额变化，退出 1。（scripts/smoke_test.py:46–58、scripts/smoke_test.py:59–82、scripts/smoke_test.py:84–90、examples/smoke/sales.csv:2、6、docs/跨宿主验收清单.md:31–40）
  - 建议　分别核对月度样本、报告往返和提示词展开。用独立预期值断言月度汇总与图表一致，重放总额不变但走势反转的样本。保留原命令、示例重建与 14 条提示词校验。

### 模块层面关联诊断

- **升级检查不完整**　同步脚本遇到相同大小和修改时间的旧正文时跳过更新。入口引用的渲染器缺失时仍会覆盖原有完整安装。（sync-to-user.sh:41–48、57–71、skills/data-analysis-skills/SKILL.md:93）
  - 维护影响　用户可能继续加载旧指令或无法生成报告。
  - 建议　按内容比较，写入前核对入口依赖。保留多宿主选择和当前源码链接跳过行为。
- **职责混杂 · 单文件报告与公开验证**　范围内未发现。模板各渲染函数服务同一报告，Python 只注入数据。验证脚本的样本与图值关联归入 smoke，无需另立模块改造。（skills/data-analysis-skills/assets/report_template.html:863–883、scripts/smoke_test.py:45–90）
- **架构漂移 · 本地序列化与浏览器渲染**　范围内未发现。继续由本地脚本写入模板，浏览器按需加载图表与表格库。（docs/architecture.md:29–40、skills/data-analysis-skills/scripts/render_report.py:28–42、skills/data-analysis-skills/assets/report_template.html:813–861）

### 源码注释核对

- `sync-to-user.sh:19–22` 将覆盖路径描述为项目目录。实际第 69–71 行直接镜像到指定路径。临时项目中分别指向项目根和 `.agents/skills`，两次都返回 0 并清除了合成的相邻文件。该问题和目标保护一并处理，详见安装行为验证。
- 建议改为 `# Set each override to the full skill directory, e.g. <project>/.agents/skills/data-analysis-skills for Codex. Files absent from the source are deleted there.` 同时保留 WorkBuddy 的项目级路径提示。

### 专项核对

本轮选定 1 项检查范围，完整核对 1 项。

| 检查项 | 模块或入口 | 核对情况 | 原因 |
| --- | --- | --- | --- |
| 代码异味 | 报告渲染与三宿主同步脚本 | 已查 |  |

## 代码异味

**检查结果**　范围内未发现

### 已查范围

- 核对 packaging/workbuddy/package_expert.py 全部 4 个函数、构建说明、专家清单、Agent 定义、技能资源与公开冒烟入口。Python 3.11.9 按 AST 与函数体词法行计量，试点阈值为 40 行、4 层、4 项布尔条件、8 个结构决策点。
- 在临时输出目录执行打包，得到 23 个文件、346055 字节，摘要与隔离副本一致。头像截断仍可通过的问题另见构建行为验证。源码未发现会误导打包维护的注释。

### 方法级检查

| 异味 | 状态 | 核对口径与结论 |
| --- | --- | --- |
| 长方法 | 范围内未发现 | read_skill、expert_files、build、main 各为 20、33、23、7 个有效行。 |
| 深层嵌套 | 范围内未发现 | read_skill 第 31–36 行依次遍历模式和文件，再判断过滤或链接，最大 3 层。 |
| 多段嵌套逻辑 | 范围内未发现 | 资源收集只有一段双层循环。build 的归档写入与完整性复核分阶段进行，未发现两段独立深嵌套。 |
| 复杂条件表达式 | 范围内未发现 | 第 26 行入口元信息和第 54–55 行头像检查最多 3 项。长度链式比较计 1 项。 |
| 复杂方法 | 范围内未发现 | read_skill 共 6 个决策点，分布在入口检查、两层遍历、两处路径判断和资源缺失检查。其余函数至多 3 点。 |

### 模块层面关联诊断

- **架构漂移 · 从技能源目录构建专家包**　范围内未发现。脚本从技能目录读取版本和运行资源，按约定排除评估资料。（packaging/workbuddy/RELEASE.md:3–14、packaging/workbuddy/package_expert.py:21–43、84–107）
- **职责混杂 · 读取、组包与交付**　范围内未发现。三个阶段分别由 read_skill、expert_files 和 build 承担。新增头像有效性校验可在 expert_files 入口单独测试。（packaging/workbuddy/package_expert.py:21–43、46–81、84–107）
- **逻辑重复 · 专家包筛选与宿主镜像**　范围内未发现。以含 evals 的完整目录为输入，专家包按约定选取 18 个技能文件，镜像安装保留 19 个。两种交付用途不同，应保留各自规则。（packaging/workbuddy/RELEASE.md:3、packaging/workbuddy/package_expert.py:29–43、sync-to-user.sh:69–71）

### 专项核对

本轮选定 1 项检查范围，完整核对 1 项。

| 检查项 | 模块或入口 | 核对情况 | 原因 |
| --- | --- | --- | --- |
| 代码异味 | WorkBuddy 专家包构建脚本 | 已查 |  |

## 行为验证

**检查结果**　发现问题

**入口**　HTML 报告模板与公开验收

**选取依据**　复查合法标题、界面语言、CDN 故障与旧示例兼容，并验证报告中的数字及公开验收对残缺报告的判断。

### 最小运行可复现

**范围内未发现**（已实跑）

- 操作与环境　在 9390e6b 临时副本根目录以 Python 3.11.9 运行 python3 -B scripts/smoke_test.py 和 scripts/prepare_evals.py --data-dir 合成目录，使用技能目录的 scripts/render_report.py 生成报告。
- 输入　公开样例、6 行销售数据、14 个 eval 的占位文件、带普通 HTML 标记和 U+2028、U+2029 的标题。
- 预期　公开验收可离线执行，报告 JSON 原样往返，脚本语法有效。
- 预期出处　docs/跨宿主验收清单.md:15–31，skills/data-analysis-skills/assets/report_template.html:6–15
- 观察　公开冒烟通过，销售收入合计 18,000。含空格与中文的目录可展开全部 14 条提示的文件路径，单选 1 仅返回该项。标题原文往返一致。Node 24.13.0 校验实际内联模块通过。
- 核对依据　scripts/smoke_test.py:45–90、scripts/prepare_evals.py:14–34、skills/data-analysis-skills/scripts/render_report.py:28–42

### 业务行为符合约定

**发现问题**（已实跑）

- 操作与环境　用 Chrome 159.0.8154.113 打开当前模板生成的报告，读取四处 narrative 的正文与列表。另用 Node 运行生成 HTML 中的 renderBackground。
- 输入　背景、概况、分析、结论分别以 12.4%、0.8%、3.5K、15.6% 开头。对照 1. First、3、Third 和年份 2025.。
- 预期　普通段首小数完整显示，真正的编号列表仍保留。
- 预期出处　skills/data-analysis-skills/assets/report_template.html:10–13，docs/跨宿主验收清单.md:44
- 观察　四处正文分别变为列表项 4%、8%、5K、6%。主源可用、主源失败、断网和窄屏都复现。编号与年份对照正常。Node 也复现 12.4% 变 4%，0.85 元变 85 元。
- 维护影响　有序列表规则允许点号后紧接数字，吞掉段首小数的整数部分。报告读者会看到错误指标。
- 核对依据　skills/data-analysis-skills/assets/report_template.html:488–501、skills/data-analysis-skills/assets/report_template.html:536、skills/data-analysis-skills/assets/report_template.html:542、skills/data-analysis-skills/assets/report_template.html:640、skills/data-analysis-skills/assets/report_template.html:650

### 回归验证有效

**发现问题**（已实跑）

- 操作与环境　用公开渲染器生成变体，逐个运行 python3 -B scripts/smoke_test.py --report 报告文件。另运行 python3 -B scripts/prepare_evals.py --data-dir 合成目录 --id 5，静态核对 T5 断言，未实跑宿主会话。
- 输入　分别删除 background、data_overview、conclusions 三个字段，移除全部图表 option，或保留段首小数。另测空发现和缺解读。将合成销售表列名改成 x1–x4，保存为 masked_data.csv。T5 交互首轮反例为「行业不明，我将直接按中性框架分析」。
- 预期　缺三段内容或图表配置的报告应被拒绝，应能发现指标在页面上发生变化。交互首轮应给 3–4 个行业选项并等回复。非交互无法确认或三轮后仍缺关键信息时才降级为标准 EDA。
- 预期出处　docs/跨宿主验收清单.md:23–27、44，skills/data-analysis-skills/assets/report_template.html:15–24，SKILL.md:41–54、137–139 与验收清单 S3
- 观察　缺三段内容和缺全部图表 option 两份报告均返回 0 并显示 PASS。段首小数失真的报告也通过。空发现和缺解读则退出 1。T5 的预期和断言允许只声明使用中性框架。反例未臆断行业且声明了中性分析，符合两条文字断言，却未列出选项和等待回复。
- 关联用例或检索范围　scripts/smoke_test.py 的 check_report 和 smoke。日常命令不执行模板 JavaScript。T5 的 unknown-industry 用例仅核对展开后的提示词和两条断言。
- 维护影响　检查只验证静态容器、部分 JSON 字段与依赖声明，空段落、没有配置的图框和渲染读数失真会漏过。T5 还会漏掉交互会话跳过行业确认的回归。
- 核对依据　scripts/smoke_test.py:26–42、scripts/smoke_test.py:93–105、skills/data-analysis-skills/assets/report_template.html:829–834、skills/data-analysis-skills/evals/evals.json:60–68、scripts/prepare_evals.py:25–34、skills/data-analysis-skills/SKILL.md:41–54、skills/data-analysis-skills/SKILL.md:137–139、docs/跨宿主验收清单.md:37

### 契约兼容

**范围内未发现**（已实跑）

- 操作与环境　Chrome 159 使用临时缓存的模板锁版依赖，在 1500 与 390 像素宽度检查中文示例，并打开英文合成报告。
- 输入　中文样例、英文标题 Sales <em>snapshot</em> & notes、20 行和 21 行表格。
- 预期　标题以文本显示，固定界面跟随语言，表格阈值与交互符合约定。
- 预期出处　skills/data-analysis-skills/SKILL.md:97，skills/data-analysis-skills/assets/report_template.html:32–34
- 观察　中文示例两种宽度均显示 5 项发现、7 张图。英文标题没有新增 em 元素，目录、导出、搜索和优先级均为英文。两图可见，20 行静态表完整，21 行交互表分 15 和 6 行。排序首两项为 $100、$200，搜索 Store-13 和目录跳转正常，聚焦后按回车打印一次。
- 核对依据　skills/data-analysis-skills/assets/report_template.html:462–481、skills/data-analysis-skills/assets/report_template.html:609–625、skills/data-analysis-skills/assets/report_template.html:839–882

### 中断与重试

**范围内未发现**（已实跑）

- 操作与环境　在 Chrome 阻断主源，再阻断全部依赖。在 Node 运行模板加载器并模拟两库主源超时、迟到和双超时。
- 输入　两张图及 20、21 行表格，ECharts 和 Grid.js 使用不同故障时序。
- 预期　主源失败后换用备源，双源失败时停止重试、给出提示并保留正文和表格。
- 预期出处　CHANGELOG.md:11，skills/data-analysis-skills/assets/report_template.html:703–745
- 观察　主源失败可从备源恢复。全阻断时两张图各有提示，正文和两张表的 20、21 行均保留。Node 中每种库最多请求两次，迟到的主源不会替换已使用的备源。
- 核对依据　skills/data-analysis-skills/assets/report_template.html:705–745、skills/data-analysis-skills/assets/report_template.html:813–826、skills/data-analysis-skills/assets/report_template.html:840–846

### 存量数据迁移与恢复

**范围内未发现**（已实跑）

- 操作与环境　从 git show a6982f0:examples/sample_report.html 取得旧示例，在临时副本以 scripts/render_report.py --from-report 原地重建两次。
- 输入　旧示例图表系列中的四个非有限数。
- 预期　将非有限数写成 null，保留其他载荷。
- 预期出处　examples/README.md:9–13
- 观察　首次和重复生成结果均与当前公开示例逐字节一致，--report 通过。
- 迁移前数据　两张图的四条系列各有一个非有限首点，共两个 NaN、两个 Infinity。
- 升级后的核对结果　只有四个首点变为 null。独立合成的负无穷也转为 null，零保持不变。
- 恢复结果或恢复约定　用保留的旧副本还原，核对原文件摘要一致。
- 核对依据　examples/README.md:9–13、skills/data-analysis-skills/scripts/render_report.py:14–25

### 失败可诊断性

**范围内未发现**（已实跑）

- 操作与环境　向渲染器输入含非有限值的新 JSON，并向提示词准备脚本提交空输入目录与无效编号。
- 输入　非标准数值、缺少 retail_orders.csv、--id 999。
- 预期　命令拒绝输入并指出原因。
- 预期出处　skills/data-analysis-skills/scripts/render_report.py:35–42，docs/跨宿主验收清单.md:48–56
- 观察　三次均拒绝，无效 JSON 未生成新 HTML。
- 调用方看到的失败信号　三次均退出 1。
- 依据提示或日志能定位到的位置　分别提示浮点值超出 JSON 范围、缺失的输入文件名和未知编号 999。
- 核对依据　skills/data-analysis-skills/scripts/render_report.py:51–57、scripts/prepare_evals.py:14–23


### 专项核对

本轮选定 1 项检查范围，完整核对 1 项。

| 检查项 | 模块或入口 | 核对情况 | 原因 |
| --- | --- | --- | --- |
| 行为验证 | HTML 报告模板与公开验收 | 已查 |  |

## 行为验证

**检查结果**　发现问题

**入口**　三宿主同步与升级

**选取依据**　复查同步脚本的首次安装、升级和旧包保留情况。

### 最小运行可复现

**范围内未发现**（已实跑）

- 操作与环境　在 9390e6b 的隔离副本运行 bash sync-to-user.sh。
- 输入　空 HOME 和带 .codex、.workbuddy 的 HOME。
- 预期　按宿主存在情况同步。
- 预期出处　README.zh-CN.md:114–134
- 观察　默认只安装 Claude。三宿主目录齐备时各 19 文件与源码一致。
- 核对依据　sync-to-user.sh:78–92、README.md:115–134

### 业务行为符合约定

**发现问题**（已实跑）

- 操作与环境　在临时 HOME 的 Claude 技能目录分别创建两个链接，执行方式 C。
- 输入　一个指向当前源码，另一个指向含 local-notes.md 的旧工作副本。
- 预期　识别开发用链接，避免清理其他源码目录中的文件。
- 预期出处　sync-to-user.sh:53–56
- 观察　指向当前源码的链接被跳过。指向另一份源码的链接进入 rsync --delete，脚本返回 0，该副本独有的 local-notes.md 被删除。
- 维护影响　默认目录已有开发链接时，从另一份克隆运行同步可能删除原工作副本内的本地文件。
- 核对依据　sync-to-user.sh:60–71、README.zh-CN.md:125–133

### 回归验证有效

**发现问题**（仅静态核对）

- 操作与环境　检索受版本控制的测试、CI 配置和公开验收命令。
- 输入　同大小同时间戳旧包、目标链接及缺失必要文件的包。
- 预期　安装路径或升级结果退化时应能从测试失败定位。
- 预期出处　README.zh-CN.md:125–134
- 观察　公开冒烟只运行渲染、示例与提示词检查，没有调用同步脚本。
- 关联用例或检索范围　git ls-files 中的测试与工作流、scripts/smoke_test.py 的 smoke 和 main。
- 维护影响　旧包内容未更新或链接目标被改写时仍可通过日常检查。
- 核对依据　scripts/smoke_test.py:45–105、docs/跨宿主验收清单.md:15–27

### 契约兼容

**待确认**（仅静态核对）

- 观察　现有 Codex、WorkBuddy 用户目录都声明 0.18.3，与本轮源码各有五个文件不同，均无 scripts 目录。Claude 默认用户目录未发现该技能。
- 核对依据　docs/跨宿主验收清单.md:5–13、docs/跨宿主验收清单.md:29–56
- 原因　当前提交在三宿主的 S1–S8 和 T1–T14 尚未逐项实跑。

### 中断与重试

**范围内未发现**（已实跑）

- 操作与环境　让临时 .codex/skills 为普通文件，运行同步，移走占位文件后重跑。
- 输入　三宿主目录齐备，第二个目标无法创建。
- 预期　首轮报错后能重跑补齐三份技能。
- 预期出处　README.md:121–134
- 观察　首轮退出 1，Claude 已更新，Codex 报 Not a directory，WorkBuddy 尚未写入。重跑返回 0，三处与源文件逐一相同。
- 核对依据　sync-to-user.sh:69–92

### 升级内容一致性

**发现问题**（已实跑）

- 操作与环境　在临时目录以 rsync 2.6.9 运行脚本。
- 输入　旧 SKILL.md 版本改为 0.18.2，大小 15,825 字节、修改时间与 0.18.3 相同。另测当前 SKILL.md 仍引用渲染器但包内缺脚本。
- 预期　完整包应替换旧版并保留相邻技能。缺少当前版本必用的渲染脚本时应保留原安装。
- 预期出处　README.zh-CN.md:125–134，skills/data-analysis-skills/SKILL.md:93
- 观察　脚本清理过期文件并保留相邻技能，拒绝缺模板的包。同大小同时间的旧正文没有更新。缺当前正文引用的脚本时删除了已安装的渲染器。
- 维护影响　脚本可报告成功却继续加载旧版。安装残缺的当前包后，阶段五无法调用渲染器。
- 核对依据　sync-to-user.sh:41–48、sync-to-user.sh:71、skills/data-analysis-skills/SKILL.md:93

| 入口 | 同一样例的操作 | 实际结果 |
| --- | --- | --- |
| 方式 C | bash sync-to-user.sh | 返回 0，仍是 0.18.2。缺脚本样本也返回 0。 |

### 失败可诊断性

**范围内未发现**（已实跑）

- 操作与环境　将源目录的 HTML 模板移出，重跑同步脚本。
- 输入　旧安装和无模板的候选包。
- 预期　显示失败并保留旧安装。
- 预期出处　sync-to-user.sh:45–48
- 观察　旧目录内容未变。
- 调用方看到的失败信号　返回 1。
- 依据提示或日志能定位到的位置　脚本直接给出模板路径。
- 核对依据　sync-to-user.sh:45–48


### 专项核对

本轮选定 1 项检查范围，完整核对 0 项。

| 检查项 | 模块或入口 | 核对情况 | 原因 |
| --- | --- | --- | --- |
| 行为验证 | 三宿主同步与升级 | 部分已查 | 契约兼容：当前提交在三宿主的 S1–S8 和 T1–T14 尚未逐项实跑。 |

## 行为验证

**检查结果**　发现问题

**入口**　WorkBuddy 专家包构建与校验

**选取依据**　本轮新增的专家 ZIP 通过单独入口构建，需验证实际包内容、损坏输入和旧产物保留。

### 最小运行可复现

**范围内未发现**（已实跑）

- 操作与环境　在 9390e6b 的临时副本根目录，使用 Python 3.11.9 依次运行 python3 -B scripts/smoke_test.py 和 python3 -B packaging/workbuddy/package_expert.py dist/workbuddy。
- 输入　当前 0.18.3 源码和随附头像。
- 预期　包内单一顶层目录、技能交付资源完整，版本与来源一致。
- 预期出处　packaging/workbuddy/RELEASE.md:3–14
- 观察　两次构建均为 23 文件、346,055 字节，SHA-256 均为 c184c6ac8f1b1655fb68bdaf43624974e373a0ae7d86895a0605e13957736fb7。18 项技能资源逐字节一致，未含 eval、示例和开发资料。解包后渲染器可原样重建示例。
- 核对依据　packaging/workbuddy/package_expert.py:21–43、packaging/workbuddy/package_expert.py:84–107

### 业务行为符合约定

**发现问题**（已实跑）

- 操作与环境　先成功构建，再在副本中截断头像并重建同版本 ZIP，检查归档与 PNG 内容。
- 输入　保留 PNG 前 24 字节，仍含签名与 512×512 尺寸，但没有完整 IHDR、IDAT 和 IEND。另测宽度 513。
- 预期　拒绝损坏头像并保留有效 ZIP。
- 预期出处　packaging/workbuddy/RELEASE.md:14
- 观察　原图完整。宽度 513 时返回 1。仅剩 24 字节时返回 0，以 67,467 字节的新包替换良包。ZIP 本身通过 CRC 校验，头像无法解码。
- 维护影响　文件头校验无法发现图片截断，损坏头像可随构建成功的 ZIP 交付。
- 核对依据　packaging/workbuddy/package_expert.py:53–56、packaging/workbuddy/package_expert.py:101–105

### 回归验证有效

**发现问题**（仅静态核对）

- 操作与环境　从构建说明追踪公开测试和打包内置检查，核对头像损坏的反例。
- 输入　只剩头像文件头的副本。
- 预期　校验能在覆盖旧 ZIP 前识别无效 PNG。
- 预期出处　packaging/workbuddy/RELEASE.md:10–14
- 观察　smoke 未调用专家打包器。内置头像检查只看大小、签名与尺寸，归档校验只检查 ZIP 可读性及条目数。
- 关联用例或检索范围　公开的 scripts/smoke_test.py 及 packaging/workbuddy/package_expert.py，未发现独立的专家包测试或 CI 工作流。
- 维护影响　无法用现有检查阻止这类坏包。
- 核对依据　scripts/smoke_test.py:45–90、packaging/workbuddy/package_expert.py:53–56、packaging/workbuddy/package_expert.py:101–105

### 契约兼容

**待确认**（仅静态核对）

- 观察　离线确认插件清单、Agent 引用、双语名称、分类、三条快捷提示和完整头像。去掉英文名称时本地仍能构建，说明中另有平台核对步骤。
- 核对依据　packaging/workbuddy/RELEASE.md:16–18
- 原因　未向 WorkBuddy 平台上传，线上解析、实际召唤与平台验收待确认。

### 中断与重试

**范围内未发现**（已实跑）

- 操作与环境　生成良包后在副本加入不可压缩的超限 README，重建失败后恢复原输入重建。
- 输入　同一目录和版本，候选 ZIP 超过 20,000,000 字节。
- 预期　超限时保留原包，修正后可重复构建。
- 预期出处　packaging/workbuddy/RELEASE.md:14
- 观察　第一次超限退出 1，良包摘要不变，临时目录已清理。恢复输入后返回 0，摘要仍相同。
- 核对依据　packaging/workbuddy/package_expert.py:90–105

### 失败可诊断性

**范围内未发现**（已实跑）

- 操作与环境　在副本分别移出渲染器、改用资源链接、缩短中文描述、减少快捷提示。
- 输入　缺失或链接脚本、1 字中文描述、2 条快捷提示。
- 预期　构建失败，提示原因与对应资源或字段。
- 预期出处　packaging/workbuddy/RELEASE.md:14
- 观察　均拒绝构建，原 ZIP 保留。
- 调用方看到的失败信号　四次都退出 1，显示 Could not package WorkBuddy Expert。
- 依据提示或日志能定位到的位置　错误列出 scripts/render_report.py、链接路径、40–50 字范围，或快捷提示与标签的数量要求。
- 核对依据　packaging/workbuddy/package_expert.py:35–51、packaging/workbuddy/package_expert.py:114–117


### 专项核对

本轮选定 1 项检查范围，完整核对 0 项。

| 检查项 | 模块或入口 | 核对情况 | 原因 |
| --- | --- | --- | --- |
| 行为验证 | WorkBuddy 专家包构建与校验 | 部分已查 | 契约兼容：未向 WorkBuddy 平台上传，线上解析、实际召唤与平台验收待确认。 |

## 治理计划

本轮选定 8 项检查范围，完整核对 6 项。

| 检查项 | 模块或入口 | 核对情况 | 原因 |
| --- | --- | --- | --- |
| 必要文档 | 安装、发布、验证与项目指引 | 已查 |  |
| 架构图 | 装载、分析和报告生成 | 已查 |  |
| 目录结构 | 技能包、示例与发布产物 | 已查 |  |
| 代码异味 | 报告渲染与三宿主同步脚本 | 已查 |  |
| 代码异味 | WorkBuddy 专家包构建脚本 | 已查 |  |
| 行为验证 | HTML 报告模板与公开验收 | 已查 |  |
| 行为验证 | 三宿主同步与升级 | 部分已查 | 契约兼容：当前提交在三宿主的 S1–S8 和 T1–T14 尚未逐项实跑。 |
| 行为验证 | WorkBuddy 专家包构建与校验 | 部分已查 | 契约兼容：未向 WorkBuddy 平台上传，线上解析、实际召唤与平台验收待确认。 |

本轮按以下顺序执行 8 项。

### 1. 防止同步删除其他工作副本或项目中的文件

- **优先理由**　错误同步会破坏用户数据，优先于一般安装失败。
- **维护影响**　可能直接删除另一个项目或其他技能的本地文件。
- **核对依据**　sync-to-user.sh:19–22、sync-to-user.sh:53–71、README.zh-CN.md:125–137、README.md:126–138
- **目标与范围**　sync-to-user.sh 的目标检查和项目级用法注释，两份 README 的方式 C，隔离回归用例。
- **改前基线**　三个危险目标均退出 0，并删除仅存在于目标的测试文件。脚本注释把项目目录写成覆盖参数。
- **执行步骤**　先验证所有实际目标，保留自指跳过和正常技能目录更新，拒绝指向外部副本的链接和误用的项目根或技能父目录。用临时 HOME 固定反例。
- **验收方法**　目标链接、项目根和父目录均受保护，标记和相邻技能保留。合法首装、已有安装、项目级完整技能路径和自指跳过均正常。
- **回退办法**　仅撤回本项的脚本、说明及回归测试差异，对照改前快照，在副本中重新检查原行为。

### 2. 保留报告段首小数与金额

- **优先理由**　无报错的数值失真直接影响报告可信度。
- **维护影响**　页面展示的业务数值与嵌入数据不符。
- **核对依据**　skills/data-analysis-skills/assets/report_template.html:487–501、skills/data-analysis-skills/assets/report_template.html:536、skills/data-analysis-skills/assets/report_template.html:542、skills/data-analysis-skills/assets/report_template.html:640、skills/data-analysis-skills/assets/report_template.html:650、skills/data-analysis-skills/references/visualization.md:109–120、examples/README.md:9–14
- **目标与范围**　报告模板 mdBlock、由同一模板重建的 examples/sample_report.html 及最小渲染回归用例。
- **改前基线**　Chrome 在线依赖回放和断网均把四个段落变成 4%、8%、5K、6% 的列表项。Node 也将 0.85 元显示为 85 元。
- **执行步骤**　按公开列表语法区分小数和编号，保留中文顿号及已有列表。用原始示例数据重新生成 HTML。
- **验收方法**　对照四段 DOM 文本和列表结构，验证小数、年份、中文及英文列表，复跑中英文、手机宽度、图表回退和公开冒烟。
- **回退办法**　按快照一起恢复模板、示例及新增验证，重建旧版并核对字节一致。

### 3. 让安装校验覆盖渲染器和等长升级

- **优先理由**　升级可能在返回成功后留下旧内容，需在改写前拒绝残包。
- **维护影响**　同步完成后可能仍运行旧逻辑，或失去阶段五所需脚本。
- **核对依据**　sync-to-user.sh:41–48、sync-to-user.sh:69–71、skills/data-analysis-skills/SKILL.md:93、packaging/workbuddy/package_expert.py:39–43
- **目标与范围**　sync-to-user.sh 和隔离安装回归测试。
- **改前基线**　方式 C 成功退出但保留 0.18.2。缺少当前渲染器时仍返回成功并清除了旧脚本。
- **执行步骤**　按内容比较，覆盖前检查入口实际依赖，保留不使用独立渲染器的旧包契约。
- **验收方法**　等长同时间戳升级内容一致，残包非零退出且旧目录未变。验证正常旧版、首次安装、清理过期文件、相邻技能保留和中断重试。
- **回退办法**　按项前快照恢复同步逻辑和相关测试，保留上一项保护。仅在隔离目录核对。

### 4. 核对双语安装路径与可用分发方式

- **优先理由**　中英文说明存在相同的路径歧义。
- **维护影响**　读者按说明操作，宿主仍加载旧文件或找不到新版。
- **核对依据**　README.md:19–21、README.zh-CN.md:19–21、sync-to-user.sh:37–39
- **目标与范围**　两份 README、版本文档、架构图、技能元数据及受影响的构建和测试入口。
- **改前基线**　初版双语示例切换宿主时，四次模拟升级将新文件放入同名子目录，原有安装未更新。
- **执行步骤**　按维护者确认的渠道更新安装与版本说明，核对插件清单、同步路径和专家包内容。
- **验收方法**　两个语言版本均列出三种安装方式，隔离安装只保留一层技能名，通用校验和专家包版本比对通过。
- **回退办法**　按修改前的副本恢复对应说明、技能元数据、构建脚本和测试。

### 5. 让公开检查识别残缺报告及样本错配

- **优先理由**　已有公开验收命令，可增加针对错误内容的断言。
- **维护影响**　日常检查可能将无正文或图框空白的报告判为合格。夹具变化也可能不被察觉。
- **核对依据**　scripts/smoke_test.py:26–42、scripts/smoke_test.py:45–90、docs/跨宿主验收清单.md:15–27、docs/跨宿主验收清单.md:44、skills/data-analysis-skills/assets/report_template.html:15–24、skills/data-analysis-skills/assets/report_template.html:829–834、examples/smoke/sales.csv:1–7
- **目标与范围**　scripts/smoke_test.py 的 check_report、smoke 和对应正反例。
- **改前基线**　残缺报告仍显示 PASS，测试数据月度反转时仍通过，夹具固定为 5000、6000、7000。缺图表解读和空发现则会报错。
- **执行步骤**　按数据契约核对必要章节、实际存在的图表配置及类型，保留合法无图场景。分开验证样本汇总、报告往返和用例路径，按月核对合成数据与报告。
- **验收方法**　完整示例、正常合成报告均通过。三段缺失、图表缺配置、无效对象及月度反转有可定位的失败提示。14 个用例路径照常展开。
- **回退办法**　恢复本项前公开检查及相应用例，核对正常冒烟和原反例。

### 6. 让 T5 区分交互确认与非交互降级

- **优先理由**　已有明确的业务约定，只需修正验收口径。
- **维护影响**　同一份交互回答在 T5 和 S3 下可能被判成相反结果。
- **核对依据**　skills/data-analysis-skills/evals/evals.json:60–68、skills/data-analysis-skills/SKILL.md:41–54、skills/data-analysis-skills/SKILL.md:137–139、docs/跨宿主验收清单.md:37、docs/跨宿主验收清单.md:42、scripts/prepare_evals.py:14–34
- **目标与范围**　skills/data-analysis-skills/evals/evals.json 的 T5、关联验证及必要的执行说明。
- **改前基线**　输出的两条文字断言允许首轮仅宣布通用分析。按规则静态对照，这个反例违反 S3。没有据此推断真实宿主已经跳过确认。
- **执行步骤**　把默认交互首轮和非交互例外分别写清楚，检查选项数量及是否停等。
- **验收方法**　重放 --id 5、全部 14 条路径及三条固定响应对照，确认跳过提问不能通过交互验收，合法降级仍可通过。
- **回退办法**　恢复 T5 和相关验收差异，比较其余用例及路径未变。

### 7. 打包前拒绝截断的 PNG 头像

- **优先理由**　校验器承诺校验头像规格，现有正反例可重复。
- **维护影响**　ZIP 校验成功不代表头像可以加载。
- **核对依据**　packaging/workbuddy/package_expert.py:53–56、packaging/workbuddy/package_expert.py:101–105、packaging/workbuddy/RELEASE.md:9–14、packaging/workbuddy/avatars/expert.png
- **目标与范围**　packaging/workbuddy/package_expert.py 及临时目录构建回归测试。
- **改前基线**　截断头像仍保留签名及宽高，构建退出 0，把 346055 字节正常包替换成 67467 字节的坏包。原图本身正常。
- **执行步骤**　按现有标准库约定补充 PNG 必要结构、数据完整性检查，在替换 ZIP 前报告错误。
- **验收方法**　原头像两次构建一致、包内 18 个资源匹配。截断、错误尺寸、校验失败均非零退出，保留上一个有效包。
- **回退办法**　仅恢复打包器和测试快照，在临时目录重新比对原头像产物。

### 8. 补全 WorkBuddy 专家加载路径和浏览器分区

- **优先理由**　新交付路径已经可以本地复现。
- **维护影响**　维护者无法从现图判断何时需要重建专家包，或定位报告页面职责。
- **核对依据**　docs/architecture.md:5–20、docs/architecture.md:30–46、README.zh-CN.md:110、packaging/workbuddy/RELEASE.md:3–18、packaging/workbuddy/package_expert.py:58–87、packaging/workbuddy/agent.md:5–9
- **目标与范围**　docs/architecture.md 中的图和维护入口表。
- **改前基线**　图中缺专家包及 Agent。当前本地 Mermaid 把正文放在 Python 分区，移动跨区连线后归属正确。
- **执行步骤**　补构建器、ZIP、清单和 Agent 调用包内技能的关系，链接构建说明。先在读者分区声明正文再连线。
- **验收方法**　重新渲染 Mermaid，对照 ZIP 引用、三条安装路径、两条分析分支及 CDN 回退方向，验证 README 与构建说明链接。
- **回退办法**　恢复图源及表格对应行，用同一渲染器检查原节点和连线。

### 未纳入本轮执行

| 发现 | 状态 | 原因 | 维护影响 | 核对依据 |
| --- | --- | --- | --- | --- |
| 三宿主当前提交的逐项行为 | 待确认 | 本轮保持真实安装不变，未在三宿主完成同一提交的逐项验收。 | 仅凭 0.18.3 和展开提示词不能证明宿主执行了当前源码。 | docs/跨宿主验收清单.md:5–13、docs/跨宿主验收清单.md:29–56、CHANGELOG.md:7–13 |
| WorkBuddy 线上解析与召唤 | 待确认 | 平台验收需要外部上传和真实任务会话，本轮不对外提交。 | 本地通过不代表平台已接受或可用。 | packaging/workbuddy/RELEASE.md:16–18、packaging/workbuddy/agent.md:5–9 |
| 将跨宿主验收摘要链接到最新场景表 | 可选优化 | 场景表和历史记录都能查到。可精简成按模式核对适用场景的链接，避免误解为所有宿主均需运行非交互用例。 | 摘要仍列 S1–S5，现有清单已列到 S8。 | README.md:21、README.zh-CN.md:21、docs/versioning.md:56、docs/跨宿主验收清单.md:35–42 |

## 执行复核

### 1. 防止同步删除其他工作副本或项目中的文件

**结果**　通过

**实际改动**　sync-to-user.sh:19–23、64–86、107–129 先检查全部目标，识别现有技能的头部名称，并跳过当前源码链接。两份 README 方式 C 写明完整目录。tests/test_install.py 覆盖误指目录和开发链接。

**结构信号增量对照**

- tests/test_install.py 从空文件对照，未发现新的 Python 结构信号。

| 验收 | 实际操作 | 预期 | 观察结果 | 结论 |
| --- | --- | --- | --- | --- |
| 结构 | 运行 bash -n，追踪三宿主目标选择和实际写入位置。 | 任何一次镜像都应在所有目录检查通过之后。 | 语法通过。后一个目标被占用时，三个宿主均没有收到半轮更新。 | 通过 |
| 行为 | 在隔离 HOME 对三宿主运行同步，包含项目根、共享目录、其他技能、源码链接、外部链接和合法覆盖路径。 | 危险目标不删除任何旧文件，合法目标可安装。 | 指向当前源码的链接跳过，指向另一份副本的链接返回 1，独有文件保留。项目根、技能父目录和其他技能均被拒绝，其他宿主没有提前同步。 | 通过 |

### 2. 保留报告段首小数与金额

**结果**　通过

**实际改动**　模板 mdBlock 识别英文编号时要求句点后有空白，保留中文顿号规则。通过 --from-report 重建 examples/sample_report.html。tests/report.test.cjs 直接执行真实模板脚本，补入三位整数部分的小数和两位列表编号混排。

| 验收 | 实际操作 | 预期 | 观察结果 | 结论 |
| --- | --- | --- | --- | --- |
| 结构 | 检查四处调用点与模板词法统计，用本地维护校验器复核。 | 保持同一个解析入口，示例与模板一致。 | 83 个 JavaScript 函数，最长 24 个有效行，最多 3 层、3 个条件项和 7 个决策点。模板 37 项检查通过。 | 通过 |
| 行为 | 运行 node --test tests/report.test.cjs，在 Chrome 对四段正文和列表进行回放。 | 小数完整、普通列表正常、原始示例数据不变。 | Chrome 四处正文完整显示 12.4%、0.8%、3.5K 和 15.6%，Node 也保留 0.85 元。补测 123.45% 与 987.65 元之间连续 11 项的中英编号，列表结构、年份及示例重建均通过。 | 通过 |

### 3. 让安装校验覆盖渲染器和等长升级

**结果**　通过

**实际改动**　sync-to-user.sh:43–57、126–127 在覆盖前检查入口依赖，按校验和同步，保留旧版直接注入模板的路径。

**结构信号增量对照**

- 安装测试对照无新增超阈值项。

| 验收 | 实际操作 | 预期 | 观察结果 | 结论 |
| --- | --- | --- | --- | --- |
| 结构 | 核对脚本的资源检查、链接策略及 rsync 参数。 | 同步前检查资源，跳过当前源码链接。 | 脚本在镜像前检查入口依赖，当前源码链接跳过，外部链接拒绝。 | 通过 |
| 行为 | 使用合成新旧版本和不完整包运行同步脚本，并补测旧版与失败重试。 | 内容一致，缺必要资源时原安装保留，正常旧包仍可安装。 | 方式 C 更新到 0.18.3，缺少入口声明的渲染器时返回 1，旧文件保留。直接使用模板的历史包仍可安装。中断修正后重试，三处各 19 个文件均匹配。 | 通过 |

### 4. 核对双语安装路径与可用分发方式

**结果**　通过

**实际改动**　按维护者确认的分发范围，双语说明保留智能体复制、插件市场和源码同步。技能版本放在 metadata.version，WorkBuddy 构建读取该值，测试对照三份清单。

| 验收 | 实际操作 | 预期 | 观察结果 | 结论 |
| --- | --- | --- | --- | --- |
| 交接 | 核对双语示例与架构图，在三个隔离目录测试首装和升级，运行通用校验与版本比对。 | 安装目录不嵌套，打包版本与各清单一致。 | 双语 README、架构图和发版指引均已按现有安装方式更新。Claude Code、Codex 和 WorkBuddy 在隔离目录首装和升级后均只有一层技能名。通用技能校验通过，包名及清单均使用 0.18.3。 | 通过 |

### 5. 让公开检查识别残缺报告及样本错配

**结果**　通过

**实际改动**　scripts/smoke_test.py:30–155 分开核对正文、图表、样本月度收入、报告往返和提示路径。tests/test_smoke.py 补入残缺输入与等总额反向趋势。

**结构信号增量对照**

- 原 smoke 的 42 行长方法信号消失。修改的脚本与新增测试均无新增超阈值项。

| 验收 | 实际操作 | 预期 | 观察结果 | 结论 |
| --- | --- | --- | --- | --- |
| 结构 | 用 Python AST 对照改前后结构，检查数据与图表的来源。 | 将样本核验和序列化、路径展开独立，减少重复手填。 | smoke 仅组织验证，图表和合计均取自已核对的月度汇总。 | 通过 |
| 行为 | 运行公开命令、独立报告检查和 Python 回归。 | 有效样本通过，残缺输入失败且指出字段，月度反例能被识别。 | 缺背景、概况、结论、图表 option 或错误图表类型，以及合成月收入反转均被拒绝。正常样本、无图但有分析正文的报告、旧样例迁移、14 条提示路径通过。 | 通过 |

### 6. 让 T5 区分交互确认与非交互降级

**结果**　通过

**实际改动**　evals/evals.json:60–70 仅收紧 T5 的预期和断言。docs/跨宿主验收清单.md 补充会话模式与本地回归命令。

| 验收 | 实际操作 | 预期 | 观察结果 | 结论 |
| --- | --- | --- | --- | --- |
| 结构 | 对照旧版和新版的 14 组输入、文件和提示。 | 只调整 T5 判定，保留所有用例的输入。 | 14 条提示和文件列表一致，只有 T5 的结果判据变化。 | 通过 |
| 行为 | 用单例、全量提示对照和三条固定回答核实 T5。 | 交互首轮必须等待，非交互符合条件时可直接降级。 | 单独展开 T5 与全量结果一致，其他 13 项未变。独立判读三条固定响应，交互时直接分析不通过，给足选项并等待、无法交互时声明假设并做标准 EDA 均通过。 | 通过 |

### 7. 打包前拒绝截断的 PNG 头像

**结果**　通过

**实际改动**　packaging/workbuddy/package_expert.py:47–84 在归档前核对 PNG 块长度、校验值、结尾和限长解压结果。tests/test_expert.py 验证旧 ZIP 保留。

**结构信号增量对照**

- 打包器与新增测试无新增超阈值项，仍只依赖 Python 标准库。

| 验收 | 实际操作 | 预期 | 观察结果 | 结论 |
| --- | --- | --- | --- | --- |
| 结构 | 核对 validate_avatar、expert_files 和 build 调用顺序与打包清单。 | 先检查图片，仍按单顶层目录构建并在归档校验后替换。 | 两次均生成 23 项、345973 字节的 ZIP。18 个技能资源匹配源码，包内脚本重建公开示例字节一致。SHA-256 为 dcfd115a4a5bbba466380ce65b14cbe85d5621fe60644d4dd2246cb184a65b67。 | 通过 |
| 行为 | 在临时目录重复打包，并以截断、缺块、错误尺寸及损坏数据替换测试副本中的头像。 | 坏图不能替换原包，正常重建可重复。 | 24 字节头像、缺结尾块、缺数据块、校验值损坏均非零退出，先前有效 ZIP 字节未变。错误宽度同样被拒绝，恢复原图后重建结果一致。 | 通过 |

### 8. 补全 WorkBuddy 专家加载路径和浏览器分区

**结果**　通过

**实际改动**　docs/architecture.md:17–54 增加专家构建、ZIP、清单与 Agent，移后跨区连线并补上维护入口。

| 验收 | 实际操作 | 预期 | 观察结果 | 结论 |
| --- | --- | --- | --- | --- |
| 交接 | 用本地 Mermaid 渲染，测量分区边界并比对实际 ZIP 和相对链接。 | 保留安装、任务分流、CDN 主备回退并能追踪专家包。 | Mermaid 本地预览共 26 个节点、28 条连线、3 个分区。核对节点边界，Agent 在专家包区、Skill 在宿主区、正文在浏览器区。清单指向包内 Agent 和技能，两个引用均可达。 | 通过 |

## 维护导读

### 变更同步目标或覆盖条件

- **当前入口**　sync-to-user.sh::check_destination
- **受影响的调用方**　方式 C 同步到 Claude Code、Codex 和 WorkBuddy。所有选中的目标都通过检查后才开始镜像。
- **核对依据**　sync-to-user.sh:64–86、sync-to-user.sh:107–129、tests/test_install.py:31–104、README.zh-CN.md:114–140

自查步骤

1. 运行 `python3 -B -m unittest discover -s tests -p test_install.py -v`。测试在临时目录使用隔离的宿主目录。
2. 核对误指向项目根、技能父目录、其他技能或外部链接时的拒绝结果。确认其他宿主没有提前更新，指回当前源码的开发链接仍可跳过。

### 调整报告正文中的列表和小数

- **当前入口**　skills/data-analysis-skills/assets/report_template.html:488
- **受影响的调用方**　背景、概况、分析小节和结论共用 mdBlock。示例 HTML 内嵌模板，需要同步重建。
- **核对依据**　skills/data-analysis-skills/assets/report_template.html:487–508、skills/data-analysis-skills/assets/report_template.html:541–548、skills/data-analysis-skills/assets/report_template.html:646–656、tests/report.test.cjs:1–40、examples/README.md:9–14、skills/data-analysis-skills/references/visualization.md:113–122

自查步骤

1. 运行 `node --test tests/report.test.cjs`。确认四处正文保留段首 12.4% 等数字，验证 123.45% 和 987.65 元之间的 11 项列表仍为一个有序列表，覆盖两位编号、句点加空格和中文顿号。按排版规范从 1 开始编号。如果单独从 10 开始，浏览器会按默认起始值 1 排列。
2. 在工作副本内按 examples/README.md 重新生成示例，运行 `python3 -B scripts/smoke_test.py`。在桌面和手机宽度核对示例中的五条发现与七张图。

### 更改包内必要文件或升级方式

- **当前入口**　sync-to-user.sh:43
- **受影响的调用方**　源码同步会镜像技能目录。更改必要文件时应同时检查当前入口和历史版本的兼容性。
- **核对依据**　sync-to-user.sh:43–57、sync-to-user.sh:121–129、tests/test_install.py:31–104

自查步骤

1. 运行 `python3 -B -m unittest discover -s tests -p test_install.py -v`。测试在临时目录使用隔离的宿主目录。
2. 核对同长度同时间戳的新内容已生效。入口引用的渲染器缺失时应保留旧版，历史上直接使用模板的包仍可安装。

### 维护双语安装说明与版本

- **当前入口**　README.zh-CN.md:33
- **受影响的调用方**　两份 README 和架构图给出可用安装方式。WorkBuddy 读取技能的 metadata.version。
- **核对依据**　README.md:33–140、README.zh-CN.md:33–139、docs/versioning.md:145–156、skills/data-analysis-skills/SKILL.md:1–6、packaging/workbuddy/package_expert.py:22–29、tests/test_expert.py:29–40

自查步骤

1. 对照两份说明里的 A、B、C 和架构图，核对三宿主目录与插件支持范围。
2. 运行 `python3 -B -m unittest discover -s tests -v`，确认三宿主均可重复升级，插件版本与专家包文件名、包内清单一致。

### 修改报告字段和样本校验

- **当前入口**　scripts/smoke_test.py::check_report
- **受影响的调用方**　默认冒烟流程和 --report 共享报告检查。月度汇总、图表和序列化往返还依赖公开销售样本。
- **核对依据**　scripts/smoke_test.py:30–155、scripts/smoke_test.py:158–174、tests/test_smoke.py:1–60

自查步骤

1. 运行 `python3 -B -m unittest discover -s tests -p test_smoke.py -v`。检查缺少必要正文、图表配置错误以及总额相同但月度趋势相反的反例。
2. 运行 `python3 -B scripts/smoke_test.py` 和 `python3 -B scripts/smoke_test.py --report examples/sample_report.html`，两者均应通过。

### 调整行业未知时的首轮判定

- **当前入口**　skills/data-analysis-skills/evals/evals.json:60
- **受影响的调用方**　T5 由 prepare_evals.py 展开，验收者按会话是否支持交互选择判据。
- **核对依据**　skills/data-analysis-skills/evals/evals.json:60–70、scripts/prepare_evals.py:14–34、docs/跨宿主验收清单.md:40–69、skills/data-analysis-skills/SKILL.md:41–54

自查步骤

1. 将 /path/to/fixtures 换成含 masked_data.csv 的测试目录，运行 `python3 -B scripts/prepare_evals.py --data-dir /path/to/fixtures --id 5`，核对展开后的文件路径。
2. 在宿主重放。交互首轮应给出 3–4 个选项并等待。无法交互或三轮后仍缺关键口径时，应声明假设并按通用框架分析。

### 更换专家头像或调整构建流程

- **当前入口**　packaging/workbuddy/package_expert.py::validate_avatar
- **受影响的调用方**　expert_files 读取头像，build 在写入正式归档前完成检查。技能资源或专家配置变化后需要重建 ZIP。
- **核对依据**　packaging/workbuddy/package_expert.py:47–90、packaging/workbuddy/package_expert.py:122–145、tests/test_expert.py:1–62、packaging/workbuddy/RELEASE.md:3–18

自查步骤

1. 运行 `python3 -B -m unittest discover -s tests -p test_expert.py -v`。损坏头像应使构建失败并保留上一次的有效 ZIP。
2. 运行 `python3 -B packaging/workbuddy/package_expert.py "$(mktemp -d)"`。核对归档清单、Agent 入口及技能文件，再按 RELEASE.md 单独做平台验收。本地构建不会拦截英文名缺失，上传前还要按清单核对双语字段。

### 维护专家分发与浏览器架构图

- **当前入口**　docs/architecture.md:19
- **受影响的调用方**　打包脚本、清单、Agent 和包内技能共同决定专家调用路径。报告生成后由读者浏览器加载图表和表格库。
- **核对依据**　docs/architecture.md:17–54、packaging/workbuddy/package_expert.py:86–145、skills/data-analysis-skills/assets/report_template.html:711–753

自查步骤

1. 渲染 Mermaid，核对专家、宿主和浏览器三个区域的节点位置与跨区连线。
2. 解包对照清单引用的 Agent 和技能路径。分别阻断主源和全部来源，核对备用库、图表提示和完整静态表格。

**可见范围与待核实事项**　复验基于 9390e6b 及当前未提交改动。11 个 Python 测试、1 个 Node 测试、通用技能校验和 37 项模板检查通过。浏览器验证使用缓存的锁版依赖和模拟断网。三宿主完整会话及 WorkBuddy 平台验收待完成。版本号保持 0.18.3。未改用户实际安装和 dist/workbuddy 的既有包。近 90 天仅一个有效提交日，不据此判断改动热点。

### 维护导读独立复验

**通过**

- 对应导读　调整报告正文中的列表和小数
- 相邻维护任务　检查三位整数部分的小数与两位编号混排，验证自查能否识别这两种回归。
- 独立复验者　独立接手者（新会话，未参与实现或导读编写）
- 找到的修改入口　skills/data-analysis-skills/assets/report_template.html:498
- 核实的调用方及影响　initReport 依次调用 renderBackground、renderOverview、renderAnalysis 和 renderConclusions。四处叙事字段共用 mdBlock 解析列表。
- 实际操作　在临时副本让 123.45% 和 987.65 元分列连续 11 项的列表前后。分别模拟只识别个位编号、误拆三位整数部分的小数。首轮发现原测试漏检这两类错误，补充混排断言后换新副本复验。单独重建示例再跑 Python 冒烟无法识别这两类错误，需同时运行 Node 回归。
- 可区分对错的预期　从 1 开始编号，四处均保留两个小数段落和中间单个有序列表，列表内有 11 项。两种错误模板均应触发断言，恢复后检查通过。
- 观察结果　四处正文的数字和 11 个列表项完整。两种错误都触发 Node 断言，恢复后 Node 与 Python 冒烟通过
- 核对依据　skills/data-analysis-skills/assets/report_template.html:488–507、skills/data-analysis-skills/assets/report_template.html:542、skills/data-analysis-skills/assets/report_template.html:548、skills/data-analysis-skills/assets/report_template.html:646、skills/data-analysis-skills/assets/report_template.html:656、skills/data-analysis-skills/assets/report_template.html:880–883、tests/report.test.cjs:11–18、tests/report.test.cjs:33–39、skills/data-analysis-skills/references/visualization.md:122、scripts/smoke_test.py:147–155

## 本轮复检依据

初检工作区　sha256:e2b80ebcc183f74c6b1bac1901829ec6b317d3a86669cd541375dd05bb61d287

交付工作区　sha256:664f80a67b27d754d305faaed557f4397fe21b81f6a37979141fcfaf5fd965e0

交付版本核对文件　.agents/plugins/marketplace.json、.claude-plugin/marketplace.json、.claude-plugin/plugin.json、.codex-plugin/plugin.json、.gitignore、CHANGELOG.md、LICENSE、README.en.md、README.md、README.zh-CN.md、docs/architecture.md、docs/versioning.md、docs/跨宿主验收清单.md、examples/README.md、examples/sample_report.html、examples/smoke/sales.csv、examples/smoke/stores.csv、packaging/workbuddy/README.md、packaging/workbuddy/RELEASE.md、packaging/workbuddy/agent.md、packaging/workbuddy/avatars/expert.png、packaging/workbuddy/expert.json、packaging/workbuddy/package_expert.py、scripts/prepare_evals.py、scripts/smoke_test.py、skills/data-analysis-skills/SKILL.md、skills/data-analysis-skills/assets/report_template.html、skills/data-analysis-skills/evals/evals.json、skills/data-analysis-skills/industries/construction.md、skills/data-analysis-skills/industries/corporate-finance.md、skills/data-analysis-skills/industries/education.md、skills/data-analysis-skills/industries/fund.md、skills/data-analysis-skills/industries/general.md、skills/data-analysis-skills/industries/real-estate.md、skills/data-analysis-skills/industries/retail.md、skills/data-analysis-skills/industries/saas.md、skills/data-analysis-skills/industries/self-media.md、skills/data-analysis-skills/references/ab-testing.md、skills/data-analysis-skills/references/causal-inference.md、skills/data-analysis-skills/references/data-sources.md、skills/data-analysis-skills/references/machine-learning.md、skills/data-analysis-skills/references/time-series.md、skills/data-analysis-skills/references/visualization.md、skills/data-analysis-skills/scripts/render_report.py、sync-to-user.sh、tests/report.test.cjs、tests/test_expert.py、tests/test_install.py、tests/test_smoke.py

**公开安装可重复升级**　在空目录首装，再对旧版重放升级，检查相邻技能并对照 Codex 官方加载位置。

预期　首次安装和已有安装升级均成功，目标 SKILL.md 为新版、相邻技能不变，Codex 项目级文档指向 .agents/skills。

实测　三种隔离宿主的首装与重复升级通过，19 个文件均与源码一致，相邻技能未变。项目级路径与 [Codex 技能说明](https://developers.openai.com/codex/skills/) 一致。

**合法报告文本的 JSON 注入**　按公开方式向模板注入带普通 HTML 标记的报告标题并检查脚本。

预期　样本文本原样呈现，脚本语法有效、正文和图表可渲染，既有样例数据结构兼容。

实测　普通 HTML 标记、U+2028 和 U+2029 的 JSON 往返一致，内联脚本通过 Node 语法检查。浏览器标题保留原文且未创建 em 元素。

**英中报告界面语言一致**　向当前模板注入 meta.lang=en 和英文报告数据，在 Chromium 读取文案与根节点语言。

预期　英语样本的 lang、目录、六段标题、图表与表格提示和打印按钮为英语，普通中文样本仍正常。

实测　Chrome 159 在 1500 与 390 像素宽度均显示中文示例和英文报告，英文目录、页码、搜索、优先级、打印入口与 lang 正确。

**图表依赖失败可诊断**　Chromium 阻止图表与表格的两个 CDN，再开合成报告到表格回退完成。

预期　CDN 双失败时图框显示明确提示并结束轮询，正文与表格全量保留，健康 CDN 仍正常交互。

实测　临时缓存锁版依赖，主源失败后两库均恢复，全部阻断时显示两条图表提示，保留 20 和 21 行。Node 中每库最多两次请求，迟到的主源没有覆盖备源。

**当前版本验收可重放**　对照 v0.18.3 变更记录，解包 HEAD Git 归档尝试运行公开校验并统计 eval 输入引用。

预期　干净克隆能跑最小合成验收，14 条提示不依赖作者路径，公开版本与宿主证据标明实际受测版本和待测项。

实测　最终副本的公开冒烟、独立报告检查和 quick_validate.py 校验通过。14 条用例都可展开，缺少输入退出 1。项目声明版本保持 0.18.3。

**完整报告门禁例外一致**　对照普通缺信息、单源用户已明确、信息充分但多源策略缺失和非交互输入四类样例的规则。

预期　四类样例可分别得出停等、直通、确认关系和标准 EDA 降级，门禁验收口径一致。

实测　按规则重新核对 S1、S6、S7 和 S8，分别应停等、直接分析、确认多源关系、声明假设并按通用框架处理。未将规则核对计作真实宿主会话。

**报告初始化职责可独立验证**　对匿名初始化层按 JS 词法行统计；浏览器与 Node 回放西文/中文报告、表格边界、排序、目录、打印和图表配置。

预期　主初始化只负责顺序，图表、表格、目录可以各自修改；复验 20/21 行、完整回退、分页、排序、颜色兜底和打印绑定。

实测　initReport 仍为 19 个有效行。中英报告重放，20 行静态、21 行分页 15 加 6，金额升序、搜索、目录跳转、一次键盘打印、默认 24 与显式 35 像素均通过。

**公开示例与模板同源**　从公开示例提取原 JSON 并注入现模板，移除两者数据后比较。

预期　示例除注入的数据外与最终模板一致，原 5 条核心发现和 7 图交互仍可看到。

实测　当前示例及旧报告转换后重建均与最终示例逐字节相同，旧数据只有四个非有限值替换成 null。中文示例在两种视口均有 5 条发现、7 张图。

**Skill 安装到报告渲染的架构图**　沿现有安装路径、两条分析路径和 HTML 浏览器打开路径逐条比对现图与实际入口。

预期　图示能从安装渠道追到宿主、分析分支、JSON 与浏览器 CDN，并用版本库内可读源码进行预览。

实测　已核对 A、B、C 三条安装途径、任务分流、分析到 HTML 及浏览器回退关系。两份 README 与架构页 15 处相对链接可达。

**三宿主现场验收**　读取现有安装并在三宿主按指定版本完成验收。

预期　记录实际安装版本和当前 T1–T14/S1–S5 结果。

实测　本机 Codex 和 WorkBuddy 目录中同版本内容与当前源码不同，Claude 默认用户级位置未见该技能。三宿主未逐项跑完当前工作区的适用 S1–S8 和 T1–T14。

**专家构建脚本职责核对**　沿 read_skill、expert_files、build、main 核实职责并扫描 Python 结构。

预期　构建与资源收集分开，主入口只协调参数和错误。

实测　打包脚本将头像结构和压缩流校验独立于清单生成，构建逻辑保留临时文件和校验后替换。Python 结构扫描未新增超阈值项。

**专家包可复现构建**　从 9390e6b 独立构建两次并解压，用内置脚本重建公开示例。

预期　单顶层目录，18 个技能资源与源码相同，重建示例一致。

实测　两次均生成 23 项、345973 字节的 ZIP。18 个技能资源匹配源码，包内脚本重建公开示例字节一致。SHA-256 为 dcfd115a4a5bbba466380ce65b14cbe85d5621fe60644d4dd2246cb184a65b67。

**同步目录边界**　隔离 HOME 下将宿主目标链接至含 local-notes.md 的另一份源码，再将 Codex 覆盖目录指向带标记文件的模拟项目根和 skills 父目录。

预期　指向当前源码的链接可跳过，其他链接和范围不明确的非空目录不应被清理。

实测　指向当前源码的链接跳过，指向另一份副本的链接返回 1，独有文件保留。项目根、技能父目录和其他技能均被拒绝，其他宿主没有提前同步

**叙事段首小数保真**　给四个 narrative 依次写入 12.4%、0.8%、3.5K、15.6% 开头的段落，并对照 1. First、3、Third 和 2025.。

预期　小数金额逐字保留。只有符合契约的编号才进入列表。

实测　Chrome 四处正文完整显示 12.4%、0.8%、3.5K 和 15.6%，Node 也保留 0.85 元。补测 123.45% 与 987.65 元之间连续 11 项的中英编号，列表结构、年份及示例重建均通过

**同步内容完整性与等长升级**　在临时旧安装中改写等长版本号并保持修改时间，运行同步脚本。另以缺少声明所需渲染器的包重试。

预期　完整包应更新到新内容，入口仍引用渲染器的残包应在覆盖旧安装前失败。

实测　方式 C 更新到 0.18.3，缺少入口声明的渲染器时返回 1，旧文件保留。直接使用模板的历史包仍可安装。中断修正后重试，三处各 19 个文件均匹配。

**双语安装说明与宿主路径**　对照中英文安装示例的三宿主路径，检查首次安装和升级后的技能目录。

预期　旧安装就地更新，目录只含一层技能名，双语指引与实际可用的安装途径一致。

实测　双语 README、架构图和发版指引均已按现有安装方式更新。Claude Code、Codex 和 WorkBuddy 在隔离目录首装和升级后均只有一层技能名。

**公开报告结构与样本校验**　移除三段正文或已有图的 option，再运行 --report。另保持总收入 18000 和订单 180，将月收入换成 7000、6000、5000 后运行 smoke。

预期　拒绝缺失章节或已有图缺必要配置。样例结论与月数据对得上。

实测　缺背景、概况、结论、图表 option 或错误图表类型，以及合成月收入反转均被拒绝。正常样本、无图但有分析正文的报告、旧样例迁移、14 条提示路径通过。

**行业不明时的交互用例判定**　运行 prepare_evals.py --id 5，再对照交互首轮只说明直接按中性框架分析、提供选项并等待、非交互降级三种响应。

预期　交互首轮应提供 3–4 个选项并等待。确实不能交互或三轮后仍缺关键口径才能按降级条件验收。

实测　单独展开 T5 与全量结果一致，其他 13 项未变。独立判读三条固定响应，交互时直接分析不通过，给足选项并等待、无法交互时声明假设并做标准 EDA 均通过。

**损坏头像不覆盖有效专家包**　先用仓库头像构建，再只保留 PNG 的前 24 字节，在相同输出目录重建。

预期　无效图片应在替换现有 ZIP 前被拒绝。

实测　24 字节头像、缺结尾块、缺数据块、校验值损坏均非零退出，先前有效 ZIP 字节未变。错误宽度同样被拒绝，恢复原图后重建结果一致。

**专家分发和浏览器边界图**　对照 9390e6b 的独立专家构建和包内清单、Agent、技能入口，渲染当前 Mermaid，核对分区。

预期　读者能沿专家 ZIP 追到技能和 HTML，正文在浏览器分区。

实测　Mermaid 本地预览共 26 个节点、28 条连线、3 个分区。核对节点边界，Agent 在专家包区、Skill 在宿主区、正文在浏览器区。清单指向包内 Agent 和技能，两个引用均可达。

**WorkBuddy 平台验收**　按构建说明核对 ZIP 和平台验收所需步骤。

预期　平台能解析专家并调用内置技能交付报告。

实测　完成本地专家 ZIP 构建、解包和生成报告。没有向 WorkBuddy 平台上传，线上解析、召唤和交付待验证。

<!-- project-architect-recheck-v1 {"workspace":"sha256:664f80a67b27d754d305faaed557f4397fe21b81f6a37979141fcfaf5fd965e0","initial_workspace":"sha256:e2b80ebcc183f74c6b1bac1901829ec6b317d3a86669cd541375dd05bb61d287","coverage":{"selected":[{"check":"必要文档","unit":"安装、发布、验证与项目指引"},{"check":"架构图","unit":"装载、分析和报告生成"},{"check":"目录结构","unit":"技能包、示例与发布产物"},{"check":"代码异味","unit":"报告渲染与三宿主同步脚本"},{"check":"代码异味","unit":"WorkBuddy 专家包构建脚本"},{"check":"行为验证","unit":"HTML 报告模板与公开验收"},{"check":"行为验证","unit":"三宿主同步与升级"},{"check":"行为验证","unit":"WorkBuddy 专家包构建与校验"}],"results":[{"check":"必要文档","unit":"安装、发布、验证与项目指引","status":"已查","verdict":"通过"},{"check":"架构图","unit":"装载、分析和报告生成","status":"已查","verdict":"通过"},{"check":"目录结构","unit":"技能包、示例与发布产物","status":"已查","verdict":"通过"},{"check":"代码异味","unit":"报告渲染与三宿主同步脚本","status":"已查","verdict":"通过"},{"check":"代码异味","unit":"WorkBuddy 专家包构建脚本","status":"已查","verdict":"通过"},{"check":"行为验证","unit":"HTML 报告模板与公开验收","status":"已查","verdict":"通过"},{"check":"行为验证","unit":"三宿主同步与升级","status":"部分已查","verdict":"待确认","reason":"契约兼容：当前提交在三宿主的 S1–S8 和 T1–T14 尚未逐项实跑。"},{"check":"行为验证","unit":"WorkBuddy 专家包构建与校验","status":"部分已查","verdict":"待确认","reason":"契约兼容：未向 WorkBuddy 平台上传，线上解析、实际召唤与平台验收待确认。"}]},"cases":[{"target":"公开安装可重复升级","check":"行为验证","unit":"三宿主同步与升级","operation":"在空目录首装，再对旧版重放升级，检查相邻技能并对照 Codex 官方加载位置。","expected":"首次安装和已有安装升级均成功，目标 SKILL.md 为新版、相邻技能不变，Codex 项目级文档指向 .agents/skills。","result":"通过","observed":"三种隔离宿主的首装与重复升级通过，19 个文件均与源码一致，相邻技能未变。项目级路径与 [Codex 技能说明](https://developers.openai.com/codex/skills/) 一致。","decision":"通过","fixed":true,"workspace":"sha256:664f80a67b27d754d305faaed557f4397fe21b81f6a37979141fcfaf5fd965e0"},{"target":"合法报告文本的 JSON 注入","check":"行为验证","unit":"HTML 报告模板与公开验收","operation":"按公开方式向模板注入带普通 HTML 标记的报告标题并检查脚本。","expected":"样本文本原样呈现，脚本语法有效、正文和图表可渲染，既有样例数据结构兼容。","result":"通过","observed":"普通 HTML 标记、U+2028 和 U+2029 的 JSON 往返一致，内联脚本通过 Node 语法检查。浏览器标题保留原文且未创建 em 元素。","decision":"通过","fixed":true,"workspace":"sha256:664f80a67b27d754d305faaed557f4397fe21b81f6a37979141fcfaf5fd965e0"},{"target":"英中报告界面语言一致","check":"行为验证","unit":"HTML 报告模板与公开验收","operation":"向当前模板注入 meta.lang=en 和英文报告数据，在 Chromium 读取文案与根节点语言。","expected":"英语样本的 lang、目录、六段标题、图表与表格提示和打印按钮为英语，普通中文样本仍正常。","result":"通过","observed":"Chrome 159 在 1500 与 390 像素宽度均显示中文示例和英文报告，英文目录、页码、搜索、优先级、打印入口与 lang 正确。","decision":"通过","fixed":true,"workspace":"sha256:664f80a67b27d754d305faaed557f4397fe21b81f6a37979141fcfaf5fd965e0"},{"target":"图表依赖失败可诊断","check":"行为验证","unit":"HTML 报告模板与公开验收","operation":"Chromium 阻止图表与表格的两个 CDN，再开合成报告到表格回退完成。","expected":"CDN 双失败时图框显示明确提示并结束轮询，正文与表格全量保留，健康 CDN 仍正常交互。","result":"通过","observed":"临时缓存锁版依赖，主源失败后两库均恢复，全部阻断时显示两条图表提示，保留 20 和 21 行。Node 中每库最多两次请求，迟到的主源没有覆盖备源。","decision":"通过","fixed":true,"workspace":"sha256:664f80a67b27d754d305faaed557f4397fe21b81f6a37979141fcfaf5fd965e0"},{"target":"当前版本验收可重放","check":"必要文档","unit":"安装、发布、验证与项目指引","operation":"对照 v0.18.3 变更记录，解包 HEAD Git 归档尝试运行公开校验并统计 eval 输入引用。","expected":"干净克隆能跑最小合成验收，14 条提示不依赖作者路径，公开版本与宿主证据标明实际受测版本和待测项。","result":"通过","observed":"最终副本的公开冒烟、独立报告检查和 quick_validate.py 校验通过。14 条用例都可展开，缺少输入退出 1。项目声明版本保持 0.18.3。","decision":"通过","fixed":true,"workspace":"sha256:664f80a67b27d754d305faaed557f4397fe21b81f6a37979141fcfaf5fd965e0"},{"target":"完整报告门禁例外一致","check":"必要文档","unit":"安装、发布、验证与项目指引","operation":"对照普通缺信息、单源用户已明确、信息充分但多源策略缺失和非交互输入四类样例的规则。","expected":"四类样例可分别得出停等、直通、确认关系和标准 EDA 降级，门禁验收口径一致。","result":"通过","observed":"按规则重新核对 S1、S6、S7 和 S8，分别应停等、直接分析、确认多源关系、声明假设并按通用框架处理。未将规则核对计作真实宿主会话。","decision":"通过","fixed":true,"workspace":"sha256:664f80a67b27d754d305faaed557f4397fe21b81f6a37979141fcfaf5fd965e0"},{"target":"报告初始化职责可独立验证","check":"代码异味","unit":"报告渲染与三宿主同步脚本","operation":"对匿名初始化层按 JS 词法行统计；浏览器与 Node 回放西文/中文报告、表格边界、排序、目录、打印和图表配置。","expected":"主初始化只负责顺序，图表、表格、目录可以各自修改；复验 20/21 行、完整回退、分页、排序、颜色兜底和打印绑定。","result":"通过","observed":"initReport 仍为 19 个有效行。中英报告重放，20 行静态、21 行分页 15 加 6，金额升序、搜索、目录跳转、一次键盘打印、默认 24 与显式 35 像素均通过。","decision":"通过","fixed":true,"workspace":"sha256:664f80a67b27d754d305faaed557f4397fe21b81f6a37979141fcfaf5fd965e0"},{"target":"公开示例与模板同源","check":"目录结构","unit":"技能包、示例与发布产物","operation":"从公开示例提取原 JSON 并注入现模板，移除两者数据后比较。","expected":"示例除注入的数据外与最终模板一致，原 5 条核心发现和 7 图交互仍可看到。","result":"通过","observed":"当前示例及旧报告转换后重建均与最终示例逐字节相同，旧数据只有四个非有限值替换成 null。中文示例在两种视口均有 5 条发现、7 张图。","decision":"通过","fixed":true,"workspace":"sha256:664f80a67b27d754d305faaed557f4397fe21b81f6a37979141fcfaf5fd965e0"},{"target":"Skill 安装到报告渲染的架构图","check":"架构图","unit":"装载、分析和报告生成","operation":"沿现有安装路径、两条分析路径和 HTML 浏览器打开路径逐条比对现图与实际入口。","expected":"图示能从安装渠道追到宿主、分析分支、JSON 与浏览器 CDN，并用版本库内可读源码进行预览。","result":"通过","observed":"已核对 A、B、C 三条安装途径、任务分流、分析到 HTML 及浏览器回退关系。两份 README 与架构页 15 处相对链接可达。","decision":"通过","fixed":true,"workspace":"sha256:664f80a67b27d754d305faaed557f4397fe21b81f6a37979141fcfaf5fd965e0"},{"target":"三宿主现场验收","check":"行为验证","unit":"三宿主同步与升级","operation":"读取现有安装并在三宿主按指定版本完成验收。","expected":"记录实际安装版本和当前 T1–T14/S1–S5 结果。","result":"待验证","observed":"本机 Codex 和 WorkBuddy 目录中同版本内容与当前源码不同，Claude 默认用户级位置未见该技能。三宿主未逐项跑完当前工作区的适用 S1–S8 和 T1–T14。","decision":"待确认","fixed":false,"workspace":"sha256:664f80a67b27d754d305faaed557f4397fe21b81f6a37979141fcfaf5fd965e0"},{"target":"专家构建脚本职责核对","check":"代码异味","unit":"WorkBuddy 专家包构建脚本","operation":"沿 read_skill、expert_files、build、main 核实职责并扫描 Python 结构。","expected":"构建与资源收集分开，主入口只协调参数和错误。","result":"通过","observed":"打包脚本将头像结构和压缩流校验独立于清单生成，构建逻辑保留临时文件和校验后替换。Python 结构扫描未新增超阈值项。","decision":"通过","fixed":false,"workspace":"sha256:664f80a67b27d754d305faaed557f4397fe21b81f6a37979141fcfaf5fd965e0"},{"target":"专家包可复现构建","check":"行为验证","unit":"WorkBuddy 专家包构建与校验","operation":"从 9390e6b 独立构建两次并解压，用内置脚本重建公开示例。","expected":"单顶层目录，18 个技能资源与源码相同，重建示例一致。","result":"通过","observed":"两次均生成 23 项、345973 字节的 ZIP。18 个技能资源匹配源码，包内脚本重建公开示例字节一致。SHA-256 为 dcfd115a4a5bbba466380ce65b14cbe85d5621fe60644d4dd2246cb184a65b67。","decision":"通过","fixed":false,"workspace":"sha256:664f80a67b27d754d305faaed557f4397fe21b81f6a37979141fcfaf5fd965e0"},{"target":"同步目录边界","check":"代码异味","unit":"报告渲染与三宿主同步脚本","operation":"隔离 HOME 下将宿主目标链接至含 local-notes.md 的另一份源码，再将 Codex 覆盖目录指向带标记文件的模拟项目根和 skills 父目录。","expected":"指向当前源码的链接可跳过，其他链接和范围不明确的非空目录不应被清理。","result":"通过","observed":"指向当前源码的链接跳过，指向另一份副本的链接返回 1，独有文件保留。项目根、技能父目录和其他技能均被拒绝，其他宿主没有提前同步","decision":"已修复","fixed":true,"workspace":"sha256:664f80a67b27d754d305faaed557f4397fe21b81f6a37979141fcfaf5fd965e0"},{"target":"叙事段首小数保真","check":"行为验证","unit":"HTML 报告模板与公开验收","operation":"给四个 narrative 依次写入 12.4%、0.8%、3.5K、15.6% 开头的段落，并对照 1. First、3、Third 和 2025.。","expected":"小数金额逐字保留。只有符合契约的编号才进入列表。","result":"通过","observed":"Chrome 四处正文完整显示 12.4%、0.8%、3.5K 和 15.6%，Node 也保留 0.85 元。补测 123.45% 与 987.65 元之间连续 11 项的中英编号，列表结构、年份及示例重建均通过","decision":"已修复","fixed":true,"workspace":"sha256:664f80a67b27d754d305faaed557f4397fe21b81f6a37979141fcfaf5fd965e0"},{"target":"同步内容完整性与等长升级","check":"行为验证","unit":"三宿主同步与升级","operation":"在临时旧安装中改写等长版本号并保持修改时间，运行同步脚本。另以缺少声明所需渲染器的包重试。","expected":"完整包应更新到新内容，入口仍引用渲染器的残包应在覆盖旧安装前失败。","result":"通过","observed":"方式 C 更新到 0.18.3，缺少入口声明的渲染器时返回 1，旧文件保留。直接使用模板的历史包仍可安装。中断修正后重试，三处各 19 个文件均匹配。","decision":"已修复","fixed":true,"workspace":"sha256:664f80a67b27d754d305faaed557f4397fe21b81f6a37979141fcfaf5fd965e0"},{"target":"双语安装说明与宿主路径","check":"必要文档","unit":"安装、发布、验证与项目指引","operation":"对照中英文安装示例的三宿主路径，检查首次安装和升级后的技能目录。","expected":"旧安装就地更新，目录只含一层技能名，双语指引与实际可用的安装途径一致。","result":"通过","observed":"双语 README、架构图和发版指引均已按现有安装方式更新。Claude Code、Codex 和 WorkBuddy 在隔离目录首装和升级后均只有一层技能名。","decision":"已修复","fixed":true,"workspace":"sha256:664f80a67b27d754d305faaed557f4397fe21b81f6a37979141fcfaf5fd965e0"},{"target":"公开报告结构与样本校验","check":"行为验证","unit":"HTML 报告模板与公开验收","operation":"移除三段正文或已有图的 option，再运行 \u002d\u002dreport。另保持总收入 18000 和订单 180，将月收入换成 7000、6000、5000 后运行 smoke。","expected":"拒绝缺失章节或已有图缺必要配置。样例结论与月数据对得上。","result":"通过","observed":"缺背景、概况、结论、图表 option 或错误图表类型，以及合成月收入反转均被拒绝。正常样本、无图但有分析正文的报告、旧样例迁移、14 条提示路径通过。","decision":"已修复","fixed":true,"workspace":"sha256:664f80a67b27d754d305faaed557f4397fe21b81f6a37979141fcfaf5fd965e0"},{"target":"行业不明时的交互用例判定","check":"行为验证","unit":"HTML 报告模板与公开验收","operation":"运行 prepare_evals.py \u002d\u002did 5，再对照交互首轮只说明直接按中性框架分析、提供选项并等待、非交互降级三种响应。","expected":"交互首轮应提供 3–4 个选项并等待。确实不能交互或三轮后仍缺关键口径才能按降级条件验收。","result":"通过","observed":"单独展开 T5 与全量结果一致，其他 13 项未变。独立判读三条固定响应，交互时直接分析不通过，给足选项并等待、无法交互时声明假设并做标准 EDA 均通过。","decision":"已修复","fixed":true,"workspace":"sha256:664f80a67b27d754d305faaed557f4397fe21b81f6a37979141fcfaf5fd965e0"},{"target":"损坏头像不覆盖有效专家包","check":"行为验证","unit":"WorkBuddy 专家包构建与校验","operation":"先用仓库头像构建，再只保留 PNG 的前 24 字节，在相同输出目录重建。","expected":"无效图片应在替换现有 ZIP 前被拒绝。","result":"通过","observed":"24 字节头像、缺结尾块、缺数据块、校验值损坏均非零退出，先前有效 ZIP 字节未变。错误宽度同样被拒绝，恢复原图后重建结果一致。","decision":"已修复","fixed":true,"workspace":"sha256:664f80a67b27d754d305faaed557f4397fe21b81f6a37979141fcfaf5fd965e0"},{"target":"专家分发和浏览器边界图","check":"架构图","unit":"装载、分析和报告生成","operation":"对照 9390e6b 的独立专家构建和包内清单、Agent、技能入口，渲染当前 Mermaid，核对分区。","expected":"读者能沿专家 ZIP 追到技能和 HTML，正文在浏览器分区。","result":"通过","observed":"Mermaid 本地预览共 26 个节点、28 条连线、3 个分区。核对节点边界，Agent 在专家包区、Skill 在宿主区、正文在浏览器区。清单指向包内 Agent 和技能，两个引用均可达。","decision":"已修复","fixed":true,"workspace":"sha256:664f80a67b27d754d305faaed557f4397fe21b81f6a37979141fcfaf5fd965e0"},{"target":"WorkBuddy 平台验收","check":"行为验证","unit":"WorkBuddy 专家包构建与校验","operation":"按构建说明核对 ZIP 和平台验收所需步骤。","expected":"平台能解析专家并调用内置技能交付报告。","result":"待验证","observed":"完成本地专家 ZIP 构建、解包和生成报告。没有向 WorkBuddy 平台上传，线上解析、召唤和交付待验证。","decision":"待确认","fixed":false,"workspace":"sha256:664f80a67b27d754d305faaed557f4397fe21b81f6a37979141fcfaf5fd965e0"}],"files":[".agents/plugins/marketplace.json",".claude-plugin/marketplace.json",".claude-plugin/plugin.json",".codex-plugin/plugin.json",".gitignore","CHANGELOG.md","LICENSE","README.en.md","README.md","README.zh-CN.md","docs/architecture.md","docs/versioning.md","docs/跨宿主验收清单.md","examples/README.md","examples/sample_report.html","examples/smoke/sales.csv","examples/smoke/stores.csv","packaging/workbuddy/README.md","packaging/workbuddy/RELEASE.md","packaging/workbuddy/agent.md","packaging/workbuddy/avatars/expert.png","packaging/workbuddy/expert.json","packaging/workbuddy/package_expert.py","scripts/prepare_evals.py","scripts/smoke_test.py","skills/data-analysis-skills/SKILL.md","skills/data-analysis-skills/assets/report_template.html","skills/data-analysis-skills/evals/evals.json","skills/data-analysis-skills/industries/construction.md","skills/data-analysis-skills/industries/corporate-finance.md","skills/data-analysis-skills/industries/education.md","skills/data-analysis-skills/industries/fund.md","skills/data-analysis-skills/industries/general.md","skills/data-analysis-skills/industries/real-estate.md","skills/data-analysis-skills/industries/retail.md","skills/data-analysis-skills/industries/saas.md","skills/data-analysis-skills/industries/self-media.md","skills/data-analysis-skills/references/ab-testing.md","skills/data-analysis-skills/references/causal-inference.md","skills/data-analysis-skills/references/data-sources.md","skills/data-analysis-skills/references/machine-learning.md","skills/data-analysis-skills/references/time-series.md","skills/data-analysis-skills/references/visualization.md","skills/data-analysis-skills/scripts/render_report.py","sync-to-user.sh","tests/report.test.cjs","tests/test_expert.py","tests/test_install.py","tests/test_smoke.py"],"initial_files":[".agents/plugins/marketplace.json",".claude-plugin/marketplace.json",".claude-plugin/plugin.json",".codex-plugin/plugin.json",".gitignore","CHANGELOG.md","LICENSE","README.en.md","README.md","README.zh-CN.md","docs/architecture.md","docs/versioning.md","docs/跨宿主验收清单.md","examples/README.md","examples/sample_report.html","examples/smoke/sales.csv","examples/smoke/stores.csv","packaging/workbuddy/README.md","packaging/workbuddy/RELEASE.md","packaging/workbuddy/agent.md","packaging/workbuddy/avatars/expert.png","packaging/workbuddy/expert.json","packaging/workbuddy/package_expert.py","scripts/prepare_evals.py","scripts/smoke_test.py","skills/data-analysis-skills/SKILL.md","skills/data-analysis-skills/assets/report_template.html","skills/data-analysis-skills/evals/evals.json","skills/data-analysis-skills/industries/construction.md","skills/data-analysis-skills/industries/corporate-finance.md","skills/data-analysis-skills/industries/education.md","skills/data-analysis-skills/industries/fund.md","skills/data-analysis-skills/industries/general.md","skills/data-analysis-skills/industries/real-estate.md","skills/data-analysis-skills/industries/retail.md","skills/data-analysis-skills/industries/saas.md","skills/data-analysis-skills/industries/self-media.md","skills/data-analysis-skills/references/ab-testing.md","skills/data-analysis-skills/references/causal-inference.md","skills/data-analysis-skills/references/data-sources.md","skills/data-analysis-skills/references/machine-learning.md","skills/data-analysis-skills/references/time-series.md","skills/data-analysis-skills/references/visualization.md","skills/data-analysis-skills/scripts/render_report.py","sync-to-user.sh"],"initial_coverage":{"selected":[{"check":"必要文档","unit":"安装、发布、验证与项目指引"},{"check":"架构图","unit":"装载、分析和报告生成"},{"check":"目录结构","unit":"技能包、示例与发布产物"},{"check":"代码异味","unit":"报告渲染与三宿主同步脚本"},{"check":"代码异味","unit":"WorkBuddy 专家包构建脚本"},{"check":"行为验证","unit":"HTML 报告模板与公开验收"},{"check":"行为验证","unit":"三宿主同步与升级"},{"check":"行为验证","unit":"WorkBuddy 专家包构建与校验"}],"results":[{"check":"必要文档","unit":"安装、发布、验证与项目指引","status":"已查","verdict":"未通过"},{"check":"架构图","unit":"装载、分析和报告生成","status":"已查","verdict":"未通过"},{"check":"目录结构","unit":"技能包、示例与发布产物","status":"已查","verdict":"通过"},{"check":"代码异味","unit":"报告渲染与三宿主同步脚本","status":"已查","verdict":"未通过"},{"check":"代码异味","unit":"WorkBuddy 专家包构建脚本","status":"已查","verdict":"通过"},{"check":"行为验证","unit":"HTML 报告模板与公开验收","status":"已查","verdict":"未通过"},{"check":"行为验证","unit":"三宿主同步与升级","status":"部分已查","verdict":"未通过","reason":"契约兼容：当前提交在三宿主的 S1–S8 和 T1–T14 尚未逐项实跑。"},{"check":"行为验证","unit":"WorkBuddy 专家包构建与校验","status":"部分已查","verdict":"未通过","reason":"契约兼容：未向 WorkBuddy 平台上传，线上解析、实际召唤与平台验收待确认。"}]}} -->
