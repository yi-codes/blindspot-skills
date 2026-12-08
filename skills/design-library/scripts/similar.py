#!/usr/bin/env python3
"""Specificity 的机器代理 —— 查"这套风格是不是另一套的换皮"。

principles.md §11.1 说唯一的真指标是 Specificity：遮住产品名，这份设计还站得住吗？
站得住 = 它不属于任何产品 = 它是模板。这条判据没法直接机器化，但有一个可判的代理：

    一套新风格如果和库里已有的风格共用同一批色值，它多半不是设计，是换皮。

这个脚本做三件事：
    1. 两两比对色板，重合度过高或共享色值过多的报 W。
    2. 主色（primary / accent）撞车的报 W —— 这是最强的换皮信号。
    3. token 里声明绝对黑/白的报 W（§11.2 #8）—— 产物层有 S5 查，声明层原先没人管。

全部是 W/I，不挡交付：撞色可能是继承关系（variant 本来就该像它的 core），
要人来判断。--strict 时 W 升 E。

用法：
    python3 scripts/similar.py
    python3 scripts/similar.py --json
    python3 scripts/similar.py --strict
"""

from __future__ import annotations

import itertools
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STYLES = ROOT / "styles"

sys.path.insert(0, str(Path(__file__).parent))
from _designmd import split_front_matter, parse_tokens, flat_fields  # noqa: E402

# 重合度 = 交集 / 较小色板。0.5 意味着"小的那套有一半以上的色是抄来的"。
OVERLAP_LIMIT = 0.5
# 共享色值绝对数。色板小的时候重合度会虚高，所以再加一道绝对量门槛。
SHARED_LIMIT = 4
# 主色字段：这些键撞车比普通色值撞车严重得多。
PRIMARY_KEYS = ("primary", "accent")
ABSOLUTE = {"#000", "#000000", "#fff", "#ffffff"}
# §11.2 #8 管的是"大面积底色"。`on-primary: #FFFFFF` 是彩色按钮上的反色文字，
# `rule: #000000` 是分隔线 —— 这些用绝对值是正常的，不该按同一条判。
LARGE_AREA_KEYS = ("canvas", "surface", "background", "bg", "page", "base")


def norm_hex(value):
    if not isinstance(value, str):
        return None
    v = value.strip().lower()
    if not v.startswith("#"):
        return None
    body = v[1:]
    if len(body) == 3:
        body = "".join(c * 2 for c in body)
    return body if len(body) == 6 else None


def load_palettes():
    """→ {slug: {"colors": set, "primary": {key: hex}, "family": str, "tier": str}}"""
    out = {}
    for d in sorted(STYLES.iterdir()):
        dm = d / "DESIGN.md"
        if not dm.is_file():
            continue
        text = dm.read_text(encoding="utf-8")
        yaml_text, _ = split_front_matter(text)
        if yaml_text is None:
            continue
        tokens = parse_tokens(yaml_text)
        colors = tokens.get("colors") or {}
        if not isinstance(colors, dict):
            continue
        flat = flat_fields(yaml_text)
        hexes = {h for h in (norm_hex(v) for v in colors.values()) if h}
        primary = {k: norm_hex(colors[k]) for k in PRIMARY_KEYS
                   if k in colors and norm_hex(colors.get(k))}
        out[d.name] = {
            "colors": hexes,
            "primary": primary,
            "family": flat.get("family", ""),
            "tier": flat.get("tier", ""),
            "raw": {k: v for k, v in colors.items() if isinstance(v, str)},
        }
    return out


