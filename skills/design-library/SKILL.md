---
name: design-library
description: 个人设计风格库与界面落地工作流。需要为网页、控制台、桌面应用、文档或生图选择视觉风格，比较现有风格，设计或重设计页面，审计风格一致性，或把新设计收进风格库时使用。把风格选择、token、实现骨架、预览、产物检查和扩展流程收在一个入口里。
metadata:
  version: 2.2.0
---

# Design Library

这是一个**可执行**的设计风格库，不是灵感清单。

每个风格同时提供：

- `DESIGN.md`：选择条件、设计理由、布局骨架、克制清单和已知缺口
- `tokens.css`：可直接引入的 CSS token 与基础组件
- `prompt.md`：同一视觉语言的生图模板
- 自动生成的预览、索引和目录数据

**一张页面由六层构成**——基础变量、排版、组件、材质体积、标识图像、动效交互。
前两层本库原本就扎实，后四层是审美与完成度的来源，已全部写进
[`LAYERS.md`](LAYERS.md) 的必填契约。设计或验收任何页面前，先读它。

**风格只回答"长什么样"，不回答"信息怎么站队"。** 后者由
[`compositions/`](compositions/INDEX.md) 承担：7 个与风格正交的构图骨架，
每个锚定真实结构类、写清主角与视线、密度、挂载点和禁用项。
选页面时**先选骨架，再选风格**；反过来会让骨架迁就配色。

库是**契约路线**：固化风格 + lint 硬校验，保证跨页面跨会话不走样。
它不负责"从 0 到 1 找方向"，也不负责"这张页面成不成立"。这两端分别由
[`docs/EXPLORING.md`](docs/EXPLORING.md) 的发散和 [`docs/REVIEW.md`](docs/REVIEW.md) 的
独立截图评审补上。三者是同一条流水线的上下游，不是三选一。

每个风格还声明 `family`、`tier` 和 `sourceRefs`：

- `tier: core`：独立承担一种页面职责，默认优先推荐
- `tier: variant`：核心风格的明暗、材料或密度变体，完整保留但不是第一入口
- `tier: technique`：可复用技法，通常与某个核心风格或组件搭配

**三类都保留。** 分层只影响推荐顺序，不删除风格。

**当前有哪些风格，一律读 [`styles/INDEX.md`](styles/INDEX.md)。不要背名字，也不要从 README 猜。**

---

## The Floor

以下规则永不豁免。违反任意一条，结果不能算完成。

1. 颜色和字体只来自所选风格的 `tokens.css`，产物里不写裸色值或裸 `font-family`。
2. 深色底不用大面积纯黑，浅色底不用大面积纯白；背景向主色偏一档。
3. 不用紫到蓝、紫到粉的渐变，不用 `background-clip: text`。
4. 标题前不放只负责宣布“下面是内容”的装饰小字。
5. 字号、圆角、间距只用 token 阶；要新值，先补 token。
6. 中文正文行高不低于 1.7。界面类可以按该风格声明的行高执行，但不得低于 1.5。
7. 中西文之间留四分之一个空格：`12 个文件`、`用 SF Pro`。
8. 深色正文比浅色少 50 字重，除非风格文档给出了实测理由。
9. 一个页面只使用一种风格，不混用两套硬约束。
10. 每个交互元素都有可见的 `:focus-visible`；动效有 reduced-motion 降级。
11. 交付前运行 `designlib check`；没运行就不能声称通过。
12. 新风格必须四件齐全：`DESIGN.md`、`tokens.css`、`prompt.md`、完整选择字段。
13. **不许只落第 1、2 层就交货**：`tokens.css` 当前主要覆盖色板与字号，实现页面时必须把所选风格 `DESIGN.md` 中的第 3 层（组件 `default / hover / focus-visible / active / disabled` 态与浮层 `open` 态）、第 4 层（固定光源、`e1/e2/e3` 阴影阶梯、`topHighlight` 顶高光）、第 5 层（标识/图标/图像融合）与第 6 层（缓动曲线、展开过渡）真实落进页面样式，否则视为“整齐但廉价”的半成品。

---

## 六个动作

### explore（方向未定时先走）

现有风格都不合适、或想试库外方向时才用。变化源必须来自模型之外：

```bash
python3 scripts/explore.py --task "独立开发者的作品集首页"
```

它输出结构不同的候选方向，**不实现页面**。选中的方向仍要填满六层字段、过 lint、
过 `principles.md` §11 自查才配沉淀。种子是一次性燃料，不进 `DESIGN.md`。
完整边界见 [`docs/EXPLORING.md`](docs/EXPLORING.md)。

