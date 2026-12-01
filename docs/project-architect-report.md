<!-- project-architect-skills sha256=1600f9e917559ec9876f22e569d219ab26ecfc66b610b3d86b367dc5cc76040a -->

# 项目治理报告

最终工作区复检（安装、发布、验证与项目指引、装载、分析和报告生成、技能包、示例与发布产物、报告渲染与三宿主同步脚本、HTML 报告模板与公开验收、三宿主同步与 SkillHub 升级）。已修复 9 项，待确认 1 项。
覆盖尚不完整的入口　三宿主同步与 SkillHub 升级。

| 入口 | 问题或用例 | 当前状态 | 来源 | 实测 |
| --- | --- | --- | --- | --- |
| 三宿主同步与 SkillHub 升级 | 公开安装可重复升级 | 已修复 | 本轮 | 初检　原命令首装成功，非空旧安装时 mv 退出 1，旧 Skill 保留；两版 README 均写 .codex/skills。收尾　首装、同秒同大小升级通过。缺资源和符号链接目标得到非零退出，旧包或源码完整。 |
| HTML 报告模板与公开验收 | 合法报告文本的 JSON 注入 | 已修复 | 本轮 | 初检　HTML 提取到截断的脚本，Node 语法检查退出 1。收尾　JSON 往返一致，HTML 标题按文本显示而无意外元素，浏览器图表正常。 |
| HTML 报告模板与公开验收 | 英中报告界面语言一致 | 已修复 | 本轮 | 初检　英文标题正确，根节点 zh-CN，章节、目录、搜索和打印为中文。收尾　中文样例 5 项发现和 7 图。英文 lang、目录、页码、搜索、优先级与导出全部符合。 |
| HTML 报告模板与公开验收 | 图表依赖失败可诊断 | 已修复 | 本轮 | 初检　Chart canvas 缺失，图内文本为空；21 行表格回退完整；代码每 300ms 重新排队。收尾　只阻断主源后两库备源均可渲染。阻断全部源后正文保留，表格为 20/21 行，两个图各显示提示；Node 验证两次最多和迟到恢复。 |
| 安装、发布、验证与项目指引 | 当前版本验收可重放 | 已修复 | 本轮 | 初检　14 条提示依赖作者路径，15 类输入未入库，公开校验脚本缺失；README 仍写现行全部通过，CHANGELOG 说明新版未跑。收尾　合成收入、报告往返、样例重建、14 条路径展开通过。缺输入给出清晰非零错误。四版本同为 0.18.3，预检通过。 |
| 安装、发布、验证与项目指引 | 完整报告门禁例外一致 | 已修复 | 本轮 | 初检　阶段 1 免问句仅列行业、目标、受众；跨宿主硬性写必须等回复；非交互另有明确降级。收尾　四个场景分别落在预期行，出现缺关系的 EDA 分析全部各源。真实宿主执行另记待验证。 |
| 报告渲染与三宿主同步脚本 | 报告初始化职责可独立验证 | 已修复 | 本轮 | 初检　IIFE 281 个物理行，排除嵌套函数仍有 80 个本层有效行。收尾　initReport 19 个非空代码行。20/21 行阈值、数字排序、页二 6 行、兜底 24px、显式 35px、目录与一次打印调用均通过。 |
| 技能包、示例与发布产物 | 公开示例与模板同源 | 已修复 | 本轮 | 初检　旧示例缺 v0.18.1 色板、图表样式兜底；复用原数据即可重建。收尾　示例与模板一致。两图首点的四个旧非有限数规范化为 null，其余载荷一致；5 条发现与 7 张图通过。 |
| 装载、分析和报告生成 | Skill 安装到报告渲染的架构图 | 已修复 | 本轮 | 初检　现图能看到资源与 JSON 到报告，分发、宿主、分析分支和 CDN 边界不在同一视图。收尾　本地 Mermaid 成功生成图，README 两个引用及治理相关文档链接存在。 |
| 三宿主同步与 SkillHub 升级 | 现场宿主与实际市场包 | 待确认 | 本轮 | 最终技能 19 文件通过三目标隔离同步和 SkillHub 本地打包。SkillHub 现有远端包与三宿主端到端 eval 未执行现场重放。 |

## 初检结果

| 质检项 | 是否通过 | 说明 |
| --- | --- | --- |
| 必要文档 | ❌ 未通过 | 中英文 README、发布和验收说明版本与门禁口径不一致，干净克隆无法重放公开验收。 核对范围：安装、发布、验证与项目指引（部分已查） |
| 架构图 | ❌ 未通过 | 现图覆盖资源与模板，缺安装渠道、宿主、分析分支和浏览器 CDN 的连线。 入口　装载、分析和报告生成 |
| 目录结构 | ❌ 未通过 | 公开示例仍用旧模板；安装包 18 文件齐备，四处版本均为 0.18.3。 核对范围：技能包、示例与发布产物（部分已查） |
| 代码异味 | ❌ 未通过 | 主渲染初始化函数外层 80 行，跨报告区块、图表、表格与打印、目录。 入口　报告渲染与三宿主同步脚本 |
| 行为验证 | ❌ 未通过 | 复现 SkillHub 升级失败、英文界面仍中文、合法文本注入导致脚本截断和图表 CDN 双故障时的空框。 入口　HTML 报告模板与公开验收 核对范围：三宿主同步与 SkillHub 升级（部分已查） |

## 必要文档

**项目规模**　小项目（独立维护单元 1 个，自维护文件 24 个）

**规模依据**　Git 跟踪 32 文件；24 个为技能包的手维护指令、模板与配置或安装脚本。、排除发布示例、仓库说明、许可证、变更日志和普通文档。

**本轮检查重点**　公开安装与发布、Skill 指令、模板报告和验收

**检查结果**　发现问题

**项目资料完整性**　待确认

### 已查范围

- 读了中英文 README、CHANGELOG.md、docs/versioning.md、docs/跨宿主验收清单.md、examples/README.md，抽取模板与示例内嵌数据和图表配置，并交叉核对 Skill 主入口、分发清单、同步脚本和公开 eval 定义。
- `git ls-files`、`git status --ignored --short` 和 `git check-ignore -v` 核实公开范围。`.gitignore:16`、`:19`、`:20`、`:23` 约定私有项目指引、内部文档、需求稿和开发验收工作区，存在这些公开边界不构成交付缺失。
- 使用公开 HEAD 的临时归档重放验证命令，在临时目录重放 SkillHub 文件搬移步骤，并核对本机 Codex 0.172.0 及 SkillHub 2026.8.5 的帮助。未安装到实际宿主、未发布，未重跑宿主行为评估。

### 按文档类别检查

#### 产品文档

| 内容 | 状态 | 当前结论 | 核对依据 |
| --- | --- | --- | --- |
| 项目用途 | 范围内未发现 | 中英入口说明输入、适用场景、单文件报告输出和联网要求，可据现有示例了解交付形态。 | README.md:10、README.md:12、README.en.md:10、examples/README.md:3 |
| 主要流程与业务规则 | 发现问题 | **与实现不符**　中英文版把确认门禁表述为总会提问并停等。Skill 在行业、目标和受众由输入直接给明时可以免问，无法交互时走 general 标准 EDA 并说明假设。跨宿主验收表的总口径也没有列出这些条件。 | README.md:25、README.md:169、README.en.md:25、README.en.md:170、docs/跨宿主验收清单.md:20、docs/跨宿主验收清单.md:61、skills/data-analysis-skills/SKILL.md:51、skills/data-analysis-skills/SKILL.md:133 |

#### 技术文档

| 内容 | 状态 | 当前结论 | 核对依据 |
| --- | --- | --- | --- |
| 启动或最小使用示例 | 发现问题 | **与实现不符**　两份 README 开头说三种安装，正文有 A–D。D 的升级仍以 mv 把下载目录移到正常安装路径，目标有旧包时在隔离目录重现 `Directory not empty`、退出 1、旧包未更新。两份 README 将 Codex 项目级路径标为 `.codex/skills/`，当前官方文档指定 `.agents/skills/`。C 的项目级示例只覆盖一个目的地，同步脚本仍安装 Claude 并更新其他已检测到的宿主。Codex 插件市场两条命令已通过本地帮助语法核对。 | README.md:36、README.md:126、README.md:138、README.md:145、README.md:155、README.en.md:36、README.en.md:139、README.en.md:146、README.en.md:156、sync-to-user.sh:37、sync-to-user.sh:78、https://developers.openai.com/codex/skills#where-to-save-skills、https://skillhub.cn/install/skillhub.md |
| 必要配置 | 范围内未发现 | 默认同步路径和匹配的环境变量均有出处；目录级安装不要求仓库侧配置。分析依赖和降级路径在 Skill 中说明。 | README.md:126、README.md:225、sync-to-user.sh:27、skills/data-analysis-skills/SKILL.md:142 |
| API 说明 | 发现问题 | **与实现不符**　模板首注释和可视化方法都要求把 json.dumps 的结果原样写进 HTML 脚本。将普通标题字符串中的字面脚本结束标记写入，HTML 解析提取的脚本只剩 49 字符，Node 语法检查退出 1。将数据里的左尖括号编码为 Unicode 转义后，同一输入脚本完整并通过语法检查。 | skills/data-analysis-skills/assets/report_template.html:8、skills/data-analysis-skills/assets/report_template.html:456、skills/data-analysis-skills/references/visualization.md:94、固定良性文本标记的 HTMLParser 与 node --check 验证 |
| Claude Code 项目指引 | 不适用 | 历史提交含 Claude 参与证据。根 CLAUDE.md 在工作区存在，Git 忽略规则明确规定它仅保留在本地，公开交付项不适用。 | 提交 d63a25f 的 Co-Authored-By、`.gitignore:16` 命中根 CLAUDE.md，`git ls-files -- CLAUDE.md` 无输出 |
| Codex / WorkBuddy 项目指引 | 不适用 | 两者在公开文档中的证据是产品安装或兼容性验收。当前检查调用 Codex 也不能证明项目采用它承担常规开发。未核实有其他项目级开发采用证据。 | README.md:20、docs/跨宿主验收清单.md:54、docs/跨宿主验收清单.md:65 |

