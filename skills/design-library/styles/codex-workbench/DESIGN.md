---
version: beta
name: Codex Workbench
description: >-
  暖中性纸面上的安静工作台。大标题负责建立叙事，正文保持连续可读，
  状态与操作只用少量低饱和绿色。不是缩小字号的仪表盘，也不是卡片拼贴。
family: workbench
tier: core
sourceRefs: openai-codex-observed
cues: Agent 任务工作台、产品方案页、设置页、插件面板、需要连续阅读和反复操作的工具页
avoid: 营销落地页、强视觉叙事作品、数据密集型分析大屏、需要高密度多维图表的事故台
surface: mixed
density: medium
register: tool
status: stable

colors:
  canvas: "#F7F5F0"
  surface: "#FCFAF5"
  surface-soft: "#EFECE5"
  ink: "#2A322D"
  ink-muted: "#66706A"
  ink-faint: "#838A85"
  hairline: "#DEDAD1"
  hairline-strong: "#C4C0B6"
  accent: "#2D7557"
  accent-soft: "#DDEADF"
  warning: "#946A2D"
  danger: "#A4483E"
  dark-canvas: "#1D211F"
  dark-surface: "#262C28"
  dark-surface-soft: "#303732"
  dark-ink: "#E9EAE5"
  dark-muted: "#ABB2AC"
  dark-line: "#3B433E"
  dark-accent: "#8DC5A8"

typography:
  display:
    fontFamily: "-apple-system, BlinkMacSystemFont, 'SF Pro Display', 'PingFang SC', sans-serif"
    fontSize: 42px
    fontWeight: 650
    lineHeight: 1.14
    letterSpacing: -0.035em
  title:
    fontFamily: "-apple-system, BlinkMacSystemFont, 'SF Pro Display', 'PingFang SC', sans-serif"
    fontSize: 28px
    fontWeight: 650
    lineHeight: 1.18
    letterSpacing: -0.02em
  body:
    fontFamily: "-apple-system, BlinkMacSystemFont, 'SF Pro Text', 'PingFang SC', sans-serif"
    fontSize: 16px
    fontWeight: 400
    lineHeight: 1.72
    letterSpacing: 0
  label:
    fontFamily: "-apple-system, BlinkMacSystemFont, 'SF Pro Text', 'PingFang SC', sans-serif"
    fontSize: 12px
    fontWeight: 500
    lineHeight: 1.4
    letterSpacing: 0

rounded:
  control: 9px
  panel: 14px
  tag: 4px

spacing:
  xs: 4px
  sm: 8px
  md: 12px
  lg: 16px
  xl: 24px
  section: 48px

components:
  surface.backgroundColor: "{colors.surface}"
  surface.textColor: "{colors.ink}"
  surface.rounded: "{rounded.panel}"
  surface.padding: "{spacing.xl}"
  action.backgroundColor: "{colors.accent}"
  action.textColor: "{colors.surface}"
  action.rounded: "{rounded.control}"
  action.padding: "{spacing.sm} {spacing.lg}"
  action-hover.backgroundColor: "color-mix(in srgb, {colors.accent} 88%, {colors.ink})"
  action-hover.textColor: "{colors.surface}"
  action-hover.derived: "推导：accent 混 12% ink，比默认暗一档，不新增色值"
  action-active.backgroundColor: "color-mix(in srgb, {colors.accent} 76%, {colors.ink})"
  action-active.textColor: "{colors.surface}"
  action-active.derived: "推导：比 hover 再暗一档，按下时不靠位移表达"
  action-focus-visible.outlineColor: "{colors.accent}"
  action-focus-visible.outlineWidth: "{motion.focusRingWidth}"
  action-focus-visible.outlineOffset: 2px
  action-focus-visible.derived: "推导：焦点环就是 motion.focusRing 的 3px accent + 2px offset，深色主题下 accent 变量已切到 dark-accent，环色随主题走，不新增色值"
  action-disabled.backgroundColor: "{colors.surface-soft}"
  action-disabled.textColor: "{colors.ink-faint}"
  action-disabled.borderColor: "{colors.hairline}"
  action-disabled.derived: "推导：surface-soft + ink-faint + hairline，禁用态不保留强调色"
  action-error.borderColor: "{colors.danger}"
  action-error.textColor: "{colors.danger}"
  action-error.derived: "推导：danger 只做边框与文字，不铺满底色，避免抢走主行动"
  panel-elevated.shadow: "{elevation.e2}"
  panel-elevated.topHighlight: "{elevation.topHighlight}"
  panel-elevated.borderColor: "{elevation.borderLight}"
  panel-elevated.derived: "推导：仅抽屉、菜单、对话框抬升，普通卡片不上阴影"
  panel-empty.backgroundColor: "{colors.surface-soft}"
  panel-empty.textColor: "{colors.ink-muted}"
  panel-empty.borderColor: "{elevation.borderDark}"
  panel-empty.derived: "推导：淡底 + 虚线边界 + 一行说明，不放装饰插画"
  panel-loading.barColor: "{colors.accent-soft}"
  panel-loading.textColor: "{colors.ink-muted}"
  panel-loading.derived: "推导：静态 2px 进度线，不用旋转图标"
  panel-error.backgroundColor: "color-mix(in srgb, {colors.danger} 8%, {colors.surface})"
  panel-error.borderColor: "{colors.danger}"
  panel-error.textColor: "{colors.ink}"
  panel-error.derived: "推导：danger 8% 混入 surface，正文仍用 ink，保留可读性"
  disclosure-open.markerColor: "{colors.accent}"
  disclosure-open.paddingBottom: "{spacing.md}"
  disclosure-open.transition: "{motion.durationFast}"
  disclosure-open.derived: "推导：展开只改标记色与 4px 位移，不放大整块容器"

