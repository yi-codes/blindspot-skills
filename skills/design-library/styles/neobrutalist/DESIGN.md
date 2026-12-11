---
version: alpha
name: Neobrutalist
description: >-
  新粗野。2px 实黑边、4px 零模糊硬阴影、5px 圆角、浅蓝底。
  悬停时元素整体平移进自己的阴影里，像一块被按下去的纸板。
  没有渐变、没有模糊、没有半透明，所有东西都是实心的。
# ---------------------------------------------------------------- 选择条件
family: expressive
tier: core
sourceRefs: neobrutalism
cues: 作品集、活动页、创意工具、需要"有态度"的产品官网、年轻用户、独立产品
avoid: 金融/医疗/政务、长文阅读、需要效率感的工具界面、企业后台
surface: light
density: medium
register: story

colors:
  canvas: "#DCEBFE"
  surface: "#FFFFFF"
  ink: "#000000"
  main: "#5294FF"
  chart-1: "#5294FF"
  chart-2: "#FF4D50"
  chart-3: "#FACC00"
  chart-4: "#05E17A"
  chart-5: "#7A83FF"

typography:
  headline-lg:
    fontFamily: "DM Sans, Noto Sans SC, PingFang SC, system-ui, sans-serif"
    fontSize: 48px
    fontWeight: 700
    lineHeight: 1.1
    letterSpacing: -0.02em
  headline-md:
    fontFamily: "DM Sans, Noto Sans SC, PingFang SC, system-ui, sans-serif"
    fontSize: 30px
    fontWeight: 700
    lineHeight: 1.1
    letterSpacing: -0.02em
  headline-sm:
    fontFamily: "DM Sans, Noto Sans SC, PingFang SC, system-ui, sans-serif"
    fontSize: 24px
    fontWeight: 700
    lineHeight: 1.3
    letterSpacing: -0.02em
  body-md:
    fontFamily: "DM Sans, Noto Sans SC, PingFang SC, system-ui, sans-serif"
    fontSize: 16px
    fontWeight: 500
    lineHeight: 1.55
    letterSpacing: 0
  body-sm:
    fontFamily: "DM Sans, Noto Sans SC, PingFang SC, system-ui, sans-serif"
    fontSize: 14px
    fontWeight: 500
    lineHeight: 1.55
    letterSpacing: 0
  label-md:
    fontFamily: "DM Sans, Noto Sans SC, PingFang SC, system-ui, sans-serif"
    fontSize: 12px
    fontWeight: 700
    lineHeight: 1
    letterSpacing: 0

rounded:
  base: 5px
  full: 9999px

spacing:
  base: 4px
  xs: 4px
  sm: 8px
  md: 12px
  lg: 16px
  xl: 24px
  xxl: 32px
  section: 48px
  measure: 38em