#### 架构文档

| 内容 | 状态 | 当前结论 | 核对依据 |
| --- | --- | --- | --- |
| 模块职责与依赖 | 范围内未发现 | 单包的核心流程、行业和方法资源、模板数据流、发行入口与维护位置可沿 README 文件树及 Skill 概述定位。 | README.md:231、README.en.md:232、skills/data-analysis-skills/SKILL.md:12、skills/data-analysis-skills/SKILL.md:104 |
| 架构决策记录（ADR） | 范围内未发现 | 单文件交付、分析与模板分离、图表库选型和在线 CDN 取舍有既有记录。未发现本轮交付范围内需另建记录的未述重大决定。 | CHANGELOG.md:191、CHANGELOG.md:201、skills/data-analysis-skills/SKILL.md:85 |

#### 测试文档

| 内容 | 状态 | 当前结论 | 核对依据 |
| --- | --- | --- | --- |
| 验证改动的方法 | 发现问题 | **与实现不符**　当前 v0.18.3 发布记录明确中文版本未重跑 T1–T14，旧英文基线不代表当前交付，但双 README 声称全量通过，验收正文还说不必重跑。从公开 HEAD 归档重放示例校验命令退出 2，私有校验器和数据生成器均不存在于归档。公开 14 条 eval 的提示词共 16 处作者机器绝对路径。示例注入正确的结构化数据，但缺当前模板的线图标记、柱宽上限及渐变兜底，示例 README 仍称当前模板生成。 | README.md:20、README.en.md:20、CHANGELOG.md:28、提交 d63a25f 的待办、docs/跨宿主验收清单.md:27、docs/跨宿主验收清单.md:51、examples/README.md:7、examples/README.md:9、skills/data-analysis-skills/evals/evals.json:9、skills/data-analysis-skills/assets/report_template.html:672、examples/sample_report.html:660 |

#### 部署文档

| 内容 | 状态 | 当前结论 | 核对依据 |
| --- | --- | --- | --- |
| 部署说明 | 发现问题 | **与实现不符**　发布指南仍标 v0.18.1 为当前，现有 Skill 和三个清单均写 0.18.3。指南及 CHANGELOG 将公开读者无法取得的私有需求文档写为版本号依据。指南只给 Git Tag / GitHub Release 路径，当前还有 SkillHub，仓库保留了其发布和 dry-run 记录。 | docs/versioning.md:96、docs/versioning.md:132、docs/versioning.md:152、CHANGELOG.md:4、CHANGELOG.md:19、CHANGELOG.md:28、skills/data-analysis-skills/SKILL.md:6、.claude-plugin/marketplace.json:11、.claude-plugin/plugin.json:4、.codex-plugin/plugin.json:4 |

### 文档冗余

| 状态 | 对照内容与维护影响 | 核对依据 | 合并建议 |
| --- | --- | --- | --- |
| 发现问题 | 当前宿主是否已通过全量验收的正文同时维护在验收清单、中英 README 和版本里程碑，已经出现当前版本口径分歧。 一次重跑或版本切换会影响多处手填声明，读者难以确认适用版本。 | docs/跨宿主验收清单.md:47、README.md:20、README.en.md:20、docs/versioning.md:52、CHANGELOG.md:28 | 保留 docs/跨宿主验收清单.md:47。保持各语言的安装及使用说明。让 README 支持表和发布里程碑引用按版本回填的跨宿主验收表，CHANGELOG 继续保存各版本的历史快照。 |
| 范围内未发现 | 双语 README 各自服务其语言读者；FAQ 中的目录提醒服务于排障，CHANGELOG 历史旧名服务于版本追溯。 | README.md:8、README.en.md:8、README.md:214、CHANGELOG.md:5 | — |

### 未核实的资料

- SkillHub `@user_6733bad6/data-analysis-skills` 当前远端详情（SkillHub 官方安装说明可读，但特定发布页面无法由当前工具核验。本地仓库可确认历史发布记录与命令搬移问题，当前远端版本与包内容仍待确认）。涉及部署说明。

### 建议补写

#### 产品文档

- **主要流程与业务规则**　接手者会按错误的停等条件判定当前宿主行为。 **补写位置**　更新两份 README 首次使用和门禁说明及验收口径，分别写清普通交互、输入已明确与无交互三条路径，引用 Skill 主规则。

#### 技术文档

- **启动或最小使用示例**　升级者照抄命令会保留旧包，Codex 项目安装者会选错公开支持目录，单项目安装者可能误更新其他宿主。 **补写位置**　修正中英文安装章节，明确 A–D、官方项目路径、C 的镜像和作用范围及 D 的 CLI 前提。D 分开首次安装和升级，验证已安装目标的 SKILL.md 更新且其他 skill 不动。
- **API 说明**　报告标题或字段值含有一般文本中的脚本结束标记时，按公开注入契约生成会使报告无法渲染。 **补写位置**　在模板注释与可视化方法示例统一描述安全的脚本上下文序列化，并核查实际报告生成使用同一路径。

#### 测试文档

- **验证改动的方法**　维护者无法在干净克隆重放至少一条验收，阅读者也会误以为当前版本已全量通过。 **补写位置**　在验收清单集中记录带版本的验证证据，并让两份 README 引用它。补一个可从干净克隆重放的小样本及可观察成功信号，让 eval 提示词按所提供输入解析。将示例用当前模板重生成，或注明样例的模板版本。

#### 部署文档

- **部署说明**　维护者照现有发布说明难以核对四处版本及完成 SkillHub 本地预检。 **补写位置**　在 `docs/versioning.md` 增补四处版本与 CHANGELOG 的公开核对，说明 SkillHub 发布目录、本地 dry-run 及异步索引的验证信号。从 CHANGELOG 链接公开的版本指南。

### 专项核对

本轮选定 1 项检查范围，完整核对 0 项。

| 检查项 | 模块或入口 | 核对情况 | 原因 |
| --- | --- | --- | --- |
| 必要文档 | 安装、发布、验证与项目指引 | 部分已查 | 待核对SkillHub `@user_6733bad6/data-analysis-skills` 当前远端详情 |

## 架构图

**检查结果**　发现问题。实现视图缺少本轮交接需要的关键关系。

**资料完整性**　已核对本轮相关资料

**适用性**　需要。安装可见性、本地分析和报告浏览器渲染属于不同的运行位置。接手者须能从同一份视图追到包入口、数据契约及实际渲染依赖。（sync-to-user.sh:34–71、skills/data-analysis-skills/SKILL.md:16–51、skills/data-analysis-skills/references/visualization.md:89–95、skills/data-analysis-skills/assets/report_template.html:52–64）

### 已查范围

- 仓库根的中英文 README、发行清单与同步脚本，docs/ 的公开资料，Skill 正文、报告模板和公开示例。
- 按 Git 忽略规则核实内部设计和工作区与公开资料的边界。本地内部资料可读部分仅用于确认图件范围。
- 静态核对四种安装入口、三个宿主的共享 Skill 包、完整报告和单点统计的分流、本地 Python 产出及浏览器依赖。

### 图件对照

