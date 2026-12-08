from __future__ import annotations

import importlib.util
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

spec = importlib.util.spec_from_file_location("consistency", ROOT / "scripts" / "consistency.py")
consistency = importlib.util.module_from_spec(spec)
assert spec and spec.loader
spec.loader.exec_module(consistency)

TOKENS = """
:where(.ds-demo) {
  --demo-canvas: #101010;
  --demo-ink: #f0f0f0;
  --demo-primary: #3a83f7;
  --demo-radius-card: 16px;
  --demo-font-body: system-ui, sans-serif;
}
"""


class Fixture:
    """建一个临时"项目"：一套 tokens.css + 若干页面。"""

    def __init__(self, tmp):
        self.root = Path(tmp)
        (self.root / "styles" / "demo").mkdir(parents=True)
        (self.root / "styles" / "demo" / "tokens.css").write_text(TOKENS, encoding="utf-8")

    def page(self, name, body, link="styles/demo/tokens.css", head=""):
        path = self.root / name
        link_tag = f'<link rel="stylesheet" href="{link}">' if link else ""
        path.write_text(f"<!doctype html><html><head>{head}{link_tag}</head><body>{body}</body></html>",
                        encoding="utf-8")
        return path


def kinds(findings):
    return [f[1] for f in findings]


class MultiStyleTests(unittest.TestCase):
    """多风格混用。

    SKILL.md v3.1 默认是「创作 / 惊艳」模式，明确允许跨风格混搭，
    所以默认只报 W；严谨工程模式（--strict）才升 E。
    """

    def test_component_classes_are_not_style_roots(self):
        """`ds-card` / `ds-tag` 是组件类，不能算成混用风格。

        用真实风格名（quiet-dark）测：临时 fixture 里的 `demo` 不在库中，
        会被当成组件类滤掉，那样这个测试就什么都证明不了。
        """
        real_tokens = ROOT / "styles" / "quiet-dark" / "tokens.css"
        self.assertTrue(real_tokens.is_file())
        with tempfile.TemporaryDirectory() as tmp:
            page = Path(tmp) / "a.html"
            page.write_text(
                f'<!doctype html><html><head><link rel="stylesheet" href="{real_tokens}"></head>'
                '<body><div class="ds-quiet-dark">'
                '<div class="ds-card"><span class="ds-tag">x</span></div>'
                '</div></body></html>',
                encoding="utf-8")
            findings, _ = consistency.analyse_page(page)
        self.assertNotIn("多风格混用", kinds(findings))

    def test_two_real_style_roots_in_one_page_is_warning(self):
        """同一页出现两个真实风格根类，即使只链了一套 tokens.css 也算混用。"""
        with tempfile.TemporaryDirectory() as tmp:
            page = Path(tmp) / "a.html"
            page.write_text(
                '<!doctype html><html><head></head><body>'
                '<div class="ds-quiet-dark"><div class="ds-swiss-grid">x</div></div>'
                '</body></html>',
                encoding="utf-8")
            findings, _ = consistency.analyse_page(page)
        self.assertIn("多风格混用", kinds(findings))

    def test_strict_mode_upgrades_mixing_to_error(self):
        """严谨工程模式锁定单套 tokens.css，混用就是 E。"""
        with tempfile.TemporaryDirectory() as tmp:
            page = Path(tmp) / "a.html"
            page.write_text(
                '<!doctype html><html><head></head><body>'
                '<div class="ds-quiet-dark"><div class="ds-swiss-grid">x</div></div>'
                '</body></html>',
                encoding="utf-8")
            findings, _ = consistency.analyse_page(page, strict=True)
        self.assertTrue([f for f in findings if f[0] == "E" and f[1] == "多风格混用"])

    def test_two_token_files_is_warning_by_default(self):
        with tempfile.TemporaryDirectory() as tmp:
            fx = Fixture(tmp)
            (fx.root / "styles" / "other").mkdir()
            (fx.root / "styles" / "other" / "tokens.css").write_text(TOKENS, encoding="utf-8")
            p = fx.page("a.html", "<p>x</p>")
            text = p.read_text(encoding="utf-8").replace(
                "</head>", '<link rel="stylesheet" href="styles/other/tokens.css"></head>')
            p.write_text(text, encoding="utf-8")
            findings, _ = consistency.analyse_page(p)
        warns = [f for f in findings if f[0] == "W" and f[1] == "多风格混用"]
        self.assertEqual(len(warns), 1)

    def test_exemption_with_reason_suppresses_the_error(self):
        with tempfile.TemporaryDirectory() as tmp:
            fx = Fixture(tmp)
            (fx.root / "styles" / "other").mkdir()
            (fx.root / "styles" / "other" / "tokens.css").write_text(TOKENS, encoding="utf-8")
            p = fx.page("a.html", "<p>x</p>",
                        head="<!-- consistency-ok: 这是两套风格的并排对照页，混用是它的目的 -->")
            text = p.read_text(encoding="utf-8").replace(
                "</head>", '<link rel="stylesheet" href="styles/other/tokens.css"></head>')
            p.write_text(text, encoding="utf-8")
            findings, _ = consistency.analyse_page(p)
        self.assertNotIn("多风格混用", kinds(findings))

    def test_exemption_without_reason_is_ignored(self):
        with tempfile.TemporaryDirectory() as tmp:
            fx = Fixture(tmp)
            (fx.root / "styles" / "other").mkdir()
            (fx.root / "styles" / "other" / "tokens.css").write_text(TOKENS, encoding="utf-8")
            p = fx.page("a.html", "<p>x</p>", head="<!-- consistency-ok: 对照 -->")
            text = p.read_text(encoding="utf-8").replace(
                "</head>", '<link rel="stylesheet" href="styles/other/tokens.css"></head>')
            p.write_text(text, encoding="utf-8")
            findings, _ = consistency.analyse_page(p)
        self.assertIn("多风格混用", kinds(findings))