elevation:
  lightSource: top-left
  steps: 3
  e1: "0 1px 2px rgba(15,23,42,0.06)"
  e2: "0 4px 12px rgba(15,23,42,0.10)"
  e3: "0 12px 32px rgba(15,23,42,0.14)"
  topHighlight: "inset 0 1px 0 rgba(255,255,255,0.60)"
  borderLight: "{colors.hairline}"
  borderDark: "{colors.hairline-strong}"
  separator: border
  darkStep: "{colors.dark-surface-soft}"
  darkBorder: "{colors.dark-line}"
  derived: "推导：darkStep 是 dark-surface 提亮一档；深色上改靠明度与 1px 内描边，不用投影"

media:
  logoType: combo
  logoRule: "字标沿用显示字族，右侧留 0.5em；图形标只用单色 {colors.ink}，最小 24px"
  imageRadius: "{rounded.panel}"
  imageRatio: "16:9"
  imageTreatment: "去饱和 6%，不加投影；与底色相接处用 1px 描边收口"
  background: "纯色 {colors.canvas}，无纹理、无氛围渐变"
  darkBackground: "纯色 {colors.dark-canvas}，无纹理、无氛围渐变"
  iconRule: "1.6px 描边，20px 基准，与正文同色，不使用彩色图标"
  emptyState: "淡底 + 一行说明文字，不放装饰插画和大号图标"
  drawingRule: "只用内联 SVG 1.6px 单色线稿表达状态示意，颜色取 {colors.ink-muted}；不画正文、按钮和数据标签；与图片同页时统一为线稿语言"
  imageLoading: "未加载时保留 {media.imageRatio} 占位与 {colors.surface-soft} 底，不显示碎图标或装饰插画"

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
  dragUsesSpring: true
  derived: "推导：曲线沿用既有声明并与 tokens.css 对齐；位移来自 {spacing.xs}"
---

## Overview

它追求“像原生工具一样安静、直接、可扫描”。暖中性底面降低长时间阅读的冷硬感，标题负责叙事，正文负责解释，只有真正需要注意的状态才出现颜色。卡片只承载并列信息，长文留在正文里。

**Key Characteristics**

- 画布 `{colors.canvas}` 是暖灰纸，面板 `{colors.surface}` 只亮一档
- 强调色 `{colors.accent}` 是低饱和绿色，只标记确认、成功和当前状态
- 正文 16px、行高 1.72，连续阅读优先
- 圆角 14px / 9px / 4px，边界主要靠发丝线
- 一屏只有一个主问题和一组主行动

## Colors

- Canvas & Surface：`{colors.canvas}`、`{colors.surface}`、`{colors.surface-soft}`
- Ink：`{colors.ink}`、`{colors.ink-muted}`、`{colors.ink-faint}`
- Line：`{colors.hairline}` 与 `{colors.hairline-strong}`
- Accent：`{colors.accent}` 与 `{colors.accent-soft}`
- Semantic：`{colors.warning}`、`{colors.danger}` 只用于风险和错误

