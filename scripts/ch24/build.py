# -*- coding: utf-8 -*-
"""构建八下第 24 章数据的分析页面：python scripts/ch24/build.py"""

import importlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
CH16 = os.path.abspath(os.path.join(HERE, "..", "ch16"))
CH22 = os.path.abspath(os.path.join(HERE, "..", "ch22"))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, HERE)
sys.path.insert(0, CH16)
sys.path.insert(0, CH22)

import _base  # noqa: E402

META = {
    "chapter_label": "第 24 章 数据的分析",
    "chapter_crumb": "八下 · 第 24 章 数据的分析",
    "chapter_eyebrow": "数据的分析 · 2024 人教版 · 八下第 24 章",
    "book_label": "八年级下册",
}

PAGES = [
    ("24.1.1", "p2401", "155–162",
     ["平均数 · 三个屏", "求和÷个数 · 加权平均", "分步链 · 5 题检测", "单文件 · 断网可用"]),
    ("24.1.2", "p2402", "163–167",
     ["中位数众数 · 三个屏", "排序定位 · 频数条形图", "子集切换 · 5 题检测", "单文件 · 断网可用"]),
    ("24.2", "p2403", "168–175",
     ["方差 · 两个屏", "偏差平方 · 两组对比", "整数滑杆 · 5 题检测", "单文件 · 断网可用"]),
    ("24.3", "p2404", "176–181",
     ["四分位数 · 两个屏", "五数概括 · 箱线图", "8/9 个数切换 · 5 题检测", "单文件 · 断网可用"]),
    ("24.4", "p2405", "182–187",
     ["数据分组 · 两个屏", "组内平方和 · 切分滑杆", "组间分解 · 5 题检测", "单文件 · 断网可用"]),
]


def main():
    only = sys.argv[1] if len(sys.argv) > 1 else ""
    out_dir = os.path.join(ROOT, "models", "8b", "24")
    if not os.path.isdir(out_dir):
        os.makedirs(out_dir)
    for pid, modname, page, bad in PAGES:
        if only and not pid.startswith(only):
            continue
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
        out = os.path.join(out_dir, pid + ".html")
        with open(out, "w", encoding="utf-8", newline="\n") as f:
            f.write(html)
        print("OK", pid, len(html), "bytes")


if __name__ == "__main__":
    main()
