# 构图骨架索引（严谨模式 / 兜底参考）

> **v3.0 定位**：在默认的「创作 / 惊艳模式」下，**不要为了套骨架而把页面关进标准三栏/两栏方框里**——空间结构应该优先从主题的视觉世界观和第一眼奇观长出来。
> 下面 10 套骨架主要作为「严谨工程模式」（政务表单、标准文档、高密数据后台）或快速起手时的结构参考。
> 规范见 [`README.md`](README.md)。

| 骨架 | 中文名 | 主角 | 密度 | 典型任务 | 活样例 |
|---|---|---|---|---|---|
| [`editorial-lede`](editorial-lede.md) | 叙事引导型 | H1 主张 | sparse | 作品集 / 发布页 / 长文封面 | [`bauhaus`](../preview/bauhaus.html) |
| [`split-manifesto`](split-manifesto.md) | 分屏对照型 | 左栏断言 | sparse | 机构介绍 / 年报摘要 / 关于我们 | [`civic`](../preview/civic.html) |
| [`workbench-rail`](workbench-rail.md) | 工作台侧栏型 | 当前任务标题 | medium | Agent 控制台 / 运维台 / 后台 | [`codex-workbench`](../preview/codex-workbench.html) |
| [`docs-three-column`](docs-three-column.md) | 文档三栏型 | 正文 | medium | API 文档 / 规范手册 / 知识库 | [`developer-docs`](../preview/developer-docs.html) |
| [`mobile-companion`](mobile-companion.md) | 移动伴侣型 | 当前状态 | medium | 硬件伴侣 / 健康记录 / 播放器 | [`adaptive-companion`](../preview/adaptive-companion.html) |
| [`data-shell`](data-shell.md) | 数据外壳型 | 数据表 | dense | 报表 / 告警列表 / 管理后台 | [`enterprise-data`](../preview/enterprise-data.html) |
| [`gallery-matrix`](gallery-matrix.md) | 作品矩阵型 | 首屏主图 | medium | 作品集 / 案例墙 / 摄影展陈 | [`gallery-matrix`](../preview/gallery-matrix.html) |
| [`conversation-stream`](conversation-stream.md) | 对话流型 | 最新一轮回应 | medium | IM / Agent 对话 / 评论串 / 工单往来 | [`conversation-stream`](../preview/conversation-stream.html) |
| [`process-timeline`](process-timeline.md) | 流程推进型 | 当前步 | medium | 订单进度 / 多步事务 / 交付里程碑 / 状态流转 | [`process-timeline`](../preview/process-timeline.html) |
| [`onboarding-first-run`](onboarding-first-run.md) | 首次引导型 | 那一个起步动作 | sparse | 首次进入空白工作区 / 空搜索结果 / 起步清单 | [`onboarding-first-run`](../preview/onboarding-first-run.html) |

## 怎么选

按用户要完成什么，不要按审美偏好：

| 用户要… | 用 |
|---|---|
| 判断"值不值得继续看" | `editorial-lede` |
| 看一句立场配一组事实 | `split-manifesto` |
| 盯着状态并动手操作 | `workbench-rail` |
| 在长文里定位某一段 | `docs-three-column` |
| 抬手一眼看状态、单手操作 | `mobile-companion` |
| 扫读筛选大量行 | `data-shell` |
| 在一批作品里挑一个看 | `gallery-matrix` |
| 读一段往来再接一句 | `conversation-stream` |
| 确认走到哪一步、卡在哪、下一步做什么 | `process-timeline` |
| 第一次进来该点哪一步，或搜完发现没有结果 | `onboarding-first-run` |

选定后读该骨架文件的「禁用项」，确认任务不在里面；再去 `styles/` 选风格。

## 结构类与职守分化

`preview/_frame.css` 按骨架职守给分隔手段定了性，选骨架时一并继承：

- 叙事（`frame-story`）：`--frame-sep: none`，靠留白
- 专业 / 数据（`frame-professional`、`frame-task`）：实线描边
- 技术 / 文档（`frame-technical`）：虚线描边
- 筛选条（`frame-filterbar`）：上下双实线
- 对话（`frame-conversation`）：实线只画顶栏 / 侧栏 / 输入区等功能边界，轮次之间靠留白
- 流程（`frame-process`）：一根贯穿节点的纵向轴线，步骤之间靠节点 + 留白，不画每步的框
- 首次引导 / 空态（`frame-onboarding`）：留白，内容块左对齐、整组在空区里居中，不画栏线或步骤连线

**一个主分隔手段只选一个**，其余退到辅助位——见 `LAYERS.md` 第 4 层合格线。

## 当前覆盖与缺口

已覆盖 10 类页面职责：叙事、对照、工具、文档、移动、数据、画廊、对话、流程推进、首次引导 / 空态。

当前覆盖与缺口清单已清空：A 类不再有待沉淀的常见页面职责，后续按轮换规则只做 B 类表现层回填，
除非出现新的、可复现结构参数的页面职责再新增骨架。

A/B 轮换：缺口清空后不再强行轮到 A；上一轮为 B 类（enterprise-data 焦点态字段回填），本轮继续 B 类（incident-room 焦点态字段回填，最后一个缺该字段的 core 风格）。下一轮先看缺口清单，仍为空则继续挑 core 风格第 3–5 层的其余缺失项，若无新目标按「重质不重量」说明并跳过。