| 图件位置 | 类型 | 核对内容 | 结果 | 说明 | 核对依据 |
| --- | --- | --- | --- | --- | --- |
| skills/data-analysis-skills/SKILL.md:16–21 | 实现视图 | 全量报告使用行业模板、按需方法和数据 JSON | 一致 | 图中标出的资源与输出路径均存在。静态核对 Skill 引用的 16 个资源路径全部可定位，模板唯一数据赋值占位符与示例中的 JSON 对应。 | skills/data-analysis-skills/SKILL.md:62–94、skills/data-analysis-skills/SKILL.md:104–124、skills/data-analysis-skills/assets/report_template.html:456、examples/sample_report.html:449 |
| skills/data-analysis-skills/SKILL.md:16–21 | 实现视图 | 分发渠道与宿主装载的关系 | 缺少关键关系 | 目录结构说明和简图未说明四种安装路径如何汇入同一 Skill 包，以及用户级安装位置和插件市场入口各由什么配置决定。 | README.md:18–25、README.md:91–157、.claude-plugin/marketplace.json:13、.agents/plugins/marketplace.json:9–12、.codex-plugin/plugin.json:20、sync-to-user.sh:34–39、sync-to-user.sh:69–91 |
| skills/data-analysis-skills/SKILL.md:16–21 | 实现视图 | 宿主分流、本地分析和浏览器渲染 | 缺少关键关系 | 简图省略门禁、单点统计直接答复的分支、宿主本地运行的 Python 与浏览器渲染的分界，以及 HTML 打开时的固定版外部库依赖。公开版控路线图、验收表和示例输出也未补足这些关系。 | skills/data-analysis-skills/SKILL.md:23–51、skills/data-analysis-skills/SKILL.md:126–144、skills/data-analysis-skills/references/visualization.md:89–95、skills/data-analysis-skills/assets/report_template.html:52–64、skills/data-analysis-skills/assets/report_template.html:456–460、skills/data-analysis-skills/assets/report_template.html:697–737、examples/README.md:3–7 |

### 建议修订

**维护影响**　定位 Skill 未装载、分析口径异常或浏览器图表不显示时，维护者要在安装说明、Skill 规则和模板之间往返查找故障所处的环节。

**修订位置**　将一张可编辑的分发与报告数据流图放入公开的 docs/architecture.md，从中英文 README 的仓库结构处链接。

- 标出直接复制、本地同步、插件市场和 SkillHub 四个入口与同一 Skill 包的关系，区分用户级同步、Claude Code / Codex 插件和 WorkBuddy 安装路径。出处为 README.md:34–157、sync-to-user.sh:34–91 及插件清单。
- 标出宿主装载 SKILL.md 后的完整报告与单点统计分流，完整报告分支包含用户确认与适用的降级、按需读取规则、本地 Python 和 report_data JSON 注入。出处为 skills/data-analysis-skills/SKILL.md:23–94、skills/data-analysis-skills/SKILL.md:126–144 和 skills/data-analysis-skills/references/visualization.md:89–95。
- 标出生成的单文件 HTML 与浏览器之间的交付，浏览器通过固定版本 CDN 获取渲染库。出处为 skills/data-analysis-skills/assets/report_template.html:52–64、skills/data-analysis-skills/assets/report_template.html:456–460 和 examples/sample_report.html:449。

### 专项核对

本轮选定 1 项检查范围，完整核对 1 项。

| 检查项 | 模块或入口 | 核对情况 | 原因 |
| --- | --- | --- | --- |
| 架构图 | 装载、分析和报告生成 | 已查 |  |

## 目录结构

**检查结果**　发现问题

### 已查范围

- HEAD 5bf5c55 的 32 个跟踪文件，核对技能目录、公开示例及验收资产、四种安装方式和内部分发边界。
- 用 Git 归档在临时目录复查技能包、镜像同步、样例重建、SkillHub 打包及 README 的升级移动步骤。实际宿主可见性和远端 SkillHub 压缩包未复核。

### 路径对照

| 实际路径 | 预期归属 | 结论 | 对照说明 | 核对依据 |
| --- | --- | --- | --- | --- |
| skills/data-analysis-skills/ | skills/data-analysis-skills/ 下的 SKILL.md、assets/、industries/、references/、evals/ | 符合约定 | 明确约定。公开仓库结构声明一个完整技能包。HEAD 归档包含 18 个文件，含 9 份行业模板和 6 份方法模块；三个临时镜像均与技能目录逐字节一致。 | README.md:234–239、README.en.md:235–240、sync-to-user.sh:35、sync-to-user.sh:71 |
| examples/sample_report.html 与 docs/跨宿主验收清单.md | examples/ 提供公开报告，docs/ 提供验收说明 | 符合约定 | 明确约定。两类公开材料均位于仓库约定目录且包含在 HEAD 归档中。 | README.md:240–244、examples/README.md:3、docs/跨宿主验收清单.md:27 |
| CLAUDE.md、docs/superpowers/、requirements/、skills/data-analysis-workspace/、.skillhub/ | 已声明的本地保留位置 | 符合约定 | 明确约定。Git 忽略规则逐路径命中，HEAD 归档不含这些内容；内部验收资产按约定留存本地，公开报告无需引用内部正文。 | .gitignore:15–23、.gitignore:30–31、docs/跨宿主验收清单.md:29–31、README.en.md:248 |

### 修改源与生成产物同步

**范围内未发现**

- 修改源　skills/data-analysis-skills/ 以及三份带版本的插件清单
- 交付产物　方式 A 复制的技能包、方式 B 指向仓库根的 Claude Code / Codex 清单、方式 C 安装镜像；方式 D 的本地打包输入
- 实际消费者　Claude Code、Codex、WorkBuddy 及 SkillHub CLI
- 生成与核对操作　从 HEAD 归档解析清单、比对同步后的三个临时目录，并用 skillhub --skip-self-upgrade publish --dry-run --json 核对临时副本。
- 预期内容　所有入口指向同一技能包；三份带版本的插件清单及 SKILL.md 的版本相同；SkillHub slug 保持和目录名一致。
- 实际观察　三份安装镜像和原技能包的 18 个文件逐字节一致，已删除旧文件；对指向源码的目的链接正确跳过。所有版本字段都是 0.18.3；SkillHub 本地打包预检返回 dryRun=true 及 slug data-analysis-skills。
- 核对依据　.claude-plugin/marketplace.json:9–13、.claude-plugin/plugin.json:2–4、.agents/plugins/marketplace.json:8–12、.codex-plugin/plugin.json:20、skills/data-analysis-skills/SKILL.md:2–6、CHANGELOG.md:28

**发现问题**

- 修改源　skills/data-analysis-skills/assets/report_template.html 和示例现有嵌入的 report_data
- 交付产物　examples/sample_report.html
- 实际消费者　从中英 README 打开示例报告的读者
- 生成与核对操作　提取样例原嵌入 JSON，保持原始字节串，将其注入 HEAD 模板唯一占位符，在临时目录重建。
- 预期内容　在保留示例数据的同时，示例使用当前模板的相同运行时代码。
- 实际观察　重建比示例多 37 行、少 2 行。示例使用旧调色板，缺少 applyMarkSpecs；7 张图均未覆盖主题色，3 张图的 6 个柱系列会由新模板补上柱宽上限。
- 维护影响　公开打开的示例与按当前技能生成的报告，图表样式和缺省行为存在可见差异。
- 核对依据　examples/README.md:7、examples/sample_report.html:449、examples/sample_report.html:647–666、skills/data-analysis-skills/assets/report_template.html:656–689、CHANGELOG.md:53

**发现问题**

- 修改源　中英 README 的 SkillHub 安装与升级命令
- 交付产物　宿主 skills 目录下的平铺技能包
- 实际消费者　方式 D 已安装旧版、按 README 升级的用户
- 生成与核对操作　用临时目录模拟命令的 namespaced 输入；测试第一轮 mv/rmdir 后，在平铺目录非空的条件下重放升级的 mv。
- 预期内容　保留 namespace 限定，升级成功后把新版本放到宿主扫得到的路径。
- 实际观察　首次 mv 退出 0。目标平铺目录已有 v0.18.2 时，macOS mv 退出 1，旧版留在扫描位置，v0.18.3 留在命名空间子目录。
- 维护影响　升级提示让用户继续使用旧版，失败后还可能看到另一份嵌套副本。
- 核对依据　README.md:146–155、README.en.md:147–156、CHANGELOG.md:38

**待确认**

- 修改源　skills/data-analysis-skills/
- 交付产物　SkillHub 远端在架包
- 实际消费者　方式 D 新安装用户
- 生成与核对操作　本机 CLI 已完成离线打包预检。
- 原因　本轮保持只读且在临时副本验证，未下载远端版本或打开各宿主确认加载结果。实际远端包与 HEAD 逐字节关系仍待核对。
- 核对依据　README.md:140–146、CHANGELOG.md:28、CHANGELOG.md:37

### 专项核对

本轮选定 1 项检查范围，完整核对 0 项。

| 检查项 | 模块或入口 | 核对情况 | 原因 |
| --- | --- | --- | --- |
| 目录结构 | 技能包、示例与发布产物 | 部分已查 | 生成产物：本轮保持只读且在临时副本验证，未下载远端版本或打开各宿主确认加载结果。实际远端包与 HEAD 逐字节关系仍待核对。 |

## 代码异味

**检查结果**　发现问题

### 已查范围

- 报告模板的自维护 JavaScript（含内联初始化和回调）、同步脚本及其安装入口。示例生成物与第三方库未计入。
- 使用本机 Node 内置 Acorn 8.15.0 解析浏览器脚本。代码行按词法记号起始行计，排除空行、注释及内层函数体；嵌套、条件和决策按每个函数单独计量。参照 40 行、4 层、4 项布尔条件和 8 个决策点的试点阈值。Shell 逐条核对并运行 bash -n。
- 用 Node 模拟 DOM、ECharts、Grid.js 和定时器重放固定数据。运行覆盖模板脚本中的表格与图表分支，本轮未实测真实浏览器与 CDN。