def analyse(palettes):
    findings = []
    slugs = sorted(palettes)

    for a, b in itertools.combinations(slugs, 2):
        A, B = palettes[a], palettes[b]
        shared = A["colors"] & B["colors"]
        if not shared:
            continue
        smaller = min(len(A["colors"]), len(B["colors"]))
        overlap = len(shared) / smaller if smaller else 0.0
        if overlap >= OVERLAP_LIMIT or len(shared) >= SHARED_LIMIT:
            findings.append(("W", "撞色",
                             f"{a} × {b} 共享 {len(shared)} 个色值（重合度 {overlap:.0%}）："
                             f"{', '.join('#' + s for s in sorted(shared)[:5])}"
                             f"{'…' if len(shared) > 5 else ''} —— 确认是继承关系还是换皮",
                             f"{a} / {b}"))

        for key in PRIMARY_KEYS:
            va, vb = A["primary"].get(key), B["primary"].get(key)
            if va and va == vb:
                findings.append(("W", "主色撞车",
                                 f"{a} 和 {b} 的 `{key}` 是同一个值 #{va} —— "
                                 f"两套风格靠主色区分不了，Specificity 存疑",
                                 f"{a} / {b}"))

    # §11.2 #8：声明层的绝对黑白。产物层有 S5，声明层原先没人查。
    for slug, data in palettes.items():
        big, small = [], []
        for k, v in data["raw"].items():
            if not isinstance(v, str) or v.strip().lower() not in ABSOLUTE:
                continue
            # 键名可能带前缀（light-canvas / dark-surface），所以看每一段而不是只看第一段。
            parts = k.split("-")
            (big if any(p in LARGE_AREA_KEYS for p in parts) else small).append(f"{k}={v}")
        if big:
            findings.append(("W", "绝对黑白",
                             f"{slug} 的大面积底色用了绝对黑/白：{', '.join(big)} —— "
                             f"§11.2 #8 说底色要往主色偏一档；如果是刻意的（瑞士平面、纸本），"
                             f"在 DESIGN.md 的 Known Gaps 里写明理由",
                             slug))
        if small:
            findings.append(("I", "绝对黑白",
                             f"{slug} 在非底色角色上用了绝对黑/白：{', '.join(small)} —— "
                             f"反色文字和分隔线用绝对值是正常的，只是提个醒",
                             slug))

    return findings


def main(argv):
    strict = "--strict" in argv
    as_json = "--json" in argv
    palettes = load_palettes()
    findings = analyse(palettes)
    if strict:
        findings = [("E" if lvl == "W" else lvl, kind, msg, where) for lvl, kind, msg, where in findings]

    overlaps = []
    for a, b in itertools.combinations(sorted(palettes), 2):
        shared = palettes[a]["colors"] & palettes[b]["colors"]
        if shared:
            smaller = min(len(palettes[a]["colors"]), len(palettes[b]["colors"]))
            overlaps.append(len(shared) / smaller if smaller else 0.0)

    if as_json:
        print(json.dumps({
            "styles": len(palettes),
            "pairs_with_overlap": len(overlaps),
            "max_overlap": round(max(overlaps), 3) if overlaps else 0.0,
            "findings": [{"level": l, "kind": k, "message": m, "where": w} for l, k, m, w in findings],
        }, ensure_ascii=False, indent=2))
        return 1 if any(l == "E" for l, _, _, _ in findings) else 0

    print(f"\n风格数 {len(palettes)}，有交集的风格对 {len(overlaps)} / "
          f"{len(palettes) * (len(palettes) - 1) // 2}")
    if overlaps:
        print(f"最高重合度 {max(overlaps):.0%}（阈值 {OVERLAP_LIMIT:.0%}），"
              f"共享色值上限 {SHARED_LIMIT} 个")
    print()
    for level, kind, msg, where in findings:
        color = {"E": "31", "W": "33", "I": "36"}[level]
        print(f"    \033[{color}m{level}\033[0m [{kind}] {msg}")
    if not findings:
        print("    没有撞色。")
    n_w = sum(1 for l, _, _, _ in findings if l == "W")
    n_e = sum(1 for l, _, _, _ in findings if l == "E")
    print(f"\n合计: {n_e} 错误 / {n_w} 警告\n")
    return 1 if n_e else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
