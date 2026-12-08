from __future__ import annotations

import importlib.util
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

spec = importlib.util.spec_from_file_location("slop", ROOT / "scripts" / "slop.py")
slop = importlib.util.module_from_spec(spec)
assert spec and spec.loader
spec.loader.exec_module(slop)


def codes(rep, level=None):
    return [item[1] for item in rep.items if level is None or item[0] == level]


def scan_html(body: str, css: str = "", name: str = "page.html"):
    """把 CSS 内联进一个临时 HTML，返回 Report。"""
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / name
        style = f"<style>{css}</style>" if css else ""
        path.write_text(f"<!doctype html><html><head>{style}</head><body>{body}</body></html>",
                        encoding="utf-8")
        return slop.scan(path, gate=0)


class FrameworkPaletteTests(unittest.TestCase):
    """§11.2 #9：框架默认色板。"""

    def test_tailwind_chromatic_in_page_css_is_error(self):
        rep = scan_html("<p>x</p>", ".btn { background: #4f46e5; }")
        self.assertIn("S8", codes(rep, "E"))

    def test_tailwind_chromatic_in_tokens_is_warning(self):
        """token 声明处是"提醒你换一版"，产物里才是"挡住交付"。"""
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "styles" / "x").mkdir(parents=True)
            (root / "styles" / "x" / "tokens.css").write_text(".t { color: #6366f1; }", encoding="utf-8")
            page = root / "page.html"
            page.write_text('<link rel="stylesheet" href="styles/x/tokens.css"><p>x</p>',
                            encoding="utf-8")
            rep = slop.scan(page, gate=0)
        self.assertIn("S8", codes(rep, "W"))
        self.assertNotIn("S8", codes(rep, "E"))

    def test_single_gray_collision_is_not_reported(self):
        """一个灰撞上 Tailwind 说明不了问题。"""
        rep = scan_html("<p>x</p>", ".a { color: #f9fafb; }")
        self.assertNotIn("S8", codes(rep))

    def test_three_grays_from_one_family_is_reported(self):
        rep = scan_html("<p>x</p>", ".a{color:#18181b}.b{color:#71717a}.c{color:#d4d4d8}")
        self.assertIn("S8", codes(rep, "W"))


class BeigeSerifTerracottaTests(unittest.TestCase):
    """§11.2 #2：三个条件同时成立才报。"""

    CSS = """
    body { background: #F1E4DE; }
    h1 { font-family: Georgia, serif; }
    .cta { color: #A63D2F; }
    """

    def test_all_three_conditions_hit(self):
        rep = scan_html("<h1>x</h1>", self.CSS)
        self.assertIn("S9", codes(rep, "W"))

    def test_missing_serif_does_not_hit(self):
        css = self.CSS.replace("Georgia, serif", "system-ui, sans-serif")
        rep = scan_html("<h1>x</h1>", css)
        self.assertNotIn("S9", codes(rep))

    def test_missing_terracotta_does_not_hit(self):
        css = self.CSS.replace("#A63D2F", "#2563eb")
        rep = scan_html("<h1>x</h1>", css)
        self.assertNotIn("S9", codes(rep))

    def test_font_family_behind_css_variable_is_resolved(self):
        """font-family 常写成 var(--x)，不解析就看不到真实字族。"""
        css = """
        :root { --font-display: Georgia, serif; }
        body { background: #F1E4DE; }
        h1 { font-family: var(--font-display); }
        .cta { color: #A63D2F; }
        """
        rep = scan_html("<h1>x</h1>", css)
        self.assertIn("S9", codes(rep, "W"))

    def test_real_editorial_serif_tokens_are_flagged(self):
        """库里记录 editorial-serif 中了 #2，检测器必须抓得到。"""
        rep = slop.scan(ROOT / "preview" / "editorial-serif.html", gate=0)
        self.assertIn("S9", codes(rep))


class DecorativeTextTests(unittest.TestCase):
    """装饰性文字。

    principles.md §11.2 明确说竖排索引、相机光圈刻度、报刊眉题在强化世界观时是点睛之笔，
    所以这一组全部是提示级（I），只有无信息的装饰才该删。
    """

    def test_badge_text(self):
        rep = scan_html("<span>BETA</span>")
        self.assertIn("S11", codes(rep, "I"))

    def test_bare_version_number(self):
        rep = scan_html("<span>v1.2.3</span>")
        self.assertIn("S11", codes(rep, "I"))

    def test_scroll_hint(self):
        rep = scan_html("<p>向下滚动查看更多</p>")
        self.assertIn("S11", codes(rep, "I"))

    def test_vertical_writing_mode(self):
        rep = scan_html("<p>x</p>", ".side { writing-mode: vertical-rl; }")
        self.assertIn("S11", codes(rep, "I"))

    def test_ordinary_text_is_not_flagged(self):
        rep = scan_html("<p>这是一段普通的正文</p>")
        self.assertNotIn("S11", codes(rep))


class RepeatedFactTests(unittest.TestCase):
    """§11.2 #12：提示级。"""

    def test_three_occurrences_reported_as_info(self):
        body = "".join(f"<p>年度订阅价格 199 元</p>" for _ in range(3))
        rep = scan_html(body)
        self.assertIn("S12", codes(rep, "I"))

    def test_two_occurrences_not_reported(self):
        rep = scan_html("<p>年度订阅价格 199 元</p><p>年度订阅价格 199 元</p>")
        self.assertNotIn("S12", codes(rep))

    def test_navigation_repetition_is_ignored(self):
        body = "<nav>" + "".join("<a>年度订阅价格 199 元</a>" for _ in range(4)) + "</nav>"
        rep = scan_html(body)
        self.assertNotIn("S12", codes(rep))