### 方法级检查

| 异味 | 状态 | 核对口径与结论 |
| --- | --- | --- |
| 长方法 | 发现问题 | 报告 IIFE 共 281 个物理行，含内层函数体时有 226 个带词法记号的行，排除内层函数体后本层仍有 80 个代码行。同步函数 17 个物理行。 |
| 深层嵌套 | 范围内未发现 | 脚本单函数最大 3 层，为 Markdown 处理的遍历、列表识别和类型切换；else if 与所在 if 同层。模板 IIFE 本层 1 层，sync_host 最多 2 层。（skills/data-analysis-skills/assets/report_template.html:468–481、sync-to-user.sh:57–73） |
| 多段嵌套逻辑 | 范围内未发现 | 同一函数的可达语句块未发现连续两段各有至少两层的独立控制流。Markdown 的有序和无序列表分支互斥；ECharts 和 Grid.js 分别由命名函数处理。（skills/data-analysis-skills/assets/report_template.html:472–478、skills/data-analysis-skills/assets/report_template.html:647–732） |
| 复杂条件表达式 | 范围内未发现 | 单个 JS if 或三元表达式最多 3 个布尔项，Shell 的宿主同步条件分别为两个并列判断。（skills/data-analysis-skills/assets/report_template.html:687–690、sync-to-user.sh:82–89） |
| 复杂方法 | 范围内未发现 | 按 if、else if、循环、三元和异常处理计点，每个函数至多 7 点（mdBlock），初始化 IIFE 本层 3 点。48 点是包含内层函数和回调的累计值。sync_host 本层 2 点。（skills/data-analysis-skills/assets/report_template.html:458–738、sync-to-user.sh:57–73） |

### 方法级治理候选

- **skills/data-analysis-skills/assets/report_template.html:458–738 `报告渲染 IIFE`**　修改表格模式或图表初始化时，需要跨读深入分析 DOM、图表和表格队列的填充、外部库初始化及缺失回退。编号和目录也在同一执行体中依赖分节顺序，改动后须一并复核。
  - **长方法**　本层 80 个带词法记号的代码行承担数据接入、六节 DOM 写入、目录和滚动、图表和表格初始化及打印绑定。第 4 节收集图表与表格渲染任务并编号，后续命名函数依赖这两个闭包队列。（skills/data-analysis-skills/assets/report_template.html:458–522、skills/data-analysis-skills/assets/report_template.html:524–598、skills/data-analysis-skills/assets/report_template.html:600–644、skills/data-analysis-skills/assets/report_template.html:647–737）
  - 建议　保留一个内联初始化入口和 report_data 契约，把章节输出以及图表／表格任务组装提取成可单独理解的函数，向后续初始化显式交接任务。

### 专项核对

本轮选定 1 项检查范围，完整核对 1 项。

| 检查项 | 模块或入口 | 核对情况 | 原因 |
| --- | --- | --- | --- |
| 代码异味 | 报告渲染与三宿主同步脚本 | 已查 |  |

## 行为验证

**检查结果**　发现问题

**入口**　HTML 报告模板与公开验收

**选取依据**　README 的公开安装或报告主路径

### 最小运行可复现

**范围内未发现**（已实跑）

- 操作与环境　Chromium 打开临时副本
- 输入　公开报告与 20/21 行合成报告
- 预期　正文、图表和交互表可用
- 预期出处　README.md:175
- 观察　样例 7/7 图；合成报告图表正常，20 行静态和 21 行分 15+6 行，390px 视口无溢出
- 核对依据　skills/data-analysis-skills/assets/report_template.html:594、skills/data-analysis-skills/assets/report_template.html:718

### 业务行为符合约定

**发现问题**（已实跑）

- 操作与环境　Chromium 打开现模板注入报告
- 输入　meta.lang=en 和英文文本
- 预期　生成英文报告
- 预期出处　skills/data-analysis-skills/SKILL.md:92
- 观察　页面 lang=zh-CN，章节目录、导出与表格界面为中文
- 维护影响　英文交付仍含中文，辅助技术读音语言不符
- 核对依据　skills/data-analysis-skills/assets/report_template.html:2、skills/data-analysis-skills/assets/report_template.html:377、skills/data-analysis-skills/assets/report_template.html:545

### 回归验证有效

**发现问题**（仅静态核对）

- 操作与环境　核对 Git 归档和 eval 文件清单
- 输入　公开 T1–T14 与验收命令
- 预期　干净克隆可重放最小验收
- 预期出处　docs/跨宿主验收清单.md:27
- 观察　14 条有作者绝对路径，15 种输入与报告校验器不在归档
- 关联用例或检索范围　T1–T14 及公开清单
- 维护影响　外部维护者无法独立重放
- 核对依据　docs/跨宿主验收清单.md:44、skills/data-analysis-skills/evals/evals.json:7

### 契约兼容

**发现问题**（已实跑）

- 操作与环境　在临时目录按文档注入，提取 HTML 中的脚本并用 Node 语法检查
- 输入　包含普通 HTML 标记的合成文本
- 预期　合法文本保留，脚本可解析
- 预期出处　skills/data-analysis-skills/references/visualization.md:94
- 观察　公开注入步骤中脚本被截断，语法检查退出 1
- 维护影响　报告可能无法渲染
- 核对依据　skills/data-analysis-skills/assets/report_template.html:8、skills/data-analysis-skills/assets/report_template.html:456

### 失败可诊断性

**发现问题**（已实跑）

- 操作与环境　当前测试标签页阻止 CDN 请求后打开报告
- 输入　含柱图和 20/21 行表的合成报告
- 预期　失败时提示图表加载问题，保留正文和表格
- 预期出处　README.md:219
- 观察　交互表回退全量，图框空白，代码反复等待
- 维护影响　读者无法区分缺数据和 CDN 故障
- 调用方看到的失败信号　图框空白
- 依据提示或日志能定位到的位置　图框无诊断文本
- 核对依据　skills/data-analysis-skills/assets/report_template.html:648、skills/data-analysis-skills/assets/report_template.html:711


### 专项核对

本轮选定 1 项检查范围，完整核对 1 项。

| 检查项 | 模块或入口 | 核对情况 | 原因 |
| --- | --- | --- | --- |
| 行为验证 | HTML 报告模板与公开验收 | 已查 |  |

## 行为验证

**检查结果**　发现问题

**入口**　三宿主同步与 SkillHub 升级

**选取依据**　README 的公开安装或报告主路径

### 最小运行可复现

**范围内未发现**（已实跑）

- 操作与环境　隔离目标执行 bash sync-to-user.sh 两次
- 输入　三空目录，第二次前放入废弃临时文件
- 预期　完整同步并清除陈旧文件
- 预期出处　README.md:115
- 观察　三份目录文件内容与源 18 文件一致
- 核对依据　sync-to-user.sh:57、sync-to-user.sh:78

### 业务行为符合约定

**发现问题**（已实跑）

- 操作与环境　隔离环境模拟 SkillHub 已下载新版，执行 README 搬运步骤
- 输入　旧安装非空，新版在命名空间目录
- 预期　在宿主加载目录更新版本
- 预期出处　README.md:155
- 观察　mv 退出 1，旧版在实际宿主路径
- 维护影响　方式 D 用户不能按公开流程升级
- 核对依据　README.md:146、README.en.md:156

### 回归验证有效

**不适用**（仅静态核对）

- 观察　安装步骤用隔离用例验证；公开验收资产已在报告入口检查
- 核对依据　README.md:140
- 原因　本入口无独立安装套件声明

### 契约兼容

**待确认**（仅静态核对）

- 观察　离线打包通过，真实市场包和宿主装载版本未复测
- 核对依据　README.md:140
- 原因　本轮未动真实宿主及分发状态


### 专项核对

本轮选定 1 项检查范围，完整核对 0 项。

| 检查项 | 模块或入口 | 核对情况 | 原因 |
| --- | --- | --- | --- |
| 行为验证 | 三宿主同步与 SkillHub 升级 | 部分已查 | 契约兼容：本轮未动真实宿主及分发状态 |

## 治理计划

本轮选定 6 项检查范围，完整核对 3 项。

| 检查项 | 模块或入口 | 核对情况 | 原因 |
| --- | --- | --- | --- |
| 必要文档 | 安装、发布、验证与项目指引 | 部分已查 | 待核对SkillHub `@user_6733bad6/data-analysis-skills` 当前远端详情 |
| 架构图 | 装载、分析和报告生成 | 已查 |  |
| 目录结构 | 技能包、示例与发布产物 | 部分已查 | 生成产物：本轮保持只读且在临时副本验证，未下载远端版本或打开各宿主确认加载结果。实际远端包与 HEAD 逐字节关系仍待核对。 |
| 代码异味 | 报告渲染与三宿主同步脚本 | 已查 |  |
| 行为验证 | HTML 报告模板与公开验收 | 已查 |  |
| 行为验证 | 三宿主同步与 SkillHub 升级 | 部分已查 | 契约兼容：本轮未动真实宿主及分发状态 |

