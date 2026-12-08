from __future__ import annotations

import importlib.util
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

spec = importlib.util.spec_from_file_location("similar", ROOT / "scripts" / "similar.py")
similar = importlib.util.module_from_spec(spec)
assert spec and spec.loader
spec.loader.exec_module(similar)


def fake(slug, colors, family="x", tier="core"):
    return {"colors": {similar.norm_hex(v) for v in colors.values() if similar.norm_hex(v)},
            "primary": {k: similar.norm_hex(v) for k, v in colors.items()
                        if k in similar.PRIMARY_KEYS and similar.norm_hex(v)},
            "family": family, "tier": tier, "raw": dict(colors)}


class NormalizeTests(unittest.TestCase):
    def test_three_digit_hex_expands(self):
        self.assertEqual(similar.norm_hex("#abc"), "aabbcc")

    def test_non_hex_returns_none(self):
        self.assertIsNone(similar.norm_hex("rgba(0,0,0,1)"))
        self.assertIsNone(similar.norm_hex("var(--x)"))


class CollisionTests(unittest.TestCase):
    def test_high_overlap_is_flagged(self):
        palettes = {
            "a": fake("a", {"canvas": "#111111", "surface": "#222222", "ink": "#333333",
                            "primary": "#aa0000", "line": "#444444"}),
            "b": fake("b", {"canvas": "#111111", "surface": "#222222", "ink": "#333333",
                            "primary": "#bb0000", "line": "#444444"}),
        }
        kinds = [f[1] for f in similar.analyse(palettes)]
        self.assertIn("撞色", kinds)

    def test_same_primary_is_flagged_even_with_low_overlap(self):
        palettes = {
            "a": fake("a", {"canvas": "#111111", "primary": "#3a83f7"}),
            "b": fake("b", {"canvas": "#999999", "primary": "#3a83f7"}),
        }
        kinds = [f[1] for f in similar.analyse(palettes)]
        self.assertIn("主色撞车", kinds)

    def test_distinct_palettes_are_clean(self):
        palettes = {
            "a": fake("a", {"canvas": "#101010", "surface": "#202020", "ink": "#f0f0f0",
                            "primary": "#aa0000"}),
            "b": fake("b", {"canvas": "#010203", "surface": "#040506", "ink": "#fafbfc",
                            "primary": "#00aa00"}),
        }
        findings = [f for f in similar.analyse(palettes) if f[1] in ("撞色", "主色撞车")]
        self.assertEqual(findings, [])


class AbsoluteBlackWhiteTests(unittest.TestCase):
    def test_large_area_background_is_warning(self):
        palettes = {"a": fake("a", {"canvas": "#FFFFFF"})}
        findings = [f for f in similar.analyse(palettes) if f[1] == "绝对黑白"]
        self.assertEqual(findings[0][0], "W")

    def test_prefixed_background_key_is_still_large_area(self):
        palettes = {"a": fake("a", {"light-canvas": "#FFFFFF"})}
        findings = [f for f in similar.analyse(palettes) if f[1] == "绝对黑白"]
        self.assertEqual(findings[0][0], "W")

    def test_reverse_text_colour_is_only_info(self):
        """`on-primary: #FFFFFF` 是彩色按钮上的反色文字，不是大面积底色。"""
        palettes = {"a": fake("a", {"on-primary": "#FFFFFF"})}
        findings = [f for f in similar.analyse(palettes) if f[1] == "绝对黑白"]
        self.assertEqual(findings[0][0], "I")


class RealLibraryTests(unittest.TestCase):
    def test_library_loads_and_has_no_error_level_findings(self):
        palettes = similar.load_palettes()
        self.assertGreaterEqual(len(palettes), 17)
        findings = similar.analyse(palettes)
        self.assertEqual([f for f in findings if f[0] == "E"], [])

    def test_current_library_stays_below_the_collision_threshold(self):
        """库现在是健康的：最高重合度 25%，阈值 50%。新增风格时别把它推过线。"""
        palettes = similar.load_palettes()
        collisions = [f for f in similar.analyse(palettes) if f[1] == "撞色"]
        self.assertEqual(collisions, [])


if __name__ == "__main__":
    unittest.main()
