# -*- coding: utf-8 -*-
"""构建七下第 11 章全部模型：python scripts/ch11/build.py"""

import importlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
OUT = os.path.join(ROOT, "models", "7b", "11")
sys.path.insert(0, HERE)

import _base  # noqa: E402

PAGES = [
    ("11.1.1", "p1111", "128–129", ["不等式及其解集 · 两个屏", "概念型 · 5 题检测", "解集成段 / 端点归属", "单文件 · 断网可用"]),
    ("11.1.2", "p1112", "130–135", ["不等式的性质 · 两个屏", "算理型 · 5 题检测", "乘负数撞反例 / 变号", "单文件 · 断网可用"]),
    ("11.2", "p112", "138–144", ["一元一次不等式 · 三个屏", "解法与应用 · 5 题检测", "解集不变 / 整数解 / 至少最多", "单文件 · 断网可用"]),
    ("11.3", "p113", "145–147", ["一元一次不等式组 · 两个屏", "算理型 · 5 题检测", "拖区间看交集 / 无解", "单文件 · 断网可用"]),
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
        html = _base.render(page_d)
        out = os.path.join(OUT, pid + ".html")
        with open(out, "w", encoding="utf-8", newline="\n") as f:
            f.write(html)
        print("OK", pid, len(html), "bytes")


if __name__ == "__main__":
    main()