components:
  action.backgroundColor: "{colors.main}"
  action.textColor: "{colors.ink}"
  action.borderColor: "{colors.ink}"
  action.typography: "{typography.body-sm}"
  action.rounded: "{rounded.base}"
  action.height: 40px
  action.padding: 0 16px
  action.shadow: "{elevation.e2}"
  action.derived: "推导：既有按钮规格 main 底 + ink 字（7.05:1），2px 墨边、5px 圆角、4px 零模糊硬影"
  action-hover.transform: "translate(4px, 4px)"
  action-hover.shadow: "none"
  action-hover.derived: "推导：位移量与 --nb-shadow-offset 同为 4px，纸板压进自己的影子；不换底色"
  action-active.transform: "translate(2px, 2px)"
  action-active.shadow: "{elevation.e1}"
  action-active.derived: "推导：2px 是 4px 的一半，按下停在中途；保留半格硬影表示已按到底"
  action-focus-visible.outlineColor: "{colors.ink}"
  action-focus-visible.outlineWidth: "{motion.focusRingWidth}"
  action-focus-visible.outlineOffset: 2px
  action-focus-visible.derived: "推导：沿用 tokens.css 既有的 2px 墨环 + 2px offset；浅蓝与白底上都看得见，不引入第三色"
  action-disabled.opacity: "0.5"
  action-disabled.shadow: "{elevation.e2}"
  action-disabled.derived: "推导：保留既有 0.5 透明度与纸板原位，不平移、不变亮，一眼看出按不动"
  action-error.borderColor: "{colors.chart-2}"
  action-error.shadow: "4px 4px 0 0 {colors.chart-2}"
  action-error.derived: "推导：错误把 chart-2 换进 2px 边与硬影，色相来自既有五色，不新增红色"
  card.backgroundColor: "{colors.surface}"
  card.textColor: "{colors.ink}"
  card.borderColor: "{colors.ink}"
  card.rounded: "{rounded.base}"
  card.padding: 24px
  card.shadow: "{elevation.e2}"
  card.derived: "推导：白纸板 + 2px 墨边 + 4px 硬影；不可点的卡不平移，动的一定能点"
  card-interactive.hoverTransform: "translate(4px, 4px)"
  card-interactive.derived: "推导：与 action-hover 同一物理叙事；e2 到 none 的切换只给可点卡片"
  field.backgroundColor: "{colors.surface}"
  field.textColor: "{colors.ink}"
  field.borderColor: "{colors.ink}"
  field.typography: "{typography.body-sm}"
  field.rounded: "{rounded.base}"
  field.height: 40px
  field.padding: 0 12px
  field.derived: "推导：既有 field 规格；聚焦不撤影，改在影外加白/墨双环"
  field-hover.borderColor: "{colors.ink}"
  field-hover.derived: "推导：字段悬停不换色，2px 墨边保持原状；这里没有第二级灰可用"
  field-focus-visible.ringOuter: "0 0 0 2px {colors.surface}, 0 0 0 4px {colors.ink}"
  field-focus-visible.derived: "推导：沿用既有聚焦双环：先白 2px 隔出纸板，再墨 2px 收口，4px 硬影留在最外层"
  field-disabled.opacity: "0.5"
  field-disabled.derived: "推导：与 action-disabled 同语义，输入框保持原位与硬影"
  field-error.borderColor: "{colors.chart-2}"
  field-error.shadow: "4px 4px 0 0 {colors.chart-2}"
  field-error.derived: "推导：既有 [aria-invalid] 实现；红影替换墨影，零模糊不变"
  tag.backgroundColor: "{colors.chart-3}"
  tag.textColor: "{colors.ink}"
  tag.typography: "{typography.label-md}"
  tag.rounded: "{rounded.base}"
  tag.padding: 4px 8px
  tag.derived: "推导：贴纸语义——实色黄底 + 2px 墨边 + 12px/700；黄底配墨字远高于 4.5:1"
  table.borderColor: "{colors.ink}"
  table.headerBackgroundColor: "{colors.canvas}"
  table.rowBorderColor: "{colors.ink}"
  table.derived: "推导：2px 外框 + 2px 行线 + canvas 表头，沿用既有表格；不做斑马纹"
  dialog.backgroundColor: "{colors.surface}"
  dialog.textColor: "{colors.ink}"
  dialog.borderColor: "{colors.ink}"
  dialog.rounded: "{rounded.base}"
  dialog.width: 440px
  dialog.padding: 24px
  dialog.shadow: "{elevation.e3}"
  dialog.derived: "推导：8px 零模糊硬影是 4px 纸板的两倍厚度，沿用既有 .ds-dialog；遮罩仍是 --nb-overlay"
  dialog-open.transition: "{motion.durationFast} linear opacity"
  dialog-open.derived: "推导：只让透明度走 100ms 硬切，不做缩放或位移，避免软化纸板边缘"
  panel-elevated.shadow: "{elevation.e3}"
  panel-elevated.derived: "推导：只有对话框与浮层抬到 e3，普通卡片停在 e2；层级靠纸板厚度而非模糊光"
  panel-empty.backgroundColor: "{colors.surface}"
  panel-empty.borderColor: "{colors.ink}"
  panel-empty.shadow: "{elevation.e2}"
  panel-empty.derived: "推导：空态是一块没有内容的纸板，保留 2px 墨边与 4px 硬影；文案用 --nb-ink-weak"
  panel-loading.trackColor: "{colors.surface}"
  panel-loading.barColor: "{colors.chart-1}"
  panel-loading.derived: "推导：4px 高的 chart-1 实色块在白轨道上平移，100ms 硬切步进；不用旋转指示器"
  panel-error.borderColor: "{colors.chart-2}"
  panel-error.shadow: "4px 4px 0 0 {colors.chart-2}"
  panel-error.textColor: "{colors.ink}"
  panel-error.derived: "推导：错误不改整块底色，只用 chart-2 替换边与影；正文仍为墨色，遵守不铺红底"
  detail-open.transform: "none"
  detail-open.derived: "推导：展开态只切透明度，不做 scaleY；纸板边缘在打开前后保持同一形状"
