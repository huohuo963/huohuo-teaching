# -*- coding: utf-8 -*-
"""构建九上第 26 章二次函数页面：python scripts/ch26/build.py"""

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
    "chapter_label": "第 26 章 二次函数",
    "chapter_crumb": "九上 · 第 26 章 二次函数",
    "chapter_eyebrow": "二次函数 · 2024 人教版 · 九上第 26 章",
    "book_label": "九年级上册",
}

PAGES = [
    ("26.1", "p2601", "30–32",
     ["二次函数 · 三个屏", "定义三看 · 一般式系数", "先化简再判断 · 5 题检测", "单文件 · 断网可用"]),
    ("26.2.1", "p2602", "33–35",
     ["y＝ax² · 三个屏", "描点画图 · a 的作用", "增减性与最值 · 5 题检测", "单文件 · 断网可用"]),
    ("26.2.2", "p2603", "36–42",
     ["平移与顶点式 · 三个屏", "左加右减 · 顶点可拖动", "开口最值增减 · 5 题检测", "单文件 · 断网可用"]),
    ("26.2.3", "p2604", "43–45",
     ["一般式配方 · 三个屏", "对称轴顶点 · 待定系数", "两条求式路径 · 5 题检测", "单文件 · 断网可用"]),
    ("26.3", "p2605", "46–50",
     ["函数与方程 · 三个屏", "交点个数 · 图象法", "不等式解集 · 5 题检测", "单文件 · 断网可用"]),
    ("26.4", "p2606", "51–55",
     ["实际问题 · 三个屏", "利润 · 面积 · 范围限制", "设列配方检验 · 5 题检测", "单文件 · 断网可用"]),
]


def main():
    only = sys.argv[1] if len(sys.argv) > 1 else ""
    out_dir = os.path.join(ROOT, "models", "9a", "26")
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
