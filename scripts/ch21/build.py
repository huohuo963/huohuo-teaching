# -*- coding: utf-8 -*-
"""构建八下第 21 章平行四边形两页：python scripts/ch21/build.py"""

import importlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
CH16 = os.path.abspath(os.path.join(HERE, "..", "ch16"))
CH19 = os.path.abspath(os.path.join(HERE, "..", "ch19"))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
OUT = os.path.join(ROOT, "models", "8b", "21")
sys.path.insert(0, HERE)
sys.path.insert(0, CH16)
sys.path.insert(0, CH19)

import _base  # noqa: E402

META = {
    "chapter_label": "第 21 章 四边形",
    "chapter_crumb": "八下 · 第 21 章 四边形",
    "chapter_eyebrow": "四边形 · 2024 人教版 · 八下第 21 章",
    "book_label": "八年级下册",
}

PAGES = [
    ("21.1.1", "p2111", "53–56", ["四边形 · 两个屏", "内角和 360° · 分步链", "拖动整数吸附 · 5 题检测", "单文件 · 断网可用"]),
    ("21.1.2", "p2112", "57–61", ["多边形 · 两个屏", "内角和公式 · 外角和", "边数切换 · 5 题检测", "单文件 · 断网可用"]),
    ("21.2.1", "p2121", "62–67", ["平行四边形 · 两个屏", "边角性质 · 对角线", "拖动整数吸附 · 5 题检测", "单文件 · 断网可用"]),
    ("21.2.2", "p2122", "68–72", ["五个判定 · 两个屏", "同一组对边 · 反例", "等腰梯形 · 5 题检测", "单文件 · 断网可用"]),
    ("21.3.1", "p2131", "75–81", ["矩形 · 三个屏", "一般→特殊 · 性质判定", "滑杆整数角 · 5 题检测", "单文件 · 断网可用"]),
    ("21.3.2", "p2132", "82–88", ["菱形 · 三个屏", "邻边相等 · 对角线垂直", "滑杆整数边 · 5 题检测", "单文件 · 断网可用"]),
    ("21.3.3", "p2133", "89–95", ["正方形 · 三个屏", "矩形∩菱形 · 包含关系", "根号横线 · 5 题检测", "单文件 · 断网可用"]),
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
