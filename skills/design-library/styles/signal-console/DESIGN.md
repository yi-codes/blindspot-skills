---
version: beta
name: Signal Console
description: >-
  日常运维信号台。先回答哪里不对劲、证据是什么、下一步是否安全，
  再把 AI 诊断放在证据旁边。高密度来自信息关系，不来自堆 KPI。
family: operations
tier: core
sourceRefs: ui-styles-ops-console
cues: AI SRE 助手、告警分诊、日志指标追踪、服务拓扑、值班交接、日常可观测性控制台
avoid: 营销页、长文报告、公开状态页、低频任务列表、正在发生重大事故时的统一事故时间线
surface: dark
density: tight
register: tool
status: stable

colors:
  canvas: "#111820"
  surface: "#172129"
  raised: "#1D2832"
  input: "#131C24"
  ink: "#E7EDF0"
  ink-muted: "#A1ADB5"
  ink-faint: "#75828C"
  line: "#2B3742"
  line-strong: "#40505E"
  accent: "#6BA7E6"
  accent-soft: "#233B57"
  ok: "#65B58D"
  warning: "#D5A44F"
  danger: "#E06B63"
  series-4: "#9B8FD1"
  series-5: "#62B2BD"

typography:
  title:
    fontFamily: "Avenir Next, 'Segoe UI Variable', 'PingFang SC', sans-serif"
    fontSize: 27px
    fontWeight: 620
    lineHeight: 1.18
    letterSpacing: -0.02em
  section:
    fontFamily: "Avenir Next, 'Segoe UI Variable', 'PingFang SC', sans-serif"
    fontSize: 21px
    fontWeight: 600
    lineHeight: 1.25
    letterSpacing: -0.01em
  body:
    fontFamily: "Avenir Next, 'Segoe UI Variable', 'PingFang SC', sans-serif"
    fontSize: 15px
    fontWeight: 400
    lineHeight: 1.55
    letterSpacing: 0
  label:
    fontFamily: "Avenir Next, 'Segoe UI Variable', 'PingFang SC', sans-serif"
    fontSize: 12px
    fontWeight: 500
    lineHeight: 1.4
    letterSpacing: 0

rounded:
  sm: 4px
  control: 6px
  panel: 8px

spacing:
  xs: 4px
  sm: 8px
  md: 12px
  lg: 16px
  xl: 24px
  section: 32px

components:
  panel.backgroundColor: "{colors.surface}"
  panel.textColor: "{colors.ink}"
  panel.rounded: "{rounded.panel}"
  panel.padding: 16px
  panel.derived: "推导：面板沿用 surface / ink 与 8px 圆角，内边距收到既有 spacing.lg，信息密度不靠压缩行距获得"
  panel-elevated.backgroundColor: "{colors.raised}"
  panel-elevated.borderColor: "{colors.line-strong}"
  panel-elevated.shadow: "{elevation.e3}"
  panel-elevated.topHighlight: "{elevation.topHighlight}"
  panel-elevated.derived: "推导：只有命令面板与批准浮层抬升，e3 的 8px 偏移阴影固定左上光源；贴面面板只留 1px 内描边"
  panel-empty.backgroundColor: "{colors.input}"
  panel-empty.textColor: "{colors.ink-muted}"
  panel-empty.borderColor: "{colors.line}"
  panel-empty.derived: "推导：空结果退到 input 底与 1px 虚线，不放装饰插画；说明文字用 ink-muted"
  panel-loading.barColor: "{colors.accent-soft}"
  panel-loading.textColor: "{colors.ink-muted}"
  panel-loading.derived: "推导：静态 2px 进度线走 accent-soft，刷新中不把无数据报成无信号"
  panel-error.backgroundColor: "color-mix(in srgb, {colors.danger} 8%, {colors.surface})"
  panel-error.borderColor: "{colors.danger}"
  panel-error.textColor: "{colors.ink}"
  panel-error.derived: "推导：danger 只按 8% 混入表面并做 1px 边界，正文仍是 ink，避免整块泛红掩盖当前信号"
  action.backgroundColor: "{colors.accent}"
  action.textColor: "{colors.canvas}"
  action.rounded: "{rounded.control}"
  action.padding: 8px 12px
  action-hover.backgroundColor: "color-mix(in srgb, {colors.accent} 88%, {colors.ink})"
  action-hover.textColor: "{colors.canvas}"
  action-hover.derived: "推导：accent 混 12% ink 升一档明度；canvas 文字对推导底 7.75:1"
  action-active.backgroundColor: "color-mix(in srgb, {colors.accent} 82%, {colors.canvas})"
  action-active.textColor: "{colors.canvas}"
  action-active.derived: "推导：按下比默认暗一档，canvas 文字对推导底 5.13:1；危险操作不靠位移强调"
  action-focus-visible.outlineColor: "{colors.accent}"
  action-focus-visible.outlineWidth: "{motion.focusRingWidth}"
  action-focus-visible.outlineOffset: 2px
  action-focus-visible.derived: "推导：3px 焦点环 + 2px offset 沿用既有 accent，圆角外不被裁切"
  action-disabled.backgroundColor: "{colors.input}"
  action-disabled.textColor: "{colors.ink-faint}"
  action-disabled.borderColor: "{colors.line}"
  action-disabled.derived: "推导：未具备执行条件时退到输入底与 ink-faint，去掉 accent 强调"
  action-error.borderColor: "{colors.danger}"
  action-error.textColor: "{colors.danger}"
  action-error.backgroundColor: "{colors.surface}"
  action-error.derived: "推导：危险操作只给 danger 描边与文字，不铺满底色抢走当前判断"
  signal-current.markerColor: "{colors.accent}"
  signal-current.derived: "推导：当前信号用 7px 方点 + 文字双重标记，不只靠颜色表达严重度"
  detail-open.transition: "{motion.durationFast}"
  detail-open.offset: "-4px"
  detail-open.derived: "推导：证据展开只走 4px 上移与透明度，原点在顶部；数值和日志不缩放"

