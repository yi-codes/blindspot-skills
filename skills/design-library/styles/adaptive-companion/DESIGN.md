---
version: beta
name: Adaptive Companion
description: >-
  跨手机、平板和桌面的陪伴型工作界面。触控目标优先，信息按使用节奏渐进展开，
  同一任务在不同窗口尺寸保持相同层次；不是把桌面后台缩成手机卡片。
family: companion
tier: core
sourceRefs: material-3,fluent-2
cues: 移动端 app、跨设备助理、陪伴型工具、个人日程、触控操作、渐进式引导、响应式产品
avoid: 高密度管理后台、宽表格、事故指挥台、营销落地页、以打印为主的文档
surface: mixed
density: roomy
register: tool
status: stable
previewVariant: adaptive

colors:
  canvas: "#F1F3F4"
  surface: "#FAFBFA"
  surface-soft: "#E9EDEB"
  raised: "#FDFDFB"
  ink: "#25302F"
  ink-muted: "#5E6865"
  ink-faint: "#737D79"
  line: "#D8DDD7"
  line-strong: "#B6C0BA"
  accent: "#356D87"
  accent-strong: "#28566C"
  accent-soft: "#DCEAF0"
  ok: "#3F8068"
  warning: "#9A6B2A"
  danger: "#A64C47"
  dark-canvas: "#171D21"
  dark-surface: "#20282C"
  dark-soft: "#293338"
  dark-ink: "#E8ECEC"
  dark-muted: "#A7B1AF"
  dark-line: "#3D484D"
  dark-accent: "#8EC1D5"

typography:
  display:
    fontFamily: "-apple-system, BlinkMacSystemFont, 'SF Pro Display', 'PingFang SC', sans-serif"
    fontSize: 32px
    fontWeight: 650
    lineHeight: 1.18
    letterSpacing: -0.03em
  title:
    fontFamily: "-apple-system, BlinkMacSystemFont, 'SF Pro Display', 'PingFang SC', sans-serif"
    fontSize: 24px
    fontWeight: 620
    lineHeight: 1.25
    letterSpacing: -0.02em
  body:
    fontFamily: "-apple-system, BlinkMacSystemFont, 'SF Pro Text', 'PingFang SC', sans-serif"
    fontSize: 16px
    fontWeight: 400
    lineHeight: 1.62
    letterSpacing: 0
  label:
    fontFamily: "-apple-system, BlinkMacSystemFont, 'SF Pro Text', 'PingFang SC', sans-serif"
    fontSize: 13px
    fontWeight: 500
    lineHeight: 1.4
    letterSpacing: 0
  nav:
    fontFamily: "-apple-system, BlinkMacSystemFont, 'SF Pro Text', 'PingFang SC', sans-serif"
    fontSize: 12px
    fontWeight: 550
    lineHeight: 1.3
    letterSpacing: 0

rounded:
  sm: 4px
  control: 10px
  panel: 20px
  pill: 9999px

spacing:
  xs: 4px
  sm: 8px
  md: 12px
  lg: 16px
  xl: 24px
  section: 32px
  page: 48px

components:
  panel.backgroundColor: "{colors.surface}"
  panel.textColor: "{colors.ink}"
  panel.rounded: "{rounded.panel}"
  panel.padding: "{spacing.xl}"
  panel.derived: "推导：面板沿用 surface / ink 与 20px 圆角，内边距收到既有 spacing.xl，跨设备保持同一档"
  panel-elevated.backgroundColor: "{colors.raised}"
  panel-elevated.borderColor: "{colors.line-strong}"
  panel-elevated.shadow: "{elevation.e3}"
  panel-elevated.topHighlight: "{elevation.topHighlight}"
  panel-elevated.derived: "推导：只有底部抽屉与浮层抬升，e3 的 12px 偏移阴影固定左上光源；贴面卡片始终不加阴影"
  panel-empty.backgroundColor: "{colors.surface-soft}"
  panel-empty.textColor: "{colors.ink-muted}"
  panel-empty.borderColor: "{colors.line}"
  panel-empty.derived: "推导：空态退到 surface-soft 与 1px line，不放装饰插画；指引文字用 ink-muted"
  panel-loading.barColor: "{colors.accent-soft}"
  panel-loading.textColor: "{colors.ink-muted}"
  panel-loading.derived: "推导：静态 2px 进度线用 accent-soft，不用旋转图标，也不把加载中报成空结果"
  panel-error.backgroundColor: "color-mix(in srgb, {colors.danger} 8%, {colors.surface})"
  panel-error.borderColor: "{colors.danger}"
  panel-error.textColor: "{colors.ink}"
  panel-error.derived: "推导：danger 只按 8% 混入表面并做 1px 边界，正文仍是 ink，避免整块泛红"
  action.backgroundColor: "{colors.accent}"
  action.textColor: "{colors.surface}"
  action.rounded: "{rounded.control}"
  action.padding: "{spacing.md} {spacing.lg}"
  action.minHeight: 44px
  action-hover.backgroundColor: "color-mix(in srgb, {colors.accent} 88%, {colors.ink})"
  action-hover.derived: "推导：accent 混 12% ink 压暗一档；触控 hover 不靠位移表达"
  action-active.backgroundColor: "color-mix(in srgb, {colors.accent} 76%, {colors.ink})"
  action-active.derived: "推导：按下比 hover 再暗一档，并给 1px 下移作为拇指即时反馈"
  action-focus-visible.outlineColor: "{colors.accent}"
  action-focus-visible.outlineWidth: "{motion.focusRingWidth}"
  action-focus-visible.outlineOffset: 2px
  action-focus-visible.derived: "推导：3px 焦点环 + 2px offset 沿用既有 accent，圆角外不被裁切"
  action-disabled.backgroundColor: "{colors.surface-soft}"
  action-disabled.textColor: "{colors.ink-faint}"
  action-disabled.borderColor: "{colors.line}"
  action-disabled.derived: "推导：禁用态退到 surface-soft 与 ink-faint，去掉 accent 强调"
  action-error.borderColor: "{colors.danger}"
  action-error.textColor: "{colors.danger}"
  action-error.derived: "推导：错误操作只给 danger 描边与文字，不铺满底色遮住当前任务"
  nav-current.textColor: "{colors.accent}"
  nav-current.markerColor: "{colors.accent}"
  nav-current.derived: "推导：当前目的地文字与 2px 形状标记同时变化，不只靠颜色表达状态"
  drawer-open.transition: "{motion.durationFast}"
  drawer-open.offset: "{spacing.sm}"
  drawer-open.derived: "推导：抽屉展开只走 8px 上移与透明度，原点在底部；文字不缩放，保证触控可读性"