class TokenDisciplineTests(unittest.TestCase):
    """颜色和字体只来自 tokens.css（创作模式默认 W，--strict 升 E）。"""

    def test_colour_outside_tokens_is_flagged(self):
        with tempfile.TemporaryDirectory() as tmp:
            fx = Fixture(tmp)
            p = fx.page("a.html", "<style>.x{color:#ff00aa}</style><p class='x'>x</p>")
            findings, _ = consistency.analyse_page(p)
        messages = [f[2] for f in findings if f[1] == "token 纪律" and f[0] == "W"]
        self.assertTrue(any("ff00aa" in m for m in messages))

    def test_token_colour_is_not_flagged(self):
        with tempfile.TemporaryDirectory() as tmp:
            fx = Fixture(tmp)
            p = fx.page("a.html", "<style>.x{color:#101010}</style><p class='x'>x</p>")
            findings, _ = consistency.analyse_page(p)
        self.assertEqual([f for f in findings if f[1] == "token 纪律" and f[0] == "W"], [])

    def test_bare_font_family_is_flagged(self):
        with tempfile.TemporaryDirectory() as tmp:
            fx = Fixture(tmp)
            p = fx.page("a.html", "<style>.x{font-family:Helvetica}</style><p class='x'>x</p>")
            findings, _ = consistency.analyse_page(p)
        messages = [f[2] for f in findings if f[1] == "token 纪律" and f[0] == "W"]
        self.assertTrue(any("helvetica" in m.lower() for m in messages))

    def test_transparent_gradient_stop_is_not_reported(self):
        with tempfile.TemporaryDirectory() as tmp:
            fx = Fixture(tmp)
            p = fx.page("a.html",
                        "<style>.x{background:linear-gradient(90deg,rgba(0,0,0,0),#101010)}</style>")
            findings, _ = consistency.analyse_page(p)
        self.assertEqual([f for f in findings if f[1] == "token 纪律"], [])

    def test_mask_image_black_is_not_reported(self):
        with tempfile.TemporaryDirectory() as tmp:
            fx = Fixture(tmp)
            p = fx.page("a.html", "<style>.x{-webkit-mask-image:linear-gradient(#000000,transparent)}</style>")
            findings, _ = consistency.analyse_page(p)
        self.assertEqual([f for f in findings if f[1] == "token 纪律" and f[0] == "W"], [])


class ScaleTests(unittest.TestCase):
    """字号、圆角只用 token 阶。"""

    def test_radius_outside_scale_is_flagged(self):
        with tempfile.TemporaryDirectory() as tmp:
            fx = Fixture(tmp)
            p = fx.page("a.html", "<style>.x{border-radius:7px}</style>")
            findings, _ = consistency.analyse_page(p)
        self.assertIn("数值阶", kinds(findings))

    def test_radius_in_scale_is_not_flagged(self):
        with tempfile.TemporaryDirectory() as tmp:
            fx = Fixture(tmp)
            p = fx.page("a.html", "<style>.x{border-radius:16px}</style>")
            findings, _ = consistency.analyse_page(p)
        self.assertNotIn("数值阶", kinds(findings))


class DedupTests(unittest.TestCase):
    def test_shared_linked_css_is_reported_once_across_pages(self):
        with tempfile.TemporaryDirectory() as tmp:
            fx = Fixture(tmp)
            (fx.root / "chrome.css").write_text(".c{color:#abcdef}", encoding="utf-8")
            seen = set()
            for name in ("a.html", "b.html"):
                p = fx.page(name, "<p class='c'>x</p>",
                            head='<link rel="stylesheet" href="chrome.css">')
                consistency.analyse_page(p, seen)
            findings, _ = consistency.analyse_page(fx.page("c.html", "<p class='c'>x</p>",
                                                            head='<link rel="stylesheet" href="chrome.css">'), seen)
        # 第三页不该再报同一条
        self.assertEqual([f for f in findings if f[1] == "token 纪律" and f[0] == "W"], [])


class RealLibraryTests(unittest.TestCase):
    def test_preview_pages_have_no_floor9_errors(self):
        for path in sorted((ROOT / "preview").glob("*.html")):
            with self.subTest(page=path.name):
                findings, _ = consistency.analyse_page(path)
                self.assertEqual([f for f in findings if f[0] == "E"], [])


if __name__ == "__main__":
    unittest.main()
