---
name: 对话流型
slug: conversation-stream
version: 1
status: beta
density: medium
register: tool
frame: [frame-conversation, frame-conversation-shell, frame-conversation-head, frame-conversation-day, frame-conversation-turn, frame-conversation-turn--user, frame-conversation-turn--assistant, frame-conversation-bubble, frame-conversation-answer, frame-conversation-meta, frame-conversation-actions, frame-conversation-rail, frame-conversation-composer, frame-conversation-empty, frame-conversation-error]
sample: ../preview/conversation-stream.html
---

# 对话流型 · conversation-stream

## 适用任务

IM 会话、Agent 对话、评论串、客服工单往来。用户来这里是"读一段往来，然后接一句"，
不是看一批独立作品，也不是扫一张表。信息单位是**一轮**（用户发起 + 对方回应），
不是一条孤立消息；因此骨架必须让"谁是发起方"一眼可辨，又不能让气泡把正文切碎。

调研依据（显式，ChatGPT iOS 设计拆解，`references/chatgpt-ios` 来源卡的原始文档）：
"Assistant Message (no bubble) — plain markdown-rendered content flowing inline"；
"User Message Bubble — align: right (trailing)"。两侧形态不同、但都不做卡片墙，
这是该职责与 `gallery-matrix` / `data-shell` 的根本分界。

## 主角与视线

唯一主角是**流底部的最新一轮回应**（助手 / 对方那条），不是顶部标题。
视线路径：顶栏（模型 / 会话名）→ 自上而下扫历史 → 停在最底部一轮 → 输入区。
第一眼若为空会话，落在略低于屏幕中心的输入区与一句问候。

调研依据（显式）：来源原文 "Centered at rest: on an empty new chat, the compose field sits
slightly below center with a small model-name + greeting"；"Minimal chrome: only the model chip
at top, the send button at bottom-right, and the sidebar when open"。

调研依据（推断）：把"最新一轮"而非"第一条"设为主角，是时间序列阅读的必然——底部才是当前。
来源只给了 chrome 极简与空态中心化，没有直接写"主角是谁"；这是本骨架的决定。

## 网格与密度

密度 `medium`：有稳定的阅读节奏，但没有表格的逐行密度，也没有叙事页的大片留白。

来源显式值（ChatGPT iOS DESIGN.md，经 `references/chatgpt-ios` 收录，本轮重新取原文核对）：

- 4pt base，间距阶 `4/8/12/16/20/24/32/40/56/72`；**轮次间距 16pt**。
- 用户气泡 `max-width: 80%` of container、靠右；助手**无气泡**、`full-width`、靠左、`line-height 1.5`。
- iPhone 通栏 + 16pt 横向 inset、输入区 dock 底部带 safe-area；iPad 分屏
  `sidebar 260pt + chat 居中 max 780pt`（横屏）/ `680pt`（竖屏）。
- 气泡圆角 18pt 三角 + 4pt 指向角；发送钮 32pt 圆、按下 `scale .94`、空输入禁用灰、
  生成中换成停止方块；输入区 min 48pt / max 144pt（约 6 行）。
- 会话项 40pt 高、12pt 左右 padding，按 `Today / Yesterday / Previous 7 Days / Previous 30 Days` 分组。
- 设备显式：iPhone SE 375pt 输入区 max 90%；Pro Max 430pt 气泡 max 70%；iPad 768 / 1024pt+。
- 动态字体：正文随系统放大，模型 chip / 会话标题 / 时间戳**固定**。

本骨架落值：

- `.frame-conversation` 上限 `74rem`；`.frame-conversation-shell` 为
  `minmax(13rem, 16.25rem)` 侧栏 + `minmax(0, 1fr)` 主列——`16.25rem = 260pt @ 16px`，
  取来源的 iPad 侧栏宽。gap `clamp(1.5rem, 5vw, 4rem)`。
- `.frame-conversation-stream` 纵向 `gap: 1rem`，即来源显式 16pt。
  用户轮 `justify-items: end` + 气泡 `max-width: 80%`；助手轮 `justify-items: start`
  + `.frame-conversation-answer { width: 100% }`，**不套任何容器**。
- 推断：桌面（≥64rem）沿用 iPad 的 260pt 侧栏比例——来源只给 iPad，桌面是外推。
  侧栏放左、主列放右，来源说 "sidebar slides in / split-view sidebar + chat" 但没指定左右，
  这里取多数 IM 惯例。
- 移动端气泡宽度本骨架合并成 88%（64rem 下）与 92%（48rem 下）两档；
  来源分别给 SE 90% / Pro Max 70%。合并是为了少一档，是取舍不是照抄。
- 响应式降级：64rem 以下侧栏移到主列下方（`order: 2`）、改横向 3 列；
  48rem 以下 2 列、气泡放到 92%。768 / 1024pt 是来源显式设备断点，
  64rem / 48rem 是等价换算。
