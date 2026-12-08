#!/usr/bin/env python3
"""产物层检查 —— 找 AI 味儿。

和 lint.py 的分工：
    lint.py  查**文档**：DESIGN.md 与 tokens.css 是否自洽、token 引用是否有效、对比度、章节。
    slop.py  查**产物**：真正做出来的 HTML 和它引用的 CSS 里，有没有 principles.md §11 的"一眼假"。

为什么必须分开：
    lint 全绿但产物很丑，是常态。因为 lint 从不读 HTML。

用法：
    python3 scripts/slop.py showcase/*.html
    python3 scripts/slop.py page.html --quiet

检查项（对应 principles.md §11.2 的 6 种廉价套路）：
    S1  渐变文字 / 紫蓝渐变          套路 #1   E
    S8  框架默认色板                  套路 #1   产物 E / token W
    S10 三列等宽的图标卡              套路 #2   I（CSS 判不了格子里装什么）
    S7  氛围光 / 无偏移的发光投影      套路 #5   W
    S9  米色纸 + 衬线 + 陶土红         条件反射配色  W（三条件同时成立才报）

    下面这些不在 6 种套路里，或者最容易被"刻意设计"误伤，所以级别压到提示：
    S2  装饰性 eyebrow               I   署名 / 时间 / 文件名是合法的
    S3  全大写或拉大字距的小标签       I   报刊眉题、相机光圈刻度、终端刻度是点睛之笔
    S4  中点拼三个以上元信息          W
    S5  裸纯黑 / 纯白                W
    S6  等宽字体当戏服                I
    S11 装饰性文字                    I   竖排索引在强化世界观时是高级感，不是 slop
    S12 同一件事说四遍                I   只看得到重复，判不了"是不是同一件事"

累计闸门（--gate N，**默认关闭**）：
    一个文件里命中 ≥N 个**不同**的 S 编号，就升一条 E。
    principles.md §11.2 已经退役"12 条计数法"——它误伤刻意设计。
    计数只适合严谨工程模式的批量产物，所以要显式开启：`--gate 3`。
    闸门按编号去重：同一个 S 编号在文件里出现 10 次也只算 1 条。

豁免 —— 写在触发那一行，理由不少于 24 个字符：
    .label { text-transform: uppercase; }  /* slop-ok S3: 这是终端风格里真实的 ENV 名 */

理由是给自己看的。写不出像样的理由，通常说明它确实不该在那儿。
三个否决条件（principles.md §11.4）：
    1. 短于 24 个字符 —— 说不清就等于没理由。
    2. 是套话 —— "风格需要""为了美观""保留"这类，换到任何一处都成立。
    3. 跟别处一字不差 —— 同一个理由连着用，它就变成你的风格了，应该写进 DESIGN.md。
另外：`/* waive 67 · ... */` 是 principles.md 早先抄 hallmark 的写法，编号体系不一样，
机器不认。写了会被明确报出来，不会静默失效。
"""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

MIN_REASON = 24
# 闸门默认关闭。principles.md §11.2 已经退役"12 条计数法"——它误伤刻意设计。
# 计数只适合严谨工程模式的批量产物，所以要显式 `--gate N` 开启。
DEFAULT_GATE = 0

# 这些编号每个文件只报第一条：报多了没人看，而且判据本身需要人确认。
DEDUPE_PER_FILE = {"S10"}

WAIVER_RE = re.compile(r"slop-ok\s+(S\d+)\s*[:：]\s*([^*]*)")
LEGACY_WAIVER_RE = re.compile(r"\bwaive\s+(\d+)")


# ------------------------------------------------------------------ 豁免理由的三个否决条件

# 换到任何一处都成立的句子，不算理由。
BOILERPLATE = {
    "设计需要", "风格需要", "风格要求", "视觉需要", "视觉要求", "排版需要", "排版要求",
    "这是规范", "符合规范", "符合风格", "符合设计", "按规范", "按设计",
    "故意的", "有意为之", "有意", "刻意", "保留", "需要保留", "特意保留",
    "好看", "更好看", "美观", "为了美观", "合适", "更合适", "没问题", "没有问题",
    "无", "同上", "见上", "略", "默认", "就是这样", "一直如此", "原本如此",
    "统一", "统一风格", "风格统一", "保持一致", "不一致", "不改", "不要改", "不用改",
    "n/a", "na", "ok", "okay", "yes", "no", "tbd", "todo", "待定", "以后再改",
}