本轮按以下顺序执行 9 项。

### 1. 修复 SkillHub 升级并校准 Codex 项目安装说明

- **优先理由**　已核实具体影响，可通过给定基线独立复核。
- **维护影响**　升级保留旧包，项目级操作可能写错目录。
- **核对依据**　README.md:138、README.md:146–155、README.en.md:139、README.en.md:147–156、sync-to-user.sh:78
- **目标与范围**　README.md、README.en.md；如需脚本，限安装步骤和隔离验证。
- **改前基线**　原命令首装成功，非空旧安装时 mv 退出 1，旧 Skill 保留；两版 README 均写 .codex/skills。
- **执行步骤**　改用可重跑的暂存与替换流程，在双语 README 同步四渠道和项目路径。
- **验收方法**　首次安装和已有安装升级均成功，目标 SKILL.md 为新版、相邻技能不变，Codex 项目级文档指向 .agents/skills。
- **回退办法**　恢复受影响的双语安装段及此次新增的安装辅助代码。

### 2. 修复报告数据的脚本上下文序列化

- **优先理由**　已核实具体影响，可通过给定基线独立复核。
- **维护影响**　合法文本可能让整份报告无法渲染。
- **核对依据**　skills/data-analysis-skills/assets/report_template.html:8、skills/data-analysis-skills/assets/report_template.html:456、skills/data-analysis-skills/references/visualization.md:94
- **目标与范围**　模板数据占位符、可重用注入方式、可视化参考说明和最小回归验证。
- **改前基线**　HTML 提取到截断的脚本，Node 语法检查退出 1。
- **执行步骤**　提供一个适用于内嵌 JSON 的规范注入方案，两个说明共同引用，并重放普通标签和标准记录。
- **验收方法**　样本文本原样呈现，脚本语法有效、正文和图表可渲染，既有样例数据结构兼容。
- **回退办法**　恢复注入方式、模板占位符和文档，普通样例仍能按原契约生成。

### 3. 让报告固定文案跟随 meta.lang

- **优先理由**　已核实具体影响，可通过给定基线独立复核。
- **维护影响**　英语报告固定界面依然使用中文。
- **核对依据**　skills/data-analysis-skills/SKILL.md:92、skills/data-analysis-skills/assets/report_template.html:2、skills/data-analysis-skills/assets/report_template.html:377、skills/data-analysis-skills/assets/report_template.html:409、skills/data-analysis-skills/assets/report_template.html:545
- **目标与范围**　单文件 HTML 模板内的固定界面及语言字段说明。
- **改前基线**　英文标题正确，根节点 zh-CN，章节、目录、搜索和打印为中文。
- **执行步骤**　由 meta.lang 控制界面文案与文档语言，复验英语和中文样例。
- **验收方法**　英语样本的 lang、目录、六段标题、图表与表格提示和打印按钮为英语，普通中文样本仍正常。
- **回退办法**　撤回新增本地化绑定，重新核对原中文样例。

### 4. 为双 CDN 故障增加可见反馈和有限重试

- **优先理由**　已核实具体影响，可通过给定基线独立复核。
- **维护影响**　图框无文字和图形，定时器持续等待。
- **核对依据**　skills/data-analysis-skills/assets/report_template.html:55–64、skills/data-analysis-skills/assets/report_template.html:647–648、skills/data-analysis-skills/assets/report_template.html:709–716、README.md:219
- **目标与范围**　单文件模板 ECharts 依赖失败处理及合成验证。
- **改前基线**　Chart canvas 缺失，图内文本为空；21 行表格回退完整；代码每 300ms 重新排队。
- **执行步骤**　明确加载结束条件，按语言给图表故障提示，回放正常加载、两源阻断。
- **验收方法**　CDN 双失败时图框显示明确提示并结束轮询，正文与表格全量保留，健康 CDN 仍正常交互。
- **回退办法**　恢复原渲染失败路径，联网样例的 7 个图表仍可呈现。

### 5. 补齐公开最小验收并校准发布证据

- **优先理由**　已核实具体影响，可通过给定基线独立复核。
- **维护影响**　外部无法独立核验，发布说明把历史验收写作当前版本。
- **核对依据**　README.md:20、README.en.md:20、docs/跨宿主验收清单.md:29–44、docs/跨宿主验收清单.md:51、skills/data-analysis-skills/evals/evals.json:7、CHANGELOG.md:28、docs/versioning.md:96
- **目标与范围**　两版 README、公开验收与发布说明、公开 eval 输入定位及最小合成样例/验证入口。
- **改前基线**　14 条提示依赖作者路径，15 类输入未入库，公开校验脚本缺失；README 仍写现行全部通过，CHANGELOG 说明新版未跑。
- **执行步骤**　补公开合成最小样例和实际可执行检查；eval 可传数据根；同步支持状态与发布版号。
- **验收方法**　干净克隆能跑最小合成验收，14 条提示不依赖作者路径，公开版本与宿主证据标明实际受测版本和待测项。
- **回退办法**　恢复旧公开文档和 eval 配置，移除本项新增合成资产。

### 6. 对齐门禁、多源确认和降级规则

- **优先理由**　已核实具体影响，可通过给定基线独立复核。
- **维护影响**　接手者会把信息齐全免问判失败，或在多源策略未定时跳过确认。
- **核对依据**　skills/data-analysis-skills/SKILL.md:43–51、skills/data-analysis-skills/SKILL.md:102、skills/data-analysis-skills/SKILL.md:132–134、docs/跨宿主验收清单.md:20、skills/data-analysis-skills/evals/evals.json:75–79
- **目标与范围**　Skill 阶段 1、非交互说明及中英文 README、跨宿主验收对应章节。
- **改前基线**　阶段 1 免问句仅列行业、目标、受众；跨宿主硬性写必须等回复；非交互另有明确降级。
- **执行步骤**　用同一条件表写清免问前提与多源策略；让公开验收覆盖分支。
- **验收方法**　四类样例可分别得出停等、直通、确认关系和标准 EDA 降级，门禁验收口径一致。
- **回退办法**　恢复门禁段落和验收说明，保留现有学科统计纪律。

### 7. 拆出报告初始化的独立渲染职责

- **优先理由**　已核实具体影响，可通过给定基线独立复核。
- **维护影响**　改表格和图表要跨准备、DOM、交互和故障回退多个区段。
- **核对依据**　skills/data-analysis-skills/assets/report_template.html:458–481、skills/data-analysis-skills/assets/report_template.html:524–598、skills/data-analysis-skills/assets/report_template.html:619–738
- **目标与范围**　只在当前单文件模板内提取渲染职责，保留数据契约和现有入口。
- **改前基线**　IIFE 281 个物理行，排除嵌套函数仍有 80 个本层有效行。
- **执行步骤**　限现模板内明确组织执行顺序，使用已完成缺陷修复后的样例，避免恢复原缺陷。
- **验收方法**　主初始化只负责顺序，图表、表格、目录可以各自修改；复验 20/21 行、完整回退、分页、排序、颜色兜底和打印绑定。
- **回退办法**　只撤销本项职责提取，按原行为重新运行相同样例。

### 8. 按现模板重建公开示例

- **优先理由**　已核实具体影响，可通过给定基线独立复核。
- **维护影响**　试读产物跑的是旧色板和样式策略。
- **核对依据**　examples/README.md:7、examples/sample_report.html:648、skills/data-analysis-skills/assets/report_template.html:657、skills/data-analysis-skills/assets/report_template.html:683
- **目标与范围**　公开 HTML 示例及重建说明，复用其内嵌的既有分析数据。
- **改前基线**　旧示例缺 v0.18.1 色板、图表样式兜底；复用原数据即可重建。
- **执行步骤**　按最终模板重建并记录源和验收入口。
- **验收方法**　示例除注入的数据外与最终模板一致，原 5 条核心发现和 7 图交互仍可看到。
- **回退办法**　还原样例与生成说明，保留原 36 个月数据。

### 9. 补足分发、分析与渲染的交接图

- **优先理由**　已核实具体影响，可通过给定基线独立复核。
- **维护影响**　改动资源或分发方式时难以追到宿主和读者浏览器。
- **核对依据**　README.md:91、README.md:140、skills/data-analysis-skills/SKILL.md:16–34、skills/data-analysis-skills/SKILL.md:85、skills/data-analysis-skills/assets/report_template.html:54–64
- **目标与范围**　公开 docs 中新增可编辑架构图，从中英文 README 链接。
- **改前基线**　现图能看到资源与 JSON 到报告，分发、宿主、分析分支和 CDN 边界不在同一视图。
- **执行步骤**　补交接图并标出职责和可跳转文件。
- **验收方法**　图示能从四渠道追到宿主、分析分支、JSON 与浏览器 CDN，并用版本库内可读源码进行预览。
- **回退办法**　移除新增图源和说明链接，原 Skill 简图保留。

### 未纳入本轮执行