elevation:
  lightSource: top-left
  steps: 3
  e1: "inset 0 0 0 1px {colors.line}"
  e2: "inset 0 0 0 1px {colors.line}, 0 1px 0 rgba(255,255,255,0.04)"
  e3: "inset 0 0 0 1px {colors.line-strong}, 0 8px 24px rgba(0,0,0,0.32)"
  topHighlight: "inset 0 1px 0 rgba(255,255,255,0.06)"
  borderLight: "{colors.line}"
  borderDark: "{colors.line-strong}"
  separator: border
  darkStep: "{colors.raised}"
  darkBorder: "{colors.line-strong}"
  derived: "推导：本风格本身是深色画布，浮层靠 raised 提亮一档加 line-strong 内描边；e3 的 8px 偏移阴影只给命令面板与批准浮层，顶高光保持左上光源"
media:
  logoType: combo
  logoRule: "字标沿用显示字族，右侧留 0.5em；图形标只用单色 {colors.ink}，最小 24px；严重度用文字徽标，不放大图形标"
  imageRadius: "{rounded.panel}"
  imageRatio: "16:9"
  imageTreatment: "去饱和 6%，不加投影；与底色相接处用 1px 描边收口"
  background: "纯色 {colors.canvas}，无纹理、无氛围渐变"
  darkBackground: "纯色 {colors.canvas}，无纹理、无氛围渐变；严重度差异只走 1px 边线与文字标记，不染整块背景"
  iconRule: "1.6px 描边，20px 基准，与正文同色，不使用彩色图标"
  emptyState: "淡底 + 一行说明文字，不放装饰插画和大号图标"
  drawingRule: "只用内联 SVG 1.6px 单色线稿画拓扑与趋势示意，颜色取 {colors.ink-muted}；不画正文、时间或命令，与截图同页时统一为线稿语言"
  imageLoading: "未加载时保留 {media.imageRatio} 占位与 {colors.input} 底，并在占位内写一行来源，不显示碎图标"
motion:
  easing: "cubic-bezier(0.2, 0.8, 0.2, 1)"
  durationFast: 120ms
  durationBase: 200ms
  hover: "背景升一档明度，位移 0；有阴影时抬高一级"
  focusRing: "3px solid {colors.accent}，offset 2px，不被圆角裁切"
  focusRingWidth: 3px
  openTransition: "opacity 0→1 与 translateY -4px→0，transform-origin top，{motion.durationFast}；展开只滚出内容不做 scaleY 缩放"
  loading: "静态 2px 进度线，不使用旋转图标"
  reducedMotion: "全部过渡降到 1ms，去掉位移"
  dragUsesSpring: true
  derived: "推导：曲线与快慢档沿用既有声明并与 tokens.css 对齐；-4px 位移来自 {spacing.xs}"
---
## Overview

信号台只围绕一个当前信号展开。页面顶部锁定环境、服务范围、时间窗和数据新鲜度；中间是信号与证据；右侧是 AI 诊断，结构固定为事实、证据、建议、风险、待批准动作。AI 不另开聊天入口，也不与系统事实混排。

**Key Characteristics**

