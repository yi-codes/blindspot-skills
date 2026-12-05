---
name: 首次引导型
slug: onboarding-first-run
version: 1
status: beta
density: sparse
register: tool
frame: [frame-onboarding, frame-onboarding-shell, frame-onboarding-visual, frame-onboarding-block, frame-onboarding-status, frame-onboarding-title, frame-onboarding-body, frame-onboarding-actions, frame-onboarding-checklist, frame-onboarding-step, frame-onboarding-step-mark, frame-onboarding-step-body, frame-onboarding-empty, frame-onboarding-inline, frame-onboarding-error, frame-onboarding-loading, frame-onboarding-skeleton, frame-onboarding-state-grid]
sample: ../preview/onboarding-first-run.html
---

# 首次引导型 · onboarding-first-run

## 适用任务

用户第一次进入一个还没有内容的工作区、项目、收件箱或工具面板；或执行搜索 / 筛选后得到一个空结果。
他要完成的是"知道这里以后会放什么、现在做哪一步能立刻看到东西"，不是读文档、扫报表或走完一套产品巡游。
信息单位是**一个可启动的动作 + 最多三条起步线索**，不是一条流水、一张作品或一行数据。

调研依据（显式，2026-12-05 抓）：

- Carbon Design System `Empty states`（`carbondesignsystem.com/building-blocks/core/patterns/empty-states`）：
  基本空态由 Image（可选，non-interactive）/ Title / Body / Primary action（可选）/ Secondary call to action（可选，
  "include it as a link below the copy"）组成；元素块左对齐，在空区里可用"wider left margin"或"block center"；
  宽图放标题上方、高图放元素块左侧；"Empty states should replace the element that would ordinarily show"；
  "Don't cover multiple options in one empty state"。
- Nielsen Norman Group `Designing Empty States in Complex Applications: 3 Guidelines`
  （`nngroup.com/articles/empty-state-interface-design/`，2021-09-19）：空态承担"communicate system status /
  provide learning cues / provide direct pathways for key tasks"；情境内的学习线索"generally more successful
  than forced tutorials shown to the user at initial use"；加载中误报"No records"会造成不信任；
  处理中要用 progress indicator，完成后仍无数据才用状态消息。
- GitLab Pajamas `Empty States`（`design.gitlab.com/patterns/empty-states`）：标题"Try to limit to 5 words
  (not counting articles or prepositions). Don't end with a period"；"use one primary button per context"；
  文档类次级动作"Use a text link instead of a button"；`Blank content` 要"Hides unnecessary UI elements"；
  `Empty search results` 不含 CTA，固定文案 `No results found` / `Edit your search and try again.`；
  组件默认 `svgHeight: 144`。
- Material Design 1 `Empty states`（`m1.material.io/patterns/empty-states.html`）：最基础的空态是
  "a non-interactive image and a text tagline"，图像要"subtle and neutral with respect to the background"，
  tagline"Has a positive tone"且"without appearing to be actionable"；三种替代是 starter content /
  educational content / best match；起始内容要可删除可替换，教育内容要可跳过且简短。

Awwwards / SiteInspire / Mobbin 本轮 WebFetch 只返回作品图库首页或营销页，没有可读的栏数、间距或动作数规格；
未把它们当作结构参数来源，只保留为视觉浏览入口。

## 主角与视线

唯一主角是**那一个起步动作**（主按钮，例如"建立第一个项目"），不是插画、不是标题、也不是三条起步线索。
插画只承担 Material 说的"传达用途与潜力"，标题只说状态和正向结果，正文解释"点哪里、之后会出现什么"。
第一眼落在插画与标题之间；随后沿左对齐文字块向下读到主按钮，最后才看三条起步线索或次要链接。

调研依据（显式）：GitLab 要求一屏一个 primary button 且文档类走 text link；Carbon 要求正文把用户指向
"primary action button positioned underneath the copy"或正文里的直接链接；NN/g 要求 direct pathway 能直接
进入任务，而不是只告诉用户"去别处找"。

调研依据（推断）：把插画放左、文字块放右，是本地化取舍——来源只给了"图在标题上方或元素块左侧"两种选项，
没有规定全页比例。横屏用左图右文让插画与动作同屏；窄屏退回"图上、文下"，直接对应 Carbon 的大空区选项与
Material 的正向 tagline 位置。".frame-onboarding-status" 是 NN/g "system status" 的落地：一句话说清"已经就绪、
只是还没有内容"，绝不承担标题。

