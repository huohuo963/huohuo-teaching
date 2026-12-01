# -*- coding: utf-8 -*-
"""构建七下第 12 章全部模型：python scripts/ch12/build.py"""

import importlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
OUT = os.path.join(ROOT, "models", "7b", "12")
sys.path.insert(0, HERE)

import _base  # noqa: E402

PAGES = [
    ("12.1.1", "p1211", "158–159", ["全面调查 · 两个屏", "概念型 · 5 题检测", "划记法逐人登记 / 调查代价", "单文件 · 断网可用"]),
    ("12.1.2", "p1212", "160–166", ["抽样调查 · 两个屏", "概念型 · 5 题检测", "换样本估计跳 / 有偏样本", "单文件 · 断网可用"]),
    ("12.2.1", "p1221", "167–171", ["扇形图、条形图和折线图 · 三个屏", "描述型 · 5 题检测", "同一组数据三种画法 / 圆心角", "单文件 · 断网可用"]),
    ("12.2.2", "p1222", "172–177", ["直方图 · 三个屏", "整理型 · 5 题检测", "组距滑杆 / 边界归属 / 与条形图比", "单文件 · 断网可用"]),
    ("12.2.3", "p1223", "178–181", ["趋势图 · 两个屏", "关系型 · 5 题检测", "折线对比 / 拖趋势线做预测", "单文件 · 断网可用"]),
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
