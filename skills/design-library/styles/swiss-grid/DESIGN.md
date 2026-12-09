---
version: alpha
name: Swiss Grid
description: >-
  理性的秩序感。纯白画布、无衬线一族到底、只留一个电蓝强调色，
  所有对齐都能追溯到一个 8px 的基线格。装饰即噪音，一律去掉。
# ---------------------------------------------------------------- 选择条件
# 这四项是 build-index.py 读的。没有它们，这个风格在索引里选不出来。
# 加字段时改 scripts/build-index.py 的 FIELDS 表即可，这里自由扩展。
family: professional
tier: core
sourceRefs: native
cues: 落地页、产品页、案例研究、数据看板、B 端界面、需要显得专业的页面
avoid: 长文阅读、需要情绪的场景、桌面应用外壳
surface: light
density: medium
register: professional

colors:
  canvas: "#FFFFFF"
  surface: "#FAFAFA"
  surface-alt: "#F2F2F2"
  ink: "#111111"
  ink-muted: "#6B6B6B"
  ink-faint: "#8F8F8F"
  hairline: "#E0E0E0"
  hairline-strong: "#111111"
  primary: "#2557D6"
  primary-soft: "#EAF0FD"
typography:
  headline-display:
    fontFamily: "Inter, Helvetica Neue, Noto Sans SC, PingFang SC, system-ui, sans-serif"
    fontSize: 49px
    fontWeight: 700
    lineHeight: 1.12
    letterSpacing: -0.022em
  headline-lg:
    fontFamily: "Inter, Helvetica Neue, Noto Sans SC, PingFang SC, system-ui, sans-serif"
    fontSize: 31px
    fontWeight: 600
    lineHeight: 1.12
    letterSpacing: -0.022em
  headline-md:
    fontFamily: "Inter, Helvetica Neue, Noto Sans SC, PingFang SC, system-ui, sans-serif"
    fontSize: 20px
    fontWeight: 600
    lineHeight: 1.35
    letterSpacing: -0.01em
  body-md:
    fontFamily: "Inter, Helvetica Neue, Noto Sans SC, PingFang SC, system-ui, sans-serif"
    fontSize: 16px
    fontWeight: 400
    lineHeight: 1.6
    letterSpacing: -0.006em
  body-sm:
    fontFamily: "Inter, Helvetica Neue, Noto Sans SC, PingFang SC, system-ui, sans-serif"
    fontSize: 13px
    fontWeight: 400
    lineHeight: 1.7
    letterSpacing: -0.004em
  label-caps:
    fontFamily: "Inter, Helvetica Neue, Noto Sans SC, PingFang SC, system-ui, sans-serif"
    fontSize: 12px
    fontWeight: 500
    lineHeight: 1.4
    letterSpacing: 0.06em
  stat-numeral:
    fontFamily: "Inter, Helvetica Neue, Noto Sans SC, PingFang SC, system-ui, sans-serif"
    fontSize: 31px
    fontWeight: 700
    lineHeight: 1.12
    letterSpacing: -0.022em
    fontFeature: "tnum"
rounded:
  none: 0px
  sm: 2px
  pill: 9999px
spacing:
  base: 8px
  micro: 4px
  xs: 8px
  sm: 12px
  md: 16px
  lg: 24px
  xl: 32px
  xxl: 48px
  xxxl: 72px
  section: 112px
  gutter: 24px
  measure: 38em
