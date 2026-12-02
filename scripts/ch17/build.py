# -*- coding: utf-8 -*-
"""构建八上第 17 章全部模型：python scripts/ch17/build.py"""

import importlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
CH16 = os.path.abspath(os.path.join(HERE, "..", "ch16"))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
OUT = os.path.join(ROOT, "models", "8a", "17")
sys.path.insert(0, HERE)
sys.path.insert(0, CH16)

import _base  # noqa: E402

META = {
    "chapter_label": "第 17 章 因式分解",
    "chapter_crumb": "八上 · 第 17 章 因式分解",
    "chapter_eyebrow": "因式分解 · 2024 人教版 · 八上第 17 章",
}

PAGES = [
    ("17.1", "p171", "124–127", ["因式分解 · 两个屏", "拖拽型 · 5 题检测", "公因式 / 提公因式法 / 符号陷阱", "单文件 · 断网可用"]),
    ("17.2", "p172", "128–132", ["因式分解 · 两个屏", "公式型 · 5 题检测", "平方差 / 完全平方 / 十字相乘", "单文件 · 断网可用"]),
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