深色模式沿用同一语义，`{colors.dark-canvas}` 作底、`{colors.dark-surface}` 作面板、`{colors.dark-accent}` 作强调；不额外引入新色相。

## Typography

标题与正文使用同族系统字体。显示标题 42px，章节标题 28px，正文 16px。辅助标签 12px。数字、时间、ID、命令使用等宽字体。不使用连续三个相近字号制造假层级。

## Layout

产品文档使用顶部产品名、单句状态、核心变化、关键结论、决策章节和下一步。工具工作台保留产品级顶部导航；设置页使用窄二级导航；详情进入抽屉或独立阅读栏，不把细节塞进任务卡。

## Elevation & Depth

普通区域使用间距和发丝线。只有抽屉、菜单和对话框允许一层柔和阴影。卡片不使用阴影做常规层级。

## Shapes

面板 14px，控件 9px，标签 4px。同一嵌套层级只使用一种圆角。按钮不使用药丸形状。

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
交互组件逐项覆盖 default / hover / focus-visible / active / disabled / error 六态，组合框另加 `open`；`.is-hover` / `.is-active` / `.is-focus-visible` 是伪状态的等价钩子，仅供截图与测试复现，不代替真实交互。
`prefers-reduced-motion` 时 `{motion.reducedMotion}`。上述取值均为既有 token 的推导，没有引入外部曲线或新色值。

## Components

- 表面：底色 `{components.surface.backgroundColor}`、圆角 `{components.surface.rounded}`，不加普通阴影
- 主操作：底色 `{components.action.backgroundColor}`、圆角 `{components.action.rounded}`，一屏最多一个
- 悬停 `{components.action-hover.backgroundColor}`、按下 `{components.action-active.backgroundColor}`；禁用取 `{components.action-disabled.backgroundColor}` 与 `{components.action-disabled.textColor}`
- 键盘焦点：`{components.action-focus-visible.outlineWidth}` 的 `{components.action-focus-visible.outlineColor}` 实线环，外移 `{components.action-focus-visible.outlineOffset}`；深色主题随 accent 变量换成 `{colors.dark-accent}`，不用额外焦点色
- 危险操作：边框与文字取 `{components.action-error.borderColor}`，不铺满底色
- 抬升面板：`{components.panel-elevated.shadow}` + `{components.panel-elevated.topHighlight}`；空态 `{components.panel-empty.backgroundColor}`、加载 `{components.panel-loading.barColor}`、错误 `{components.panel-error.backgroundColor}`
- 展开细节：`{components.disclosure-open.markerColor}`，底部留白 `{components.disclosure-open.paddingBottom}`，过渡 `{components.disclosure-open.transition}`
- 章节标题：一句结论在上，解释和证据在下
- 状态标签：文字先说明状态，颜色只辅助

## Do's and Don'ts

### Do

- 让正文保持 60 至 72ch 的阅读宽度
- 每个章节先给结论，再给解释和证据
- 把技术约束放进可折叠细节

### Don't

- 不要每段都包卡片
- 不要在正文里再嵌套第二层卡片
- 不要用过小字号和 GPT 式假窗口装饰冒充 Codex
- 不要把 `.is-*` 状态钩子写进业务状态逻辑；它们只用于复现与验收

## Chinese Typography

正文行高 1.72。中英文之间留四分之一个空格。正文 400，强调 650；不使用无效的 500 与 600 连续堆叠。深色模式正文改为 350。

## When to Use

**用**：

- 产品方案、任务工作台、设置页、Agent 插件面板
- 需要连续阅读同时反复操作的界面

**别用**：

- 高密度多维图表的大屏
- 需要强烈视觉冲击的品牌页

## Iteration Guide

先问这一屏唯一要回答的问题，再决定容器。能用段落说清就不要做卡；能用一个主行动就不要并排放三个。

## Known Gaps

未覆盖复杂表格和实时拓扑；这两类应该使用 `quiet-dark`、`signal-console` 或 `incident-room`。
`{media.drawingRule}` 目前只定义单色线稿，没有覆盖图表类矢量；真要做图表应换 `enterprise-data`。