components:
  card.backgroundColor: "{colors.canvas}"
  card.borderColor: "{colors.hairline}"
  card.rounded: "{rounded.sm}"
  card.padding: 24px
  card.derived: "推导：白底 + 1px hairline + 2px 圆角 + spacing.lg 内边距；卡片不投影，靠对齐与留白呼吸"
  card-elevated.backgroundColor: "{colors.canvas}"
  card-elevated.borderColor: "{colors.hairline-strong}"
  card-elevated.shadow: "{elevation.e3}"
  card-elevated.topHighlight: "{elevation.topHighlight}"
  card-elevated.derived: "推导：只有下拉与弹层抬升，e3 的固定左上偏移阴影配 60% 白顶高光；贴面卡片保持无阴影"
  panel-empty.backgroundColor: "{colors.surface}"
  panel-empty.textColor: "{colors.ink-muted}"
  panel-empty.borderColor: "{colors.hairline}"
  panel-empty.derived: "推导：空结果退到 surface 底与 1px 虚线 hairline，不放装饰插画；说明文字用 ink-muted"
  panel-loading.barColor: "{colors.primary-soft}"
  panel-loading.textColor: "{colors.ink-muted}"
  panel-loading.derived: "推导：静态 2px 进度线走 primary-soft，刷新中不把无数据报成空白"
  panel-error.borderColor: "{colors.hairline-strong}"
  panel-error.textColor: "{colors.ink}"
  panel-error.derived: "推导：本风格不设第三个色族，错误靠 2px 墨线 + 文字标记表达，不用红色铺底"
  action.backgroundColor: "{colors.ink}"
  action.textColor: "{colors.canvas}"
  action.typography: "{typography.label-caps}"
  action.rounded: "{rounded.sm}"
  action.padding: 12px 24px
  action.derived: "推导：实心按钮沿用 ink/canvas，字距 0.06em；一屏最多一个主按钮"
  action-hover.backgroundColor: "{colors.primary}"
  action-hover.textColor: "{colors.canvas}"
  action-hover.derived: "推导：悬停底色换成唯一电蓝 primary，白字对 primary 5.49:1"
  action-active.backgroundColor: "color-mix(in srgb, {colors.ink} 82%, {colors.canvas})"
  action-active.textColor: "{colors.canvas}"
  action-active.derived: "推导：按下比默认略浅，不靠位移强调；白字对推导底仍 ≥7:1"
  action-focus-visible.outlineColor: "{colors.primary}"
  action-focus-visible.outlineWidth: "{motion.focusRingWidth}"
  action-focus-visible.outlineOffset: 2px
  action-focus-visible.derived: "推导：3px focus ring + 2px offset 走电蓝，2px 圆角外不被裁切"
  action-disabled.backgroundColor: "{colors.surface-alt}"
  action-disabled.textColor: "{colors.ink-faint}"
  action-disabled.borderColor: "{colors.hairline}"
  action-disabled.derived: "推导：禁用退到 surface-alt 底与 ink-faint，去掉电蓝强调"
  action-error.borderColor: "{colors.hairline-strong}"
  action-error.textColor: "{colors.ink}"
  action-error.backgroundColor: "{colors.canvas}"
  action-error.derived: "推导：错误操作只给 2px 墨线与文字标记，不引入红色，保持两色族纪律"
  action-ghost.backgroundColor: "transparent"
  action-ghost.textColor: "{colors.ink}"
  action-ghost.borderColor: "{colors.hairline-strong}"
  action-ghost.derived: "推导：次按钮透明底 + 墨边，和主按钮并排时拉开层级"
  tag.backgroundColor: "{colors.primary-soft}"
  tag.textColor: "{colors.primary}"
  tag.typography: "{typography.label-caps}"
  tag.rounded: "{rounded.sm}"
  tag.padding: 4px 10px
  tag.derived: "推导：标签走 primary-soft/primary，12px 全大写，是唯一允许彩色的静态元素"
  stat.borderColor: "{colors.hairline-strong}"
  stat.derived: "推导：指标块顶部 2px 墨线压边，是网格风的重力锚点"
  stat-value.typography: "{typography.stat-numeral}"
  stat-value.textColor: "{colors.ink}"
  stat-value.derived: "推导：数值 31px/700 + tabular-nums，表格与指标行对齐"
  stat-label.typography: "{typography.label-caps}"
  stat-label.textColor: "{colors.ink-muted}"
  stat-label.derived: "推导：标签 12px 全大写走 ink-muted，与数值拉开字重与字号"
  detail-open.transition: "{motion.durationFast}"
  detail-open.offset: "-4px"
  detail-open.derived: "推导：展开只走 4px 上移与透明度，原点在顶部；网格风不做 scaleY 缩放"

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
  derived: "推导：本风格是浅色纯白画布，不定义深色阶梯，深底会变成 terminal-mono 的劣化版；层级靠 1px 边框 + canvas→surface→surface-alt 明度差 + 关键处 2px 墨线。阴影只给浮层，e1/e2/e3 都带固定左上偏移，顶高光是 60% 白，绝不做居中发光"