- 深色画布 `{colors.canvas}`，表面只提升数个百分点
- 唯一强强调 `{colors.accent}` 标记当前选择和主操作
- 红色只表示故障、拒绝或高危，绿色只表示健康与验证通过
- 正文 15px、行高 1.55，密集但可扫读
- 常规面板无阴影，表格与日志优先接近方形

## Colors

- Canvas & Surface：`{colors.canvas}`、`{colors.surface}`、`{colors.raised}`、`{colors.input}`
- Ink：`{colors.ink}`、`{colors.ink-muted}`、`{colors.ink-faint}`
- Line：`{colors.line}` 与 `{colors.line-strong}`
- Accent：`{colors.accent}` 与 `{colors.accent-soft}`
- Semantic：`{colors.ok}`、`{colors.warning}`、`{colors.danger}`
- Series：`{colors.series-4}`、`{colors.series-5}` 只用于图表系列且必须直接标注

## Typography

界面使用一族无衬线。标题 27px，章节 21px，正文 15px，标签 12px。日志、时间戳、指标和 ID 使用等宽字体。表格头保持句首大写，不使用大写与宽字距伪装标签。

## Layout

顶栏放环境、服务范围、时间窗口、刷新状态。左栏是服务和严重度过滤。主区只显示当前信号或事故，以及统一的指标、日志、拓扑证据。右栏承载 AI 诊断与待批准动作。小屏依次折叠过滤、证据与诊断，不压缩宽表。

## Elevation & Depth

层级主要靠明度与 1px 内描边。命令面板、证据抽屉和批准浮层才使用带偏移的阴影。不要使用发光描边。

## Shapes

圆角 4 / 6 / 8px。表格、日志、拓扑优先接近方形。同一嵌套层级只使用一档圆角。

## Material & Elevation

光从 `{elevation.lightSource}` 来，固定这一个方位。共 `{elevation.steps}` 级：
`{elevation.e1}` 贴面、`{elevation.e2}` 卡片、`{elevation.e3}` 浮层。
深色上靠 `{elevation.darkStep}` 提亮一档与 `{elevation.darkBorder}` 细描边，高光是 `{elevation.topHighlight}`；只有浮层带 8px 偏移阴影——不做居中发光。
主分隔手段是 `{elevation.separator}`，其余只做辅助。

## Mark & Media

标识：`{media.logoRule}`（`{media.logoType}`）。
图片：比例 `{media.imageRatio}`、圆角 `{media.imageRadius}`、处理 `{media.imageTreatment}`；未加载时按 `{media.imageLoading}` 降级。
背景：`{media.background}`；深色声明：`{media.darkBackground}`。
图标：`{media.iconRule}`。线稿：`{media.drawingRule}`。空态：`{media.emptyState}`。
只写规则不写品牌资产；图片处理都是可复现参数。

## Motion & States

过渡曲线 `{motion.easing}`，快档 `{motion.durationFast}`、基准 `{motion.durationBase}`。
hover：`{motion.hover}`；焦点：`{motion.focusRing}`（环宽 `{motion.focusRingWidth}`）；展开：`{motion.openTransition}`；加载：`{motion.loading}`。
交互组件逐项覆盖 default / hover / focus-visible / active / disabled / error 六态，面板另有空 / 加载 / 错态。
`prefers-reduced-motion` 时 `{motion.reducedMotion}`。

## Components

- 面板、命令浮层与空 / 加载 / 错态的取值见 `components.panel.*` 与 `components.panel-elevated/empty/loading/error.*`
- 主操作一屏最多一个；六态见 `components.action.*` 与 `components.action-hover/active/focus-visible/disabled/error.*`
- 当前信号按 `components.signal-current.*` 用 7px 方点 + 文字双重标记，颜色只作辅助
- 证据展开按 `components.detail-open.*`，只滚出内容不缩放数值与日志

## Do's and Don'ts

### Do

- 所有数字带时间窗口和单位
- 把 AI 建议与系统事实分开
- 让批准动作与证据保持相邻

### Don't

- 不要做 KPI 卡片墙
- 不要使用霓虹、全屏渐变和装饰性拓扑动画
- 不要把 AI 聊天常驻在屏幕中心

## Chinese Typography

正文行高 1.55，长解释 1.7。中英文之间留四分之一个空格。正文 350，强调 600。日志与指标使用等宽数字。

## When to Use

**用**：

- 告警分诊、可观测性、服务拓扑
- AI 排障与值班交接

**别用**：

- 正在发生重大事故且需要统一事件叙事
- 公开状态页与营销页面

## Iteration Guide

先确定当前信号，再选支撑它的三组证据。任何不服务于当前判断的图表都应移到次级视图。

## Known Gaps

未覆盖三屏以上的大型数据墙与打印。复杂拓扑需要独立的交互与标签避让策略。
