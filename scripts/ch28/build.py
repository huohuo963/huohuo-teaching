# -*- coding: utf-8 -*-
"""构建九上第 28 章圆、第 29 章直线与圆的位置关系：python scripts/ch28/build.py"""

import importlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
CH16 = os.path.abspath(os.path.join(HERE, "..", "ch16"))
CH18 = os.path.abspath(os.path.join(HERE, "..", "ch18"))
CH19 = os.path.abspath(os.path.join(HERE, "..", "ch19"))
CH22 = os.path.abspath(os.path.join(HERE, "..", "ch22"))
CH25 = os.path.abspath(os.path.join(HERE, "..", "ch25"))
CH29 = os.path.abspath(os.path.join(HERE, "..", "ch29"))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
for p in (HERE, CH16, CH18, CH19, CH22, CH25, CH29):
    if p not in sys.path:
        sys.path.insert(0, p)

import _base  # noqa: E402

PAGES = [
    {
        "dir": "28", "id": "28.1.1", "mod": "p2801", "page": "72–75",
        "label": "第 28 章 圆", "crumb": "九上 · 第 28 章 圆", "eyebrow": "圆 · 2024 人教版 · 九上第 28 章",
        "bad": ["圆的有关概念 · 两个屏", "真圆 · 弦 · 直径 · 弧", "可拖圆上点 P · 5 题检测", "单文件 · 断网可用"],
    },
    {
        "dir": "28", "id": "28.1.2", "mod": "p2805", "page": "76–78",
        "label": "第 28 章 圆", "crumb": "九上 · 第 28 章 圆", "eyebrow": "圆 · 2024 人教版 · 九上第 28 章",
        "bad": ["过三点的圆 · 点与圆 · 三个屏", "d 与 r · 三点定圆", "外心位置 · 5 题检测", "单文件 · 断网可用"],
    },
    {
        "dir": "28", "id": "28.2.1", "mod": "p2802", "page": "79–82",
        "label": "第 28 章 圆", "crumb": "九上 · 第 28 章 圆", "eyebrow": "圆 · 2024 人教版 · 九上第 28 章",
        "bad": ["垂径定理 · 三个屏", "知二推三 · 弦心距", "3-4-5 计算 · 5 题检测", "单文件 · 断网可用"],
    },
    {
        "dir": "28", "id": "28.2.2", "mod": "p2803", "page": "83–85",
        "label": "第 28 章 圆", "crumb": "九上 · 第 28 章 圆", "eyebrow": "圆 · 2024 人教版 · 九上第 28 章",
        "bad": ["弧、弦、圆心角 · 三个屏", "同圆或等圆 · 对应关系", "可拖圆心角 · 5 题检测", "单文件 · 断网可用"],
    },
    {
        "dir": "28", "id": "28.2.3", "mod": "p2804", "page": "86–89",
        "label": "第 28 章 圆", "crumb": "九上 · 第 28 章 圆", "eyebrow": "圆 · 2024 人教版 · 九上第 28 章",
        "bad": ["圆周角定理 · 三个屏", "分类讨论 · 直径所对直角", "可拖圆周角 · 5 题检测", "单文件 · 断网可用"],
    },
    {
        "dir": "28", "id": "28.3", "mod": "p2806", "page": "90–93",
        "label": "第 28 章 圆", "crumb": "九上 · 第 28 章 圆", "eyebrow": "圆 · 2024 人教版 · 九上第 28 章",
        "bad": ["弧长和扇形面积 · 三个屏", "l=nπr/180 · S=lr/2", "r=6 整数角 · 5 题检测", "单文件 · 断网可用"],
    },
    {
        "dir": "29", "id": "29.1", "mod": "p2901", "page": "94–98",
        "label": "第 29 章 直线与圆", "crumb": "九上 · 第 29 章 直线与圆", "eyebrow": "直线与圆 · 2024 人教版 · 九上第 29 章",
        "bad": ["直线与圆 · 切线 · 三个屏", "d 与 r · 判定与性质", "连半径证垂直 · 5 题检测", "单文件 · 断网可用"],
    },
    {
        "dir": "29", "id": "29.2", "mod": "p2902", "page": "99–102",
        "label": "第 29 章 直线与圆", "crumb": "九上 · 第 29 章 直线与圆", "eyebrow": "直线与圆 · 2024 人教版 · 九上第 29 章",
        "bad": ["切线长 · 内切圆 · 三个屏", "r=2S/C · 内外心", "6-8-10 三角形 · 5 题检测", "单文件 · 断网可用"],
    },
    {
        "dir": "29", "id": "29.3", "mod": "p2903", "page": "103–106",
        "label": "第 29 章 直线与圆", "crumb": "九上 · 第 29 章 直线与圆", "eyebrow": "直线与圆 · 2024 人教版 · 九上第 29 章",
        "bad": ["正多边形和圆 · 三个屏", "中心角 · 半径 · 边心距", "正六边形 · 5 题检测", "单文件 · 断网可用"],
    },
]


def main():
    only = sys.argv[1] if len(sys.argv) > 1 else ""
    for it in PAGES:
        if only and not (it["id"].startswith(only) or it["dir"] == only):
            continue
        m = importlib.import_module(it["mod"])
        out_dir = os.path.join(ROOT, "models", "9a", it["dir"])
        if not os.path.isdir(out_dir):
            os.makedirs(out_dir)
        page_d = {
            "id": it["id"],
            "page": it["page"],
            "title": m.TITLE,
            "subtitle": m.SUBTITLE,
            "badges": _base.badges(it["bad"]),
            "goal": m.GOAL,
            "sections": m.SECTIONS,
            "teacher": m.TEACHER,
            "script": m.SCRIPT,
            "extra_css": getattr(m, "EXTRA_CSS", ""),
            "chapter_label": it["label"],
            "chapter_crumb": it["crumb"],
            "chapter_eyebrow": it["eyebrow"],
            "book_label": "九年级上册",
        }
        html = _base.render(page_d)
        out = os.path.join(out_dir, it["id"] + ".html")
        with open(out, "w", encoding="utf-8", newline="\n") as f:
            f.write(html)
        print("OK", it["dir"], it["id"], len(html), "bytes")


if __name__ == "__main__":
    main()