class ThreeColumnGridTests(unittest.TestCase):
    """§11.2 #7：CSS 判不了格子里装什么，所以只提示，且每文件一次。"""

    def test_reported_once_per_file_as_info(self):
        css = ".a{grid-template-columns:repeat(3,1fr)}.b{grid-template-columns:repeat(3,minmax(0,1fr))}"
        rep = scan_html("<p>x</p>", css)
        self.assertEqual(codes(rep, "I").count("S10"), 1)


class WaiverTests(unittest.TestCase):
    """principles.md §11.4 的三个否决条件。"""

    def test_short_reason_is_rejected(self):
        css = ".l { text-transform: uppercase; font-size: 12px; } /* slop-ok S3: 终端原生语法 */"
        rep = scan_html("<p>x</p>", css)
        self.assertIn("S3", codes(rep, "W"))
        self.assertEqual(rep.waived, [])

    def test_boilerplate_reason_is_rejected(self):
        reason = "这里使用全大写标签是风格需要"
        css = f".l {{ text-transform: uppercase; font-size: 12px; }} /* slop-ok S3: {reason} */"
        rep = scan_html("<p>x</p>", css)
        self.assertIn("S3", codes(rep, "W"))
        self.assertEqual(rep.waived, [])

    def test_good_reason_is_accepted(self):
        reason = "终端风格中的状态标签保留大写作为系统原生命令语法"
        css = f".l {{ text-transform: uppercase; font-size: 12px; }} /* slop-ok S3: {reason} */"
        rep = scan_html("<p>x</p>", css)
        self.assertEqual(len(rep.waived), 1)
        self.assertNotIn("S3", codes(rep, "W"))

    def test_duplicate_reason_across_files_is_rejected(self):
        reason = "图纸区块标签按制图惯例全大写，是功能性图例不是装饰序言"
        css = f".l {{ text-transform: uppercase; font-size: 12px; }} /* slop-ok S3: {reason} */"
        ledger = slop.WaiverLedger()
        with tempfile.TemporaryDirectory() as tmp:
            first = Path(tmp) / "a.html"
            second = Path(tmp) / "b.html"
            html = f"<style>{css}</style><p>x</p>"
            first.write_text(html, encoding="utf-8")
            second.write_text(html, encoding="utf-8")
            rep_a = slop.scan(first, ledger=ledger, gate=0)
            rep_b = slop.scan(second, ledger=ledger, gate=0)
        self.assertEqual(len(rep_a.waived), 1)
        self.assertEqual(len(rep_b.waived), 0)
        self.assertIn("S3", codes(rep_b, "W"))

    def test_legacy_waive_syntax_is_reported_not_silently_ignored(self):
        css = ".l { text-transform: uppercase; font-size: 12px; } /* waive 67 · 这是真实文件名 */"
        rep = scan_html("<p>x</p>", css)
        self.assertIn("S0", codes(rep, "W"))


class GateTests(unittest.TestCase):
    """累计闸门。

    principles.md §11.2 已经退役"12 条计数法"（误伤刻意设计），所以闸门**默认关闭**，
    只在严谨工程模式的批量产物上显式开启（--gate N）。
    """

    # 注意：夹具里的色值不能撞 Tailwind 默认色，否则会额外触发 S8，闸门就数不准了。
    CSS_THREE = (
        ".a{background:linear-gradient(90deg,#7a1fd1,#1f6fd1)}"      # S1
        ".b{color:#ffffff}"                                              # S5
        ".c{box-shadow:0 0 40px #7a1fd1}"                                # S7
    )

    def test_gate_is_off_by_default(self):
        rep = scan_html("<p>x</p>", self.CSS_THREE)
        self.assertNotIn("S-GATE", codes(rep))

    def test_three_distinct_codes_trip_the_gate(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "p.html"
            path.write_text(f"<style>{self.CSS_THREE}</style><p>x</p>", encoding="utf-8")
            rep = slop.scan(path, gate=3)
        self.assertIn("S-GATE", codes(rep, "E"))

    def test_two_distinct_codes_do_not_trip_the_gate(self):
        css = ".a{background:linear-gradient(90deg,#7a1fd1,#1f6fd1)}.b{color:#ffffff}"
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "p.html"
            path.write_text(f"<style>{css}</style><p>x</p>", encoding="utf-8")
            rep = slop.scan(path, gate=3)
        self.assertNotIn("S-GATE", codes(rep))

    def test_same_code_many_times_counts_once(self):
        css = "".join(f".r{i}{{color:#ffffff}}" for i in range(10))
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "p.html"
            path.write_text(f"<style>{css}</style><p>x</p>", encoding="utf-8")
            rep = slop.scan(path, gate=3)
        self.assertNotIn("S-GATE", codes(rep))

    def test_info_level_findings_do_not_count_toward_the_gate(self):
        css = ".a{grid-template-columns:repeat(3,1fr)}.b{font-family:monospace;font-size:11px}"
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "p.html"
            path.write_text(f"<style>{css}</style><p>x</p>", encoding="utf-8")
            rep = slop.scan(path, gate=2)
        self.assertNotIn("S-GATE", codes(rep))


class VarResolutionTests(unittest.TestCase):
    def test_one_level_of_vars_is_resolved(self):
        self.assertEqual(slop.resolve_vars("--a: Georgia; h1{font-family:var(--a)}"),
                         "--a: Georgia; h1{font-family:Georgia}")

    def test_unknown_var_is_left_alone(self):
        self.assertIn("var(--missing)", slop.resolve_vars("h1{font-family:var(--missing)}"))


if __name__ == "__main__":
    unittest.main()
