---
name: 流程推进型
slug: process-timeline
version: 1
status: beta
density: medium
register: professional
frame: [frame-process, frame-process-head, frame-process-shell, frame-process-rail, frame-process-step, frame-process-step--done, frame-process-step--active, frame-process-step--blocked, frame-process-node, frame-process-body, frame-process-detail, frame-process-detail-head, frame-process-detail-body, frame-process-actions, frame-process-empty, frame-process-error]
sample: ../preview/process-timeline.html
---

# 流程推进型 · process-timeline

## 适用任务

订单 / 申请 / 工单的进度追踪、开户或报销等多步事务、交付里程碑、状态流转审计。
用户来这里是"确认我走到哪一步、卡在哪、下一步要做什么"，不是读一段往来，也不是扫一张表。
信息单位是**一步**（有明确先后与完成判据），不是一条消息、也不是一行可排序的数据。

调研依据（显式，USWDS Step indicator，`designsystem.digital.gov/components/step-indicator/`，2026-12-03 抓）：
"A step indicator updates users on their progress through a multi-step process"，
五步示例给出 completed / current / not-completed 三态与 `aria-current="true"`，
并给出四种变体 default / no-labels / centered / counters。
USWDS Process list（同站 `/components/process-list/`）写明"A process list displays the steps or
stages of important instructions or processes"，用有序 `<ol>` + 每步 `<h4>` 标题 + 正文 + 可选子清单。
GOV.UK Step by step navigation（`design-system.service.gov.uk/patterns/step-by-step-navigation/`）
补充：步骤按先后顺序组织，步骤内文字只放"点击前必需的上下文"与"完成该步的条件"。

## 主角与视线

唯一主角是**当前步**（`.frame-process-step--active` 及其右侧详情），不是步骤总数、不是第一步、
也不是底部操作按钮。第一眼落在当前步的节点序号 + 标题 + 一句"现在要做什么"。
视线路径：顶部计数器（第 3 步 / 共 5 步）→ 左侧纵向轴自上而下看已完成 → 停在当前步 →
右移读该步详情 → 底部动作。

调研依据（显式）：USWDS 的 header 结构是 `Step 3 of 5` 计数器 + 当前步名
（`usa-step-indicator__heading-counter` 与 `__heading-text`），当前步带 `aria-current="true"`；
Ant Design Steps（`ant.design/components/steps`）显式给 `status`（wait / process / finish / error）
与 `current`（从 0 计）——当前步是状态机里的 process，天然是主角。

调研依据（推断）：把当前步详情放在右侧、而非像 USWDS 那样把标签压在节点下方，是本骨架的决定。
来源只给了 step indicator 的标签变体，没有规定"当前步详情"放哪；右置让纵向轴始终可读、
详情可长可短而不挤压轴。GOV.UK 的步骤是链接到下一屏，本骨架改为同屏展开，属本地化取舍。

## 网格与密度

密度 `medium`：步骤间有稳定节奏，但没有数据表的逐行密度，也没有叙事页的大片留白。
每个步骤节点占一行，行内只放序号 + 一步名；展开的详情单独占右栏。

来源显式值（2026-12-03 抓取，能拿到的都写在这里）：

- USWDS step indicator：5 步示例，三态 completed / current / not-completed，
  计数器 "Step 3 of 5"，四种标签变体；`aria-current="true"` 标当前步。
- USWDS process list：有序 `<ol>`，每步 `<h4>` 标题 + `<p>` 正文 + 可选 `<ul>` 子项。
- Ant Design Steps：`direction: horizontal | vertical`、`labelPlacement`、`progress dot`、
  `status: error`、`maxCount`（≥3 时把中间步折叠为省略号）、`percent` 进度圈。
- GOV.UK：步骤按序组织，步骤名里用 "sequential" / "and" / "or"，费用写在链接文字之后。

本骨架落值（均为**推断**，来源没有给 px 级几何）：

- `.frame-process` 上限 `70rem`；`.frame-process-shell` 为
  `minmax(13rem, 16.25rem)` 轴列 + `minmax(0, 1fr)` 详情列，`gap: clamp(1.5rem, 5vw, 4rem)`。
  轴列宽 `16.25rem = 260pt @ 16px`，借用会话骨架的同款侧栏尺度，让"步骤名 + 节点"有稳定落点。
- 轴列 `.frame-process-rail` 是 `<ol>`，步骤间 `gap: 1.25rem`；每步行内
  `grid-template-columns: 2.25rem minmax(0, 1fr)`，节点 2.25rem 见方。
  已完成步只留节点 + 一步名（正文折叠），当前步展开、加粗并在右栏给完整详情。
- 节点之间的连线是 `:before` 伪元素画的 1px 竖线，从当前节点底部连到下一个节点顶部；
  最后一步无连线。连线用 `--frame-sep`，**不是**每步自带边框。
- 响应式降级：64rem 以下轴列移到主体上方、改横向步骤条（`display: flex`，每步 `flex: 1 1 0`，
  连线改横向），详情列沉到下方——这一步直接对应 USWDS 的 horizontal step indicator 变体；
  48rem 以下允许步骤名换行、节点缩到 2rem、连线隐藏只留序号，详情占满宽。
