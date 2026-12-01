# -*- coding: utf-8 -*-
"""构建七下第 8 章全部模型：python scripts/ch8/build.py"""

import importlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
OUT = os.path.join(ROOT, "models", "7b", "08")
sys.path.insert(0, HERE)

import _base  # noqa: E402

PAGES = [
    ("8.1", "p81", "47–54", ["平方根 · 三个屏", "概念型 · 5 题检测", "平方根 / 算术平方根 / 往返", "单文件 · 断网可用"]),
    ("8.2", "p82", "55–57", ["立方根 · 两个屏", "概念型 · 5 题检测", "负体积 · 平方根对照", "单文件 · 断网可用"]),
    ("8.3", "p83", "59–64", ["无理数 · 数轴 · 运算", "概念型 · 5 题检测", "π 滚动 · 一一对应", "单文件 · 断网可用"]),
    ("8-rd", "p8rd", "58", ["阅读与思考 · 反证法", "一屏 · 5 题检测", "√2 不是有理数", "单文件 · 断网可用"]),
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
