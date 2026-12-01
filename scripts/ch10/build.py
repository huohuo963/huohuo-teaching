# -*- coding: utf-8 -*-
"""构建七下第 10 章全部模型：python scripts/ch10/build.py"""

import importlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
OUT = os.path.join(ROOT, "models", "7b", "10")
sys.path.insert(0, HERE)

import _base  # noqa: E402

PAGES = [
    ("10.1", "p101", "95–97", ["二元一次方程组 · 三个屏", "概念型 · 5 题检测", "无数解成线 / 两线交点", "单文件 · 断网可用"]),
    ("10.2.1", "p1021", "98–101", ["代入消元法 · 两个屏", "算理型 · 5 题检测", "亲手替换 / 选变形", "单文件 · 断网可用"]),
    ("10.2.2", "p1022", "102–107", ["加减消元法 · 两个屏", "算理型 · 5 题检测", "同列抵消 / 配系数", "单文件 · 断网可用"]),
    ("10.3", "p103", "108–113", ["实际问题与二元一次方程组 · 两个屏", "应用型 · 5 题检测", "找关系 / 方案分配", "单文件 · 断网可用"]),
    ("10.4", "p104", "114–118（选学）", ["三元一次方程组 · 一个屏", "选学 · 5 题检测", "三元 → 二元 → 一元", "单文件 · 断网可用"]),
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
