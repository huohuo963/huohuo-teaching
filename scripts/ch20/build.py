# -*- coding: utf-8 -*-
"""构建八下第 20 章全部模型：python scripts/ch20/build.py"""

import importlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
CH16 = os.path.abspath(os.path.join(HERE, "..", "ch16"))
CH18 = os.path.abspath(os.path.join(HERE, "..", "ch18"))
CH19 = os.path.abspath(os.path.join(HERE, "..", "ch19"))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
OUT = os.path.join(ROOT, "models", "8b", "20")
sys.path.insert(0, HERE)
sys.path.insert(0, CH16)
sys.path.insert(0, CH18)
sys.path.insert(0, CH19)

import _base  # noqa: E402

META = {
    "chapter_label": "第 20 章 勾股定理",
    "chapter_crumb": "八下 · 第 20 章 勾股定理",
    "chapter_eyebrow": "勾股定理 · 2024 人教版 · 八下第 20 章",
    "book_label": "八年级下册",
}

PAGES = [
    ("20.1.1", "p2011", "30–32", ["勾股定理 · 两个屏", "网格探究 · 5 题检测", "3-4-5 / 5-12-13 / 8-15-17", "单文件 · 断网可用"]),
    ("20.1.2", "p2012", "33–37", ["勾股定理 · 两个屏", "求边长 · 5 题检测", "分类讨论 / 梯子问题", "单文件 · 断网可用"]),
    ("20-rd", "prd20", "38–40", ["阅读与思考 · 两个屏", "面积法证明 · 5 题检测", "赵爽弦图 / 梯形面积法", "单文件 · 断网可用"]),
    ("20.2.1", "p2021", "41–45", ["逆定理 · 两个屏", "判断 · 5 题检测", "找最长边 / SSS 证明", "单文件 · 断网可用"]),
    ("20.2.2", "p2022", "46–49", ["综合应用 · 两个屏", "网格 · 5 题检测", "等腰直角 / 勾股数", "单文件 · 断网可用"]),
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
