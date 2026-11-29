"""v3.0 艺术指导发散器、评审回路与核心工作流契约测试。

验证能被机器检查的部分：外部随机源、反差艺术透镜抽取、四根发散轴、
文档互引不断链、以及 v3.0 反平庸核心约定。
"""

from __future__ import annotations

import importlib.util
import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPTS = ROOT / "scripts"

spec = importlib.util.spec_from_file_location("explore", SCRIPTS / "explore.py")
explore = importlib.util.module_from_spec(spec)
assert spec and spec.loader
spec.loader.exec_module(explore)


class ExploreScriptTests(unittest.TestCase):
    def test_seed_is_external_and_long_enough(self):
        seed = explore.build_seed(None, 48)
        self.assertEqual(len(seed), 96)
        self.assertTrue(all(c in "0123456789abcdef" for c in seed))
        self.assertNotEqual(seed, explore.build_seed(None, 48))

    def test_explicit_seed_reproduces_lenses(self):
        given = "ab" * 48
        self.assertEqual(explore.build_seed(given, 48), given)
        self.assertEqual(
            explore.pick_lenses(given, 3),
            explore.pick_lenses(given, 3),
        )
        self.assertEqual(len(set(explore.pick_lenses(given, 4))), 4)

    def test_rejects_non_hex_seed(self):
        with self.assertRaises(ValueError):
            explore.build_seed("not-hex-zz", 48)

    def test_prompt_drives_art_direction_without_stifling_shackles(self):
        prompt = explore.build_prompt("ab" * 48, "一个作品集首页", 3)
        for needle in (
            "世界观与空间隐喻",
            "第一眼视觉奇观",
            "光影、材质与色彩张力",
            "物理交互与把玩节奏",
            "只换主色",
            "Specificity",
            "先不写实现代码",
        ):
            with self.subTest(needle=needle):
                self.assertIn(needle, prompt)
        # v3.0 发散期不再捆死单风格/严格 token 禁令
        for forbidden in ("一个页面只用一种风格", "不写裸值"):
            with self.subTest(forbidden=forbidden):
                self.assertNotIn(forbidden, prompt)

    def test_cli_runs_and_json_is_parseable(self):
        result = subprocess.run(
            [sys.executable, str(SCRIPTS / "explore.py"), "--json", "--task", "测试"],
            cwd=ROOT, capture_output=True, text=True, check=True,
        )
        payload = json.loads(result.stdout)
        self.assertEqual(payload["task"], "测试")
        self.assertTrue(payload["ephemeral"])
        self.assertEqual(payload["source"], "secrets.token_hex (external)")
        self.assertEqual(len(payload["axes"]), 4)
        self.assertEqual(len(payload["lenses"]), 3)

    def test_cli_rejects_invalid_count(self):
        result = subprocess.run(
            [sys.executable, str(SCRIPTS / "explore.py"), "--count", "1"],
            cwd=ROOT, capture_output=True, text=True,
        )
        self.assertNotEqual(result.returncode, 0)


class WorkflowDocTests(unittest.TestCase):
    def test_new_docs_exist(self):
        for relative in (
            "docs/EXPLORING.md", "docs/REVIEW.md",
            "references/ai-design-workflow/NOTES.md",
        ):
            with self.subTest(relative=relative):
                self.assertTrue((ROOT / relative).is_file(), relative)

    def test_review_uses_art_director_rubric_and_keeps_score_out_of_lint(self):
        text = (ROOT / "docs" / "REVIEW.md").read_text(encoding="utf-8")
        for needle in (
            "只给四样东西",
            "绝对不给",
            "最多两轮",
            "不进 `lint.py`",
            "审美评价",
            "功能验证",
            "降级",
            "艺术总监",
            "平庸不通过",
            "极简白板",
        ):
            with self.subTest(needle=needle):
                self.assertIn(needle, text)

    def test_layer5_supports_art_media_with_soul_test(self):
        text = (ROOT / "LAYERS.md").read_text(encoding="utf-8")
        for needle in ("灵魂测试", "不可替代性", "降级齐备", "不让生图模型画字", "艺术背景"):
            with self.subTest(needle=needle):
                self.assertIn(needle, text)

    def test_skill_v3_wires_art_direction_workflow(self):
        text = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        for needle in (
            "docs/EXPLORING.md",
            "docs/REVIEW.md",
            "3.1.0",
            "四步造物工作流",
            "5 条防翻车底线",
            "创作 / 惊艳模式",
            "景深叠层遮挡",
            "65%+ 视口",
            "视觉定调图",
        ):
            with self.subTest(needle=needle):
                self.assertIn(needle, text)

    def test_google_openai_notes_records_take_and_reject(self):
        text = (ROOT / "references/google-openai-skills/NOTES.md").read_text(encoding="utf-8")
        for needle in ("## 取", "## 弃", "gemini-frontend-design", "frontend-app-builder"):
            with self.subTest(needle=needle):
                self.assertIn(needle, text)

    def test_notes_records_rejections(self):
        text = (ROOT / "references/ai-design-workflow/NOTES.md").read_text(encoding="utf-8")
        for needle in ("## 弃", "9/10", "随机种子写进", "没有验证网页设计质量"):
            with self.subTest(needle=needle):
                self.assertIn(needle, text)


if __name__ == "__main__":
    unittest.main()