media:
  logoType: combo
  logoRule: "字标沿用显示字族，右侧留 0.5em；图形标只用单色 {colors.ink}，最小 24px；纯白底上不描边不投影"
  imageRadius: "{rounded.sm}"
  imageRatio: "3:2"
  imageTreatment: "去饱和 6%，不加投影；与底色相接处用 1px 描边收口"
  background: "纯色 {colors.canvas}，无纹理、无氛围渐变"
  drawingRule: "只用内联 SVG 1.6px 单色线稿画结构示意与图表，颜色取 {colors.ink-muted}；不画正文、不画数字，与 8px 网格对齐"
  imageLoading: "未加载时保留 {media.imageRatio} 占位与 {colors.surface} 底，并在占位内写一行来源，不显示碎图标"
  iconRule: "1.6px 描边，20px 基准，与正文同色，不使用彩色图标"
  emptyState: "淡底 + 一行说明文字，不放装饰插画和大号图标"
motion:
  easing: "cubic-bezier(0.2, 0.8, 0.2, 1)"
  durationFast: 120ms
  durationBase: 200ms
  hover: "背景升一档明度，位移 0；有阴影时抬高一级"
  focusRing: "3px solid {colors.primary}，offset 2px，不被圆角裁切"
  focusRingWidth: 3px
  openTransition: "opacity 0→1 与 translateY -4px→0，transform-origin top，{motion.durationFast}；展开只滚出内容不做 scaleY 缩放"
  loading: "静态 2px 进度线，不使用旋转图标"
  reducedMotion: "全部过渡降到 1ms，去掉位移"
  dragUsesSpring: false
  derived: "推导：曲线与快慢档沿用既有声明并与 tokens.css 对齐；-4px 位移来自 {spacing.micro}，网格风用克制位移替代缩放"
---
## Overview

Swiss Grid 是这套库里唯一一个**为信息而生**的风格。原型是 1950 年代的国际主义平面设计：网格先于内容，字重先于颜色，对齐先于装饰。

它做出的两个约定让整个系统保持干净：**字体只有一族**（无衬线，靠字重分层），**彩色只有一个**（电蓝，只出现在可点击的东西上）。任何偏离这两条的改动，都会立刻让它从"专业"掉到"普通"。

**Key Characteristics**

- 画布是纯白 `{colors.canvas}`（#FFFFFF）。这个风格不怕纯白，因为它有网格和硬边撑着。
- 字体一族到底 `{typography.body-md}` / `{typography.headline-display}`，只有 400 和 600/700 两档字重。
- 间距全部是 8 的倍数，4px 只做微调（`{spacing.micro}`）。这一条比任何视觉规则都重要。
- 唯一彩色 `{colors.primary}`（电蓝 #2557D6），只用于链接、主按钮悬停、栏目名、标签。
- 圆角几乎为方 `{rounded.sm}` = 2px。不是 4，不是 8。
- 阴影只给浮层，且浅到几乎看不见。常规层级用 `{colors.hairline}` 的 1px 边框表达。
- 数字必须等宽 `tabular-nums`，否则表格和指标行对不齐。
- 大字字距收紧到 -0.022em，否则 49px 的标题会散。

## Colors

只有两类：灰阶（承担 95% 的界面）和一个电蓝。

### Neutral Scale

