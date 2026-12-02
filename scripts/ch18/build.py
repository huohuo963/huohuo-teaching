# -*- coding: utf-8 -*-
"""构建八上第 18 章全部模型：python scripts/ch18/build.py"""

import importlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
CH16 = os.path.abspath(os.path.join(HERE, "..", "ch16"))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
OUT = os.path.join(ROOT, "models", "8a", "18")
sys.path.insert(0, HERE)
sys.path.insert(0, CH16)

import _base  # noqa: E402

META = {
    "chapter_label": "第 18 章 分式",
    "chapter_crumb": "八上 · 第 18 章 分式",
    "chapter_eyebrow": "分式 · 2024 人教版 · 八上第 18 章",
}

PAGES = [
    ("18.1.1", "p1811", "138–139", ["分式 · 两个屏", "撞 0 型 · 5 题检测", "分母≠0 / 分子=0", "单文件 · 断网可用"]),
    ("18.1.2", "p1812", "140–145", ["分式 · 两个屏", "积木块 · 5 题检测", "基本性质 / 约分 / 通分", "单文件 · 断网可用"]),
    ("18.2", "p182", "146–151", ["分式 · 两个屏", "因式分解 · 5 题检测", "乘除 / 颠倒相乘 / 约分", "单文件 · 断网可用"]),
    ("18.3.1", "p1831", "152–154", ["分式 · 一个屏", "分子合并 · 5 题检测", "同分母 / 分母不变", "单文件 · 断网可用"]),
    ("18.3.2", "p1832", "155–157", ["分式 · 两个屏", "通分型 · 5 题检测", "异分母 / 最简公分母", "单文件 · 断网可用"]),
    ("18.4", "p184", "158–163", ["幂 · 两个屏", "翻转型 · 5 题检测", "负指数 / 指数相加", "单文件 · 断网可用"]),
    ("18.5", "p185", "164–169", ["方程 · 两个屏", "验根型 · 5 题检测", "去分母 / 增根 / 无解", "单文件 · 断网可用"]),
]


def main():
    if not os.path.isdir(OUT):
        os.makedirs(OUT)
    for pid, modname, page, bad in PAGES:
        m = importlib.import_module(modname)
        page_d = {
            "id": pid,
            "page": page,
            "title": m.TITLE,
            "subtitle": m.SUBTITLE,
            "badges": _base.badges(bad),
            "goal": m.GOAL,
            "sections": m.SECTIONS,
            "teacher": m.TEACHER,
            "script": m.SCRIPT,
            "extra_css": getattr(m, "EXTRA_CSS", ""),
        }
        page_d.update(META)
        html = _base.render(page_d)
        out = os.path.join(OUT, pid + ".html")
        with open(out, "w", encoding="utf-8", newline="\n") as f:
            f.write(html)
        print("OK", pid, len(html), "bytes")


if __name__ == "__main__":
    main()