elevation:
  lightSource: top-left
  steps: 3
  e1: "0 1px 2px rgba(15,23,42,0.06)"
  e2: "0 4px 12px rgba(15,23,42,0.10)"
  e3: "0 12px 32px rgba(15,23,42,0.14)"
  topHighlight: "inset 0 1px 0 rgba(255,255,255,0.60)"
  borderLight: "{colors.line}"
  borderDark: "{colors.line-strong}"
  separator: border
  darkStep: "{colors.dark-soft}"
  darkBorder: "{colors.dark-line}"
  darkShadow: "0 12px 32px rgba(23,29,33,0.32)"
  derived: "推导：深色主题把 raised 换成 dark-soft、line 换成 dark-line，投影 RGB 取自 dark-canvas；e3 只给底部抽屉，顶高光保持左上光源"
media:
  logoType: combo
  logoRule: "字标沿用显示字族，右侧留 0.5em；图形标只用单色 {colors.ink}，最小 24px，深色主题换 {colors.dark-ink}"
  imageRadius: "{rounded.panel}"
  imageRatio: "16:9"
  imageTreatment: "去饱和 6%，不加投影；与底色相接处用 1px 描边收口"
  background: "纯色 {colors.canvas}，无纹理、无氛围渐变"
  darkBackground: "纯色 {colors.dark-canvas}，无纹理、无氛围渐变；深色下浮面换 {colors.dark-soft}、边线换 {colors.dark-line}"
  iconRule: "1.6px 描边，20px 基准，与正文同色，不使用彩色图标"
  emptyState: "淡底 + 一行说明文字，不放装饰插画和大号图标"
  drawingRule: "只用内联 SVG 1.6px 单色线稿画进度与状态图形，颜色取 {colors.ink-muted}；不画正文与按钮，与触控目标同页时统一为线稿语言"
  imageLoading: "未加载时保留 {media.imageRatio} 占位与 {colors.surface-soft} 底，并在占位内写一行图片来源，不显示碎图标"
motion:
  easing: "cubic-bezier(0.2, 0.8, 0.2, 1)"
  durationFast: 120ms
  durationBase: 200ms
  hover: "背景升一档明度，位移 0；有阴影时抬高一级"
  focusRing: "3px solid {colors.accent}，offset 2px，不被圆角裁切"
  focusRingWidth: 3px
  openTransition: "opacity 0→1 与 translateY {spacing.sm}→0，transform-origin bottom，{motion.durationFast}；抽屉从底部升起，文字不缩放"
  loading: "静态 2px 进度线，不使用旋转图标"
  reducedMotion: "全部过渡降到 1ms，去掉位移"
  dragUsesSpring: true
  derived: "推导：曲线与快慢档沿用既有声明并与 tokens.css 对齐；8px 位移来自 {spacing.sm}，展开只滚出内容不做 scaleY 缩放"
---
## Overview

这是一套随上下文改变结构、但不改变身份的工具型界面。手机上一屏只回答一个问题，平板允许并列信息，桌面可展开更多历史；导航、主操作和状态始终留在用户熟悉的位置。触控不是给按钮增大内边距，而是让整个页面按手势与单手操作重新编排。