elevation:
  lightSource: "none —— 阴影恒为右下 4px 实色块，不模拟光"
  steps: 3
  e1: "2px 2px 0 0 {colors.ink}"
  e2: "4px 4px 0 0 {colors.ink}"
  e3: "8px 8px 0 0 {colors.ink}"
  topHighlight: "none —— 纸板不反光，禁止 inset 高光"
  borderLight: "{colors.surface}"
  borderDark: "{colors.ink}"
  separator: shadow
  derived: "推导：e2 从 tokens.css 既有 --nb-shadow 原样折出（4px/0 模糊）；e1 是 active 的半程 2px，e3 是 dialog 双倍 8px；不定义深色阶梯（Known Gaps）"
media:
  logoType: wordmark
  logoRule: "字标用 {typography.headline-md} 700 与正文同族，右侧留 0.5em；图形标只用单色 {colors.ink}，最小 24px，不加投影与渐变"
  imageRadius: "{rounded.base}"
  imageRatio: "4:3"
  imageTreatment: "去饱和 6%，不加投影；与底色相接处用 2px {colors.ink} 实边收口，禁止圆角之外的柔化"
  drawingRule: "定制 SVG 统一用 2px {colors.ink} 描边，实色填充只取 {colors.chart-1} 至 {colors.chart-5}，零模糊零渐变"
  background: "纯色 {colors.canvas}，无纹理、无氛围渐变；层次只由白色纸板与墨色硬影给出"
  iconRule: "2px 描边，20px 基准，与正文同色 {colors.ink}，不使用彩色图标"
  emptyState: "{colors.surface} 纸板 + 2px 墨边 + 4px 硬影，一行说明文字；不放装饰插画和大号图标"
  imageLoading: "缺图时保留 4:3 白底纸板 + 2px 墨边，中央放 {colors.chart-1} 实色几何占位，不出现破图图标"
  darkBackground: "不定义深色背景（Known Gaps）：浅蓝画布是唯一底色，深色版会变成霓虹赛博，属于另一套语言"
motion:
  easing: "linear"
  durationFast: 100ms
  durationBase: 100ms
  hover: "整体平移 4px 进自己的硬影，阴影归零；不靠变色，不抬高一档"
  focusRing: "2px solid {colors.ink}，offset 2px，焦点双环不被 5px 圆角裁切"
  openTransition: "对话框与浮层以 100ms linear 透明度切入，硬影同时出现；不做 scaleY 或位移"
  reducedMotion: "平移与透明度过渡降到 1ms；2px 墨边与 4px 硬影保留，它们承担结构而不是动效"
  dragUsesSpring: false
  focusRingWidth: 2px
  loading: "进度块 100ms linear 步进平移，不旋转、不发光；加载文案用 --nb-ink-weak"
  derived: "推导：easing 与时长取 tokens.css 既有 --nb-ease=linear / --nb-duration=100ms；改变原模板的 0.2/0.8/0.2/1 与 120/200ms，因为正文已明确要求硬切"
