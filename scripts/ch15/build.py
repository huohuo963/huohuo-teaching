# -*- coding: utf-8 -*-
"""构建八上第 15 章全部模型：python scripts/ch15/build.py"""

import importlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
OUT = os.path.join(ROOT, "models", "8a", "15")
sys.path.insert(0, HERE)

import _base  # noqa: E402

PAGES = [
    ("15.1.1", "p1511", "62–66", ["轴对称及其性质 · 两个屏", "概念型 · 5 题检测", "轴对称图形 / 成轴对称 / 对称轴垂直平分", "单文件 · 断网可用"]),
    ("15.1.2", "p1512", "67–71", ["线段的垂直平分线 · 两个屏", "性质判定 · 5 题检测", "到两端等距 / 尺规作图", "单文件 · 断网可用"]),
    ("15.2.1", "p1521", "72–74", ["画轴对称的图形 · 两个屏", "作图型 · 5 题检测", "斜对称轴 / 找点作垂线截等距连线", "单文件 · 断网可用"]),
    ("15.2.2", "p1522", "75–77", ["用坐标表示轴对称 · 两个屏", "坐标型 · 5 题检测", "关于 x 轴 / 关于 y 轴 / 符号规律", "单文件 · 断网可用"]),
    ("15.3.1", "p1531", "78–81", ["等腰三角形 · 三个屏", "性质判定 · 5 题检测", "等边对等角 / 三线合一 / 分类讨论", "单文件 · 断网可用"]),
    ("15.3.2", "p1532", "82–85", ["等边三角形 · 三个屏", "性质判定 · 5 题检测", "三个 60° / 判定 / 含 30° 直角三角形", "单文件 · 断网可用"]),
    ("15.sp", "psp", "94–96", ["最短路径问题 · 三个屏", "应用型 · 5 题检测", "将军饮马 / 造桥选址 / 方法总结", "单文件 · 断网可用"]),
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
