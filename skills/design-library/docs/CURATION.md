# 设计库的策展规则

> **v3.0 定位**：库里全部风格平等参与采样与混搭。`tier` 仅作目录结构元数据与历史兼容，**不再把稳重风默认置顶、也不压低个性风格的推荐权重**。

## 审美气质光谱（主浏览入口）

[`../styles/INDEX.md`](../styles/INDEX.md) 默认按六大审美气质分组：

1. **电影沉浸与暗光剧场**（`nocturne`、`deco-ceremony`、`tactile-3d`、`vaporwave`）
2. **先锋海报与强烈态度**（`bauhaus`、`constructivism`、`memphis`、`neobrutalist`、`riso-zine`、`art-nouveau`）
3. **编辑画廊与纸感叙事**（`gallery-wall`、`newsprint-grid`、`editorial-serif`、`sketch-notes`、`academic`）
4. **工艺拟物与复古未来**（`frutiger-aero`、`os-desktop`、`pixel-arcade`、`neumorphism`、`liquid-glass`、`soft-pastel`）
5. **极客装置与精密图纸**（`blueprint`、`terminal-mono`、`signal-console`、`incident-room`、`developer-docs`）
6. **现代几何与冷静秩序**（`bento-grid`、`quiet-dark`、`codex-workbench`、`adaptive-companion`、`swiss-grid`、`enterprise-data`、`civic`）

## 目录元数据层级（`tier`，仅作资产分类）

| 字段值 | 含义 |
|---|---|
| `core` | 独立承担某类标准页面职责的完整基座风格 |
| `variant` | 具鲜明艺术流派、明暗材质或场景个性的特色风格 |
| `technique` | 可跨风格叠加的动效、3D 或材质技法 |

## 新风格入库门槛

一次性创意项目直接落地即可，不必硬塞进 `styles/`。只有当一套视觉语言高度可复用、并满足以下条件时才入库：

1. 有一组可执行 `tokens.css` 与完整六层字段（[`../LAYERS.md`](../LAYERS.md)）。
2. 有对应的生图视觉出口 `prompt.md`。
3. 有明确的世界观气质、可验证的交互与状态。
4. 有清晰的灵感来源与取舍记录（`references/<slug>/NOTES.md`）。

## 开源来源

许可与边界见 [`../references/SOURCES.md`](../references/SOURCES.md)。使用规则：

- 提炼神韵、光影逻辑、比例与可复用数值，不照搬他人品牌标识、授权字体与产品文案。
- 每个来源在 `references/<slug>/NOTES.md` 记录取、弃、待观察。

当前全部风格清单由 [`../styles/INDEX.md`](../styles/INDEX.md) 自动生成。
