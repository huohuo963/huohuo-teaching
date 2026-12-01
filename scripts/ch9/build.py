# -*- coding: utf-8 -*-
"""构建七下第 9 章全部模型：python scripts/ch9/build.py"""

import importlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
OUT = os.path.join(ROOT, "models", "7b", "09")
sys.path.insert(0, HERE)

import _base  # noqa: E402

PAGES = [
    ("9.1.1", "p911", "71–73", ["平面直角坐标系 · 两个屏", "概念型 · 5 题检测", "有序数对 / 象限与轴", "单文件 · 断网可用"]),
    ("9.1.2", "p912", "74–78", ["用坐标描述图形 · 两个屏", "操作型 · 5 题检测", "描点画图 / 换原点", "单文件 · 断网可用"]),
    ("9.2.1", "p921", "79–80", ["用坐标表示地理位置 · 一屏", "应用型 · 5 题检测", "定原点 / 写坐标", "单文件 · 断网可用"]),
    ("9.2.2", "p922", "81–85", ["用坐标表示平移 · 两个屏", "算理型 · 5 题检测", "点平移 / 图形平移", "单文件 · 断网可用"]),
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