## 网格与密度

密度 `sparse`：一屏只服务一个决定，没有逐行数据，也没有叙事页的大段正文。

来源显式值（2026-12-05 抓取）：

- GitLab：标题 ≤5 个实词、无句号；一个 primary button；次级文档走文字链接；插画默认 144px 高；
  空搜索结果无 CTA，标题与描述用固定文案。
- Carbon：元素块左对齐；大空区可"wide left margin"或"block center"；宽图在上、高图在左；
  多个空态同时出现时用 tertiary button，避免一屏多个主按钮。
- Material：插画非交互、对底色中性；起始内容可删可换；教育内容可跳过且简短。
- NN/g：加载中不得报"No records"；处理中用 progress indicator，完成后无数据才给状态消息。

本骨架落值（均为**推断**，来源没有给 px 级几何）：

- `.frame-onboarding` 上限 `68rem`；`.frame-onboarding-shell` 为
  `minmax(0, 0.95fr)` 插画列 + `minmax(0, 1.05fr)` 文案列，`gap: clamp(2rem, 6vw, 5rem)`，
  `align-items: center`。文字列 `.frame-onboarding-block` 上限 `34rem`，保持一条可读行宽。
- 插画 `.frame-onboarding-visual :where(img, svg)` 上限 `26rem`、正方形 `aspect-ratio: 1 / 1`；
  这是"宽图在上 / 高图在左"之外的第三种本地选择——正方形便于内联 SVG 主题化，且不会把文字挤出首屏。
- 文案块顺序固定为 status → title → body → actions → checklist；块内**不画线、不加卡片边框**，
  唯一分隔手段是留白（`--frame-sep: none`）。状态行只说系统状态，不复制标题。
- 起步线索最多三条（`.frame-onboarding-checklist`），每条是"标记 + 一句动作 + 一句收益"，
  没有完成判据、没有先后连线——这是它和 `process-timeline` 的本质区别。
- 响应式降级：64rem 以下插画列移到文案上方、插画缩到 `20rem`，文案块占满宽；
  48rem 以下动作按钮占满宽，步骤标记缩到 `1.75rem`。空搜索结果用 `.frame-onboarding-empty` 替换原内容区，
  保留左对齐文字块，不显示 CTA（GitLab 显式规则）。
- **主分隔手段只有留白**：结构层不画栏线、不画 checklist 连线。风格若有 elevation，阴影只允许落在
  插画承载面或凹槽面板上，不用来分隔文字段（见 `LAYERS.md` 第 4 层）。

## 挂载点

| 结构类 | 挂什么 | 状态要求 |
|---|---|---|
| `frame-onboarding` | 整页容器，限宽 68rem | 只承载首次引导 / 空态，不包裹正常数据页 |
| `frame-onboarding-shell` | 插画列 + 文案列 | 64rem 以下单栏；不是三栏布局 |
| `frame-onboarding-visual` | 非交互插画（内联 SVG 或 img） | 非交互、对底色中性；无加载失败占位图 |
| `frame-onboarding-block` | 左对齐的元素块 | 上限 34rem；整组在空区里居中或留宽左margin |
| `frame-onboarding-status` | 一句系统状态 | "已就绪 / 还没有内容"；加载中改用 `frame-onboarding-loading` |
| `frame-onboarding-title` | 正向短句标题 | 无句号；GitLab 上限 5 个实词；不写"欢迎使用"式空话 |
| `frame-onboarding-body` | 说明以后会出现什么、点哪里 | 正文里出现主按钮或文字链接的动词，但自身不装成 CTA |
| `frame-onboarding-actions` | 一个主按钮 + 可选次级文字链接 | 一个 context 只能有一个主按钮；文档链接用 `<a>` 不用按钮 |
| `frame-onboarding-checklist` | 最多三条起步线索（`<ol>`） | 可跳过；不暗示严格先后；不做进度条 |
| `frame-onboarding-step` / `-mark` / `-body` | 单条线索：序号 / 动作 / 一句收益 | 标记只占位，不是必做步骤的状态机 |
| `frame-onboarding-empty` | 空搜索 / 空筛选结果 | 替换原列表与表头；无 CTA；文案回显查询或筛选条件 |
| `frame-onboarding-inline` | 小卡片 / 侧栏里的局部空态 | 内容左对齐；空间不足时去掉插画只留文字 |
| `frame-onboarding-error` | 权限、配置或系统错误 | 普通语言说明原因 + 恢复入口，不写错误码；`role="alert"` |
| `frame-onboarding-loading` / `-skeleton` | 正在取数 | 用骨架条 + `aria-busy="true"`；绝不显示"No records" |
| `frame-onboarding-state-grid` | 并列的空 / 错 / 加载示例区 | 仅用于规范展示；真实页面同一时刻只出现一种状态 |

