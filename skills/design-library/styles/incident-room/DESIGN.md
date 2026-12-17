---
version: beta
name: Incident Room
description: >-
  重大事故响应台。用一条连续时间线把发现、判断、动作、验证和回执串起来，
  让接班者不读整段聊天也能恢复现场。高密度但不制造警报噪音。
family: operations
tier: core
sourceRefs: ui-styles-ops-console
cues: 正在发生的事故、事故响应、值班交接、故障复盘、重大变更回滚、需要统一事件叙事的跨团队协作
avoid: 日常低风险监控、营销页、长期产品文档、需要同时比较多个无关信号的普通控制台
surface: dark
density: tight
register: tool
status: stable

colors:
  canvas: "#1A1714"
  surface: "#221E1A"
  raised: "#2B2520"
  input: "#171411"
  ink: "#F0E8DE"
  ink-muted: "#B4A89C"
  ink-faint: "#7F746A"
  line: "#3A332C"
  line-strong: "#574B40"
  accent: "#E0A458"
  accent-soft: "#49351F"
  ok: "#7BBE9A"
  warning: "#E0A458"
  danger: "#D76E66"

typography:
  title:
    fontFamily: "Avenir Next, 'Segoe UI Variable', 'PingFang SC', sans-serif"
    fontSize: 34px
    fontWeight: 650
    lineHeight: 1.12
    letterSpacing: -0.025em
  section:
    fontFamily: "Avenir Next, 'Segoe UI Variable', 'PingFang SC', sans-serif"
    fontSize: 26px
    fontWeight: 620
    lineHeight: 1.2
    letterSpacing: -0.015em
  body:
    fontFamily: "Avenir Next, 'Segoe UI Variable', 'PingFang SC', sans-serif"
    fontSize: 16px
    fontWeight: 380
    lineHeight: 1.62
    letterSpacing: 0
  label:
    fontFamily: "Avenir Next, 'Segoe UI Variable', 'PingFang SC', sans-serif"
    fontSize: 13px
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
  panel-elevated.backgroundColor: "{colors.raised}"
  panel-elevated.borderColor: "{colors.line-strong}"
  panel-elevated.shadow: "{elevation.e3}"
  panel-elevated.topHighlight: "{elevation.topHighlight}"
  panel-elevated.derived: "推导：只有批准弹层与证据抽屉抬升，时间线正文保持贴面，不靠阴影制造紧张感"
  panel-empty.backgroundColor: "{colors.input}"
  panel-empty.textColor: "{colors.ink-muted}"
  panel-empty.borderColor: "{colors.line}"
  panel-empty.derived: "推导：虚线边界 + 一行说明，空结果不提供与事故处置无关的装饰插画"
  panel-loading.barColor: "{colors.accent-soft}"
  panel-loading.textColor: "{colors.ink-muted}"
  panel-loading.derived: "推导：静态 2px 进度线，不用旋转图标；加载中不把无数据报成无事件"
  panel-error.backgroundColor: "color-mix(in srgb, {colors.danger} 8%, {colors.surface})"
  panel-error.borderColor: "{colors.danger}"
  panel-error.textColor: "{colors.ink}"
  panel-error.derived: "推导：danger 只以 8% 混入表面并做 1px 边界，正文仍用 ink，避免整页泛红"
  action.backgroundColor: "{colors.accent}"
  action.textColor: "{colors.canvas}"
  action.rounded: "{rounded.control}"
  action.padding: 8px 12px
  action-hover.backgroundColor: "color-mix(in srgb, {colors.accent} 88%, {colors.ink})"
  action-hover.textColor: "{colors.canvas}"
  action-hover.derived: "推导：accent 混 12% ink 压暗一档，光标停在主操作时亮度收敛"
  action-active.backgroundColor: "color-mix(in srgb, {colors.accent} 76%, {colors.ink})"
  action-active.textColor: "{colors.canvas}"
  action-active.derived: "推导：比 hover 再暗一档，按下不靠位移表达，避免误触危险操作"
  action-focus-visible.outlineColor: "{colors.accent}"
  action-focus-visible.outlineWidth: "{motion.focusRingWidth}"
  action-focus-visible.outlineOffset: 2px
  action-focus-visible.derived: "推导：焦点环就是 motion.focusRing 的 3px accent 实线 + 2px offset；本风格为暖黑单主题、无明暗切换，accent 恒为琥珀，环色直接取 {colors.accent}，不新增色值"
  action-disabled.backgroundColor: "{colors.input}"
  action-disabled.textColor: "{colors.ink-faint}"
  action-disabled.borderColor: "{colors.line}"
  action-disabled.derived: "推导：未拿到批准前的主操作退到输入底，不保留琥珀强调色"
  action-error.borderColor: "{colors.danger}"
  action-error.textColor: "{colors.danger}"
  action-error.derived: "推导：回滚这类危险操作只用 danger 描边与文字，不铺满底色抢走当前决定"
  approval-open.markerColor: "{colors.accent}"
  approval-open.paddingBottom: "{spacing.sm}"
  approval-open.transition: "{motion.durationFast}"
  approval-open.derived: "推导：批准区展开只改标记色与 8px 内边距，不放大整块容器"
  event-ok.markerColor: "{colors.ok}"
  event-ok.derived: "推导：验证通过只把时间线节点换成 ok，文字仍用 ink，不给整条事件上绿底"
  event-danger.markerColor: "{colors.danger}"
  event-danger.derived: "推导：故障节点换成 danger，仍是 7px 方点，不用发光点模拟警报"

