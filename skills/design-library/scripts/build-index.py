#!/usr/bin/env python3
"""扫描 styles/*/DESIGN.md，生成唯一风格索引。

产物：
    styles/INDEX.md
    styles/index.json

索引是纯生成物。新增或修改风格只改风格目录，然后运行本脚本。
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from _designmd import load_design, split_list  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
STYLES = ROOT / "styles"

FIELDS = [
    ("family", "家族"),
    ("tier", "层级"),
    ("register", "职守"),
    ("surface", "明暗"),
    ("density", "密度"),
    ("cues", "什么时候用"),
    ("avoid", "什么时候别用"),
]

REQUIRED = ("name", "family", "tier", "register", "surface", "density", "cues", "avoid")

REGISTER_ZH = {
    "story": "讲故事",
    "professional": "讲专业",
    "technical": "讲技术",
    "tool": "讲工具",
}
SURFACE_ZH = {"light": "浅色", "dark": "深色", "mixed": "双模"}
DENSITY_ZH = {"tight": "紧", "medium": "中", "roomy": "松"}
TIER_ZH = {"core": "核心", "variant": "变体", "technique": "技法"}

# v3.0：按审美气质光谱组织 33 套风格弹药库，取消“稳重核心优先、个性风格垫底”的层级歧视。
VIBE_GROUPS: tuple[tuple[str, str, str, tuple[str, ...]], ...] = (
    (
        "cinematic",
        "电影沉浸与暗光剧场",
        "强氛围、聚光灯层次、立体质感与夜色仪式感",
        ("nocturne", "deco-ceremony", "tactile-3d", "vaporwave"),
    ),
    (
        "poster",
        "先锋海报与强烈态度",
        "大胆撞色、戏剧排版、几何张力与独立出版气场",
        ("bauhaus", "constructivism", "memphis", "neobrutalist", "riso-zine", "art-nouveau"),
    ),
    (
        "editorial",
        "编辑画廊与纸感叙事",
        "摄影展陈、报刊编排、纸张呼吸感与手绘表达",
        ("gallery-wall", "newsprint-grid", "editorial-serif", "sketch-notes", "academic"),
    ),
    (
        "tactile",
        "工艺拟物与复古未来",
        "物理触感、玻璃折射、晴空光泽、复古桌面与像素玩趣",
        ("frutiger-aero", "os-desktop", "pixel-arcade", "neumorphism", "liquid-glass", "soft-pastel"),
    ),
    (
        "instrument",
        "极客装置与精密图纸",
        "蓝晒图纸、示波终端、高密度信号与精密工程仪器感",
        ("blueprint", "terminal-mono", "signal-console", "incident-room", "developer-docs"),
    ),
    (
        "structured",
        "现代几何与冷静秩序",
        "便当格拼图、原生极简工作台、网格与严谨专业系统（按需可混入高级局部微光）",
        ("bento-grid", "quiet-dark", "codex-workbench", "adaptive-companion", "swiss-grid", "enterprise-data", "civic"),
    ),
)

SLUG_TO_VIBE: dict[str, str] = {
    slug: vibe_id
    for vibe_id, _, _, slugs in VIBE_GROUPS
    for slug in slugs
}


def resolve_vibe(slug: str, family: str, register: str) -> str:
    if slug in SLUG_TO_VIBE:
        return SLUG_TO_VIBE[slug]
    if family in ("ceremonial",):
        return "cinematic"
    if family in ("expressive", "zine"):
        return "poster"
    if family in ("gallery", "editorial", "reading", "illustration"):
        return "editorial"
    if family in ("retro", "companion"):
        return "tactile"
    if family in ("developer", "operations") or register == "technical":
        return "instrument"
    return "structured"


def guess_prefix(style_dir: Path) -> str:
    css = style_dir / "tokens.css"
    if not css.exists():
        return ""
    found = re.findall(r"--([a-z]{2,4})-", css.read_text(encoding="utf-8"))
    if not found:
        return ""
    best = max(set(found), key=found.count)
    return f"--{best}-*"


def guess_class(style_dir: Path, slug: str) -> str:
    css = style_dir / "tokens.css"
    if not css.exists():
        return f"ds-{slug}"
    text = css.read_text(encoding="utf-8")
    match = re.search(r":where\(\.(ds-[\w-]+)(?:\[[^]]+\])?\)", text)
    return match.group(1) if match else f"ds-{slug}"


def collect() -> tuple[list[dict], list[str]]:
    rows, problems = [], []

    for style_dir in sorted(path for path in STYLES.iterdir() if path.is_dir()):
        design = style_dir / "DESIGN.md"
        css = style_dir / "tokens.css"
        prompt = style_dir / "prompt.md"
        if not design.exists():
            problems.append(f"{style_dir.name}: 没有 DESIGN.md")
            continue

        flat, tokens, _ = load_design(design)
        if flat is None:
            problems.append(f"{style_dir.name}: front matter 解析失败")
            continue

        missing = [key for key in REQUIRED if not flat.get(key, "").strip()]
        if missing:
            problems.append(f"{style_dir.name}: 缺少选择字段 {', '.join(missing)}")

        colors = (tokens or {}).get("colors", {})
        accent = (
            colors.get("primary")
            or colors.get("accent")
            or colors.get("main")
            or colors.get("link")
            or colors.get("ink")
        )
        family = flat.get("family", "")
        register = flat.get("register", "")
        rows.append({
            "slug": style_dir.name,
            "name": flat.get("name", style_dir.name),
            "description": flat.get("description", "").strip(),
            "version": flat.get("version", "alpha"),
            "status": flat.get("status", "stable"),
            "previewVariant": flat.get("previewVariant", ""),
            "family": family,
            "tier": flat.get("tier", ""),
            "vibe": resolve_vibe(style_dir.name, family, register),
            "sourceRefs": split_list(flat.get("sourceRefs", "")),
            "register": register,
            "surface": flat.get("surface", ""),
            "density": flat.get("density", ""),
            "cues": split_list(flat.get("cues", "")),
            "avoid": split_list(flat.get("avoid", "")),
            "prefix": guess_prefix(style_dir),
            "className": guess_class(style_dir, style_dir.name),
            "canvas": colors.get("canvas") or colors.get("bg") or colors.get("background") or "",
            "ink": colors.get("ink") or colors.get("text") or "",
            "accent": accent or "",
            "previewUrl": f"preview/{style_dir.name}.html",
            "designPath": f"styles/{style_dir.name}/DESIGN.md",
            "tokensPath": f"styles/{style_dir.name}/tokens.css",
            "promptPath": f"styles/{style_dir.name}/prompt.md",
            "has_prompt": prompt.exists(),
            "has_css": css.exists(),
        })

    return rows, problems


def render_markdown(rows: list[dict], problems: list[str]) -> str:
    by_slug = {row["slug"]: row for row in rows}
    out = [
        "# 风格弹药库索引",
        "",
        "> 这个文件是脚本生成的，不要手改。改风格定义去改 `styles/<slug>/DESIGN.md`。",
        ">",
        "> 重建：`python3 scripts/designlib.py build`",
        "",
        f"当前 **{len(rows)}** 个风格。全部风格平等参与采样与混搭——它们是**质感起跳板和艺术原料**，不是把设计锁死在平庸里的紧箍咒。",
        "",
        "## 按审美气质挑弹药（v3.0 首选入口）",
        "",
        "先定你想要的**视觉世界观与情绪气质**，挑 1 套做基底、或跨组采样质感（例如「冷静秩序基底 + 电影沉浸光源 + 定制艺术背景」）。",
        "",
        "| 审美气质 | 核心调性 | 风格弹药 |",
        "|---|---|---|",
    ]

    for vibe_id, title, subtitle, ordered_slugs in VIBE_GROUPS:
        grouped = [by_slug[s] for s in ordered_slugs if s in by_slug]
        extra = [row for row in rows if row["vibe"] == vibe_id and row["slug"] not in ordered_slugs]
        items = grouped + extra
        if not items:
            continue
        cells = "、".join(f"`{item['slug']}`" for item in items)
        out.append(f"| **{title}** | {subtitle} | {cells} |")

    out.extend([
        "",
        "## 各气质速览（一句话看性格）",
        "",
    ])

    for vibe_id, title, subtitle, ordered_slugs in VIBE_GROUPS:
        grouped = [by_slug[s] for s in ordered_slugs if s in by_slug]
        extra = [row for row in rows if row["vibe"] == vibe_id and row["slug"] not in ordered_slugs]
        items = grouped + extra
        if not items:
            continue
        out.extend([
            f"### {title}",
            "",
            "| 风格 | 明暗 | 画布 | 一句话性格 |",
            "|---|---|---|---|",
        ])
        for row in items:
            summary = row["description"].split("。")[0]
            swatch = f"`{row['canvas']}`" if row["canvas"] else "—"
            out.append(
                f"| **{row['name']}** `{row['slug']}` | {SURFACE_ZH.get(row['surface'], row['surface'] or '—')} | "
                f"{swatch} | {summary}。 |"
            )
        out.append("")

    out.extend([
        "## 完整属性表",
        "",
        "| 风格 | 气质 | 家族 | 职守 | 明暗 | 密度 | 适合场景 | 不适用（严谨模式避坑） | 画布 |",
        "|---|---|---|---|---|---|---|---|---|",
    ])
    vibe_title = {vid: title for vid, title, _, _ in VIBE_GROUPS}
    for row in rows:
        swatch = f"`{row['canvas']}`" if row["canvas"] else "—"
        out.append(
            f"| **{row['name']}** `{row['slug']}` | {vibe_title.get(row['vibe'], row['vibe'])} | "
            f"{row['family']} | "
            f"{REGISTER_ZH.get(row['register'], row['register'] or '—')} | "
            f"{SURFACE_ZH.get(row['surface'], row['surface'] or '—')} | "
            f"{DENSITY_ZH.get(row['density'], row['density'] or '—')} | "
            f"{'、'.join(row['cues']) or '—'} | {'、'.join(row['avoid']) or '—'} | {swatch} |"
        )

    out.extend([
        "",
        "## 用法速查",
        "",
        "```html",
        '<link rel="stylesheet" href="styles/<slug>/tokens.css">',
        '<div class="ds-<slug>">…</div>',
        "```",
        "",
        "常用命令：",
        "",
        "```bash",
        'python3 scripts/designlib.py recommend "<任务与想要的气质>"',
        "python3 scripts/designlib.py show <slug>",
        'python3 scripts/explore.py --task "<页面任务>"',
        "```",
        "",
        "## 关于混搭与排他",
        "",
        "- **创作 / 惊艳模式（默认）**：鼓励取风格的神韵、色阶、材质与生图提示词做起跳板，并结合定制艺术背景、SVG/Canvas 装置与跨风格质感打破平庸。",
        "- **严谨工程模式**：若在做正式政务/金融/高密后台，严格遵守 `avoid` 排他说明与单风格 `tokens.css`。",
        "",
    ])

    if problems:
        out.extend(["## 生成时的问题", ""])
        out.extend(f"- {problem}" for problem in problems)
        out.append("")
    return "\n".join(out)


def main() -> int:
    rows, problems = collect()
    payload = {
        "generatedFrom": "styles/*/DESIGN.md",
        "count": len(rows),
        "styles": rows,
    }
    (STYLES / "index.json").write_text(
        json.dumps(payload, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    (STYLES / "INDEX.md").write_text(render_markdown(rows, problems), encoding="utf-8")

    print(f"已生成 styles/INDEX.md 和 styles/index.json，共 {len(rows)} 个风格。")
    if problems:
        for problem in problems:
            print(f"  ! {problem}")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