---
## Overview

Neobrutalist 是从**网页的粗野主义**（brutalist web）进化来的一支：它接受了粗野主义"不假装"的态度，但把"难看"换成了"有力"。

具体到实现上，它只做三件事，而且三件事都做到极端：

1. **所有边界都是 2px 实黑线。** 不是 1px 灰线，不是 `rgba(0,0,0,.08)`。边界必须被看见，因为这套界面的可信感来自"每一块都分得清"。
2. **所有阴影都是 4px 位移、0 模糊的实色块。** 阴影不是模拟光，是一块真的偏移的纸板。所以悬停时元素会**平移进自己的阴影里**，阴影消失——它在物理上被按下去了。
3. **所有颜色都是实心的。** 没有渐变、没有模糊、没有半透明叠色。图表五色（蓝、红、黄、绿、紫）全部是原色相，不降饱和。

这套风格的原始素材是 `neobrutalism-components`（5.6k★，一个把 neobrutalism 做成 shadcn 组件库的项目）。圆角 5px、2px 边、4px 阴影、正文 500 字重这些值都是照抄的，包括那个"悬停平移"的交互。

**Key Characteristics**

- 浅蓝画布 `{colors.canvas}`（#DCEBFE）+ 白纸板块 `{colors.surface}` + 纯黑边线 `{colors.ink}`。
- **圆角只有一个值**：5px `{rounded.base}`。不是 4、不是 6、不是 8。
- **正文 500 字重** `{typography.body-md}`，不是 400。这是这套风格最容易被抄错的一条——粗体正文是必要的，因为 2px 黑边的重量需要更沉的笔画来配。
- **阴影零模糊**：`4px 4px 0 0` 黑。模糊半径一出现，粗野感立刻消失。
- **悬停 = 平移进阴影**，不是变色、不是变亮。
- 动效 100ms、`linear`。**不用缓动曲线**——这套风格要的是硬切，不是顺滑。
- 图表五色是原色相：蓝 #5294FF / 红 #FF4D50 / 黄 #FACC00 / 绿 #05E17A / 紫 #7A83FF。

## Colors

这套颜色不讲克制，讲**分明**。每一块颜色都必须能被一眼指认为"那一块"。

### Canvas & Surface