- **Canvas** (`{colors.canvas}` — #FFFFFF): 页面底。纯白，不心虚。
- **Surface** (`{colors.surface}` — #FAFAFA): 次级区块底，用于表格条纹、代码块外围。
- **Surface Alt** (`{colors.surface-alt}` — #F2F2F2): 悬停底、禁用底。
- **Ink** (`{colors.ink}` — #111111): 正文与标题。近黑，不是纯黑（纯黑会让细字重显得发毛）。
- **Ink Muted** (`{colors.ink-muted}` — #6B6B6B): 次要文字、说明、单位。
- **Ink Faint** (`{colors.ink-faint}` — #8F8F8F): 占位符、禁用文字。

### Line

- **Hairline** (`{colors.hairline}` — #E0E0E0): 常规分隔线、卡片边框。
- **Hairline Strong** (`{colors.hairline-strong}` — #111111): 强调分隔（表格顶线、指标卡顶线）。这一条经常被忽略——**网格风需要一条硬线来"压住"版面**。

### Accent

- **Primary** (`{colors.primary}` — #2557D6): 电蓝。只出现在可交互元素和栏目名上。它指路，不装饰。
- **Primary Soft** (`{colors.primary-soft}` — #EAF0FD): 标签底、选中态底。

状态色（成功/警告/错误）不设 token。真需要时用文字 + 图标表达，避免引入第三个色族。

## Typography

无衬线一族到底，靠字重和字号分层级。

- **Display** (`{typography.headline-display}` — 49px / 700 / 字距 -0.022em): 首屏主标题。负字距是必须的，大字号下正字距会显得松散无力。
- **Headline** (`{typography.headline-lg}` — 31px / 600): 区块标题。600 而不是 700，跟 display 拉开层次。
- **Body** (`{typography.body-md}` — 16px / 400 / 行高 1.6): 正文基准。1.6 是这个风格的下限，中文再紧就发闷。
- **Label** (`{typography.label-caps}` — 12px / 500 / 字距 0.06em / 全大写): 栏目名、单位、表头。
- **Stat** (`{typography.stat-numeral}` — 31px / 700 / `tnum`): 指标数字。必须等宽数字。

字号阶 12 / 13 / 16 / 20 / 25 / 31 / 39 / 49，比例 1.25。**只用两档字重：400 和 600/700。**

## Layout

12 列网格，8px 基线，桌面固定最大宽度 1200px。

- 间距阶 `{spacing.micro}` 4 / `{spacing.xs}` 8 / `{spacing.sm}` 12 / `{spacing.md}` 16 / `{spacing.lg}` 24 / `{spacing.xl}` 32 / `{spacing.xxl}` 48 / `{spacing.xxxl}` 72 / `{spacing.section}` 112。
- 栅格间距 `{spacing.gutter}` = 24px，全局统一。
- 卡片内边距 `{spacing.lg}`，卡片之间 `{spacing.lg}`。**同类元素间距必须一致**，一乱就露馅。
- 正文字宽 `{spacing.measure}` = 38em。

## Elevation & Depth

**基本没有高度。** 层级靠三件事：

1. **1px 边框** (`{colors.hairline}`)——卡片、分割、输入框。
2. **底色差**——canvas → surface → surface-alt。
3. **硬线** (`{colors.hairline-strong}`)——关键分隔处的 2px 墨线，用来"压住"版面。

阴影只允许出现在浮层（下拉、弹窗、tooltip）上，规格 `0 1px 2px rgba(0,0,0,.06), 0 8px 24px rgba(0,0,0,.04)`。**卡片不要阴影**——加了就变成 Bootstrap。

## Shapes

形状语言是**近乎方形**：`{rounded.sm}` = 2px。

- 按钮：2px。
- 卡片：2px。
- 输入框：2px。
- 标签：2px。
- 例外只有一种：状态圆点、头像、开关，用 `{rounded.pill}` / 50%。

不要在同一个页面里混用 2px 和 8px。**要么统一 2px，要么统一 pill，没有中间派。**

## Material & Elevation

光从 `{elevation.lightSource}` 来，固定这一个方位。共 `{elevation.steps}` 级：
`{elevation.e1}` 贴面、`{elevation.e2}` 卡片、`{elevation.e3}` 浮层。
本风格是浅色纯白画布，不定义深色阶梯（`{elevation.derived}`）；浅色上靠带固定偏移的柔和接触投影、1px 边框与 2px 硬线表达层级，高光是 `{elevation.topHighlight}`——绝不做居中发光。
主分隔手段是 `{elevation.separator}`，其余只做辅助。

## Mark & Media

标识：`{media.logoRule}`（`{media.logoType}`）。
图片：比例 `{media.imageRatio}`、圆角 `{media.imageRadius}`、处理 `{media.imageTreatment}`；未加载时按 `{media.imageLoading}` 降级。
背景：`{media.background}`。图标：`{media.iconRule}`。线稿：`{media.drawingRule}`。空态：`{media.emptyState}`。
只写规则不写品牌资产；图片处理都是可复现参数。

## Motion & States

过渡曲线 `{motion.easing}`，快档 `{motion.durationFast}`、基准 `{motion.durationBase}`。
hover：`{motion.hover}`；焦点：`{motion.focusRing}`（环宽 `{motion.focusRingWidth}`）；展开：`{motion.openTransition}`；加载：`{motion.loading}`。
交互组件逐项覆盖 default / hover / focus-visible / active / disabled / error 六态，面板另有空 / 加载 / 错态。
`prefers-reduced-motion` 时 `{motion.reducedMotion}`。

## Components

- 卡片与抬升浮层的取值见 `components.card.*` 与 `components.card-elevated.*`；贴面卡片无阴影，只有浮层带偏移阴影 + 顶高光。
- 主操作一屏最多一个；六态见 `components.action.*` 与 `components.action-hover/active/focus-visible/disabled/error.*`，次按钮见 `components.action-ghost.*`。
- 面板的空 / 加载 / 错态见 `components.panel-empty/loading/error.*`；错误靠 2px 墨线 + 文字，不引入红色。
- 标签、指标见 `components.tag.*` 与 `components.stat/stat-value/stat-label.*`；详情展开按 `components.detail-open.*`，只做 4px 位移与透明度。

## Do's and Don'ts

### Do

- 所有间距用 8 的倍数。4px 只做微调，不允许出现 10px、15px 这种数字。
- 字号从 12/13/16/20/25/31/39/49 里选。级差至少 1.25 倍。
- 字重只用 400 和 600/700。不要用 500——它会把前后两档的对比削平。
- 数字一律 `tabular-nums`。表格、指标、价格，全都要。
- 彩色只给 `{colors.primary}`。它出现在链接、主按钮悬停、栏目名、标签上，不出现大面积色块。
- 关键分隔处用 `{colors.hairline-strong}` 的 2px 墨线压边，让版面有"重力"。
- 大标题字距收紧到 -0.022em。

### Don't

- 不要加第二个强调色（成功绿、警告黄一起上）。这是网格风最大的破口。
- 不要用 8px 圆角。2px 是性格，8px 是默认值。
- 不要给卡片加阴影。加了立刻变"扁平化 Bootstrap"。
- 不要用字号 1.125 倍这种小跳跃。层级看不出来就等于没有层级。
- 不要在一个页面里混用 2px 和 pill 圆角。
- 不要用装饰性背景（渐变、纹理、插画铺底）。网格风的白底是资产，不是空白。
- 不要让文字左边参差——至少一条边必须是硬的，要么严格对齐栅格，要么两端对齐。

## Chinese Typography

> 这一节是 DESIGN.md 生态里普遍缺失的部分。

- **行高 1.6 是下限**：13px 及以下要放到 1.7。
- **中西文之间留 1/4 空格**：`12 列网格`、`用 Inter 字体`。
- **全大写 + 宽字距只用于栏目名、单位、表头**，不要用在正文。
- **两档字重**：中文 500 和 600 差别极小，实际只有 400 和 700 有效。规范里写 600，实际回退到 700 也没问题。
- **避头尾**：`line-break: strict`。
- **不首行缩进**：靠段落间距。

## When to Use

**用**：产品落地页、功能页、定价页、作品集、案例展示、数据看板、报表、B 端后台、产品静物图。

**别用**：讲情绪的品牌故事页（太冷）、长文阅读（留白节奏不像阅读器）、儿童/文创/餐饮这类需要温度的品类、深色主题需求。

## Iteration Guide

1. 一次改一个组件，用 `{components.xxx}` 指代。
2. 新组件的所有数值必须从 `{spacing.*}` / `{typography.*}` / `{colors.*}` 里取，不许内联。
3. 需要强调时的优先级：字号大一级 > 字重加一档 > 用 `{colors.hairline-strong}` 压边 > 最后一个才是加颜色。
4. 加任何新东西前，先检查它是否落在 8px 网格上。
5. 做完眯眼看一下：版面有没有"歪"的感觉。有，就是某个间距不是 8 的倍数。

## Known Gaps

- 没有定义图表配色。做数据可视化时建议只用电蓝的单色明度阶，不要引入图表库默认的多色。
- 深色模式未定义，也没有深色 token；这个风格是白底性格，硬做深色会变成 terminal-mono 的劣化版。
- 状态色（成功/警告/错误）不设 token，错误态靠 2px 墨线 + 文字标记表达；需要红黄绿语义时应换风格，不要在这里破例。
- 生图侧说明在 `prompt.md`。