elevation:
  lightSource: top-left
  steps: 3
  e1: "inset 0 0 0 1px {colors.line}"
  e2: "inset 0 0 0 1px {colors.line}, 0 1px 0 rgba(255,255,255,0.04)"
  e3: "inset 0 0 0 1px {colors.line-strong}, inset 0 1px 0 rgba(255,255,255,0.06), 0 8px 24px rgba(0,0,0,0.32)"
  topHighlight: "inset 0 1px 0 rgba(255,255,255,0.06)"
  borderLight: "{colors.line}"
  borderDark: "{colors.line-strong}"
  separator: border
  darkStep: "{colors.raised}"
  darkBorder: "{colors.line-strong}"
  derived: "推导：本风格本身是暖黑深色画布，浮层靠 raised 提亮一档加 line-strong 内描边；e3 的 8px 偏移阴影只给批准弹层与证据抽屉"
media:
  logoType: combo
  logoRule: "字标沿用显示字族，右侧留 0.5em；图形标只用单色 {colors.ink}，最小 24px；事故级别用文字徽标，不放大图形标"
  imageRadius: "{rounded.panel}"
  imageRatio: "16:9"
  imageTreatment: "去饱和 6%，不加投影；与底色相接处用 1px 描边收口"
  background: "纯色 {colors.canvas}，无纹理、无氛围渐变"
  darkBackground: "纯色 {colors.canvas}，无纹理、无氛围渐变；级别差异只走边线颜色，不染整块背景"
  iconRule: "1.6px 描边，20px 基准，与正文同色，不使用彩色图标"
  emptyState: "淡底 + 一行说明文字，不放装饰插画和大号图标"
  drawingRule: "只用内联 SVG 1.6px 单色线稿画时间线箭头与拓扑示意，颜色取 {colors.ink-muted}；不画正文、时间和命令，与证据图同页时统一为线稿语言"
  imageLoading: "未加载时保留 {media.imageRatio} 占位与 {colors.input} 底，并在占位内写一行证据来源，不显示碎图标"
motion:
  easing: "cubic-bezier(0.2, 0.8, 0.2, 1)"
  durationFast: 120ms
  durationBase: 200ms
  hover: "背景升一档明度，位移 0；有阴影时抬高一级"
  focusRing: "3px solid {colors.accent}，offset 2px，不被圆角裁切"
  focusRingWidth: 3px
  openTransition: "opacity 0→1 与 translateY -4px→0，origin top，{motion.durationFast}"
  loading: "静态 2px 进度线，不使用旋转图标"
  reducedMotion: "全部过渡降到 1ms，去掉位移"
  dragUsesSpring: true
  derived: "推导：曲线与快慢档沿用既有声明并与 tokens.css 对齐；-4px 位移来自 {spacing.xs}"
---
## Overview

事故台的核心对象不是图表，而是一条可审计的时间线。顶部固定事故级别、影响范围、开始时间、当前负责人和下一次更新。主区以时间为轴显示事实、假设、动作和验证，右栏只保留当前决定与待批准操作。所有结论都带来源与时间。

**Key Characteristics**

- 画布 `{colors.canvas}` 是暖黑石墨，避免冷蓝控制台的常规感
- 强调 `{colors.accent}` 是琥珀色，用于当前步骤与需要决定的事项
- 红色只保留给故障和危险操作，绿色只表示验证通过
- 正文 16px、行高 1.62，重要信息可连续阅读
- 圆角 4 / 6 / 8px，时间线使用连续细线而非卡片墙

## Colors

- Canvas & Surface：`{colors.canvas}`、`{colors.surface}`、`{colors.raised}`
- Ink：`{colors.ink}`、`{colors.ink-muted}`、`{colors.ink-faint}`
- Line：`{colors.line}` 与 `{colors.line-strong}`
- Accent：`{colors.accent}` 与 `{colors.accent-soft}`
- Semantic：`{colors.ok}`、`{colors.warning}`、`{colors.danger}`

