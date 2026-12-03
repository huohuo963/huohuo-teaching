# -*- coding: utf-8 -*-
"""构建八下第 22/23 章函数与一次函数页面：python scripts/ch22/build.py"""

import importlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
CH16 = os.path.abspath(os.path.join(HERE, "..", "ch16"))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, HERE)
sys.path.insert(0, CH16)

import _base  # noqa: E402

META = {
    "22": {
        "chapter_label": "第 22 章 函数",
        "chapter_crumb": "八下 · 第 22 章 函数",
        "chapter_eyebrow": "函数 · 2024 人教版 · 八下第 22 章",
        "book_label": "八年级下册",
    },
    "23": {
        "chapter_label": "第 23 章 一次函数",
        "chapter_crumb": "八下 · 第 23 章 一次函数",
        "chapter_eyebrow": "一次函数 · 2024 人教版 · 八下第 23 章",
        "book_label": "八年级下册",
    },
}

PAGES = [
    ("22.1.1", "p2201", "97–106", "22",
     ["函数概念 · 三个屏", "竖线检验 · 取值范围", "拖动整数吸附 · 5 题检测", "单文件 · 断网可用"]),
    ("22.2.1", "p2202", "107–119", "22",
     ["三种表示 · 三个屏", "描点三步 · 读图", "分步链 · 5 题检测", "单文件 · 断网可用"]),
    ("23.1.1", "p2301", "121–123", "23",
     ["一次函数 · 三个屏", "k、b 辨认 · 正比例", "整数滑杆 · 5 题检测", "单文件 · 断网可用"]),
    ("23.2.1", "p2302", "124–133", "23",
     ["图象性质 · 三个屏", "k 增减 · b 平移", "待定系数法 · 5 题检测", "单文件 · 断网可用"]),
    ("23.3", "p2303", "134–137", "23",
     ["三个关联 · 三个屏", "方程 · 不等式 · 方程组", "整数滑杆 · 5 题检测", "单文件 · 断网可用"]),
    ("23.4", "p2304", "138–149", "23",
     ["实际应用 · 两个屏", "分段计费 · 方案选择", "整数滑杆 · 5 题检测", "单文件 · 断网可用"]),
]


def main():
    only = sys.argv[1] if len(sys.argv) > 1 else ""
    for pid, modname, page, chap, bad in PAGES:
        if only and chap != only:
            continue
        out_dir = os.path.join(ROOT, "models", "8b", chap)
        if not os.path.isdir(out_dir):
            os.makedirs(out_dir)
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
        page_d.update(META[chap])
        html = _base.render(page_d)
        out = os.path.join(out_dir, pid + ".html")
        with open(out, "w", encoding="utf-8", newline="\n") as f:
            f.write(html)
        print("OK", pid, len(html), "bytes")


if __name__ == "__main__":
    main()