- **主分隔手段只有一根纵向轴线**：步骤之间靠节点 + 留白分行，不画线、不加卡片边框；
  轴列与详情列之间是 `gap` 留白，不画竖分隔线。顶栏的 1px 线与错误态的红条是功能边界，
  不参与"分行"（见 `LAYERS.md` 第 4 层）。

## 挂载点

| 结构类 | 挂什么 | 状态要求 |
|---|---|---|
| `frame-process` | 整页容器，限宽 70rem | — |
| `frame-process-head` | 标题 + 第 N 步 / 共 M 步计数器 | 计数器随当前步更新；标题只说"这件事是什么" |
| `frame-process-shell` | 轴列 + 详情列两栏 | 64rem 以下单栏 |
| `frame-process-rail` | 步骤轴（`<ol>`） | 有序语义；`aria-current="step"` 标当前步 |
| `frame-process-step` | 一步：节点 + 一步名 + 时间 | 未完成步正文折叠 |
| `frame-process-step--done` / `--active` / `--blocked` | 完成 / 当前 / 受阻三态 | 对应 Ant Design 的 finish / process / error |
| `frame-process-node` | 序号圆点或完成勾 | 节点 2.25rem；完成态用勾，当前态用序号 |
| `frame-process-body` | 一步名 + 可选时间 | 步骤名固定字号，不随正文缩放 |
| `frame-process-detail` | 当前步详情容器 | 随当前步切换内容，不新开页面 |
| `frame-process-detail-head` | 当前步标题 + 状态标签 | 状态标签用所选风格的 tag 类 |
| `frame-process-detail-body` | 当前步要做的事 + 条件清单 | 用真实 `<ul>`；每项是一条完成判据 |
| `frame-process-actions` | 上一步 / 下一步 / 提交 | 首步禁用上一步；受阻步禁用下一步 |
| `frame-process-empty` | 还没有流程或已完结 | 轴列隐藏，详情区居中一句说明 + 起点动作 |
| `frame-process-error` | 当前步受阻 | 挂在详情内、动作区之前；写清卡在哪 + 恢复入口 |

空态与错误态都不新起页面：还没有流程时用 `frame-process-empty` 替换整个 shell，
给"开始办理"入口；当前步受阻时把 `frame-process-error` 就地插进详情，
保留轴列已完成状态，用户不必重新定位。Ant Design 的 `status: error` 是本骨架 blocked 态的直接依据。

## 与风格的咬合

适合 `register: professional` / `tool`，family 偏 civic、enterprise-data、codex-workbench 一类
克制、有明确状态色的风格（本样例用 `civic`——调研来源 GOV.UK / USWDS 本就是公共服务设计系统）。
强装饰海报、作品墙、无状态色的极简风格会打架：这里的核心是"三态一眼可辨"，
没有完成 / 当前 / 受阻的色差，骨架就失去意义。

结构层会覆盖风格 token，页面侧必须显式钉回：

- `.frame-process-node` / `.frame-process-body` 自带 `opacity` 与 `font-size` 结构默认值，
  页面侧钉回 `opacity: 1` 并用该风格的 `--*-text-*` / `--*-ink-*` token 重设，不写裸字号。
- 三态颜色一律在页面侧用风格 token 指定：完成 `--cv-success`、当前 `--cv-link`、
  受阻 `--cv-error`；结构层只画形状，不写任何色值。
- 第 4 层：`civic` 零圆角、零投影、唯一分隔是左侧粗线。本骨架的轴线用 1px `--cv-line-strong`
  钉回，当前步节点用 4px 实线框强调——**没有阴影、没有高光**，光照逻辑是"印刷品"。
  不存在"指认光源"的问题，因为这套风格明确不用体积；若换用有 elevation 的风格，
  只允许当前步详情用 e1，且阴影必须带偏移。
- 第 5 层：流程追踪不放装饰插画。完成勾用 CSS `::after` 画的对勾（或内联 SVG，
  `stroke` 走 token），不放廉价对勾贴图；错误态用文字 + 左侧红条，不放警示图标图片。
- 第 3 层：上一步 / 下一步补齐 `default / hover / focus-visible / active / disabled`；
  受阻步的下一次动作禁用但有说明。步骤节点本身不做按钮——来源 USWDS 的 step indicator
  是状态展示，不是导航；要跳转请用详情里的链接。

## 禁用项

- 往来对话、评论串、工单问答：消息的单位是"一轮"，先后顺序由时间戳决定，没有完成判据。
  硬塞成步骤会把"谁说了什么"变成"走到第几步"，用户找不到最新回应。改用 `conversation-stream`。
- 一屏扫完上百行的报表 / 告警列表：纵向步骤轴强迫逐行读，且没有列排序与筛选模型，
  异常行会被"第 N 步"的序号掩盖。改用 `data-shell`。
- 长文阅读、API 文档、规范手册：步骤轴的节点 + 连线会把连续段落切成小段，
  目录定位失效，读者无法跳读。改用 `docs-three-column` 或 `editorial-lede`。
- 无依赖关系的任务清单（购物清单、待办集合）：步骤轴暗示严格先后，
  用户会被迫按序处理本可并行的项。改用 `workbench-rail` 或普通列表。
- 少于两步的流程：计数器恒为 "1 of 1"，轴线没有连线，装饰多于信息。
  直接用 `editorial-lede` 单页说明即可。