| 发现 | 状态 | 原因 | 维护影响 | 核对依据 |
| --- | --- | --- | --- | --- |
| 核实当前远端包与三宿主实际行为 | 待确认 | 当前远端包未能确认，真实三宿主整套行为仍需按版本重跑。 | 本地包通过不代表当前远端包和三宿主行为。 | README.md:140、docs/跨宿主验收清单.md:54、CHANGELOG.md:28 |

## 执行复核

### 1. 修复 SkillHub 升级并校准 Codex 项目安装说明

**结果**　通过

**实际改动**　两版 README 使用暂存目录和校验和同步，校准 Codex 项目级目录。

| 验收 | 实际操作 | 预期 | 观察结果 | 结论 |
| --- | --- | --- | --- | --- |
| 交接 | 从两版 README 提取同一命令，在隔离宿主目录模拟 SkillHub 下包。 | 首装和升级均装到平铺目录，保留相邻技能和符号链接。 | 首装、同秒同大小升级通过。缺资源和符号链接目标得到非零退出，旧包或源码完整。 | 通过 |

### 2. 修复报告数据的脚本上下文序列化

**结果**　通过

**实际改动**　提供统一的报告生成脚本，编码内嵌 JSON 并验证数据字段。

| 验收 | 实际操作 | 预期 | 观察结果 | 结论 |
| --- | --- | --- | --- | --- |
| 结构 | 按实际调用点核对模板与入口位置 | 改动覆盖本项职责并落到使用者的入口 | 提供统一的报告生成脚本，编码内嵌 JSON 并验证数据字段。 | 通过 |
| 行为 | 运行公开冒烟例并在 Chromium 打开含合法标记字符的英文标题。 | 合法文本原样保留，浏览器运行脚本并正常渲染图表。 | JSON 往返一致，HTML 标题按文本显示而无意外元素，浏览器图表正常。 | 通过 |

### 3. 让报告固定文案跟随 meta.lang

**结果**　通过

**实际改动**　按 meta.lang 设置页面语言和译文，目录直接读取本地化标题并同步图表表格界面。

| 验收 | 实际操作 | 预期 | 观察结果 | 结论 |
| --- | --- | --- | --- | --- |
| 结构 | 按实际调用点核对模板与入口位置 | 改动覆盖本项职责并落到使用者的入口 | 按 meta.lang 设置页面语言和译文，目录直接读取本地化标题并同步图表表格界面。 | 通过 |
| 行为 | Chromium 打开中文公开例和合成英文报告，对照页面语言、目录、表格与打印。 | 英文报告固定界面和页面语言均为英语，既有中文样例照常渲染。 | 中文样例 5 项发现和 7 图。英文 lang、目录、页码、搜索、优先级与导出全部符合。 | 通过 |

### 4. 为双 CDN 故障增加可见反馈和有限重试

**结果**　通过

**实际改动**　通过普通异步函数分开加载锁版依赖，界面随按需加载结果回退。

| 验收 | 实际操作 | 预期 | 观察结果 | 结论 |
| --- | --- | --- | --- | --- |
| 结构 | 按实际调用点核对模板与入口位置 | 改动覆盖本项职责并落到使用者的入口 | 通过普通异步函数分开加载锁版依赖，界面随按需加载结果回退。 | 通过 |
| 行为 | 用 Chromium 分别阻断主源和全部 CDN，并用 Node 模拟主源超时后迟到。 | 主源故障时使用备源，双源故障留下图表提示和全量表格，超时结束且迟到源不替换活跃库。 | 只阻断主源后两库备源均可渲染。阻断全部源后正文保留，表格为 20/21 行，两个图各显示提示；Node 验证两次最多和迟到恢复。 | 通过 |

### 5. 补齐公开最小验收并校准发布证据

**结果**　通过

**实际改动**　公开合成输入、标准库冒烟脚本、eval 路径配置，标注当前版与历史验收。

| 验收 | 实际操作 | 预期 | 观察结果 | 结论 |
| --- | --- | --- | --- | --- |
| 交接 | 在只含可公开文件的最终临时副本执行冒烟、校验合成输入、检查版本和 SkillHub dry-run。 | 干净副本可执行报告验收；14 个用例路径可配置；四份版本及历史验收标注一致。 | 合成收入、报告往返、样例重建、14 条路径展开通过。缺输入给出清晰非零错误。四版本同为 0.18.3，预检通过。 | 通过 |

### 6. 对齐门禁、多源确认和降级规则

**结果**　通过

**实际改动**　更新阶段一矩阵、多源约定与双语使用说明，并提供公开 S1/S6/S7/S8 用例。

| 验收 | 实际操作 | 预期 | 观察结果 | 结论 |
| --- | --- | --- | --- | --- |
| 交接 | 静态对照四个公开合成场景与阶段一及多源规则。 | 缺信息停等，信息齐备直通，多源关系未定等回复，非交互缺确认按标准 EDA 且各源保留。 | 四个场景分别落在预期行，出现缺关系的 EDA 分析全部各源。真实宿主执行另记待验证。 | 通过 |

### 7. 拆出报告初始化的独立渲染职责

**结果**　通过

**实际改动**　单文件原生模块内分开章节、图表、表格、数据加载和目录，initReport 负责顺序。

**结构信号增量对照**

- 报告初始化从原 IIFE 的 80 个本层词法行，转成 initReport 的 19 个非空行。图表、表格和目录各有命名渲染函数。

| 验收 | 实际操作 | 预期 | 观察结果 | 结论 |
| --- | --- | --- | --- | --- |
| 结构 | 按实际调用点核对模板与入口位置 | 改动覆盖本项职责并落到使用者的入口 | 单文件原生模块内分开章节、图表、表格、数据加载和目录，initReport 负责顺序。 | 通过 |
| 行为 | Node 语法与初始化结构检查，Chromium 对照分页、排序、图表样式、内容导航、Markdown 和浏览器打印。 | 主初始化低于原版 80 行且业务结构验证通过。 | initReport 19 个非空代码行。20/21 行阈值、数字排序、页二 6 行、兜底 24px、显式 35px、目录与一次打印调用均通过。 | 通过 |

### 8. 按现模板重建公开示例

**结果**　通过

**实际改动**　用最终模板重建 SaaS 例报并补上可重跑生成命令。

| 验收 | 实际操作 | 预期 | 观察结果 | 结论 |
| --- | --- | --- | --- | --- |
| 交接 | 重建后比较 HTML 与最终模板，复核规范化数据，并 Chromium 检查 5 条发现和 7 张图。 | 示例与最终模板一致，分析结论和图表保留。 | 示例与模板一致。两图首点的四个旧非有限数规范化为 null，其余载荷一致；5 条发现与 7 张图通过。 | 通过 |

### 9. 补足分发、分析与渲染的交接图

**结果**　通过

**实际改动**　补交接图及三条维护定位，并在两版 README 链接。

| 验收 | 实际操作 | 预期 | 观察结果 | 结论 |
| --- | --- | --- | --- | --- |
| 交接 | 从实际配置对照图的安装、宿主、分析分支和浏览器依赖，使用临时本地的 Mermaid 10.9.3 浏览器预览。 | 四条渠道、宿主、分析分流、JSON 到 HTML 和图表表格 CDN 连线正确，图能渲染。 | 本地 Mermaid 成功生成图，README 两个引用及治理相关文档链接存在。 | 通过 |

## 维护导读

### 验证新安装和升级

- **当前入口**　README.md#方式 D：从 SkillHub 安装或升级
- **受影响的调用方**　双语 README 示例经 SkillHub 暂存，再写入各宿主自动发现的目标技能目录。
- **核对依据**　README.en.md:141、sync-to-user.sh:57

自查步骤

1. 在隔离目录从空目标执行 README 方式 D。对照 SKILL.md 和资产都到位，再重跑升级并检查旧文件清理和相邻技能完整。

### 修改报告数据或界面

- **当前入口**　skills/data-analysis-skills/scripts/render_report.py::render_report
- **受影响的调用方**　Skill 阶段 5 根据可视化参考组好 data，报告模板的独立渲染函数在浏览器读取 JSON。公开例报随模板重建。
- **核对依据**　skills/data-analysis-skills/SKILL.md:89、skills/data-analysis-skills/assets/report_template.html:863、examples/README.md:9

自查步骤

1. python3 -B scripts/smoke_test.py
2. 在浏览器打开公开示例，预期 7 个图表和 5 条关键发现。修改依赖加载时重放 CDN 正常、主源故障和双源故障。

### 准备宿主行为复验

- **当前入口**　docs/跨宿主验收清单.md#宿主行为重放
- **受影响的调用方**　双 README 引用验证状态；prepare_evals 从手头的完整数据目录解出 T1–T14 输入路径。
- **核对依据**　docs/跨宿主验收清单.md:48、scripts/prepare_evals.py

自查步骤

1. python3 -B scripts/smoke_test.py
2. 向宿主提供同样的公开 CSV，逐项走过 S1–S8，记录版本与实际结果。完整 eval 先传 prepare_evals 的 --data-dir。

**可见范围与待核实事项**　现场核验按当前 SkillHub 远端包和各宿主的实际版本单独记录。

## 本轮复检依据

初检工作区　sha256:b1cc9f29f2884bfec521250f87244d67efc99e0aa3836b7dca3da07355b18449

