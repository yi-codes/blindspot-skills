---
version: beta
name: Enterprise Data
description: >-
  面向真实业务操作的数据界面。表格、筛选、批量动作、权限与审计信息共用一套稳定尺度，
  让熟练用户在一屏内完成判断和修改；不把后台做成 KPI 卡片墙。
family: enterprise-data
tier: core
sourceRefs: carbon,radix
cues: 企业管理后台、数据表格、批量操作、权限与审计、订单账单、客户运营、B 端管理工作流
avoid: 品牌营销页、长文阅读、移动优先消费产品、事故时间线、沉浸式展示
surface: mixed
density: tight
register: professional
status: stable
previewVariant: table

colors:
  canvas: "#EEF1F2"
  surface: "#F8FAFA"
  surface-alt: "#E7ECEE"
  sunk: "#E1E7E9"
  ink: "#20282E"
  ink-muted: "#56656D"
  ink-faint: "#6E7D84"
  line: "#D1D9DE"
  line-strong: "#AEBAC2"
  accent: "#2E6D58"
  accent-strong: "#225542"
  accent-soft: "#DDECE5"
  info: "#356B9D"
  warning: "#92671F"
  danger: "#A7433D"
  dark-canvas: "#151B1F"
  dark-surface: "#1D252A"
  dark-raised: "#263037"
  dark-ink: "#E7EDF0"
  dark-muted: "#A3AFB6"
  dark-line: "#39464F"
  dark-accent: "#79BCA2"

typography:
  title:
    fontFamily: "Inter, -apple-system, BlinkMacSystemFont, 'PingFang SC', sans-serif"
    fontSize: 28px
    fontWeight: 620
    lineHeight: 1.18
    letterSpacing: -0.02em
  section:
    fontFamily: "Inter, -apple-system, BlinkMacSystemFont, 'PingFang SC', sans-serif"
    fontSize: 20px
    fontWeight: 600
    lineHeight: 1.28
    letterSpacing: -0.01em
  body:
    fontFamily: "Inter, -apple-system, BlinkMacSystemFont, 'PingFang SC', sans-serif"
    fontSize: 15px
    fontWeight: 400
    lineHeight: 1.5
    letterSpacing: 0
  label:
    fontFamily: "Inter, -apple-system, BlinkMacSystemFont, 'PingFang SC', sans-serif"
    fontSize: 12px
    fontWeight: 500
    lineHeight: 1.35
    letterSpacing: 0
  data:
    fontFamily: "Inter, -apple-system, BlinkMacSystemFont, 'PingFang SC', sans-serif"
    fontSize: 13px
    fontWeight: 420
    lineHeight: 1.45
    letterSpacing: 0

rounded:
  sm: 2px
  control: 4px
  panel: 6px

spacing:
  xs: 4px
  sm: 8px
  md: 12px
  lg: 16px
  xl: 24px
  section: 32px

components:
  surface.backgroundColor: "{colors.surface}"
  surface.textColor: "{colors.ink}"
  surface.rounded: "{rounded.panel}"
  surface.padding: "{spacing.lg}"
  action.backgroundColor: "{colors.accent}"
  action.textColor: "{colors.surface}"
  action.rounded: "{rounded.control}"
  action.padding: "{spacing.sm} {spacing.md}"
  action-hover.backgroundColor: "color-mix(in srgb, {colors.accent} 88%, {colors.ink})"
  action-hover.textColor: "{colors.surface}"
  action-hover.derived: "推导：accent 混 12% ink，比默认暗一档，不新增色值"
  action-active.backgroundColor: "color-mix(in srgb, {colors.accent} 76%, {colors.ink})"
  action-active.textColor: "{colors.surface}"
  action-active.derived: "推导：比 hover 再暗一档；按下不靠位移表达"
  action-focus-visible.outlineColor: "{colors.accent}"
  action-focus-visible.outlineWidth: "{motion.focusRingWidth}"
  action-focus-visible.outlineOffset: 2px
  action-focus-visible.derived: "推导：焦点环就是 motion.focusRing 的 3px accent + 2px offset，深色主题下 accent 变量已切到 dark-accent，环色随主题走，不新增色值"
  action-disabled.backgroundColor: "{colors.surface-alt}"
  action-disabled.textColor: "{colors.ink-faint}"
  action-disabled.borderColor: "{colors.line}"
  action-disabled.derived: "推导：surface-alt + ink-faint + line，禁用态不保留强调色"
  action-error.borderColor: "{colors.danger}"
  action-error.textColor: "{colors.danger}"
  action-error.derived: "推导：danger 只做边框与文字，不铺满底色，避免抢走主行动"
  panel-elevated.shadow: "{elevation.e2}"
  panel-elevated.topHighlight: "{elevation.topHighlight}"
  panel-elevated.borderColor: "{elevation.borderLight}"
  panel-elevated.derived: "推导：仅抽屉、筛选浮层、命令菜单抬升，普通表格行不上阴影"
  panel-empty.backgroundColor: "{colors.surface-alt}"
  panel-empty.textColor: "{colors.ink-muted}"
  panel-empty.borderColor: "{elevation.borderDark}"
  panel-empty.derived: "推导：淡底 + 虚线边界 + 一行补数说明，不放装饰插画"
  panel-loading.barColor: "{colors.accent-soft}"
  panel-loading.textColor: "{colors.ink-muted}"
  panel-loading.derived: "推导：静态 2px 进度线，不用旋转图标"
  panel-error.backgroundColor: "color-mix(in srgb, {colors.danger} 8%, {colors.surface})"
  panel-error.borderColor: "{colors.danger}"
  panel-error.textColor: "{colors.ink}"
  panel-error.derived: "推导：danger 8% 混入 surface，正文仍用 ink，保留可读性"
  filter-open.markerColor: "{colors.accent}"
  filter-open.paddingBottom: "{spacing.sm}"
  filter-open.transition: "{motion.durationFast}"
  filter-open.derived: "推导：展开只改标记色与 4px 位移，不整块缩放表格容器"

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
  darkStep: "{colors.dark-raised}"
  darkBorder: "{colors.dark-line}"
  derived: "推导：darkStep 是 dark-surface 提亮一档；深色上改靠明度与 1px 内描边，不用投影"