空态与错误态都**替换**原本的内容区，不在原表格下方补一句提示。首次使用没有数据时给起点动作；
搜索后没有结果时按 GitLab 去掉 CTA；权限或配置问题用 `frame-onboarding-error` 给具体恢复路径；
加载中用 `frame-onboarding-loading`，完成后才判定是否真的为空。

## 与风格的咬合

适合 `register: tool` / `professional`，family 偏 companion、enterprise-data、codex-workbench 一类
有明确主按钮与次级链接视觉差的风格（本样张用 `neumorphism`：光源固定左上、凸起/凹陷双向阴影、
主分隔只有 shadow，与"留白分组 + 材质承载面"最贴合）。
强装饰海报、纯作品墙风格会打架：它们把插画当主角，而这里插画必须退到配角；
没有主 / 次按钮色差的极简风格也会让"一个起步动作"消失在文字里。

结构层会覆盖风格 token，页面侧必须显式钉回：

- `.frame-onboarding-title` 的结构层用了 `clamp()` 大字号，页面侧要重设为所选风格的 `--*-text-display`
  或 `--*-text-heading`，不要保留裸 `clamp()`；`.frame-onboarding-status` / `-body` 的 `font-size`
  同样用风格 token 重设。
- `.frame-onboarding-skeleton` 用 `currentColor` + `opacity` 画骨架条；页面侧把 `color` 钉到
  `--*-ink-faint`，不要写裸灰值。插画的 `fill` / `stroke` 一律走风格 token。
- 第 4 层：样张的插画盘用 `--ne-e2`（右下暗影 + 左上高光），起步线索面板用 `--ne-e3` 凹槽，
  光源固定 top-left；主按钮 hover 从 `e1` 升到 `e2`、active 切成 `e3`，所有阴影都有偏移。
  文字段之间不靠阴影分行，只靠留白。
- 第 5 层：插画是主题专属的非交互 SVG（本例是"空工作区里的一张待建项目卡"），不是通用云朵 / 放大镜贴图；
  正文与按钮始终是真实 HTML。素材未加载时底色 + 标题 + 动作仍完整可用。
- 第 3 层：主按钮补 `default / hover / focus-visible / active / disabled`；次级"查看示例"是文字链接，
  带可见焦点环；三条起步线索不是按钮，不冒充可点对象。

## 禁用项

- 加载中或查询尚未结束就显示"暂无数据 / No records"：用户会以为系统坏了并反复刷新，
  NN/g 明确指出这会损害信任；加载中用 `frame-onboarding-loading`，完成后才判空。
- 筛选无结果时塞进"新建 / 导入 / 联系管理员"三个按钮：Carbon 要求一个空态只讲一个重点，
  GitLab 规定空搜索结果无 CTA；多按钮会让用户选错路径，也掩盖"清除筛选"这个真正需要的动作。
- 权限不足、系统故障、配置缺失：这些是错误管理，不是首次使用；塞进正向起步清单会让用户误以为是自己没操作，
  找不到恢复入口，应按 `frame-onboarding-error` 写清原因与下一步。
- 一屏同时出现多个空卡片 / 空图表的仪表盘：每个都放居中插画与按钮会互相抢注意力，
  Carbon 明确说多个空态应改用纯文字与 tertiary 按钮；改用 `data-shell` 或 `frame-onboarding-inline`。
- 用 5–12 步强制教程挡住第一次操作：NN/g 指出初始使用时的强制教程记忆效果差，
  用户会一路跳过 product tour；把教育内容压成三条可跳过的起步线索或直接给 starter content。