### select

先描述**用户要完成什么**，不要从“想换个感觉”开始。

**第一步先定骨架**：读 [`compositions/INDEX.md`](compositions/INDEX.md) 的对照表，
按用户要完成的动作选一个骨架，再读该骨架文件的「主角与视线」「网格与密度」「禁用项」。
骨架决定了谁先被看到、占多大，这部分不能靠风格 token 补。

**第二步再定风格**：

```bash
python3 scripts/designlib.py recommend "内部 Agent 控制台，任务运行状态和待确认操作"
```

它会按场景、职守、明暗、密度和排除条件排序，并说明为什么推荐。然后只读：

1. `styles/<slug>/DESIGN.md`
2. `styles/<slug>/tokens.css`

不要同时读多套风格；读多了会互相污染。
密度要与骨架对齐：`sparse` 骨架别配 `dense` 风格，冲突时以骨架为准。

想先只看主入口：

```bash
python3 scripts/designlib.py list --tier core
```

### apply

```html
<link rel="stylesheet" href="styles/<slug>/tokens.css">
<div class="ds-<slug>"> … </div>
```

结构按所选骨架的 `frame-*` 类搭，视觉一律走所选风格的 token。骨架文件里已经写死
「唯一主角是谁、视线从哪到哪、每块挂什么组件」，不要临场另发明布局。
配色、字族、圆角、材质从 `DESIGN.md` 的硬约束推导，不从别的风格借用。

**落地六层硬约束（防“只套色板”退化成 Demo）**：
- 读取 `LAYERS.md` 与该风格 `DESIGN.md` 的 `elevation` / `media` / `motion` 三段（它们往往尚未全部写进 `tokens.css`）；
- **第 3 层组件**：交互控件补齐 `active` 按压态、浮层/菜单补齐 `open` 展开态，不用生硬的原生 `<select>` 与瞬间闪现的 `hidden` 弹窗；
- **第 4 层材质体积**：按 `lightSource` 落齐 `e1/e2/e3` 阴影阶梯与 `topHighlight`（深色模式靠明度递增 + 内描边，浅色模式靠有偏移投影），主分隔手段只选一个；
- **第 5 层标识图像**：建立清晰视觉锚点（字标/图标/来源徽标）与图片融合处理，过删除测试；
- **第 6 层动效交互**：套用风格声明的 `easing`、`durationFast/Base` 与 `openTransition`，并附 `prefers-reduced-motion` 降级。

### audit

只读对照所选风格与 `LAYERS.md`，检查五件事：

1. 是否仍只有一个主问题、一个主行动
2. 颜色、字体、间距、圆角是否全部走 token
3. 交互状态（含 `active` 按压态、浮层 `open` 态）、键盘焦点、空态、错误态是否完整
4. 第 4–6 层（`elevation` 阴影阶梯与顶高光、`media` 视觉锚点与图像融合、`motion` 曲线与展开过渡）是否真实落地，而非停留在第 1–2 层扁平色块
5. 是否踩中了该风格 `DESIGN.md` 的 `Don't` 和 `Known Gaps`

报告问题，不擅自改代码，除非用户同时要求修复。

### review（实现之后、交付之前）

`designlib check` 证明的是字段齐全，不是设计成立。渲染真实截图，交给**新上下文**
按 [`docs/REVIEW.md`](docs/REVIEW.md) 评 1–2 轮：只给截图和 brief，不给代码、历史意见
或目标分数；量表就是六层合格线 + §11.2 十二条一眼假 + Specificity + §12 光源判据。
审美评价与功能验证分开报告，评分只作内部收敛信号，不进 lint、不作上线门槛。

### collect

只有“新场景必须违反现有风格的硬约束”时才新增风格。只是换颜色、换字号或想试试新感觉，应修改现有风格。

```bash
python3 scripts/designlib.py new <slug> "<中文名>"
```

然后填写三个文件，再运行：

```bash
python3 scripts/designlib.py build
python3 scripts/designlib.py check
```

---

## 日常命令

```bash
python3 scripts/designlib.py list
python3 scripts/designlib.py show <slug>
python3 scripts/designlib.py recommend "<页面任务>"
python3 scripts/designlib.py build
python3 scripts/designlib.py check
python3 scripts/designlib.py new <slug> "<中文名>"
python3 scripts/explore.py --task "<页面任务>"
```

