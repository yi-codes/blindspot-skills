#!/usr/bin/env python3
"""跨页面一致性 —— 查 token 纪律和多风格混用。

lint.py 只查单套风格的文档，slop.py 只查单个产物文件。没有任何检查跨文件比对过。
5 个页面用了 3 套圆角、2 套字号阶，机器全绿。

这个脚本对一批页面（一个项目）做四件事：

    W  多风格混用   一个页面引用多套 tokens.css 或多个 ds- 根类。
    W  token 纪律   颜色和字体只来自所选风格的 tokens.css —— 页面自己的 CSS 里出现
                   tokens.css 里没有的字面色值 / font-family。
    W  数值阶       字号、圆角只用 token 阶 —— 页面里写了 tokens.css 数值阶里没有的值。
    I  同一批页面引用了不同的 tokens.css —— 可能是有意的，提个醒。

**默认全部是 W/I，不挡交付。** SKILL.md v3.1 的默认模式是「创作 / 惊艳」，明确允许
跨风格混搭、允许从主题世界观长出自己的配色和结构 —— 那些正是这个脚本会报的东西。
只有「严谨工程模式」才要求锁定单套 tokens.css，那种场景用 `--strict` 把 W 升成 E。

豁免：页面里写 `<!-- consistency-ok: 多风格对照页 -->`，理由照样要具体。

用法：
    python3 scripts/consistency.py preview/*.html
    python3 scripts/consistency.py showcase/ops-ai-console/*.html --quiet
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

LINK_RE = re.compile(r"<link[^>]+href=[\"']([^\"']+\.css)[\"']", re.I)
STYLE_RE = re.compile(r"<style[^>]*>(.*?)</style>", re.S | re.I)
ROOT_CLASS_RE = re.compile(r"class=[\"'][^\"']*\bds-([a-z0-9-]+)\b", re.I)
EXEMPT_RE = re.compile(r"consistency-ok\s*[:：]\s*(.+?)\s*(?:-->|\n|$)", re.I)
VAR_DECL_RE = re.compile(r"(--[\w-]+)\s*:\s*([^;}]+)")
RULE_RE = re.compile(r"([^{}@;]+)\{([^{}]*)\}")
HEX_RE = re.compile(r"#[0-9A-Fa-f]{3,8}\b")
FUNC_COLOR_RE = re.compile(r"\b(?:rgba?|hsla?)\([^)]*\)", re.I)
MIN_REASON = 12
# mask 里的黑色是遮罩约定，不是色值；透明停靠点是渐变结构，不是颜色。
MASK_PROPS = ("mask", "mask-image", "-webkit-mask", "-webkit-mask-image")
TRANSPARENT_RE = re.compile(r",\s*0\s*\)\s*$|,\s*0?\.0+\s*\)\s*$")


def strip_comments(css):
    return re.sub(r"/\*.*?\*/", lambda m: re.sub(r"[^\n]", " ", m.group()), css, flags=re.S)


def norm_hex(value):
    h = value.strip().lower().lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    return h if len(h) in (6, 8) else None


def token_values(css_text):
    """tokens.css 里所有自定义属性的值，拆成可比的原子。"""
    values = set()
    for _, raw in VAR_DECL_RE.findall(strip_comments(css_text)):
        for part in raw.split(","):
            part = part.strip().lower()
            if part:
                values.add(part)
        for h in HEX_RE.findall(raw):
            n = norm_hex(h)
            if n:
                values.add("#" + n)
    return values


def token_numbers(css_text, prefix):
    """tokens.css 里某类数值阶（圆角 / 字号），返回 px 数值集合。"""
    out = set()
    for name, raw in VAR_DECL_RE.findall(strip_comments(css_text)):
        if prefix not in name:
            continue
        for m in re.finditer(r"(-?[\d.]+)\s*(px|rem)", raw):
            n = float(m.group(1))
            out.add(int(round(n * 16)) if m.group(2) == "rem" else int(round(n)))
    return out


def page_css(path, html):
    """页面自己的 CSS：内联 style + 非 tokens.css 的外链。返回 [(label, text)]。"""
    out = []
    for m in STYLE_RE.finditer(html):
        out.append((path.name, m.group(1)))
    for href in LINK_RE.findall(html):
        if href.startswith("http") or href.endswith("tokens.css"):
            continue
        css_path = (path.parent / href).resolve()
        if css_path.exists():
            try:
                label = str(css_path.relative_to(ROOT))
            except ValueError:
                label = f"{css_path.parent.name}/{css_path.name}"
            out.append((label, css_path.read_text(encoding="utf-8", errors="replace")))
    return out


def known_slugs():
    return {d.name for d in (ROOT / "styles").iterdir() if d.is_dir()}


def analyse_page(path, seen_global=None, strict=False):
    html = path.read_text(encoding="utf-8", errors="replace")
    findings = []
    seen_global = seen_global if seen_global is not None else set()

    exempt = None
    m = EXEMPT_RE.search(html)
    if m and len(m.group(1).strip()) >= MIN_REASON:
        exempt = m.group(1).strip()

    token_files = []
    for href in LINK_RE.findall(html):
        if href.endswith("tokens.css") and not href.startswith("http"):
            p = (path.parent / href).resolve()
            if p.exists():
                token_files.append(p)
    # 只认真正的风格根类。`ds-card` / `ds-tag` 是组件类，不是风格。
    slugs = known_slugs()
    roots = sorted({r for r in ROOT_CLASS_RE.findall(html) if r in slugs})

    # Floor #9：一个页面只使用一种风格
    style_count = max(len(token_files), len(roots))
    if style_count > 1 and not exempt:
        which = [p.parent.name for p in token_files] or roots
        key = ("floor9", tuple(sorted(which)))
        if key not in seen_global:
            seen_global.add(key)
            findings.append(("E" if strict else "W", "多风格混用",
                             f"一个页面混用了 {len(which)} 套风格（{', '.join(which)}）—— "
                             f"创作模式允许混搭，但要么写 `<!-- consistency-ok: 具体理由 -->`，"
                             f"要么确认这是有意的；严谨工程模式（--strict）下这条是 E",
                             path.name))

    if not token_files:
        findings.append(("I", "无 token",
                         "没有引用任何 tokens.css，跳过 token 一致性检查",
                         path.name))
        return findings, [p.parent.name for p in token_files]

    tokens = set()
    radius_scale, size_scale = set(), set()
    for p in token_files:
        text = p.read_text(encoding="utf-8", errors="replace")
        tokens |= token_values(text)
        radius_scale |= token_numbers(text, "radius") | token_numbers(text, "rounded")
        size_scale |= token_numbers(text, "size") | token_numbers(text, "font")

    seen = set()
    for label, css in page_css(path, html):
        for sel, body in RULE_RE.findall(strip_comments(css)):
            sel = sel.strip()
            if not sel or sel.startswith("@"):
                continue
            decls = {}
            for d in body.split(";"):
                if ":" in d:
                    k, v = d.split(":", 1)
                    decls[k.strip().lower()] = v.strip()

            for prop, val in decls.items():
                if prop in MASK_PROPS:
                    continue
                # Floor #1：字面色值必须来自 tokens.css
                for h in HEX_RE.findall(val):
                    n = norm_hex(h)
                    if not n or ("#" + n) in tokens:
                        continue
                    # 外链 CSS 是多个页面共用的，同一条发现只报一次
                    key = ("hex", label, n)
                    if key in seen or key in seen_global:
                        continue
                    seen.add(key)
                    seen_global.add(key)
                    findings.append(("E" if strict else "W", "token 纪律",
                                     f"`{prop}: {val[:36]}` 用了 tokens.css 里没有的色值 #{n}",
                                     f"{label} {sel}"))

                # rgba/hsl 多半是叠层和阴影，判不了，给提示
                for fn in FUNC_COLOR_RE.findall(val):
                    if TRANSPARENT_RE.search(fn):
                        continue
                    if fn.lower() in tokens:
                        continue
                    key = ("fn", label, fn.lower())
                    if key in seen or key in seen_global:
                        continue
                    seen.add(key)
                    seen_global.add(key)
                    findings.append(("I", "token 纪律",
                                     f"`{prop}` 用了 tokens.css 之外的 {fn[:30]} —— "
                                     f"叠层和阴影常用这种写法，确认它是不是该进 token",
                                     f"{label} {sel}"))

                # Floor #1：字体必须来自 tokens.css
                if prop == "font-family":
                    for part in val.split(","):
                        part = part.strip().lower()
                        if part and part not in tokens and not part.startswith("var("):
                            key = ("ff", label, part)
                            if key in seen or key in seen_global:
                                continue
                            seen.add(key)
                            seen_global.add(key)
                            findings.append(("E" if strict else "W", "token 纪律",
                                             f"font-family 里的 `{part}` 不在 tokens.css 里 —— "
                                             f"产物里不写裸 font-family",
                                             f"{label} {sel}"))

                # Floor #5：圆角 / 字号只用 token 阶
                if prop in ("border-radius", "font-size") and "var(" not in val:
                    scale = radius_scale if prop == "border-radius" else size_scale
                    for m2 in re.finditer(r"(-?[\d.]+)\s*(px|rem)", val):
                        n2 = float(m2.group(1))
                        px = int(round(n2 * 16)) if m2.group(2) == "rem" else int(round(n2))
                        if px in scale or px == 0 or not scale:
                            continue
                        key = (prop, label, px)
                        if key in seen or key in seen_global:
                            continue
                        seen.add(key)
                        seen_global.add(key)
                        findings.append(("E" if strict else "W", "数值阶",
                                         f"`{prop}: {px}px` 不在 token 阶里 —— "
                                         f"要新值先补 token",
                                         f"{label} {sel}"))

    return findings, [p.parent.name for p in token_files]


def main(argv):
    quiet = "--quiet" in argv
    strict = "--strict" in argv
    files = [Path(a) for a in argv[1:] if not a.startswith("-")]
    if not files:
        print("用法: python3 scripts/consistency.py <html...> [--quiet] [--strict]")
        print("  --strict  把 W 升成 E，用于严谨工程模式（锁定单套 tokens.css 的场景）")
        return 2

    total = {"E": 0, "W": 0, "I": 0}
    used_styles = {}
    seen_global = set()
    for path in files:
        if not path.exists():
            print(f"跳过（不存在）: {path}")
            continue
        findings, styles = analyse_page(path, seen_global, strict)
        for level, kind, msg, where in findings:
            total[level] += 1
        used_styles[path.name] = styles
        if quiet:
            continue
        errs = [f for f in findings if f[0] == "E"]
        mark = "✗" if errs else "✓"
        print(f"\n{mark} {path.name}   E{len(errs)} "
              f"W{sum(1 for f in findings if f[0] == 'W')} "
              f"I{sum(1 for f in findings if f[0] == 'I')}")
        for level, kind, msg, where in findings:
            color = {"E": "31", "W": "33", "I": "36"}[level]
            print(f"    \033[{color}m{level}\033[0m [{kind}] {msg}   ({where})")

    distinct = sorted({s for styles in used_styles.values() for s in styles})
    if len(distinct) > 1:
        total["I"] += 1
        print(f"\n\033[36mI\033[0m [跨页面] 这批页面引用了 {len(distinct)} 套不同的风格"
              f"（{', '.join(distinct)}）—— 确认这是有意的")

    print(f"\n合计: {total['E']} 错误 / {total['W']} 警告 / {total['I']} 提示")
    return 1 if total["E"] else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