media:
  logoType: combo
  logoRule: "字标沿用显示字族，右侧留 0.5em；图形标只用单色 {colors.ink}，最小 24px"
  imageRadius: "{rounded.panel}"
  imageRatio: "3:2"
  imageTreatment: "去饱和 6%，不加投影；与底色相接处用 1px 描边收口"
  background: "纯色 {colors.canvas}，无纹理、无氛围渐变"
  darkBackground: "纯色 {colors.dark-canvas}，无纹理、无氛围渐变"
  iconRule: "1.6px 描边，20px 基准，与正文同色，不使用彩色图标"
  emptyState: "淡底 + 一行说明文字，不放装饰插画和大号图标"
  drawingRule: "只用内联 SVG 1.6px 单色线稿表达状态或字段示意，颜色取 {colors.ink-muted}；不画正文、按钮与数据标签；与图片同页时统一为线稿语言"
  imageLoading: "未加载时保留 {media.imageRatio} 占位与 {colors.surface-alt} 底，不显示碎图标或装饰插画"
motion:
  easing: "cubic-bezier(0.2, 0.8, 0.2, 1)"
  durationFast: 120ms
  durationBase: 200ms
  hover: "背景降一档明度，位移 0；有阴影时抬高一级"
  focusRing: "3px solid {colors.accent}，offset 2px，不被圆角裁切"
  focusRingWidth: 3px
  openTransition: "opacity 0→1 与 translateY -4px→0，origin top，{motion.durationFast}"
  loading: "静态 2px 进度线，不使用旋转图标"
  reducedMotion: "全部过渡与展开动画降到 1ms，去掉位移"
  dragUsesSpring: false
  derived: "推导：曲线沿用既有声明并与 tokens.css 对齐；位移来自 {spacing.xs}"
---
## Overview

企业数据界面不靠卡片表达业务，而靠可比较的行、可复用的列和始终可见的动作。用户多数已经在工作中，目标不是被吸引，而是快速找到记录、判断状态、批量修改并留下审计证据。

**Key Characteristics**

- 画布 `{colors.canvas}`、内容面 `{colors.surface}` 和表头 `{colors.surface-alt}` 形成三级工作表面
- 唯一主动作色 `{colors.accent}` 用于选中、提交和确认
- 正文 15px，表格数据 13px，所有数字等宽对齐
- 圆角 2 / 4 / 6px，表格和筛选区接近方形
- 表格优先，卡片只用于独立详情

## Colors

- Canvas & Surface：`{colors.canvas}`、`{colors.surface}`、`{colors.surface-alt}`、`{colors.sunk}`
- Ink：`{colors.ink}`、`{colors.ink-muted}`、`{colors.ink-faint}`
- Line：`{colors.line}`、`{colors.line-strong}`
- Accent：`{colors.accent}`、`{colors.accent-strong}`、`{colors.accent-soft}`
- Semantic：`{colors.info}`、`{colors.warning}`、`{colors.danger}`

## Typography

标题 28px，章节 20px，正文 15px，表格与筛选标签 13px，辅助元信息 12px。数字、金额、ID、时间和计数启用 tabular numerals。标签不通过全大写和宽字距制造层级。

## Layout

顶栏放组织、环境和全局搜索；左栏放业务域与保存视图；主区是全宽表格或列表；详情使用右侧抽屉，不把每一行变成卡。移动端保留主键列和主操作，其他列进入行详情。

## Elevation & Depth

常规区域只使用表面色与边界，主分隔是 border，不靠阴影堆叠。批量操作栏固定时用底边分界；只有抽屉、筛选浮层和命令菜单抬升一级带偏移阴影。禁止给每一行加阴影，也不做居中发光。

## Shapes

