# -*- coding: utf-8 -*-
"""构建九上第 27 章旋转页面：python scripts/ch27/build.py"""

import importlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
CH16 = os.path.abspath(os.path.join(HERE, "..", "ch16"))
CH18 = os.path.abspath(os.path.join(HERE, "..", "ch18"))
CH19 = os.path.abspath(os.path.join(HERE, "..", "ch19"))
CH22 = os.path.abspath(os.path.join(HERE, "..", "ch22"))
CH25 = os.path.abspath(os.path.join(HERE, "..", "ch25"))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, HERE)
sys.path.insert(0, CH16)
sys.path.insert(0, CH18)
sys.path.insert(0, CH19)
sys.path.insert(0, CH22)
sys.path.insert(0, CH25)

import _base  # noqa: E402

META = {
    "chapter_label": "第 27 章 旋转",
    "chapter_crumb": "九上 · 第 27 章 旋转",
    "chapter_eyebrow": "旋转 · 2024 人教版 · 九上第 27 章",
    "book_label": "九年级上册",
}

PAGES = [
    ("27.1.1", "p2701", "60–62",
     ["旋转的概念与三要素 · 三个屏", "旋转中心 · 方向 · 角度", "可拖中心与角度 · 5 题检测", "单文件 · 断网可用"]),
    ("27.1.2", "p2702", "63–64",
     ["旋转的性质与作图 · 三个屏", "三条性质 · 作图三步", "正方形旋转证明链 · 5 题检测", "单文件 · 断网可用"]),
    ("27.2.1", "p2703", "65–67",
     ["中心对称 · 三个屏", "180° 旋转 · 中点性质", "概念对比 · 5 题检测", "单文件 · 断网可用"]),
    ("27.2.2", "p2704", "68–70",
     ["中心对称图形 · 三个屏", "绕自身旋转 180° 重合", "常见图形辨析 · 5 题检测", "单文件 · 断网可用"]),
    ("27.2.3", "p2705", "71",
     ["关于原点对称的点的坐标 · 三个屏", "拖动点推导坐标变化", "三种对称对比 · 5 题检测", "单文件 · 断网可用"]),
]


def main():
    only = sys.argv[1] if len(sys.argv) > 1 else ""
    out_dir = os.path.join(ROOT, "models", "9a", "27")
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