交付工作区　sha256:e1466fc4fb7cac9ec66f4db770ccc4080bb4cfc4407fd7db098bdecf87d4b8e1

交付版本核对文件　.agents/plugins/marketplace.json、.claude-plugin/marketplace.json、.claude-plugin/plugin.json、.codex-plugin/plugin.json、.gitignore、CHANGELOG.md、LICENSE、README.en.md、README.md、docs/architecture.md、docs/versioning.md、docs/跨宿主验收清单.md、examples/README.md、examples/sample_report.html、examples/smoke/sales.csv、examples/smoke/stores.csv、scripts/prepare_evals.py、scripts/smoke_test.py、skills/data-analysis-skills/SKILL.md、skills/data-analysis-skills/assets/report_template.html、skills/data-analysis-skills/evals/evals.json、skills/data-analysis-skills/industries/construction.md、skills/data-analysis-skills/industries/corporate-finance.md、skills/data-analysis-skills/industries/education.md、skills/data-analysis-skills/industries/fund.md、skills/data-analysis-skills/industries/general.md、skills/data-analysis-skills/industries/real-estate.md、skills/data-analysis-skills/industries/retail.md、skills/data-analysis-skills/industries/saas.md、skills/data-analysis-skills/industries/self-media.md、skills/data-analysis-skills/references/ab-testing.md、skills/data-analysis-skills/references/causal-inference.md、skills/data-analysis-skills/references/data-sources.md、skills/data-analysis-skills/references/machine-learning.md、skills/data-analysis-skills/references/time-series.md、skills/data-analysis-skills/references/visualization.md、skills/data-analysis-skills/scripts/render_report.py、sync-to-user.sh

**公开安装可重复升级**　在空目录首装，再用平铺旧包和模拟下载新版重放文档步骤，对照 Codex 官方加载位置。

预期　首次安装和已有安装升级均成功，目标 SKILL.md 为新版、相邻技能不变，Codex 项目级文档指向 .agents/skills。

实测　首装、同秒同大小升级通过。缺资源和符号链接目标得到非零退出，旧包或源码完整。

**合法报告文本的 JSON 注入**　按公开方式向模板注入带普通 HTML 标记的报告标题并检查脚本。

预期　样本文本原样呈现，脚本语法有效、正文和图表可渲染，既有样例数据结构兼容。

实测　JSON 往返一致，HTML 标题按文本显示而无意外元素，浏览器图表正常。

**英中报告界面语言一致**　向当前模板注入 meta.lang=en 和英文报告数据，在 Chromium 读取文案与根节点语言。

预期　英语样本的 lang、目录、六段标题、图表与表格提示和打印按钮为英语，普通中文样本仍正常。

实测　中文样例 5 项发现和 7 图。英文 lang、目录、页码、搜索、优先级与导出全部符合。

**图表依赖失败可诊断**　Chromium 阻止图表与表格的两个 CDN，再开合成报告到表格回退完成。

预期　CDN 双失败时图框显示明确提示并结束轮询，正文与表格全量保留，健康 CDN 仍正常交互。

实测　只阻断主源后两库备源均可渲染。阻断全部源后正文保留，表格为 20/21 行，两个图各显示提示；Node 验证两次最多和迟到恢复。

**当前版本验收可重放**　对照 v0.18.3 变更记录，解包 HEAD Git 归档尝试运行公开校验并统计 eval 输入引用。

预期　干净克隆能跑最小合成验收，14 条提示不依赖作者路径，公开版本与宿主证据标明实际受测版本和待测项。

实测　合成收入、报告往返、样例重建、14 条路径展开通过。缺输入给出清晰非零错误。四版本同为 0.18.3，预检通过。

**完整报告门禁例外一致**　对照普通缺信息、单源用户已明确、信息充分但多源策略缺失和非交互输入四类样例的规则。

预期　四类样例可分别得出停等、直通、确认关系和标准 EDA 降级，门禁验收口径一致。

实测　四个场景分别落在预期行，出现缺关系的 EDA 分析全部各源。真实宿主执行另记待验证。

**报告初始化职责可独立验证**　对匿名初始化层按 JS 词法行统计；浏览器与 Node 回放西文/中文报告、表格边界、排序、目录、打印和图表配置。

预期　主初始化只负责顺序，图表、表格、目录可以各自修改；复验 20/21 行、完整回退、分页、排序、颜色兜底和打印绑定。

实测　initReport 19 个非空代码行。20/21 行阈值、数字排序、页二 6 行、兜底 24px、显式 35px、目录与一次打印调用均通过。

**公开示例与模板同源**　从公开示例提取原 JSON 并注入现模板，移除两者数据后比较。

预期　示例除注入的数据外与最终模板一致，原 5 条核心发现和 7 图交互仍可看到。

实测　示例与模板一致。两图首点的四个旧非有限数规范化为 null，其余载荷一致；5 条发现与 7 张图通过。

**Skill 安装到报告渲染的架构图**　沿安装四渠道、两条分析路径和 HTML 浏览器打开路径逐条比对现图与实际入口。

预期　图示能从四渠道追到宿主、分析分支、JSON 与浏览器 CDN，并用版本库内可读源码进行预览。

实测　本地 Mermaid 成功生成图，README 两个引用及治理相关文档链接存在。

**现场宿主与实际市场包**　读取实际在架包并在三宿主按指定版本完成验收。

预期　记录实际安装版本和当前 T1–T14/S1–S5 结果。

实测　最终技能 19 文件通过三目标隔离同步和 SkillHub 本地打包。SkillHub 现有远端包与三宿主端到端 eval 未执行现场重放。