表格与筛选区接近方形；控件 4px，面板 6px。状态标签 2px。不要在表格里混用大量药丸和圆形按钮。

## Material & Elevation

光从 `{elevation.lightSource}` 来，固定这一个方位。共 `{elevation.steps}` 级：
`{elevation.e1}` 贴面、`{elevation.e2}` 卡片、`{elevation.e3}` 浮层；抬升块再叠一条
`{elevation.topHighlight}` 顶部高光，亮边取 `{elevation.borderLight}`、暗边取 `{elevation.borderDark}`。
深色上层级靠明度与内描边：`{elevation.darkStep}` 提一档、`{elevation.darkBorder}` 收边，不做居中发光。
主分隔手段是 `{elevation.separator}`，其余只做辅助。

## Mark & Media

标识：`{media.logoRule}`（`{media.logoType}`）。
图片：比例 `{media.imageRatio}`、圆角 `{media.imageRadius}`、处理 `{media.imageTreatment}`；未加载时按 `{media.imageLoading}` 降级。
背景：浅色 `{media.background}`，深色 `{media.darkBackground}`。图标：`{media.iconRule}`。空态：`{media.emptyState}`。
绘画：`{media.drawingRule}`。规则来自 `{colors.ink-muted}` 等既有 token 推导，只写规则不写品牌资产；图片处理都是可复现参数。

## Motion & States

过渡曲线 `{motion.easing}`，快档 `{motion.durationFast}`、基准 `{motion.durationBase}`。
hover：`{motion.hover}`；焦点：`{motion.focusRing}`（宽度 `{motion.focusRingWidth}`）；展开：`{motion.openTransition}`；加载：`{motion.loading}`。
交互组件逐项覆盖 default / hover / focus-visible / active / disabled / error 六态，筛选与详情抽屉另加 `open`。键盘焦点用 `{components.action-focus-visible.outlineWidth}` 的实线环，色取 `{components.action-focus-visible.outlineColor}`，外移 `{components.action-focus-visible.outlineOffset}`，深色主题随 accent 变量换成 `{colors.dark-accent}`，不额外定义焦点色。`.is-hover` / `.is-active` / `.is-focus-visible` 是伪状态的等价钩子，仅供截图与测试复现，不代替真实交互。
`prefers-reduced-motion` 时 `{motion.reducedMotion}`。上述取值均为既有 token 的推导，没有引入外部曲线或新色值。

## Components

- 表面：底色 `{components.surface.backgroundColor}`、圆角 `{components.surface.rounded}`；表格行不加普通阴影
- 数据表：固定表头、可排序、可调整列宽；主键列与行操作保持稳定位置
- 主操作：底色 `{components.action.backgroundColor}`、圆角 `{components.action.rounded}`，批量动作必须显示作用数量
- 悬停 `{components.action-hover.backgroundColor}`、按下 `{components.action-active.backgroundColor}`；禁用取 `{components.action-disabled.backgroundColor}` 与 `{components.action-disabled.textColor}`
- 键盘焦点：`{components.action-focus-visible.outlineWidth}` 的 `{components.action-focus-visible.outlineColor}` 实线环，外移 `{components.action-focus-visible.outlineOffset}`；深色主题随 accent 变量换成 `{colors.dark-accent}`，不额外定义焦点色
- 危险操作：边框与文字取 `{components.action-error.borderColor}`，不铺满底色
- 筛选：当前条件有可见摘要并提供一键清除；展开只改标记色 `{components.filter-open.markerColor}` 与 4px 位移，过渡 `{components.filter-open.transition}`
- 抬升面板：`{components.panel-elevated.shadow}` + `{components.panel-elevated.topHighlight}`；空态 `{components.panel-empty.backgroundColor}`、加载 `{components.panel-loading.barColor}`、错误 `{components.panel-error.backgroundColor}`
- 详情：抽屉展示完整记录、权限和审计
- 空态还要解释为何为空，并给唯一补数动作；状态标签文字先说明状态，颜色只辅助

## Do's and Don'ts

### Do

- 让主键列和行操作保持稳定位置
- 批量操作前明确影响范围和不可逆性
- 把审计信息放在记录详情内

### Don't

- 不要用 KPI 卡片墙代替数据关系
- 不要让每个单元格都成为可点击卡片
- 不要只用颜色表示状态

## Chinese Typography

界面行高 1.5，长说明可提升到 1.7。中英文之间留四分之一个空格。表格标签 13px 起，关键标签不低于 12px。数字与单位之间保持不换行。

## When to Use

**用**：

- 客户、订单、账单、权限、审计与运营管理
- 需要筛选、批量修改和记录追踪的 B 端工作流

**别用**：

- 面向消费者的轻量 app
- 品牌叙事和长文阅读

## Iteration Guide

先设计一条真实记录从发现到修改的路径，再决定列和筛选。能用一个表格表达的关系，不要拆成卡片网格。

## Known Gaps

未覆盖超宽 50 列以上表格的冻结策略与虚拟滚动。复杂权限矩阵需要独立交互验证。
