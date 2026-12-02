# -*- coding: utf-8 -*-
"""构建八上第 16 章全部模型：python scripts/ch16/build.py"""

import importlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
OUT = os.path.join(ROOT, "models", "8a", "16")
sys.path.insert(0, HERE)

import _base  # noqa: E402

META = {
    "chapter_label": "第 16 章 整式的乘法",
    "chapter_crumb": "八上 · 第 16 章 整式的乘法",
    "chapter_eyebrow": "整式的乘法 · 2024 人教版 · 八上第 16 章",
}

PAGES = [
    ("16.1.1", "p1611", "97–99", ["幂的运算 · 两个屏", "拼叠型 · 5 题检测", "同底数幂相乘 / 底数不变指数相加", "单文件 · 断网可用"]),
    ("16.1.2", "p1612", "100–102", ["幂的运算 · 两个屏", "网格型 · 5 题检测", "幂的乘方 / 积的乘方 / 每个因式都乘方", "单文件 · 断网可用"]),
    ("16.2.1", "p1621", "103–105", ["整式的乘法 · 两个屏", "面积型 · 5 题检测", "单项式乘单项式 / 单项式乘多项式", "单文件 · 断网可用"]),
    ("16.2.2", "p1622", "106–107", ["整式的乘法 · 一个屏", "四块面积 · 5 题检测", "多项式乘多项式 / 合并同类项", "单文件 · 断网可用"]),
    ("16.3.1", "p1631", "108–113", ["乘法公式 · 两个屏", "剪拼型 · 5 题检测", "平方差公式 / 图形验证", "单文件 · 断网可用"]),
    ("16.3.2", "p1632", "114–118", ["乘法公式 · 一个屏", "四块面积 · 5 题检测", "完全平方公式 / 2ab 不能漏", "单文件 · 断网可用"]),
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