<!-- project-architect-recheck-v1 {"workspace":"sha256:e1466fc4fb7cac9ec66f4db770ccc4080bb4cfc4407fd7db098bdecf87d4b8e1","initial_workspace":"sha256:b1cc9f29f2884bfec521250f87244d67efc99e0aa3836b7dca3da07355b18449","coverage":{"selected":[{"check":"必要文档","unit":"安装、发布、验证与项目指引"},{"check":"架构图","unit":"装载、分析和报告生成"},{"check":"目录结构","unit":"技能包、示例与发布产物"},{"check":"代码异味","unit":"报告渲染与三宿主同步脚本"},{"check":"行为验证","unit":"HTML 报告模板与公开验收"},{"check":"行为验证","unit":"三宿主同步与 SkillHub 升级"}],"results":[{"check":"必要文档","unit":"安装、发布、验证与项目指引","status":"已查","verdict":"通过"},{"check":"架构图","unit":"装载、分析和报告生成","status":"已查","verdict":"通过"},{"check":"目录结构","unit":"技能包、示例与发布产物","status":"已查","verdict":"通过"},{"check":"代码异味","unit":"报告渲染与三宿主同步脚本","status":"已查","verdict":"通过"},{"check":"行为验证","unit":"HTML 报告模板与公开验收","status":"已查","verdict":"通过"},{"check":"行为验证","unit":"三宿主同步与 SkillHub 升级","status":"部分已查","verdict":"待确认","reason":"隔离安装和本地打包已过，远端包和三个真实宿主的整套行为有待现场重放。"}]},"cases":[{"target":"公开安装可重复升级","check":"行为验证","unit":"三宿主同步与 SkillHub 升级","operation":"在空目录首装，再用平铺旧包和模拟下载新版重放文档步骤，对照 Codex 官方加载位置。","expected":"首次安装和已有安装升级均成功，目标 SKILL.md 为新版、相邻技能不变，Codex 项目级文档指向 .agents/skills。","result":"通过","observed":"首装、同秒同大小升级通过。缺资源和符号链接目标得到非零退出，旧包或源码完整。","decision":"已修复","fixed":true,"workspace":"sha256:e1466fc4fb7cac9ec66f4db770ccc4080bb4cfc4407fd7db098bdecf87d4b8e1"},{"target":"合法报告文本的 JSON 注入","check":"行为验证","unit":"HTML 报告模板与公开验收","operation":"按公开方式向模板注入带普通 HTML 标记的报告标题并检查脚本。","expected":"样本文本原样呈现，脚本语法有效、正文和图表可渲染，既有样例数据结构兼容。","result":"通过","observed":"JSON 往返一致，HTML 标题按文本显示而无意外元素，浏览器图表正常。","decision":"已修复","fixed":true,"workspace":"sha256:e1466fc4fb7cac9ec66f4db770ccc4080bb4cfc4407fd7db098bdecf87d4b8e1"},{"target":"英中报告界面语言一致","check":"行为验证","unit":"HTML 报告模板与公开验收","operation":"向当前模板注入 meta.lang=en 和英文报告数据，在 Chromium 读取文案与根节点语言。","expected":"英语样本的 lang、目录、六段标题、图表与表格提示和打印按钮为英语，普通中文样本仍正常。","result":"通过","observed":"中文样例 5 项发现和 7 图。英文 lang、目录、页码、搜索、优先级与导出全部符合。","decision":"已修复","fixed":true,"workspace":"sha256:e1466fc4fb7cac9ec66f4db770ccc4080bb4cfc4407fd7db098bdecf87d4b8e1"},{"target":"图表依赖失败可诊断","check":"行为验证","unit":"HTML 报告模板与公开验收","operation":"Chromium 阻止图表与表格的两个 CDN，再开合成报告到表格回退完成。","expected":"CDN 双失败时图框显示明确提示并结束轮询，正文与表格全量保留，健康 CDN 仍正常交互。","result":"通过","observed":"只阻断主源后两库备源均可渲染。阻断全部源后正文保留，表格为 20/21 行，两个图各显示提示；Node 验证两次最多和迟到恢复。","decision":"已修复","fixed":true,"workspace":"sha256:e1466fc4fb7cac9ec66f4db770ccc4080bb4cfc4407fd7db098bdecf87d4b8e1"},{"target":"当前版本验收可重放","check":"必要文档","unit":"安装、发布、验证与项目指引","operation":"对照 v0.18.3 变更记录，解包 HEAD Git 归档尝试运行公开校验并统计 eval 输入引用。","expected":"干净克隆能跑最小合成验收，14 条提示不依赖作者路径，公开版本与宿主证据标明实际受测版本和待测项。","result":"通过","observed":"合成收入、报告往返、样例重建、14 条路径展开通过。缺输入给出清晰非零错误。四版本同为 0.18.3，预检通过。","decision":"已修复","fixed":true,"workspace":"sha256:e1466fc4fb7cac9ec66f4db770ccc4080bb4cfc4407fd7db098bdecf87d4b8e1"},{"target":"完整报告门禁例外一致","check":"必要文档","unit":"安装、发布、验证与项目指引","operation":"对照普通缺信息、单源用户已明确、信息充分但多源策略缺失和非交互输入四类样例的规则。","expected":"四类样例可分别得出停等、直通、确认关系和标准 EDA 降级，门禁验收口径一致。","result":"通过","observed":"四个场景分别落在预期行，出现缺关系的 EDA 分析全部各源。真实宿主执行另记待验证。","decision":"已修复","fixed":true,"workspace":"sha256:e1466fc4fb7cac9ec66f4db770ccc4080bb4cfc4407fd7db098bdecf87d4b8e1"},{"target":"报告初始化职责可独立验证","check":"代码异味","unit":"报告渲染与三宿主同步脚本","operation":"对匿名初始化层按 JS 词法行统计；浏览器与 Node 回放西文/中文报告、表格边界、排序、目录、打印和图表配置。","expected":"主初始化只负责顺序，图表、表格、目录可以各自修改；复验 20/21 行、完整回退、分页、排序、颜色兜底和打印绑定。","result":"通过","observed":"initReport 19 个非空代码行。20/21 行阈值、数字排序、页二 6 行、兜底 24px、显式 35px、目录与一次打印调用均通过。","decision":"已修复","fixed":true,"workspace":"sha256:e1466fc4fb7cac9ec66f4db770ccc4080bb4cfc4407fd7db098bdecf87d4b8e1"},{"target":"公开示例与模板同源","check":"目录结构","unit":"技能包、示例与发布产物","operation":"从公开示例提取原 JSON 并注入现模板，移除两者数据后比较。","expected":"示例除注入的数据外与最终模板一致，原 5 条核心发现和 7 图交互仍可看到。","result":"通过","observed":"示例与模板一致。两图首点的四个旧非有限数规范化为 null，其余载荷一致；5 条发现与 7 张图通过。","decision":"已修复","fixed":true,"workspace":"sha256:e1466fc4fb7cac9ec66f4db770ccc4080bb4cfc4407fd7db098bdecf87d4b8e1"},{"target":"Skill 安装到报告渲染的架构图","check":"架构图","unit":"装载、分析和报告生成","operation":"沿安装四渠道、两条分析路径和 HTML 浏览器打开路径逐条比对现图与实际入口。","expected":"图示能从四渠道追到宿主、分析分支、JSON 与浏览器 CDN，并用版本库内可读源码进行预览。","result":"通过","observed":"本地 Mermaid 成功生成图，README 两个引用及治理相关文档链接存在。","decision":"已修复","fixed":true,"workspace":"sha256:e1466fc4fb7cac9ec66f4db770ccc4080bb4cfc4407fd7db098bdecf87d4b8e1"},{"target":"现场宿主与实际市场包","check":"行为验证","unit":"三宿主同步与 SkillHub 升级","operation":"读取实际在架包并在三宿主按指定版本完成验收。","expected":"记录实际安装版本和当前 T1–T14/S1–S5 结果。","result":"待验证","observed":"最终技能 19 文件通过三目标隔离同步和 SkillHub 本地打包。SkillHub 现有远端包与三宿主端到端 eval 未执行现场重放。","decision":"待确认","fixed":false,"workspace":"sha256:e1466fc4fb7cac9ec66f4db770ccc4080bb4cfc4407fd7db098bdecf87d4b8e1"}],"files":[".agents/plugins/marketplace.json",".claude-plugin/marketplace.json",".claude-plugin/plugin.json",".codex-plugin/plugin.json",".gitignore","CHANGELOG.md","LICENSE","README.en.md","README.md","docs/architecture.md","docs/versioning.md","docs/跨宿主验收清单.md","examples/README.md","examples/sample_report.html","examples/smoke/sales.csv","examples/smoke/stores.csv","scripts/prepare_evals.py","scripts/smoke_test.py","skills/data-analysis-skills/SKILL.md","skills/data-analysis-skills/assets/report_template.html","skills/data-analysis-skills/evals/evals.json","skills/data-analysis-skills/industries/construction.md","skills/data-analysis-skills/industries/corporate-finance.md","skills/data-analysis-skills/industries/education.md","skills/data-analysis-skills/industries/fund.md","skills/data-analysis-skills/industries/general.md","skills/data-analysis-skills/industries/real-estate.md","skills/data-analysis-skills/industries/retail.md","skills/data-analysis-skills/industries/saas.md","skills/data-analysis-skills/industries/self-media.md","skills/data-analysis-skills/references/ab-testing.md","skills/data-analysis-skills/references/causal-inference.md","skills/data-analysis-skills/references/data-sources.md","skills/data-analysis-skills/references/machine-learning.md","skills/data-analysis-skills/references/time-series.md","skills/data-analysis-skills/references/visualization.md","skills/data-analysis-skills/scripts/render_report.py","sync-to-user.sh"],"initial_files":[".agents/plugins/marketplace.json",".claude-plugin/marketplace.json",".claude-plugin/plugin.json",".codex-plugin/plugin.json",".gitignore","CHANGELOG.md","LICENSE","README.en.md","README.md","docs/versioning.md","docs/跨宿主验收清单.md","examples/README.md","examples/sample_report.html","skills/data-analysis-skills/SKILL.md","skills/data-analysis-skills/assets/report_template.html","skills/data-analysis-skills/evals/evals.json","skills/data-analysis-skills/industries/construction.md","skills/data-analysis-skills/industries/corporate-finance.md","skills/data-analysis-skills/industries/education.md","skills/data-analysis-skills/industries/fund.md","skills/data-analysis-skills/industries/general.md","skills/data-analysis-skills/industries/real-estate.md","skills/data-analysis-skills/industries/retail.md","skills/data-analysis-skills/industries/saas.md","skills/data-analysis-skills/industries/self-media.md","skills/data-analysis-skills/references/ab-testing.md","skills/data-analysis-skills/references/causal-inference.md","skills/data-analysis-skills/references/data-sources.md","skills/data-analysis-skills/references/machine-learning.md","skills/data-analysis-skills/references/time-series.md","skills/data-analysis-skills/references/visualization.md","sync-to-user.sh"],"initial_coverage":{"selected":[{"check":"必要文档","unit":"安装、发布、验证与项目指引"},{"check":"架构图","unit":"装载、分析和报告生成"},{"check":"目录结构","unit":"技能包、示例与发布产物"},{"check":"代码异味","unit":"报告渲染与三宿主同步脚本"},{"check":"行为验证","unit":"HTML 报告模板与公开验收"},{"check":"行为验证","unit":"三宿主同步与 SkillHub 升级"}],"results":[{"check":"必要文档","unit":"安装、发布、验证与项目指引","status":"部分已查","verdict":"未通过","reason":"待核对SkillHub `@user_6733bad6/data-analysis-skills` 当前远端详情"},{"check":"架构图","unit":"装载、分析和报告生成","status":"已查","verdict":"未通过"},{"check":"目录结构","unit":"技能包、示例与发布产物","status":"部分已查","verdict":"未通过","reason":"生成产物：本轮保持只读且在临时副本验证，未下载远端版本或打开各宿主确认加载结果。实际远端包与 HEAD 逐字节关系仍待核对。"},{"check":"代码异味","unit":"报告渲染与三宿主同步脚本","status":"已查","verdict":"未通过"},{"check":"行为验证","unit":"HTML 报告模板与公开验收","status":"已查","verdict":"未通过"},{"check":"行为验证","unit":"三宿主同步与 SkillHub 升级","status":"部分已查","verdict":"未通过","reason":"契约兼容：本轮未动真实宿主及分发状态"}]}} -->
