# -*- coding: utf-8 -*-
"""构建八上第 13 章全部模型：python scripts/ch13/build.py"""

import importlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
OUT = os.path.join(ROOT, "models", "8a", "13")
sys.path.insert(0, HERE)

import _base  # noqa: E402

PAGES = [
    ("13.1", "p131", "2–4", ["三角形的概念 · 两个屏", "概念型 · 5 题检测", "三点共线 / 按角按边分类", "单文件 · 断网可用"]),
    ("13.2.1", "p1321", "5–6", ["三角形的边 · 三个屏", "关系型 · 5 题检测", "三边关系 / 第三边范围 / 稳定性", "单文件 · 断网可用"]),
    ("13.2.2", "p1322", "7–10", ["中线、角平分线、高 · 三个屏", "作图型 · 5 题检测", "三种线段 / 钝角高在形外 / 三线共点", "单文件 · 断网可用"]),
    ("13.3.1", "p1331", "11–14", ["三角形的内角 · 三个屏", "证明型 · 5 题检测", "内角和证明 / 直角三角形互余", "单文件 · 断网可用"]),
    ("13.3.2", "p1332", "15–17", ["三角形的外角 · 三个屏", "证明型 · 5 题检测", "外角定义 / 外角性质 / 外角和", "单文件 · 断网可用"]),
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