# 套话的句式：换掉中间那几个字，句子照样成立。
BOILERPLATE_PATTERNS = [
    r"^因为.{0,8}需要",
    r"^为了.{0,8}(好看|美观|统一|一致|协调|平衡)",
    r"^这是.{0,6}(风格|设计|规范|视觉)(的)?(需要|要求|选择)",
    r"^符合.{0,8}(风格|设计|规范|整体)",
    r"^按.{0,6}(规范|设计|风格|要求)",
    r"^根据.{0,6}(规范|设计|风格|要求)",
    r"^这里.{0,6}(用|使用|采用).{0,6}(是|为了)",
    r"(好看|美观|好看一点|更好看)$",
]

# 理由里最好有一个"证据"：具体标识符、色值、带单位数字，或引号包起来的片段。
# "风格需要"没有证据；"这是终端风格里真实的 ENV 名"有（ENV）。
# 注意：这一条只做提示，不否决 —— 写得好的中文理由常常通篇没有一个 ASCII 标识符
# （"终端风格中的状态标签保留大写作为系统原生命令语法"就是），否决它只会逼人写废话。
EVIDENCE_RE = re.compile(
    r"#[0-9A-Fa-f]{3,8}\b"                     # 色值
    r"|[A-Za-z][\w.-]{1,}"                     # 标识符 / 文件名 / 选择器
    r"|「[^」]+」|“[^”]+”|\"[^\"]+\"|`[^`]+`"   # 引号片段
    r"|\d+(?:\.\d+)?(?:px|rem|em|%|deg|ms|s)\b"  # 带单位的数值
)


def normalize_reason(reason):
    """去掉空白和标点，只留内容，用来判"套话"和"一字不差"。"""
    return re.sub(r"[\s，。、；：,.;:!?！？·\-—_]+", "", reason or "").lower()


def reason_verdict(reason):
    """→ None 表示通过；否则返回否决原因。"""
    text = (reason or "").strip()
    if len(text) < MIN_REASON:
        return f"理由太短（{len(text)}<{MIN_REASON} 字符）"
    norm = normalize_reason(text)
    if norm in BOILERPLATE or norm.rstrip("了的") in BOILERPLATE:
        return "理由是套话 —— 换到任何一处都成立，不算理由"
    for pattern in BOILERPLATE_PATTERNS:
        if re.search(pattern, norm):
            return f"理由是套话（命中句式 `{pattern}`）—— 换掉中间那几个字它照样成立"
    return None


def reason_is_vague(reason):
    """只做提示：理由里没有任何具体指向。"""
    return not EVIDENCE_RE.search(reason or "")


# ------------------------------------------------------------------ 框架默认色板（§11.2 #9）

# Tailwind v3 默认色。彩色档是 AI 最爱直接抄的，判 E；
# 无彩色档单看一个值说明不了问题，同一家族出现 ≥3 个才判 W。
TW_CHROMATIC = {
    "indigo-400": "818cf8", "indigo-500": "6366f1", "indigo-600": "4f46e5", "indigo-700": "4338ca",
    "violet-400": "a78bfa", "violet-500": "8b5cf6", "violet-600": "7c3aed", "violet-700": "6d28d9",
    "purple-500": "a855f7", "purple-600": "9333ea", "purple-700": "7e22ce",
    "blue-400": "60a5fa", "blue-500": "3b82f6", "blue-600": "2563eb", "blue-700": "1d4ed8",
    "sky-400": "38bdf8", "sky-500": "0ea5e9", "sky-600": "0284c7",
    "cyan-500": "06b6d4", "cyan-600": "0891b2",
    "teal-500": "14b8a6", "teal-600": "0d9488",
    "emerald-400": "34d399", "emerald-500": "10b981", "emerald-600": "059669",
    "green-500": "22c55e", "green-600": "16a34a",
    "lime-500": "84cc16",
    "amber-400": "fbbf24", "amber-500": "f59e0b",
    "orange-500": "f97316", "orange-600": "ea580c",
    "red-500": "ef4444", "red-600": "dc2626",
    "rose-500": "f43f5e", "rose-600": "e11d48",
    "pink-500": "ec4899", "pink-600": "db2777",
    "fuchsia-500": "d946ef", "fuchsia-600": "c026d3",
}
TW_ACHROMATIC = {
    "slate": {"0f172a", "1e293b", "334155", "64748b", "94a3b8", "cbd5e1", "e2e8f0", "f1f5f9", "f8fafc"},
    "gray": {"111827", "1f2937", "374151", "6b7280", "9ca3af", "d1d5db", "e5e7eb", "f3f4f6", "f9fafb"},
    "zinc": {"18181b", "27272a", "3f3f46", "71717a", "a1a1aa", "d4d4d8", "e4e4e7", "f4f4f5", "fafafa"},
    "neutral": {"171717", "262626", "404040", "737373", "a3a3a3", "d4d4d4", "e5e5e5", "f5f5f5", "fafafa"},
    "stone": {"1c1917", "292524", "44403c", "78716c", "a8a29e", "d6d3d1", "e7e5e4", "f5f5f4", "fafaf9"},
}
TW_CHROMATIC_BY_HEX = {v: k for k, v in TW_CHROMATIC.items()}