- **主分隔手段只有轮次间留白**：轮次之间不画线、不加卡片边框。顶栏 / 侧栏 / 输入区的
  1px 线与日期刻度是功能边界，不参与"分行"（见 `LAYERS.md` 第 4 层）。

## 挂载点

| 结构类 | 挂什么 | 状态要求 |
|---|---|---|
| `frame-conversation` | 整页容器，限宽 74rem | — |
| `frame-conversation-shell` | 侧栏 + 主列两栏 | — |
| `frame-conversation-rail` | 会话历史，按日期分组 | 当前会话 `aria-current`；项 hover 才出更多操作 |
| `frame-conversation-head` | 会话名 + 模型 chip + 动作 | chip 的展开态用所选风格的浮层类 |
| `frame-conversation-stream` | 消息流本体，纵向滚动 | 轮次间只留白，不画线 |
| `frame-conversation-day` | 日期刻度 | 跨时间标记，不是分隔符 |
| `frame-conversation-turn--user` / `--assistant` | 一轮的两端 | 用户靠右带气泡，助手靠左无容器 |
| `frame-conversation-bubble` | 用户说的话 | `max-width: 80%`；指向角朝用户侧 |
| `frame-conversation-answer` | 助手正文 | 无气泡；末尾操作行 hover / tap 才显 |
| `frame-conversation-meta` | 时间戳 / 送达状态 | 时间戳固定字号，不随正文缩放 |
| `frame-conversation-actions` | 复制 / 重试 / 反馈 | 桌面 hover 显、移动 tap 显 |
| `frame-conversation-composer` | 底部输入区 | 发送钮空输入禁用；生成中换停止 |
| `frame-conversation-empty` | 空会话 | 输入区略低于中心 + 一句问候，复用同一 composer |
| `frame-conversation-error` | 单轮失败 | 挂在失败那一轮下方，不新起一屏 |

错误态与空态都不新开页面：某轮发送失败就地把 `frame-conversation-error` 挂在该轮下方并保留
重试入口；空态复用同一个 composer，只把消息流换成 `frame-conversation-empty`。
这样用户在两种状态下都不需要重新定位。

## 与风格的咬合

适合 `register: tool` / `professional`，family 偏 quiet-dark、codex-workbench 一类克制的会话风格
（本样例用 `quiet-dark`）。强装饰海报、作品墙、数据仪表会打架：那些靠边框和色块分层，
这里主角是文字流，装饰会压过正文。

结构层会覆盖风格 token，页面侧必须显式钉回：

- `.frame-conversation-day` / `.frame-conversation-meta` 自带 `opacity: .72 / .64`，
  叠在 `ink-tertiary` 上会二次削弱；页面侧钉回 `opacity: 1`，颜色用 `ink-tertiary` 级 token。
- `.frame-conversation-rail .frame-muted` 自带 `font-size: .75rem`；
  页面侧用该风格的 `--*-text-xs` 重设，不写裸字号。
- 助手正文**不得**套 `ds-card` / `ds-panel`；来源明确 "no bubble, no box"。
  用户气泡背景用 `surface-raised`，不用 primary——强调色只留给发送与焦点。
- 第 4 层：`quiet-dark` 的 `lightSource: top-left`。本骨架只在模型选择弹层用
  `--qd-shadow-pop`（`0 8px 24px`，带方向偏移），输入区顶边用 1px inset 高光；
  不给气泡加投影，否则一轮轮会浮起来抢走最新一轮。主分隔 = 留白；顶栏 / 侧栏 /
  输入区细线是功能边界，不参与分行。
- 第 5 层：会话是文字流，不放装饰插画。头像用 `ds-avatar` 单字，不用生图；
  错误态用一行文字 + 重试，不放廉价占位图。来源写的是 "optional 24pt avatar"，
  本样例用 32pt 的 `ds-avatar` token 基准，是取舍。
- 第 3 层：发送钮补齐 `default / hover / focus-visible / active / disabled`；
  生成中换成停止方块；模型 chip 用风格浮层类的 `open` 展开态。

## 禁用项

- 作品集、图库、摄影展陈：左右气泡会把图片撕成对话，用户找不到"看一批、挑一个"的路径。
  改用 `gallery-matrix`。
- 长文阅读、文档、规范手册：逐轮留白会把连续段落切成碎片，目录定位失效。
  改用 `docs-three-column` 或 `editorial-lede`。
- 一屏扫完上百行的报表 / 告警：对话是时间序列，没法按列排序筛选，最新一轮主角会把异常行
  压进历史里。改用 `data-shell`。
- 表单 / 向导类需要一次填完的流程：dock 在底部的输入区会诱导逐条提交，
  用户丢失"一屏看完全部字段"的全局。改用 `split-manifesto` 或 `workbench-rail`。