**Key Characteristics**

- 画布 `{colors.canvas}` 和表面 `{colors.surface}` 保持柔和但清楚的亮度差
- 强调色 `{colors.accent}` 只标记主操作、当前页和选中状态
- 正文 16px，行高 1.62；导航与标签 12–13px
- 触控目标至少 44px，面板圆角 20px
- 手机、平板和桌面使用同一组信息角色

## Colors

- Canvas & Surface：`{colors.canvas}`、`{colors.surface}`、`{colors.surface-soft}`、`{colors.raised}`
- Ink：`{colors.ink}`、`{colors.ink-muted}`、`{colors.ink-faint}`
- Line：`{colors.line}`、`{colors.line-strong}`
- Accent：`{colors.accent}`、`{colors.accent-strong}`、`{colors.accent-soft}`
- Semantic：`{colors.ok}`、`{colors.warning}`、`{colors.danger}`

## Typography

系统无衬线负责全部界面。手机标题 32px，章节 24px，正文 16px；导航标签 12px，普通标签 13px。数字和计时器使用 tabular numerals，不用展示字体。

## Layout

手机单列，主操作固定在拇指可达区；平板使用 8 列网格；桌面最多 12 列。导航在手机上使用底部栏或抽屉，在桌面上才升级为侧栏。任何桌面宽表在手机上都要变成记录列表和详情，不横向压缩。

## Elevation & Depth

普通内容使用表面色和间距。底部操作条、抽屉和浮层允许一层柔和阴影。浮层不得遮住当前主任务的标题和主操作。

## Shapes

面板 20px、控件 10px、标签 4px，药丸只用于导航状态和极短标签。同一嵌套层级只使用一种圆角。

## Material & Elevation

光从 `{elevation.lightSource}` 来，固定这一个方位。共 `{elevation.steps}` 级：
`{elevation.e1}` 贴面、`{elevation.e2}` 卡片、`{elevation.e3}` 浮层。
浅色上靠带方向偏移的接触投影；深色上靠 `{elevation.darkStep}` 提亮一档与 `{elevation.darkBorder}` 细描边，高光是 `{elevation.topHighlight}`，深色抽屉投影是 `{elevation.darkShadow}`——不做居中发光。
主分隔手段是 `{elevation.separator}`，其余只做辅助。

## Mark & Media

标识：`{media.logoRule}`（`{media.logoType}`）。
图片：比例 `{media.imageRatio}`、圆角 `{media.imageRadius}`、处理 `{media.imageTreatment}`；未加载时按 `{media.imageLoading}` 降级。
背景：浅色用 `{media.background}`；深色用 `{media.darkBackground}`。
图标：`{media.iconRule}`。线稿：`{media.drawingRule}`。空态：`{media.emptyState}`。
只写规则不写品牌资产；图片处理都是可复现参数。

## Motion & States

过渡曲线 `{motion.easing}`，快档 `{motion.durationFast}`、基准 `{motion.durationBase}`。
hover：`{motion.hover}`；焦点：`{motion.focusRing}`；展开：`{motion.openTransition}`；加载：`{motion.loading}`。
交互组件逐项覆盖 default / hover / focus-visible / active / disabled / error 六态，面板另有空 / 加载 / 错态。
`prefers-reduced-motion` 时 `{motion.reducedMotion}`。

## Components

- 主面板与主操作的状态取值见 `components.panel.*` / `components.action.*`；触控高度至少 44px，焦点环 3px
- 底部栏：3–5 个目的地，当前项按 `components.nav-current.*` 同时改文字与形状标记
- 底部抽屉：先显示摘要和一个主操作，详细设置按 `components.drawer-open.*` 渐进展开；只有抽屉使用 `components.panel-elevated.*`
- 空 / 加载 / 错态分别按 `components.panel-empty.*` / `components.panel-loading.*` / `components.panel-error.*` 挂载，不互相替代

## Do's and Don'ts

### Do

- 保持跨设备一致的术语和操作顺序
- 让主操作在单手可达区域
- 为离线、加载、错误和空状态分别设计

### Don't

- 不要把桌面表格直接缩小
- 不要用底部导航承载超过五个目的地
- 不要用装饰性动效掩盖状态延迟

## Chinese Typography

正文行高 1.62，长说明 1.75。中英文之间留四分之一个空格。手机正文不因窄屏缩小到 16px 以下。导航标签保持原样大小写，不拉字距。

## When to Use

**用**：

- 移动助理、个人任务、跨设备笔记和轻量工作流
- 需要触控、渐进披露和多窗口适配的产品

**别用**：

- 高密度宽表与批量管理
- 以打印和长文为主的页面

## Iteration Guide

先画手机上的唯一主任务，再扩展到平板和桌面。每增加一处并列内容，都要回答它在手机上如何收起。

## Known Gaps

未覆盖原生手势冲突、平板分屏的手写笔输入和复杂离线同步。桌面端仍需使用同一 token，不另造一套主题。