## Typography

标题 34px，章节 26px，正文 16px，标签 13px。时间、命令、回执 ID 使用等宽字体。正文 380 字重，强调 620。事件标题与前一步的结论必须能单独扫读。

## Layout

顶部固定事故元信息。主区三分：时间线、当前证据、决定与待批准动作。移动端先显示元信息与当前决定，再展开时间线。时间线不隐藏历史，长事件按阶段折叠。

## Elevation & Depth

使用背景明度与分隔线表达层级。只有命令面板、批准弹层和证据抽屉使用带偏移阴影。禁止用红色边框贯穿整页制造持续恐慌。

## Shapes

面板 8px，控件 6px，标签 4px。时间点保持小尺寸圆形或方形，不使用发光点。

## Material & Elevation

光从 `{elevation.lightSource}` 来，固定这一个方位。共 `{elevation.steps}` 级：
`{elevation.e1}` 贴面、`{elevation.e2}` 卡片、`{elevation.e3}` 浮层。
深色上层级靠 `{elevation.darkStep}` 提亮一档与 `{elevation.darkBorder}` 内描边，高光是 `{elevation.topHighlight}`；不做居中发光。
主分隔手段是 `{elevation.separator}`，其余只做辅助。

## Mark & Media

标识：`{media.logoRule}`（`{media.logoType}`）。
图片：比例 `{media.imageRatio}`、圆角 `{media.imageRadius}`、处理 `{media.imageTreatment}`。
背景：`{media.background}`；深色下沿用 `{media.darkBackground}`。图标：`{media.iconRule}`。空态：`{media.emptyState}`。
线稿：`{media.drawingRule}`。图片降级：`{media.imageLoading}`。
只写规则不写品牌资产；图片处理都是可复现参数。

## Motion & States

过渡曲线 `{motion.easing}`，快档 `{motion.durationFast}`、基准 `{motion.durationBase}`。
hover：`{motion.hover}`；焦点：`{motion.focusRing}`（宽度 `{motion.focusRingWidth}`）；展开：`{motion.openTransition}`；加载：`{motion.loading}`。
交互组件逐项覆盖 default / hover / focus-visible / active / disabled / error 六态，批准展开区另加 `open`。键盘焦点用 `{components.action-focus-visible.outlineWidth}` 的实线环，色取 `{components.action-focus-visible.outlineColor}`，外移 `{components.action-focus-visible.outlineOffset}`；本风格为单深色主题，accent 恒为琥珀，不额外定义焦点色。`.is-hover` / `.is-active` / `.is-focus-visible` 是伪状态的等价钩子，仅供截图与测试复现，不代替真实交互。
`prefers-reduced-motion` 时 `{motion.reducedMotion}`。

## Components

- 事件：时间、类型、事实、来源、执行者、回执；通过 `event-ok.markerColor` / `event-danger.markerColor` 区分验证与故障
- 当前步骤：使用 `{colors.accent}` 强调，不闪烁
- 决定：结论、依据、风险、批准人、时间；批准区展开态见 `approval-open.markerColor`
- 验证：结果、时间窗、验证人
- 键盘焦点：`{components.action-focus-visible.outlineWidth}` 的 `{components.action-focus-visible.outlineColor}` 实线环，外移 `{components.action-focus-visible.outlineOffset}`；单深色主题下环色恒为琥珀，不额外定义焦点色
- 主操作与面板各状态取值见 `components` 字段，所有状态都由既有 token 推导

## Do's and Don'ts

### Do

- 每条事实带时间和来源
- 把假设明确标成假设
- 把执行动作与回执相邻
- 让接班者从顶部恢复现场

### Don't

- 不要用装饰动画模拟“紧张感”
- 不要把事实和 AI 推测混在同一列表
- 不要每天低频监控也套用事故模式

## Chinese Typography

正文行高 1.62，长说明 1.75。中英文之间留四分之一个空格。正文 380，关键结论 620。时间与单位之间使用不换行空格。

## When to Use

**用**：

- 正在发生的事故与跨团队响应
- 值班交接、故障复盘和回滚验证

**别用**：

- 日常低风险告警
- 需要同时自由探索多个无关信号的控制台

## Iteration Guide

先写清楚事故当前状态和下一步，再倒推时间线。任何不帮助接班者判断的图表都移到证据抽屉。

## Known Gaps

未覆盖公开状态页、事后长文报告和跨月多事故归档。多事故并行时需要独立的优先级视图。
