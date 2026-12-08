#!/usr/bin/env python3
"""真实数据压力测试 —— 用假数据把页面逼到边界，看它会不会崩。

为什么需要：slop.py / consistency.py / overflow.mjs 量的都是页面**现在的样子**。
而 AI 生成的页面最常见的死法是：Demo 数据好看，一上真数据就崩 —— 长标题撑破、缺图留白、
列表为空时塌成一团、超长数字把表格挤歪。这些在原始页面上一个都测不出来。

这个脚本把页面复制成几个变体，每个变体只改数据不改结构，然后交给 overflow.mjs 量：

    long-text   标题和段落拉长到 3 倍
    long-token  塞一个 60 字符不换行的长串（查 overflow-wrap）
    broken-img  所有 <img> 指向不存在的文件
    empty-list  清空 <ul>/<ol>/<tbody> 的内容

变体写在原页面旁边（`.stress-<kind>.html`），跑完就删 —— 相对路径的 CSS 才能继续生效。

**能力边界**：这个脚本只抓「撑破」这一类失败，因为它把变体交给 overflow.mjs 量横向溢出。
缺图留白、空列表塌成一团、加载态错位这些**视觉**问题它抓不到 —— 那要靠 docs/REVIEW.md 的
独立截图评审。别把它当成"五态都验过了"。

用法：
    python3 scripts/stress.py preview/quiet-dark.html
    python3 scripts/stress.py showcase/*.html --quiet
    python3 scripts/stress.py page.html --kinds long-text,empty-list
"""

from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

ALL_KINDS = ("long-text", "long-token", "broken-img", "empty-list")
LONG_TOKEN = "Supercalifragilisticexpialidocious_" + "x" * 40

HEADING_RE = re.compile(r"(<h[1-3]\b[^>]*>)(.*?)(</h[1-3]>)", re.S | re.I)
PARA_RE = re.compile(r"(<p\b[^>]*>)(.*?)(</p>)", re.S | re.I)
IMG_SRC_RE = re.compile(r"(<img\b[^>]*?\bsrc=)([\"'])([^\"']*)\2", re.I)
LIST_RE = re.compile(r"(<(?:ul|ol)\b[^>]*>)(.*?)(</(?:ul|ol)>)", re.S | re.I)
TBODY_RE = re.compile(r"(<tbody\b[^>]*>)(.*?)(</tbody>)", re.S | re.I)


def strip_tags(html):
    return re.sub(r"<[^>]+>", "", html).strip()


def long_text(html):
    def grow(m):
        inner = m.group(2)
        text = strip_tags(inner)
        if not text:
            return m.group(0)
        # 短标题（三个字的中文很常见）也要拉到够长，否则测不出问题
        filler = text
        while len(filler) < 40:
            filler += " " + text
        return m.group(1) + inner + " " + filler + m.group(3)
    out = HEADING_RE.sub(grow, html)
    return PARA_RE.sub(grow, out, count=6)


def long_token(html):
    def inject(m):
        inner = m.group(2)
        if not strip_tags(inner):
            return m.group(0)
        return m.group(1) + inner + " " + LONG_TOKEN + m.group(3)
    out = HEADING_RE.sub(inject, html, count=2)
    return PARA_RE.sub(inject, out, count=2)


def broken_img(html):
    return IMG_SRC_RE.sub(lambda m: f'{m.group(1)}{m.group(2)}__stress_missing__.png{m.group(2)}', html)


def empty_list(html):
    out = LIST_RE.sub(lambda m: m.group(1) + m.group(3), html)
    return TBODY_RE.sub(lambda m: m.group(1) + m.group(3), out)


TRANSFORMS = {
    "long-text": long_text,
    "long-token": long_token,
    "broken-img": broken_img,
    "empty-list": empty_list,
}


def main(argv):
    quiet = "--quiet" in argv
    kinds = ALL_KINDS
    for i, a in enumerate(argv):
        if a == "--kinds" and i + 1 < len(argv):
            kinds = tuple(k for k in argv[i + 1].split(",") if k in TRANSFORMS)
    skip = set()
    for i, a in enumerate(argv):
        if a in ("--kinds",):
            skip.update({i, i + 1})
    files = [Path(a) for i, a in enumerate(argv) if i and i not in skip and not a.startswith("-")]
    if not files:
        print("用法: python3 scripts/stress.py <html...> [--quiet] [--kinds long-text,empty-list]")
        return 2

    created = []
    failed = 0
    try:
        for path in files:
            if not path.exists():
                print(f"跳过（不存在）: {path}")
                continue
            html = path.read_text(encoding="utf-8", errors="replace")
            variants = []
            for kind in kinds:
                changed = TRANSFORMS[kind](html)
                if changed == html:
                    continue          # 这个页面没有可改的东西
                out = path.with_name(f"{path.stem}.stress-{kind}{path.suffix}")
                out.write_text(changed, encoding="utf-8")
                created.append(out)
                variants.append(out)
            if not variants:
                if not quiet:
                    print(f"· {path.name}：没有可压力测试的内容")
                continue
            result = subprocess.run(
                ["node", str(ROOT / "scripts" / "overflow.mjs"), *[str(v) for v in variants], "--quiet"],
                cwd=ROOT, capture_output=True, text=True)
            if result.returncode != 0:
                failed += 1
                print(f"\n✗ {path.name} 在压力数据下崩了：")
                print(result.stdout.strip())
            elif not quiet:
                print(f"✓ {path.name} 撑住了 {len(variants)} 种压力数据（{', '.join(kinds)}）")
    finally:
        for out in created:
            out.unlink(missing_ok=True)

    print(f"\n合计: {failed} 个页面在压力数据下出问题")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
