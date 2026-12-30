# 从安装到报告的架构

```mermaid
flowchart TD
    A["方式 A · 让智能体复制技能目录"]
    B["方式 B · Claude Code / Codex 插件市场"]
    C["方式 C · sync-to-user.sh"]
    Install["宿主扫描的技能目录"]
    A --> Install
    C --> Install
    Install --> Claude["Claude Code"]
    Install --> Codex["Codex"]
    Install --> WorkBuddy["WorkBuddy"]
    B --> Claude
    B --> Codex

    subgraph Expert["WorkBuddy 专家包"]
        Build["package_expert.py"] -->|"打包技能与专家配置"| Zip["专家 ZIP"]
        Zip -->|"WorkBuddy 读取"| Manifest[".codebuddy-plugin/plugin.json"]
        Manifest -->|"指定入口"| Agent["数据分析报告助手 Agent"]
    end

    subgraph Local["宿主内的分析与本地 Python"]
        Files["CSV / Excel / JSON / TSV"] --> Skill["SKILL.md · 任务分流"]
        Skill -->|"单点统计问题"| Quick["本地计算并回复"]
        Skill -->|"完整分析报告"| Gate["阶段一 · 枚举数据源并按需确认"]
        Gate -->|"信息齐备；或按规则降级"| Analysis["本地清洗、转换和分析"]
        Industry["industries/ 行业模板"] --> Analysis
        Methods["references/ 方法与可视化规则"] --> Analysis
        Analysis -->|"report_data JSON"| Renderer["scripts/render_report.py"]
        Template["assets/report_template.html"] --> Renderer
    end

    subgraph Reader["读者的浏览器"]
        Report["正文、目录和处理说明"]
        Report -->|"有图表时请求"| Charts["锁版 ECharts CDN"]
        Report -->|"表格超过 20 行时请求"| Grid["锁版 Grid.js CDN"]
        Report -->|"加载排版组件"| Tailwind["锁版 Tailwind CDN"]
        Charts -->|"主备失败"| Notice["显示图表加载提示"]
        Grid -->|"主备失败"| Static["显示全量静态表"]
    end

    Claude --> Skill
    Codex --> Skill
    WorkBuddy --> Skill
    Agent -->|"调用包内技能"| Skill
    Renderer -->|"单文件 HTML"| Report
```

| 维护任务 | 修改入口与受影响的路径 |
|---|---|
| 改安装位置或包内容 | [安装说明](../README.zh-CN.md#安装)、[同步脚本](../sync-to-user.sh)、[Claude Code 市场](../.claude-plugin/marketplace.json)和 [Codex 市场](../.agents/plugins/marketplace.json)。三种方式交付同一技能目录，插件市场覆盖图中的两个宿主 |
| 更新 WorkBuddy 专家包 | [打包脚本](../packaging/workbuddy/package_expert.py)根据[专家配置](../packaging/workbuddy/expert.json)和 [Agent 指令](../packaging/workbuddy/agent.md)生成清单及入口，并复制技能运行文件。技能、模板或专家配置有改动时，按[构建与验收说明](../packaging/workbuddy/RELEASE.md)重建 ZIP。同步到用户技能目录不会更新 ZIP |
| 改门禁、行业或计算方式 | [Skill 流程](../skills/data-analysis-skills/SKILL.md)、[多源接入](../skills/data-analysis-skills/references/data-sources.md)和各行业或方法文件。使用[跨宿主场景](跨宿主验收清单.md#宿主行为重放)核对分流与确认 |
| 改报告数据或渲染 | [模板数据契约](../skills/data-analysis-skills/assets/report_template.html)、[可视化规则](../skills/data-analysis-skills/references/visualization.md)和[生成脚本](../skills/data-analysis-skills/scripts/render_report.py)。重建[公开示例](../examples/README.md)后运行冒烟检查 |

分析和序列化在宿主所在环境完成。浏览器打开报告时读取文件中已经嵌入的数据，并向 CDN 请求图表、表格及排版组件。报告可以直接分享，交互图表依赖浏览器能访问图表库。