- `list`：紧凑列出全部风格
- `show`：输出一个风格的给 Agent 用的最小读数路径
- `recommend`：按任务描述排序并给出理由
- `build`：重建索引、目录数据和预览页
- `check`：生成检查、文档 lint、链接检查和目录自洽检查
- `new`：创建风格骨架

所有命令都保留全部风格；`--tier` 只用于缩小浏览范围。

浏览器目录直接打开 [`catalog/index.html`](catalog/index.html)。支持搜索任务、按职守/明暗/密度筛选、并排比较和复制接入代码。

---

## 使用顺序（页面设计实现 SOP：先拉上限，再保下限）

> **核心原则**：先定第一眼主角与外部标杆、先看粗胚比例和呼吸感，最后才跑红线安检。不要一上来被防错条文绑住手脚、做出“合规但平庸”的模板。

1. **定“第一眼主角”、外部标杆与独到性锚点（拉上限）**：
   先说清用户打开页面第一眼必须被什么镇住（例如摄影集就是大图、运维台就是活的排查轨迹），锚定 1 个同类优秀页面的排版气质，并明确写下 **1 个专门属于当前主题、别人抄不走的视觉/交互记忆点（Signature）**；若现有骨架都不贴合，优先运行 `explore.py` 或按任务重定主视觉占比，**不硬套不合身的 `frame-*` 骨架**。
2. **先搭粗胚看比例与呼吸感（白盒布局）**：
   先摆主视觉、标题、留白的位置和面积占比（确认主次和留白是否舒展），不急着堆组件细节；比例不对直接重摆。
3. **再选风格、充实内容血肉并落齐六层质感**：
   运行 `recommend` 或读 `styles/INDEX.md`（确认不在 `avoid` 场景），只读首选风格的 `DESIGN.md` 与 `tokens.css`；**严禁只抄 `tokens.css` 的第 1、2 层**，必须对照 `LAYERS.md` 与 `DESIGN.md` 落齐第 3–6 层。**同时拒绝概念空壳与两行占位假字**：样例必须具备真实领域密度（如真实日志流、瀑布流/波形或完整展签），工具与数据界面要用有明确语义的多色阶拉开节奏，不把“克制”理解成“单色干瘪”。
4. **独立截图评审与红线安检（保下限，不可跳过）**：
   实现后**必须真实打开渲染页面截图**，按 `docs/REVIEW.md` 做独立评审（对照六层合格线按 1–3 个主要问题收敛，未看真实截图禁止交付），最后用 `The Floor` 和 `designlib check` 做兜底安检；交付时分开报告审美评价与功能验证。

全都排除了，说明这里需要新风格或需要先走 `explore`，不是硬套。

---

## 按需加载

| 遇到什么 | 读什么 |
|---|---|
| 现有风格都不合适 / 想试库外方向 | `docs/EXPLORING.md` + 运行 `scripts/explore.py` |
| 要判断"这张页面成不成立" | `docs/REVIEW.md` |
| **不知道信息怎么排 / 谁先被看到** | `compositions/INDEX.md` + 所选骨架文件 |
| 不知道该选哪个风格 | `styles/INDEX.md` 或运行 `recommend` |
| 要做 UI / 重设计 | 骨架文件 + 所选风格 `DESIGN.md` + `tokens.css` |
| 中文排版出问题 | `principles.md` §6 + 风格里的 `Chinese Typography` |
| 页面有 AI 味儿 | `principles.md` §11 |
| 想新增风格 | `principles.md` §8 + `docs/ADDING-A-STYLE.md` |
| 收集外部参考 | `references/README.md` |
| 要生图 | 所选风格 `prompt.md` + `prompts/negative.md` |
| 要审计实现 | 所选风格的克制清单、Don't、Known Gaps |

---

## 不该做

- 不要为了“换个感觉”新开风格。
- 不要用生图代替真实 UI 效果图；模型不懂精确圆角、行高和细边框。
- 不要为了让检查变绿而隐藏问题；lint 是下限，不是设计目标。
- 不要把主观评分（如 9/10）写进 lint、build 或验收门槛；它只是同一评审下的相对信号。
- 不要把随机种子写进 `DESIGN.md` front matter，也不要把发散产物直接塞进 `styles/`。
- 不要拿 SSoT 论文给"随机串能出好设计"背书；它只验证输出多样性，没验证审美。
- 不要复制旧 `style-library` 或 `ui-styles` 的规则到新地方；本目录是唯一正本。