- **Canvas** (`{colors.canvas}` — #DCEBFE): 页面底。浅蓝，`hsl(214 95% 93%)`。用浅蓝而不是米黄/浅灰，是为了让白色的卡板能"跳"出来——这是这套风格的层次手段。
- **Surface** (`{colors.surface}` — #FFFFFF): 卡片、按钮底、表格底。纯白是故意的：它要像一张没印刷的纸板。

### Ink

- **Ink** (`{colors.ink}` — #000000): 文字与所有边线。**这里用纯黑是对的**，理由见下面「对 Floor 规则 2 的豁免」。
- **弱化文字**：没有第二级灰。需要弱化时用 `rgba(0,0,0,0.65)`，或者干脆靠字号变小。引入一个"灰色文字"会立刻破坏这套风格的硬边。

### Main

- **Main** (`{colors.main}` — #5294FF): 主按钮底。**注意它是配黑字的**，不是白字——白字在这个蓝上只有 2.98:1，黑字是 7.05:1。这是原项目的原样做法（`--main-foreground: oklch(0% 0 0)`）。

### 图表五色

`{colors.chart-1}` / `{colors.chart-2}` / `{colors.chart-3}` / `{colors.chart-4}` / `{colors.chart-5}`。

这一整套是原样搬的，**顺序也没动**。它们的存在说明了一个立场：这套风格不认为"多色 = 乱"。它认为多色是好的，前提是每个色都是实心原色、并且都被黑边圈住。

### 对 Floor 规则 2 的豁免（留痕）

`principles.md` 的 Floor 规则 2 说「浅色底不许大面积 #fff」。这个风格在白卡片的面积上接近违规，而且正文是纯黑 #000。

理由：**粗野主义的全部表达就是"不调制"**。把黑调成 #0B0C0C、把白调成 #FAFAFA，这套风格就变成了"柔和的卡片式设计"——那是另一个风格（是 `swiss-grid`，甚至是 `quiet-dark` 的浅色版）。这里的纯黑纯白不是偷懒，是这套风格唯一诚实的做法。

范围限定：**纯黑只用于文字和 2px 边线，纯白只用于卡板底**。不做整屏纯白、不做整屏纯黑。

## Typography

**DM Sans** 是原项目的正文字体，几何无衬线、字腔大方、在粗字重下不糊。中文退到 PingFang SC。

字号：12 / 14 / 16 / 20 / 24 / 30 / 48。

**字重只有 500 和 700 两档，而且正文是 500。** 这是最容易抄错的地方：

- 用 400 做正文，2px 黑边会显得"边框比字重"——视觉上字被框压住了。
- 用 700 做正文，就分不出标题了。
- 500 是唯一能跟 2px 线条平分秋色的字重。

标题字距 `-0.02em`。DM Sans 在大字号下字距偏松，收一点才能聚成块——这套风格的标题要像印上去的色块，不是排出来的句子。

## Layout

- 版心 `{spacing.measure}` 1300px。宽，因为这套风格的页面通常是"几块大板子并排"。
- 间距：4 / 8 / 12 / 16 / 24 / 32 / 48。
- **块与块之间靠阴影的 4px 拉开，不靠留白。** 这是关键：这套风格的"呼吸"来自阴影投出的那 4px 黑边，不是来自 48px 的空白。所以它可以在很窄的间距下依然分得清。

## Elevation & Depth

**深度只有三档，而且都是假的。**

- `{elevation.e1}`：2px 右下硬影，只出现在 active 的半程按压。
- `{elevation.e2}`：4px 右下硬影，按钮、卡片、输入框、空态的默认厚度。
- `{elevation.e3}`：8px 右下硬影，对话框与浮层才用，表示"更厚一块纸板"。

三档都不带模糊、不带高光。阴影方向恒为右下，不随光源变——这里没有光源。唯一允许的"动"是悬停时元素平移进自己的影子，见 `{components.action-hover.transform}`。

## Shapes

**圆角 5px，一个值。** 加 `{rounded.full}` 用于头像和开关这类必须是圆的东西。

5px 是个奇怪的值：它比 0 软，比 8 硬。这个尺寸刚好让 2px 的直角转弯处不显得"割手"，又不会让矩形变成"胶囊"。

线宽只有 **2px**。不用 1px（在浅蓝底上像铅笔线），不用 3px（会抢字）。

## Material & Elevation

`{elevation.lightSource}`；共 `{elevation.steps}` 级——`{elevation.e1}` 贴面按压、`{elevation.e2}` 纸板、`{elevation.e3}` 浮层。

所有值都是对既有 `tokens.css` 的推导，不是新材质：`--nb-shadow` 本来就是 `4px 4px 0 0`，`--nb-shadow-offset` 是 4px，对话框本来就写死 `calc(2 * var(--nb-shadow-offset))`。`{elevation.topHighlight}` 明确拒绝 inset 高光——纸板不反光。主分隔手段只有 `{elevation.separator}`：块与块靠那 4px 墨色实块分开，不靠 48px 留白，也不靠第二级灰线。

不定义深色阶梯：`{elevation.derived}`。浅色上也不做居中发光，任何 `0 0 Npx` 的投影都会把这风格变成廉价塑料。

## Mark & Media

标识：`{media.logoRule}`（`{media.logoType}`）。图片：比例 `{media.imageRatio}`、圆角 `{media.imageRadius}`、处理 `{media.imageTreatment}`。背景：`{media.background}`。图标：`{media.iconRule}`。空态：`{media.emptyState}`。

新增两条可复现降级：**线稿** `{media.drawingRule}`，**缺图** `{media.imageLoading}`。`{media.darkBackground}` 说明为什么这里不存在深色背景规则。所有图像规则都从既有 token 推导，不引入第二套色板；只写规则不写品牌资产。

## Motion & States

曲线 `{motion.easing}`，快档 `{motion.durationFast}`、基准 `{motion.durationBase}`；这里刻意推翻模板里的 0.2/0.8/0.2/1 与 120/200ms，因为正文早就写明"硬切，不用缓动"。

hover：`{motion.hover}`；焦点：`{motion.focusRing}`；展开：`{motion.openTransition}`；加载：`{motion.loading}`。交互组件逐项覆盖 default / hover / focus-visible / active / disabled / error 六态，逐项定义见下一节。`prefers-reduced-motion` 时 `{motion.reducedMotion}`；`{motion.derived}` 记录了每个值的来源。

## Components

组件字段按扁平点号键列出，便于 agents 直接查到单个状态；每条 `.derived` 都说明它从哪里推导。来源只有两类：`tokens.css` 里已经存在的声明，以及 `{colors.*}` / `{elevation.*}` / `{motion.*}` 的组合。

### 主操作 action

`{components.action.backgroundColor}` 底、`{components.action.textColor}` 字、2px 墨边、`{components.action.rounded}` 圆角、`{components.action.shadow}` 硬影，高 `{components.action.height}`。

| 状态 | 值 | 物理含义 |
|---|---|---|
| default | `{components.action.derived}` | 纸板浮着 |
| hover | `{components.action-hover.transform}`，影归零 | 整体压进自己的影子，不换底色 |
| focus-visible | `{components.action-focus-visible.outlineWidth}` 墨环，offset `{components.action-focus-visible.outlineOffset}` | 纸板还在，多一圈焦点标记 |
| active | `{components.action-active.transform}`，影缩到 `{components.action-active.shadow}` | 按到底，停在中途 |
| disabled | `{components.action-disabled.opacity}`，影保留 | 看得见但按不动 |
| error | `{components.action-error.borderColor}` 边 + `{components.action-error.shadow}` 影 | 错误换影色，不铺红底 |

**这五态是一条连续的物理叙事**，改成变色就散了。

### 卡片 card 与可点卡片 card-interactive

`{components.card.backgroundColor}` + 2px 墨边 + `{components.card.rounded}` + `{components.card.shadow}` + `{components.card.padding}` 内边距。可点版本才继承 `{components.card-interactive.hoverTransform}`；不可点的卡片不动——动的东西一定能点。

### 输入框 field

`{components.field.backgroundColor}` + 2px 墨边 + 4px 硬影，高 `{components.field.height}`。聚焦时不撤影，而是叠 `{components.field-focus-visible.ringOuter}`；错误态换成 `{components.field-error.borderColor}` 边与 `{components.field-error.shadow}` 影；禁用态 `{components.field-disabled.opacity}`。悬停态 `{components.field-hover.derived}`——这套风格没有第二级灰，不能靠淡化表达可交互。

### 标签 tag 与表格 table

标签是贴纸：`{components.tag.backgroundColor}` 实底 + 墨边 + `{components.tag.typography}`，不透明、不淡、不加圆角超过 5px。表格是 `{components.table.borderColor}` 外框 + `{components.table.rowBorderColor}` 行线 + `{components.table.headerBackgroundColor}` 表头，不做斑马纹。

### 对话框 dialog 与展开态 dialog-open

`{components.dialog.backgroundColor}` + 2px 墨边 + `{components.dialog.shadow}` + `{components.dialog.padding}`，宽 `{components.dialog.width}`；遮罩用既有的 `--nb-overlay`。展开是 `{components.dialog-open.transition}`，`{components.detail-open.derived}`——不做 scaleY，纸板边缘在打开前后保持同一形状。

### 面板挂载点

空：`{components.panel-empty.derived}`。加载：`{components.panel-loading.derived}`。错误：`{components.panel-error.derived}`。三者都是同一块纸板的变体，不引入新形状；没有"加载中却报没有结果"的歧义。

## Do's and Don'ts

### Do

- 所有边界 2px 实黑。所有阴影 4px 零模糊。
- 圆角只有 5px 和全圆两个值。
- 正文 500 字重。不是 400。
- 悬停让元素平移进阴影，不要变色。
- 主色配黑字（#5294FF 上白字只有 2.98:1）。
- 图表用原色相，不降饱和。
- 动效 100ms、linear。硬切。
- 块与块靠阴影分开，不靠大留白。

### Don't

- 不要给阴影加模糊。一处都不要。
- 不要用渐变、半透明叠色、毛玻璃。
- 不要引入第二级灰色文字。
- 不要让主按钮配白字。
- 不要用 1px 边框（太细）或 3px 以上（抢字）。
- 不要用缓动曲线（`ease`、`cubic-bezier`）。这个风格要硬切。
- 不要用斑马纹表格。
- 不要做"柔和的卡片式设计"——那是别的风格。

## Chinese Typography

- **中文需要降一档字号**。DM Sans 16px 的观感接近中文 17-18px，所以 `{typography.body-md}` 的 16px 用在中文上会偏大。建议中文正文字号用 15px，或接受 16 但把行高从 1.55 提到 1.65。
- **中文不要用 `letter-spacing: -0.02em`**。汉字是满方块，负字距会压笔画。标题的负字距只对拉丁有效，中文要写回 0。
- **500 字重对中文是可用的**：PingFang SC 有 Medium（500），渲染稳定。这一点比拉丁更幸运——很多中文字体只有 400 和 700。
- **2px 边框对中文有利**：汉字笔画密，边框粗一点才不会被字的重量压住。这是这套风格少见地"对中文更友好"的地方。
- **不要给中文加 `text-transform: uppercase`**：无效，只会把混排的拉丁拉宽。
- **标签里的中文不需要加宽字距**：短标签加字距在中文里读起来像"逐字念"。

## When to Use

**用**：独立产品官网、创意工具落地页、作品集、活动页、面向年轻用户的产品、需要"这个团队有态度"的第一印象。

**别用**：金融、医疗、政务（轻浮）、长文阅读（密度和对比度都不适合）、需要效率感的工具界面（阴影和平移会增加认知负担）、企业后台。

## Iteration Guide

1. 加任何元素前先问：它有边界吗？没有边界的东西在这套风格里不存在。
2. 边界 2px、阴影 4px、圆角 5px。三个值是固定的。
3. 颜色从五色图表里选，不要调出新色相。
4. 需要强调时：先加粗，再用色块，最后才考虑加粗边框。
5. 每个可交互元素都要有"浮着 → 按下"这两个状态。

## Known Gaps

- **DM Sans 需要自托管或走 Google Fonts**，离线环境会退到系统无衬线，几何感会掉一半。
- 没有定义暗色版。粗野主义的暗色版很容易变成"霓虹赛博"，那不是同一套语言，所以暂不做。
- 没有定义移动端。1300px 版心和小屏的适配需要重排成单列，规则未写。
- 错误态现在有边、影与文字色的层级（`{components.panel-error.derived}`），但**错误文案句式**仍未规定：一句话说清"哪里错了、怎么改"，不要只写"输入无效"。
- 空态与加载态已作为纸板变体补齐（`{components.panel-empty.derived}` / `{components.panel-loading.derived}`），但仍缺真实长文案压力测试：长句会把 4px 硬影的视觉重量压垮，需在具体页面里再验。
- 图表五色里有三个（红 #FF4D50、黄 #FACC00、绿 #05E17A）**对白底对比度不足 3:1**，只能做填充块、不能做文字。要用它们做文字时必须配黑边。
- 生图侧说明在 `prompt.md`——这套风格的配图应该像"印刷品"，不像照片。
