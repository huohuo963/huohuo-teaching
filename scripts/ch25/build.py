# -*- coding: utf-8 -*-
"""构建九上第 25 章一元二次方程页面：python scripts/ch25/build.py"""

import importlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
CH16 = os.path.abspath(os.path.join(HERE, "..", "ch16"))
CH18 = os.path.abspath(os.path.join(HERE, "..", "ch18"))
CH19 = os.path.abspath(os.path.join(HERE, "..", "ch19"))
CH22 = os.path.abspath(os.path.join(HERE, "..", "ch22"))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, HERE)
sys.path.insert(0, CH16)
sys.path.insert(0, CH18)
sys.path.insert(0, CH19)
sys.path.insert(0, CH22)

import _base  # noqa: E402

META = {
    "chapter_label": "第 25 章 一元二次方程",
    "chapter_crumb": "九上 · 第 25 章 一元二次方程",
    "chapter_eyebrow": "一元二次方程 · 2024 人教版 · 九上第 25 章",
    "book_label": "九年级上册",
}

PAGES = [
    ("25.1", "p2501", "2–4",
     ["一元二次方程 · 三个屏", "定义三看 · 一般形式", "先化简再判断 · 5 题检测", "单文件 · 断网可用"]),
    ("25.2.1", "p2502", "5–9",
     ["配方法 · 三个屏", "直接开平方 · 配方五步", "系数化 1 · 5 题检测", "单文件 · 断网可用"]),
    ("25.2.2", "p2503", "10–13",
     ["公式法 · 三个屏", "求根公式推导 · Δ 三情况", "分步代入 · 5 题检测", "单文件 · 断网可用"]),
    ("25.2.3", "p2504", "14–16",
     ["因式分解法 · 三个屏", "提公因式 · 十字相乘", "方法选择 · 5 题检测", "单文件 · 断网可用"]),
    ("25.2.4", "p2505", "17",
     ["根与系数 · 三个屏", "两根和积 · 系数对照", "已知一根求另一根 · 5 题检测", "单文件 · 断网可用"]),
    ("25.3", "p2506", "20–24",
     ["实际问题 · 三个屏", "降价率 · 面积 · 传播", "设列解验答 · 5 题检测", "单文件 · 断网可用"]),
]


def main():
    only = sys.argv[1] if len(sys.argv) > 1 else ""
    out_dir = os.path.join(ROOT, "models", "9a", "25")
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
