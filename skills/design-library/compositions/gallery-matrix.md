---
name: 作品矩阵型
slug: gallery-matrix
version: 1
status: beta
density: medium
register: story
frame: [frame-nav, frame-gallery, frame-gallery-lead, frame-filterbar, frame-gallery-grid, frame-gallery-card, frame-gallery-meta, frame-gallery-empty]
sample: ../preview/gallery-matrix.html
---

# 作品矩阵型 · gallery-matrix

## 适用任务

作品集索引、设计工作室案例墙、摄影/影像作品列表、策展图库。用户来这里是"看一批作品，挑一个进去"，
不是读完一个完整案例。信息单位是**一件作品**，不是一段文字。

调研依据（显式）：Mobbin Gallery UI 词条把 portfolio 列为画廊的典型用途，同时写明
`Limited content (1-2 items)` 与 `Non-visual content` 都不该用画廊；SiteInspire 的描述是
"a flexible grid layout (typically 3 columns) displays project thumbnails"——缩略图优先，
文字退为元数据。

## 主角与视线

唯一主角是 `frame-gallery-lead` 里的**那张首屏主图**；第二落点是其下 3 列网格第一行的图块。
视线路径：首屏主图 → 筛选条（这一批按什么分类）→ 第一行图 → 图下元数据（标题 / 年份 / 类别）。
H1 只交代"这一批是什么"，最多两行，不解释任何单件作品；任何段落文字都不许排在图块之前。

调研依据（显式）：Awwwards 页面的 hero 是 "full-width photography"，card 是
"Clean image-forward cards with minimal or no visible borders"；SiteInspire 的 card 是
"a large thumbnail image with metadata (title, date, author) cleanly aligned underneath"。
调研依据（推断）：把首屏主图与 H1 左右并置、而非上下堆叠，是本骨架的决策——来源只规定"通栏主视觉"，
未规定它与标题的相对位置；并置让第一眼同时拿到批次说明与作品样貌。

## 网格与密度

密度 `medium`：3 列大图网格，不是 4 列小缩略图墙（那是素材库，属于 dense）。

- 来源显式值：Awwwards 页 `1280 container / 12 columns / 24px gutter / 768 / 1024 breakpoints`；
  SiteInspire 页 `1400 container / 12 columns / 24px gutter / 768 / 1024 breakpoints`，通常 3 列。
  两者都有通栏主视觉。
- 本骨架落值：`.frame-gallery` 上限 `87.5rem`（取 SiteInspire 的 1400px）；6 列底栅，常规卡片
  `span 2` → 每行 3 张；`--wide` 卡 `span 4` → 一行里"一张大图 + 一张小图"并置。这就是 Mobbin
  明说的 quilted："a mix of images with varying sizes... emphasises certain images"。
  `gap: 1.5rem` 对齐来源的 24px gutter。
- 图片比例：主图 16:9、常规 4:3、大图 16:9。来源只给"通栏 / 大缩略图"，没给具体比例，
  这三个值是推断，取常见屏幕与摄影素材比例，避免为凑网格裁掉主体。
- 响应式降级：64rem 以下改 4 列底栅（每行 2 张，wide 仍跨 2）；48rem 以下改 2 列底栅、
  所有卡片跨满宽成单列，主图区改上下堆叠。768/1024 是来源显式断点，64rem 是本骨架推断；
  手机上单列大图比双列小图更能保住"图片优先"。
- 主分隔手段**只有留白**：卡片无边框、无投影，靠 1.5rem 间隙与图块自身分行。
  `frame-filterbar` 的上下双线是筛选条的功能边界，不是页面的主分隔。

## 挂载点

| 结构类 | 挂什么 | 状态要求 |
|---|---|---|
| `frame-gallery` | 整页容器，限宽 87.5rem | — |
| `frame-gallery-lead` | 一句 H1 + 通栏作品图 | 图片有 `alt`；加载失败时由 `alt` 承担说明，不放装饰性占位图 |
| `frame-filterbar` | 类别 / 年份筛选 | 当前项 `aria-current`；筛选条件可移除 |
| `frame-gallery-grid` | 作品网格本体 | — |
| `frame-gallery-card` / `--wide` | 一件作品：图 + 图下元数据 | hover 只升一档明度，不位移、不加阴影 |
| `frame-gallery-meta` | 标题 / 年份 / 类别 | 标题字号必须在页面侧用风格 token 钉回 |
| `frame-gallery-empty` | 空态、无结果态、错误态 | 跨满行；写清"没有匹配作品"并给出清除筛选 / 重试入口 |

错误态不与空态分家：筛选请求失败时复用 `frame-gallery-empty` 同一位置，只换文案与动作，
避免用户在两种"什么都没有"的界面之间重新定位。

## 与风格的咬合

适合 `register: story` / `professional`，family 偏 gallery、editorial、portfolio 一类，
字阶克制、边框极少的风格（本样例用 `gallery-wall`）。强装饰复古、密集仪表盘、拟物高光风格
会与它打架：那些风格靠边框和阴影分层，而这里图块本身就是分隔手段，两套语言会互相抵消。

结构层会覆盖风格 token，页面侧必须显式钉回：

- `.frame-gallery-meta h3` 自带 `font-size: 1rem`，会压过风格字阶；页面侧用
  `var(--ga-text-lg)` 等该风格 token 重设，不写裸字号。
- `.frame-gallery-meta span` 与 `.frame-nav span` 自带 `opacity: .68`，深底上叠加风格 muted
  会二次削弱；页面侧钉回 `opacity: 1`，颜色改用 `ink-muted` 级 token。
- 第 4 层：本骨架是平面展陈，不产生投影与高光，不存在光源歧义。若所用风格定义了 `elevation`，
  只允许 hover 时用 `e1`，且阴影必须带偏移；e2–e4 不进作品墙，否则卡片会浮起来抢图。
- 第 5 层：每张图过删除测试——删掉后用户失去作品样貌，才配占这个格子。本样例的内联 SVG 是统一
  几何语言的"绘画"占位，颜色全走 token；真实项目应替换为 `<img>` 并写清裁切与混色规则。
  文字、标题、分类一律真实 HTML/SVG 之外的文本排版，不让图形画字。

## 禁用项

- 只有 1–2 件作品：3 列网格会留大片空洞，通栏主图又抢走唯一作品。改用 `editorial-lede`
  （Mobbin 显式："Limited content (1-2 items) → Use standalone images or videos instead"）。
- 正文、表格或数据为主：图块加图下元数据会把长文撕成碎片，用户定位不到段落。改用
  `docs-three-column` 或 `data-shell`（Mobbin 显式："Non-visual content → use Tables or Lists"）。
- 需要逐张精细操作（批量编辑、勾选、排序）：网格没有行选择模型，跨格卡片会让操作区漂移，
  键盘焦点顺序也跟着乱。改用 `workbench-rail` 或 `data-shell`。
- 素材比例高度不一致又必须对齐基线：quilted 的强调法会把某些图强制拉成统一比例，
  失去作品原貌。这类素材改用单列叙事骨架，不要硬塞进矩阵。