# ------------------------------------------------------------------ 米色 / 陶土 / 衬线（§11.2 #2）

SERIF_KEYWORDS = re.compile(
    r"\b(Georgia|Times New Roman|Times|Songti|宋体|Noto Serif|Source Han Serif|思源宋体"
    r"|Playfair|Merriweather|Lora|Newsreader|EB Garamond|Cormorant|Baskerville)\b",
    re.I,
)


def hex_hsv(h):
    """'#abc' / '#aabbcc' → (hue°, saturation, value)。"""
    h = h.lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    if len(h) != 6:
        return None
    try:
        r, g, b = (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
    except ValueError:
        return None
    mx, mn = max(r, g, b), min(r, g, b)
    d = mx - mn
    if d == 0:
        return (0.0, 0.0, mx)
    if mx == r:
        hh = ((g - b) / d) % 6
    elif mx == g:
        hh = (b - r) / d + 2
    else:
        hh = (r - g) / d + 4
    return (hh * 60, d / mx, mx)


def resolve_vars(text):
    """把 var(--x) 换成同文件里声明的值（一层）。

    font-family 常常写成 `font-family: var(--ed-font-display)`，
    不解析就看不到真实字族，S9 会漏判。
    """
    decl = {m.group(1): m.group(2).strip()
            for m in re.finditer(r"(--[\w-]+)\s*:\s*([^;}]+)", text)}
    return re.sub(r"var\(\s*(--[\w-]+)\s*\)", lambda m: decl.get(m.group(1), m.group(0)), text)


# ------------------------------------------------------------------ 小工具

def to_lines(text):
    return text.split("\n")


def line_of(text, index):
    return text.count("\n", 0, index) + 1


def hex_hs(h):
    """返回 (色相, 饱和度)。饱和度低于 0.12 的算中性色，色相无意义。"""
    h = h.lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    r, g, b = (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
    mx, mn = max(r, g, b), min(r, g, b)
    d = mx - mn
    if d == 0:
        return None, 0.0
    sat = d / mx if mx else 0.0
    if mx == r:
        hue = ((g - b) / d) % 6
    elif mx == g:
        hue = (b - r) / d + 2
    else:
        hue = (r - g) / d + 4
    return hue * 60, sat


def hex_hue(h):
    return hex_hs(h)[0]


def hue_gap(hues):
    """色相环上的最大间距。中性色（饱和度 < 0.12）不参与——
    近黑 #0B0B0D 这种值算出来的"色相"是噪声，会把单光源渐变误判成多色相渐变。"""
    hs = [h for h, sat in hues if h is not None and sat >= 0.12]
    if len(hs) < 2:
        return 0.0
    best = 0.0
    for i in range(len(hs)):
        for j in range(i + 1, len(hs)):
            d = abs(hs[i] - hs[j])
            best = max(best, min(d, 360 - d))
    return best


def px_value(v):
    """'15px' → 15 ; '0.9375rem' → 15 ; 其它 → None"""
    v = v.strip().lower()
    m = re.match(r"^(-?[\d.]+)px$", v)
    if m:
        return float(m.group(1))
    m = re.match(r"^(-?[\d.]+)rem$", v)
    if m:
        return float(m.group(1)) * 16
    m = re.match(r"^(-?[\d.]+)em$", v)
    if m:
        return float(m.group(1)) * 16
    return None


def em_value(v):
    v = v.strip().lower()
    m = re.match(r"^(-?[\d.]+)em$", v)
    if m:
        return float(m.group(1))
    m = re.match(r"^(-?[\d.]+)px$", v)
    if m:
        return float(m.group(1)) / 16
    return None


# ------------------------------------------------------------------ CSS 规则切分

RULE_RE = re.compile(r"([^{}@;]+)\{([^{}]*)\}")


def strip_comments(css):
    """把 /* */ 换成等长空白，保留换行。这样行号不变，注释也不会混进 selector。"""
    def blank(m):
        return re.sub(r"[^\n]", " ", m.group())
    return re.sub(r"/\*.*?\*/", blank, css, flags=re.S)


def iter_rules(css):
    """→ 生成 (selector, {prop: value}, 行号)。跳过 @media/@supports 的外壳。"""
    for m in RULE_RE.finditer(css):
        sel = m.group(1).strip()
        body = m.group(2)
        if not sel or sel.startswith("@") or "/*" in sel and "*/" not in sel:
            continue
        decls = {}
        for d in body.split(";"):
            if ":" not in d:
                continue
            k, v = d.split(":", 1)
            k = k.strip().lower()
            if k:
                decls[k] = v.strip()
        yield sel, decls, line_of(css, m.start())


# ------------------------------------------------------------------ 检查

class Report:
    def __init__(self, name, ledger=None):
        self.name = name
        self.items = []
        self.waived = []
        self.gate = DEFAULT_GATE
        self.ledger = ledger if ledger is not None else WaiverLedger()

    def add(self, level, code, msg, where=""):
        self.items.append((level, code, msg, where))

    def has_code(self, code):
        return any(item[1] == code for item in self.items)

    def waiver(self, code, reason, where):
        self.waived.append((code, reason, where))

    def bump(self, count):
        self.items = self.items[count:]


class WaiverLedger:
    """一次运行里所有豁免理由的账本，用来判"跟别处一字不差"。

    跨文件记：同一个理由在两个页面里各用一次，一样算重复。
    """

    def __init__(self):
        self.used = {}

    def check_duplicate(self, reason):
        norm = normalize_reason(reason)
        return self.used.get(norm)

    def record(self, reason, code, where):
        self.used[normalize_reason(reason)] = (code, where)


def check_css(css, fname, rep, line_offset=0, strict=False, is_tokens=False):
    rules = list(iter_rules(strip_comments(css)))
    lines = to_lines(css)
    seen = set()

    def key(code, ln):
        return (code, ln)

    for sel, decls, ln_raw in rules:
        ln = ln_raw + line_offset
        raw_line = lines[ln_raw - 1] if ln_raw - 1 < len(lines) else ""
        # 豁免：规则起始行或带声明的那几行里的 slop-ok
        window = "\n".join(lines[max(0, ln_raw - 1):ln_raw + 6])
        waivers = {}
        for wm in WAIVER_RE.finditer(window):
            waivers[wm.group(1)] = (wm.group(2) or "").strip()

        hit = []

        # S8 框架默认色板（§11.2 #9）
        for prop, val in decls.items():
            for h in re.findall(r"#[0-9A-Fa-f]{6}\b", val):
                h = h.lower().lstrip("#")
                name = TW_CHROMATIC_BY_HEX.get(h)
                if name:
                    # token 声明处给 W（提醒你换一版），产物里给 E（挡住交付）
                    lvl = "W" if is_tokens else "E"
                    hit.append((lvl, "S8",
                                f"`{prop}: {val.strip()[:40]}` 是 Tailwind 默认色 {name}（#{h}）"
                                f"—— 框架色板直接当 token 用，自己调一版",
                                f"{fname}:{ln} {sel}"))

        # S1 渐变
        for prop in ("background", "background-image"):
            val = decls.get(prop, "")
            if "gradient(" in val:
                hues = [hex_hs(h) for h in re.findall(r"#[0-9A-Fa-f]{3,6}\b", val)]
                colored = [(h, sat) for h, sat in hues if h is not None and sat >= 0.12]
                purple = any(248 <= h <= 305 for h, _ in colored)
                if purple:
                    hit.append(("E", "S1", f"渐变里有紫色相（{val[:60]}），这是第一号 AI 特征", f"{fname}:{ln} {sel}"))
                elif hue_gap(colored) >= 20:
                    hit.append(("W", "S1",
                                f"多色相渐变（色相跨 {hue_gap(colored):.0f}°）—— 确认它是否承担了语义",
                                f"{fname}:{ln} {sel}"))
        if "text" in decls.get("background-clip", "").lower() or "text" in decls.get("-webkit-background-clip", "").lower():
            hit.append(("E", "S1", "渐变文字（background-clip: text）", f"{fname}:{ln} {sel}"))

        # S2 eyebrow
        if re.search(r"eyebrow|kicker|overline|pretitle|pre-title", sel, re.I):
            # 报刊眉题、署名、<time> 都是合法的。只有"宣布下面是什么"的小字才该删，
            # 而 CSS 判不了这个区别，所以只提示（principles.md §11.2 的"刻意设计 vs 偷懒套路"）。
            hit.append(("I", "S2", f"装饰性 eyebrow：`{sel}` —— 它是署名/时间/文件名这类带信息的，"
                                   f"还是只负责宣布「下面是内容」？后者删掉", f"{fname}:{ln}"))

        # S3 全大写 / 拉大字距
        # principles.md §11.2 明确说报刊眉题、相机光圈刻度、终端刻度是点睛之笔，
        # 所以默认只提示；--strict（严谨工程模式）才升级。
        tt = decls.get("text-transform", "").lower()
        ls = em_value(decls.get("letter-spacing", "")) if decls.get("letter-spacing") else None
        fs = px_value(decls.get("font-size", "")) if decls.get("font-size") else None
        if tt in ("uppercase", "full-width") or decls.get("font-variant-caps", "") in ("small-caps", "all-small-caps"):
            if fs is None:
                hit.append(("I", "S3", f"全大写标签，字号未知（`{sel}`）—— 是眉题/刻度这类有职能的，"
                                       f"还是无信息的装饰？", f"{fname}:{ln}"))
            elif fs <= 15:
                lvl = "W" if strict else "I"
                hit.append((lvl, "S3", f"全大写 + {fs:g}px 小标签（`{sel}`）—— 有职能（眉题/刻度/命令语法）"
                                       f"就写 slop-ok 说明；没职能就删", f"{fname}:{ln}"))
        if ls is not None and ls > 0.03 and (fs is None or fs <= 16):
            lvl = "W" if strict else "I"
            hit.append((lvl, "S3", f"字距 {ls:g}em 超过 0.03（`{sel}`）—— 眉题和刻度本来就拉字距，"
                                   f"确认它有职能", f"{fname}:{ln}"))

        # S5 裸纯黑白
        for prop, val in decls.items():
            if prop.startswith("--"):
                continue
            v = val.strip().lower()
            if v in ("#fff", "#ffffff", "white", "#000", "#000000", "black"):
                lvl = "E"
                hit.append((lvl, "S5", f"`{prop}: {val}` 是绝对黑/白 —— 往主色偏一点", f"{fname}:{ln} {sel}"))
            m = re.match(r"^rgba?\(\s*(255\s*,\s*255\s*,\s*255|0\s*,\s*0\s*,\s*0)\s*(?:,\s*1(\.0+)?\s*)?\)$", v)
            if m and prop in ("color", "background", "background-color"):
                hit.append(("W", "S5", f"`{prop}: {val[:40]}` 用了绝对黑/白", f"{fname}:{ln} {sel}"))

        # S6 mono 当戏服
        ff = decls.get("font-family", "").lower()
        CODEISH = r"code|pre\b|kbd|samp|mono|diff|cmd|log|terminal|token|num|line|hunk|dline|d2|fhead|fchip|gutter|\bln\b"
        if ("mono" in ff) and not re.search(CODEISH, sel, re.I):
            if fs is not None and fs <= 13:
                hit.append(("I", "S6", f"等宽字体用在 {fs:g}px 的非代码元素（`{sel}`）", f"{fname}:{ln}"))

        # S7 发光
        sh = decls.get("box-shadow", "")
        if sh:
            for part in sh.split(","):
                # 偏移写成 `0 0 40px`（前两个 0 不带单位）是最常见的写法，
                # 只匹配带 px 的数字会把它整个漏掉 —— 而"无光源居中死发光"是 6 种套路之一。
                head = part.split("#")[0].split("rgb")[0]
                nums = re.findall(r"-?[\d.]+(?:px)?", head)
                nums = [n for n in nums if n not in ("", "-", ".")]
                if len(nums) >= 3:
                    try:
                        ox = float(nums[0].replace("px", ""))
                        oy = float(nums[1].replace("px", ""))
                        blur = float(nums[2].replace("px", ""))
                    except ValueError:
                        continue
                    color = re.search(r"#[0-9A-Fa-f]{3,6}|rgba?\([^)]*\)", part)
                    if ox == 0 and oy == 0 and blur > 0 and not (color and "0, 0, 0" in color.group() or color and color.group().lower().startswith("#0")):
                        hit.append(("W", "S7", f"无偏移的发光投影（{part.strip()[:44]}）—— 深色上的投影会变成光", f"{fname}:{ln} {sel}"))
        if re.search(r"filter:\s*blur", " ".join(f"{k}:{v}" for k, v in decls.items())):
            hit.append(("W", "S7", "filter: blur —— 模糊光斑是 AI 最爱的氛围手段", f"{fname}:{ln} {sel}"))

        # S10 三列等宽（§11.2 #7）
        gtc = decls.get("grid-template-columns", "")
        if re.search(r"repeat\(\s*3\s*,\s*(?:minmax\(\s*0\s*,\s*)?1fr", gtc):
            # CSS 看不出格子里装的是不是「图标在上、标题在下」，所以只能提示，
            # 并且每个文件只报一次 —— 报 78 条没人会看。
            hit.append(("I", "S10",
                        f"三列等宽网格（`{gtc.strip()[:40]}`）—— 如果每格是「图标在上、标题在下」，"
                        f"那是第 7 条一眼假；改成不等宽不等高，图标内联进标题行",
                        f"{fname}:{ln} {sel}"))

        # S11 装饰性文字（§11.2 #11）· CSS 侧
        wm = decls.get("writing-mode", "")
        if re.search(r"vertical", wm):
            hit.append(("I", "S11",
                        f"竖排文字（`writing-mode: {wm}`）—— 竖排索引在强化世界观时是点睛之笔；"
                        f"只有无信息的装饰才该删",
                        f"{fname}:{ln} {sel}"))
        tf = decls.get("transform", "")
        if re.search(r"rotate\(\s*-?(?:90|270)deg", tf) and re.search(
                r"label|tag|badge|text|title|note|caption|meta|side", sel, re.I):
            hit.append(("I", "S11",
                        f"旋转 90° 的文字标签（`{tf.strip()[:30]}`）—— 它承担职能（刻度/索引）还是纯装饰？",
                        f"{fname}:{ln} {sel}"))

        for item in hit:
            code, where = item[1], item[3]
            if code in DEDUPE_PER_FILE and rep.has_code(code):
                continue
            if code in waivers:
                reason = waivers[code]
                verdict = reason_verdict(reason)
                first = rep.ledger.check_duplicate(reason)
                if verdict is None and first is None and code + where not in seen:
                    rep.waiver(code, reason, where)
                    rep.ledger.record(reason, code, where)
                    seen.add(code + where)
                    if reason_is_vague(reason):
                        rep.add("I", code,
                                "豁免理由里没有具体指向（标识符 / 色值 / 带单位数值 / 引号片段）"
                                "—— 不算错，但半年后你只会想知道当时指的是哪个元素",
                                where)
                    continue
                if verdict is None and first is not None:
                    rep.add("W", code,
                            f"豁免理由跟 [{first[1]}] 一字不差 —— 同一个理由连着用，"
                            f"它就变成你的风格了，应该写进 DESIGN.md",
                            where)
                elif verdict is not None:
                    rep.add("W", code, f"豁免不算数：{verdict}", where)
            if code + where in seen:
                continue
            seen.add(code + where)
            rep.add(*item)

    return rep


def check_file_level(css_all, fname, rep):
    """跨规则才能判的两条：S8 的无彩色家族、S9 的三条件组合。

    单看一条规则永远判不出来，所以必须拿到整个文件的 CSS 再看。
    """
    text = resolve_vars(css_all)
    hexes = {h.lstrip("#").lower() for h in re.findall(r"#[0-9A-Fa-f]{3,6}\b", text)}

    # S8 无彩色家族：同一家族出现 ≥3 个才报，单个值撞车说明不了问题
    for family, values in TW_ACHROMATIC.items():
        shared = sorted(hexes & values)
        if len(shared) >= 3:
            shown = ", ".join("#" + s for s in shared[:4]) + ("…" if len(shared) > 4 else "")
            rep.add("W", "S8",
                    f"命中 Tailwind 的 {family} 灰阶 {len(shared)} 个（{shown}）"
                    f"—— 整套默认灰直接拿来用，自己调一版",
                    fname)

    # S9 米色纸 + 衬线 + 陶土红：三个条件同时成立才报
    beige, terracotta = [], []
    for h in hexes:
        hsv = hex_hsv(h)
        if not hsv:
            continue
        hue, sat, val = hsv
        if 15 <= hue <= 60 and 0.03 <= sat <= 0.35 and val >= 0.85:
            beige.append(h)
        elif 5 <= hue <= 30 and 0.3 <= sat <= 0.85 and 0.3 <= val <= 0.78:
            terracotta.append(h)
    if beige and terracotta and SERIF_KEYWORDS.search(text):
        rep.add("W", "S9",
                f"米色纸（{', '.join('#' + h for h in sorted(beige)[:3])}）+ 衬线标题 + "
                f"陶土/砖红点缀（{', '.join('#' + h for h in sorted(terracotta)[:3])}）—— "
                f"第 2 条一眼假。修法是换掉一个轴：先换点缀色，再换纸色，最后才换字体",
                fname)


def visible_text(html):
    """去掉 style/script/nav/footer/header 之后的文本，保留长度以便算行号。"""
    stripped = re.sub(r"<(style|script)[^>]*>.*?</\1>", lambda m: " " * len(m.group()), html,
                      flags=re.S | re.I)
    # 导航和页脚天然会重复同一批词，不算"同一件事说四遍"
    return re.sub(r"<(nav|footer|header)\b[^>]*>.*?</\1>", lambda m: " " * len(m.group()), stripped,
                  flags=re.S | re.I)


def check_markup(html, fname, rep):
    """S4 中点串、S11 徽章与滚动提示、S12 重复事实。"""
    stripped = visible_text(html)
    counts = {}
    for m in re.finditer(r">([^<>]{2,})<", stripped):
        text = m.group(1)
        ln = line_of(stripped, m.start())
        if text.count("·") >= 2:
            rep.add("W", "S4", f"中点拼了三段以上元信息：`{text.strip()[:48]}` —— 换行、分栏或细分隔线", f"{fname}:{ln}")

        bare = text.strip()
        if not bare:
            continue

        # S11 装饰性文字：徽章、版本号、滚动提示
        if re.fullmatch(r"(?:BETA|NEW|HOT|PRO|POPULAR|TRENDING)", bare, re.I):
            rep.add("I", "S11", f"徽章 `{bare}` —— 有职能（真实状态/版本）就留，无信息的装饰才删", f"{fname}:{ln}")
        elif re.fullmatch(r"v?\d+\.\d+(?:\.\d+)?", bare):
            rep.add("I", "S11", f"裸露的版本号 `{bare}` —— 它在这个页面里有功能吗？没有就删", f"{fname}:{ln}")
        elif re.search(r"向下滚动|向下滑动|滑动查看|向下探索|scroll down|swipe up", bare, re.I):
            rep.add("I", "S11", f"滚动提示 `{bare[:24]}` —— 滚动条已经说明了一切，除非它是叙事的一部分", f"{fname}:{ln}")

        # S12 计数：太短的片段（"了解更多"）重复是正常的按钮文案
        seg = re.sub(r"\s+", " ", bare)
        if 8 <= len(seg) <= 60:
            counts.setdefault(seg, []).append(ln)

    for seg, lines in counts.items():
        if len(lines) >= 3:
            rep.add("I", "S12",
                    f"`{seg[:40]}` 出现了 {len(lines)} 次（第 {', '.join(map(str, lines[:4]))} 行）"
                    f"—— 一个事实只放在它干活的那一处",
                    f"{fname}:{lines[0]}")


def check_legacy_waivers(html, fname, rep):
    """principles.md 早先教的 `waive 67` 写法，编号体系和本脚本的 S 编号不一样。

    不静默失效：写错了就明确报出来。
    """
    for m in LEGACY_WAIVER_RE.finditer(html):
        rep.add("W", "S0",
                f"`waive {m.group(1)}` 是旧写法，机器不认 —— 改用 `slop-ok S<编号>: 理由`",
                f"{fname}:{line_of(html, m.start())}")


# ------------------------------------------------------------------ 主流程

def scan(path, strict=False, ledger=None, gate=DEFAULT_GATE):
    html = path.read_text(encoding="utf-8", errors="replace")
    rep = Report(str(path), ledger)
    rep.gate = gate
    css_all = []

    # 1) 内联 <style>
    for m in re.finditer(r"<style[^>]*>(.*?)</style>", html, re.S | re.I):
        css_all.append(m.group(1))
        check_css(m.group(1), path.name, rep, line_offset=line_of(html, m.start(1)) - 1, strict=strict)

    # 2) 外链 CSS
    for m in re.finditer(r"<link[^>]+href=[\"']([^\"']+\.css)[\"']", html, re.I):
        href = m.group(1)
        if href.startswith("http"):
            continue
        css_path = (path.parent / href).resolve()
        if not css_path.exists():
            rep.add("W", "S0", f"引用的 CSS 不存在：{href}", path.name)
            continue
        # 每套风格都有 tokens.css，只写文件名看不出是哪一套。
        # 优先用相对仓库根的路径，其次带上父目录名。
        try:
            label = str(css_path.relative_to(ROOT))
        except ValueError:
            label = f"{css_path.parent.name}/{css_path.name}"
        css_text = css_path.read_text(encoding="utf-8", errors="replace")
        css_all.append(css_text)
        check_css(css_text, label, rep, strict=strict, is_tokens=css_path.name == "tokens.css")

    # 3) 文本层
    check_markup(html, path.name, rep)
    check_legacy_waivers(html, path.name, rep)

    # 4) 跨规则层
    if css_all:
        check_file_level("\n".join(css_all), path.name, rep)

    # 5) 累计闸门：命中 ≥N 个不同编号就升 E（principles.md §11.5 那句"中 3 条先别发布"）
    if gate:
        codes = {code for level, code, _, _ in rep.items
                 if re.fullmatch(r"S\d+", code) and level in ("E", "W")}
        if len(codes) >= gate:
            rep.add("E", "S-GATE",
                    f"命中 {len(codes)} 条不同的一眼假（{', '.join(sorted(codes, key=lambda c: int(c[1:])))}）"
                    f"—— 闸门是 {gate}。principles.md §11.5：中了 3 条以上先别发布",
                    path.name)
    return rep


def main(argv):
    quiet = "--quiet" in argv
    strict = "--strict" in argv
    gate = DEFAULT_GATE
    if "--no-gate" in argv:
        gate = 0
    consumed = set()
    for i, a in enumerate(argv):
        if a == "--gate" and i + 1 < len(argv):
            try:
                gate = int(argv[i + 1])
            except ValueError:
                sys.exit(f"--gate 需要一个整数，收到 {argv[i + 1]!r}")
            consumed.update({i, i + 1})
    files = [a for i, a in enumerate(argv) if i and i not in consumed and not a.startswith("-")]
    if not files:
        print("用法: python3 scripts/slop.py <html...> [--quiet] [--strict] [--gate N] [--no-gate]")
        return 2

    total = {"E": 0, "W": 0, "I": 0}
    n_waived = 0
    ledger = WaiverLedger()   # 跨文件记：同一个理由在两个页面里各用一次，一样算重复
    for f in files:
        p = Path(f)
        if not p.exists():
            print(f"跳过（不存在）: {f}")
            continue
        rep = scan(p, strict=strict, ledger=ledger, gate=gate)
        errs = [i for i in rep.items if i[0] == "E"]
        warns = [i for i in rep.items if i[0] == "W"]
        infos = [i for i in rep.items if i[0] == "I"]
        for k, v in (("E", len(errs)), ("W", len(warns)), ("I", len(infos))):
            total[k] += v
        n_waived += len(rep.waived)

        mark = "✓" if not errs else "✗"
        print(f"\n{mark} {p.name}   E{len(errs)} W{len(warns)} I{len(infos)}"
              + (f"  豁免{len(rep.waived)}" if rep.waived else ""))
        if quiet:
            continue
        for lvl, code, msg, where in errs + warns + infos:
            print(f"    {lvl} [{code}] {msg}")
            if where:
                print(f"           {where}")
        for code, reason, where in rep.waived:
            print(f"    · [{code}] 已豁免：{reason}   ({where})")

    print(f"\n合计: {total['E']} 错误 / {total['W']} 警告 / {total['I']} 提示"
          + (f" / {n_waived} 处豁免" if n_waived else ""))
    print("\nE 是 principles.md §11.2 里点名的特征，改掉或用 `slop-ok` 写明理由。")
    print("W 需要你自己确认；I 只是提示。")
    return 1 if total["E"] else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
