from __future__ import annotations

import importlib.util
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

spec = importlib.util.spec_from_file_location("stress", ROOT / "scripts" / "stress.py")
stress = importlib.util.module_from_spec(spec)
assert spec and spec.loader
spec.loader.exec_module(stress)


class LongTextTests(unittest.TestCase):
    def test_short_chinese_heading_is_still_grown(self):
        """三个字的中文标题很常见，阈值太低会静默跳过，等于没测。"""
        out = stress.long_text("<h2>短标题</h2>")
        self.assertNotEqual(out, "<h2>短标题</h2>")
        self.assertGreater(len(stress.strip_tags(out)), 40)

    def test_empty_element_is_left_alone(self):
        self.assertEqual(stress.long_text("<h2></h2>"), "<h2></h2>")

    def test_paragraphs_are_grown(self):
        out = stress.long_text("<p>一段正文。</p>")
        self.assertIn("一段正文。", out)
        self.assertGreater(len(out), len("<p>一段正文。</p>") + 20)


class LongTokenTests(unittest.TestCase):
    def test_unbroken_token_is_injected(self):
        out = stress.long_token("<h1>标题</h1>")
        self.assertIn(stress.LONG_TOKEN, out)

    def test_no_text_means_no_change(self):
        self.assertEqual(stress.long_token("<h1></h1>"), "<h1></h1>")


class BrokenImageTests(unittest.TestCase):
    def test_all_image_sources_are_broken(self):
        out = stress.broken_img('<img src="a.png" alt="x"><img src="b.jpg">')
        self.assertNotIn("a.png", out)
        self.assertNotIn("b.jpg", out)
        self.assertEqual(out.count("__stress_missing__.png"), 2)

    def test_non_image_src_is_untouched(self):
        html = '<link href="a.css"><script src="b.js"></script>'
        self.assertEqual(stress.broken_img(html), html)


class EmptyListTests(unittest.TestCase):
    def test_list_items_are_removed(self):
        out = stress.empty_list("<ul><li>一</li><li>二</li></ul>")
        self.assertEqual(out, "<ul></ul>")

    def test_table_body_is_emptied(self):
        out = stress.empty_list("<tbody><tr><td>x</td></tr></tbody>")
        self.assertEqual(out, "<tbody></tbody>")


class TransformRegistryTests(unittest.TestCase):
    def test_every_kind_has_a_transform(self):
        self.assertEqual(set(stress.TRANSFORMS), set(stress.ALL_KINDS))

    def test_transforms_do_not_touch_structure(self):
        """只改数据不改结构：标签数量不能变。"""
        html = '<div class="card"><h2>标题</h2><p>正文</p><ul><li>一</li></ul></div>'
        for kind, fn in stress.TRANSFORMS.items():
            with self.subTest(kind=kind):
                out = fn(html)
                self.assertEqual(out.count("<div"), html.count("<div"))
                self.assertEqual(out.count("<h2"), html.count("<h2"))


class RealPageTests(unittest.TestCase):
    def test_preview_page_produces_at_least_one_variant(self):
        html = (ROOT / "preview" / "quiet-dark.html").read_text(encoding="utf-8")
        changed = [k for k, fn in stress.TRANSFORMS.items() if fn(html) != html]
        self.assertTrue(changed, "预览页应该至少有一种压力数据可测")


if __name__ == "__main__":
    unittest.main()
