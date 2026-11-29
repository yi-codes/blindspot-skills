#!/usr/bin/env python3
"""艺术指导碰撞发散器（v3.0）：结合外部随机源与反差视角透镜，撞出惊艳不平庸的概念方向。

用法:
    python3 scripts/explore.py --task "个人 AI 信息流阅读器"
    python3 scripts/explore.py --count 4 --json
    python3 scripts/explore.py --seed <hex>   # 复现同一轮随机透镜组合

核心作用：
1. 用外部随机源抽取一组彼此气质反差极大的艺术指导视角（Art Direction Lenses）；
2. 强制从世界观隐喻、第一眼视觉奇观、材质光影与色彩张力、物理交互四根轴发散；
3. 发散期不套“单风格 / 严格 token / 禁装饰”紧箍咒，全力把审美上限推高。
"""

from __future__ import annotations

import argparse
import json
import random
import secrets
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# 方向之间必须在这些轴上彻底不同。只换颜色不算不同方向。
STRUCTURE_AXES = (
    "世界观与空间隐喻（如果它不是普通网页，它是一件什么实物、空间、仪器或出版物）",
    "第一眼视觉奇观与媒介（全屏艺术画作/摄影背景、程序化 SVG/Canvas 装置、巨型戏剧排版）",
    "光影、材质与色彩张力（可指认光源、材质肌理、克制区与高级局部彩光的对比）",
    "物理交互与把玩节奏（鼠标/状态响应、阻尼弹簧手感、空间连续过渡）",
)

# 8 种高辨识度艺术指导碰撞透镜，由外部随机种子打乱抽取
ART_DIRECTION_LENSES = (
    "电影暗房与聚光舞台（深邃暗部 + 单一可指认光源 + 胶片/光学镀膜细节，如 nocturne / tactile-3d）",
    "精密物理装置与航空仪表（蓝晒图纸、示波刻度、物理拨盘与实时信号脉冲，如 blueprint / terminal-mono）",
    "独立美术馆与画廊策展（极端呼吸留白、满屏作品主导、纤细索引与柔和自然光，如 gallery-wall / newsprint-grid）",
    "先锋海报与独立出版物（大胆不对称比例、强撞色/套印肌理、宣言式巨型字阶，如 bauhaus / constructivism / riso-zine）",
    "全屏艺术画布与沉浸梦境（AI 生成专属插画/摄影底图 + 通透磨砂玻璃承托层，打破方框边界）",
    "复古未来与触感玩具（晴空玻璃高光、经典窗口隐喻或 8-bit 互动巧思，如 frutiger-aero / os-desktop / pixel-arcade）",
    "装饰艺术与手工工艺（烫金细线、拱形画框、丝绸/大理石/宣纸肌理与仪式感，如 art-nouveau / deco-ceremony）",
    "极简冷峻基底 + 局部高级光学奇观（大面积干净留白或深炭基底，但在核心交互处释放迷人的彩色折射与物理动效）",
)

PROMPT = """\
【艺术指导探索任务】{task}

本次由外部随机源抽取了 {count} 个反差极大的艺术指导碰撞透镜（随机火花 `{seed_short}`，仅供打破惯性，不写进页面）：

{lenses}

请按以下步骤产出 {count} 个**足够惊艳、风格与结构截然不同**的概念方向：

1. 每个方向对应上面的一个碰撞透镜，用 3–4 句话写清：
   - **世界观与第一眼奇观（Signature）**：打开 3 秒内靠什么镇住观者？
   - **空间构图与艺术媒介**：如何打破死板的三栏方框？（明确说明是否使用全屏艺术背景/AI 生图/摄影/SVG 或 Canvas 互动装置）
   - **光影材质与色彩爆发点**：底色气质是什么？光从哪来？哪里用高级彩色或语义色阶点亮画面？
   - **专属性检验（Specificity）**：哪一个视觉或交互决定只属于这个主题、换到别的产品就不成立？
2. 差异必须打穿这四根轴：{axes}
   只换主色或圆角不算不同方向——那是换皮。
3. **反平庸自检**：
   - 如果某个方向听起来“很稳重、很安全、像常见的标准 B 端/博客模板”，直接撕掉重写！
   - 远离无脑紫蓝渐变、三列等宽圆角图标卡、两行假字空壳。
   - 如果某个方向让你既兴奋又怀疑“网页真能做得这么酷吗”，它才真的触碰到了上限。
4. 本轮只输出方向提案供拍板，**先不写实现代码**。等选定方向后，再结合 `styles/INDEX.md` 采样混搭并落齐六层质感与真实浏览器评审。
"""

OUTPUT_NOTE = """\
---
下一步：挑中最让你眼前一亮的 1 个方向写 3 句话艺术 brief → 采样/混搭 `styles/` 质感并动用定制艺术背景或 SVG/Canvas 奇观 → 实现后截真图走 `docs/REVIEW.md` 艺术总监盲审。
（随机种子仅作一次性碰撞火花，不写入 DESIGN.md 或长期记忆。）
"""


def build_seed(seed: str | None, length: int) -> str:
    if seed:
        stripped = seed.strip().lower()
        if not stripped or any(c not in "0123456789abcdef" for c in stripped):
            raise ValueError("--seed 必须是十六进制字符串")
        return stripped
    return secrets.token_hex(length)


def pick_lenses(seed: str, count: int) -> list[str]:
    rng = random.Random(int(seed, 16))
    pool = list(ART_DIRECTION_LENSES)
    rng.shuffle(pool)
    return pool[:count]


def build_prompt(seed: str, task: str, count: int) -> str:
    chosen = pick_lenses(seed, count)
    lenses_block = "\n".join(f"- 方向 {i}：{lens}" for i, lens in enumerate(chosen, start=1))
    return PROMPT.format(
        task=task,
        count=count,
        seed_short=seed[:12],
        lenses=lenses_block,
        axes="；".join(STRUCTURE_AXES),
    )


def main() -> int:
    parser = argparse.ArgumentParser(
        description="艺术指导碰撞发散器：结合外部随机源产出惊艳不平庸的概念方向提示词"
    )
    parser.add_argument(
        "--task", default="一个希望让人眼前一亮的个人产品页面",
        help="页面任务与主题描述（越具体越好）",
    )
    parser.add_argument("--count", type=int, default=3, help="候选方向数量（2-8），默认 3")
    parser.add_argument("--seed", default=None, help="复现用的十六进制种子")
    parser.add_argument("--length", type=int, default=48, help="随机字节数，默认 48")
    parser.add_argument("--json", action="store_true", help="输出 JSON 便于脚本消费")
    args = parser.parse_args()

    if args.count < 2 or args.count > 8:
        print("错误：--count 需在 2 到 8 之间", file=sys.stderr)
        return 2
    if args.length < 8 or args.length > 256:
        print("错误：--length 需在 8 到 256 之间", file=sys.stderr)
        return 2

    try:
        seed = build_seed(args.seed, args.length)
    except ValueError as error:
        print(f"错误：{error}", file=sys.stderr)
        return 2

    lenses = pick_lenses(seed, args.count)
    prompt = build_prompt(seed, args.task, args.count)

    if args.json:
        print(json.dumps({
            "seed": seed,
            "task": args.task,
            "count": args.count,
            "axes": list(STRUCTURE_AXES),
            "lenses": lenses,
            "prompt": prompt,
            "source": "secrets.token_hex (external)",
            "ephemeral": True,
        }, ensure_ascii=False, indent=2))
    else:
        print(prompt)
        print(OUTPUT_NOTE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
