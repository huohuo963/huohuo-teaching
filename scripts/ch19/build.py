# -*- coding: utf-8 -*-
"""构建八下第 19 章全部模型：python scripts/ch19/build.py"""

import importlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
CH16 = os.path.abspath(os.path.join(HERE, "..", "ch16"))
CH18 = os.path.abspath(os.path.join(HERE, "..", "ch18"))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
OUT = os.path.join(ROOT, "models", "8b", "19")
sys.path.insert(0, HERE)
sys.path.insert(0, CH16)
sys.path.insert(0, CH18)

import _base  # noqa: E402

META = {
    "chapter_label": "第 19 章 二次根式",
    "chapter_crumb": "八下 · 第 19 章 二次根式",
    "chapter_eyebrow": "二次根式 · 2024 人教版 · 八下第 19 章",
}

PAGES = [
    ("19.1.1", "p1911", "2–3", ["二次根式 · 两个屏", "撞边界 · 5 题检测", "被开方数≥0 / 分母>0", "单文件 · 断网可用"]),
    ("19.1.2", "p1912", "4–6", ["二次根式 · 两个屏", "面积模型 · 5 题检测", "√(a²)=|a| / 前提条件", "单文件 · 断网可用"]),
    ("19.2.1", "p1921", "7–10", ["二次根式 · 两个屏", "拆因数 · 5 题检测", "√32 拆干净 / 先化再乘", "单文件 · 断网可用"]),
    ("19.2.2", "p1922", "11–13", ["二次根式 · 两个屏", "有理化 · 5 题检测", "除法 / 共轭 / 同乘", "单文件 · 断网可用"]),
    ("19.3.1", "p1931", "14–16", ["二次根式 · 两个屏", "同类合并 · 5 题检测", "化最简 / 合并系数", "单文件 · 断网可用"]),
    ("19.3.2", "p1932", "16–17", ["二次根式 · 两个屏", "公式型 · 5 题检测", "平方差 / 完全平方 / 顺序", "单文件 · 断网可用"]),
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
