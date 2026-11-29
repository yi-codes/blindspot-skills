# Design Library v3.0

一套给 AI 用、也给自己看的**艺术指导与视觉造物引擎**（内置 33 套可执行风格弹药库）。

它不再把 AI 关进“稳重不出错但平庸枯燥”的合规牢笼，而是把 **艺术指导破壁（世界观 / 第一眼奇观 / 多方向碰撞）→ 33 套风格平等采样与混搭 → 定制艺术背景与六层质感落地 → 艺术总监真图盲审** 串成一条拉高审美上限的创作流水线。

## v3.0 核心改变

- **先拉上限，再兜底线**：去掉压在开局的 13 条禁令墙，只留 5 条极简防翻车底线放最后安检。
- **解放 33 套风格弹药库**：取消“稳重 `core` 优先、个性 `variant` 靠边站”的推荐歧视，按六大审美气质光谱平等浏览与混搭。
- **打破死板方框骨架**：`compositions/` 退回严谨模式兜底参考，创作模式下布局从主题世界观自然长出来。
- **扶正视觉造物为一等武器**：鼓励定制 AI 艺术背景、摄影、程序化 SVG/Canvas 互动装置与高级局部彩光交互。
- **艺术总监真图评审**：[`docs/REVIEW.md`](docs/REVIEW.md) 枪毙平庸模板与概念空壳，禁止“靠删成极简白板过关”。

## 快速开始

```bash
# 从 0 到 1 撞出 3 个反差极大的艺术指导方向
python3 scripts/explore.py --task "个人 AI 信息流阅读器"

# 看全部 33 套风格弹药
python3 scripts/designlib.py list

# 按任务与想要的气质找参考原料（平等推荐）
python3 scripts/designlib.py recommend "暗房胶片感 个人摄影作品集"

# 查看某个风格的最小读数路径
python3 scripts/designlib.py show nocturne

# 重建索引、目录与预览
python3 scripts/designlib.py build

# 风格库资产完整自检
python3 scripts/designlib.py check
```

浏览器打开 `catalog/index.html`，可以搜索、筛选、查看 33 套风格的真实渲染并并排比较。

## 目录

```text
design-library/
├── SKILL.md                  # v3.0 艺术指导主入口
├── LAYERS.md                 # 六层质感构成（重点第 3-6 层）
├── principles.md             # 品味、光源、色彩、中文排版与反平庸原则
├── README.md
├── PRODUCT.md
├── DESIGN.md                 # 风格库浏览器自身规范
├── styles/
│   ├── INDEX.md              # 自动生成（按六大审美气质分组）
│   ├── index.json            # 自动生成
│   └── <slug>/
│       ├── DESIGN.md
│       ├── tokens.css
│       └── prompt.md
├── catalog/                  # 离线可搜索、比较的静态目录浏览器
├── preview/                  # 自动生成的单风格样张
├── compositions/             # 严谨模式/B端兜底骨架参考
├── docs/                     # EXPLORING.md / REVIEW.md / CURATION.md / WORKFLOWS.md
├── references/               # 外部设计提炼卡（取与弃）
├── prompts/
└── scripts/                  # designlib.py / explore.py / build-* / lint.py
```

## 沉淀新风格

```bash
python3 scripts/designlib.py new twilight-atelier "暮光画室"
```

填写 `DESIGN.md`、`tokens.css`、`prompt.md` 后运行：

```bash
python3 scripts/designlib.py build
python3 scripts/designlib.py check
```

完整策展规则见 [`docs/CURATION.md`](docs/CURATION.md)，旧入口迁移对照见 [`docs/MIGRATION.md`](docs/MIGRATION.md)。

## 让本地 Agent 用上

从仓库根目录软链安装（保证始终读同一份正本）：

```bash
mkdir -p ~/.gemini/config/skills
ln -sfn "$PWD/skills/design-library" ~/.gemini/config/skills/design-library
```

Codex / Claude Code 同理软链至 `~/.codex/skills/design-library` 或 `~/.claude/skills/design-library`。
