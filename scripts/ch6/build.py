# -*- coding: utf-8 -*-
"""构建七上第 6 章全部模型：python scripts/ch6/build.py"""

import importlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
OUT = os.path.join(ROOT, "models", "7a", "06")
sys.path.insert(0, HERE)

import _base  # noqa: E402

PAGES = [
    ("6.1.1", "p611", ["空间观念 · 长春必考", "概念型 · 5 题检测", "2 课时内容（认识图形 · 三视图 · 展开图）", "单文件 · 断网可用"]),
    ("6.1.2", "p612", ["图形构成 · 动态生成", "概念型 · 5 题检测", "面棱顶点 · 点线面体", "单文件 · 断网可用"]),
    ("6.2.1", "p621", ["符号语言 · 基本事实", "概念型 · 5 题检测", "三种语言互译", "单文件 · 断网可用"]),
    ("6.2.2", "p622", ["S 旗舰样板 · 中点与分类讨论", "证明三件事 L1–L4", "模型型 · 5 题检测", "单文件 · 断网可用"]),
    ("6.3.1", "p631", ["角的表示 · 度分秒", "概念型 · 5 题检测", "60 进制换算", "单文件 · 断网可用"]),
    ("6.3.2", "p632", ["S 旗舰样板 · 角平分线", "证明三件事 L1–L4", "模型型 · 5 题检测", "单文件 · 断网可用"]),
    ("6.3.3", "p633", ["S 旗舰样板 · 余角补角", "证明三件事 L1–L4", "模型型 · 5 题检测", "单文件 · 断网可用"]),
]


def main():
    if not os.path.isdir(OUT):
        os.makedirs(OUT)
    for pid, modname, bad in PAGES:
        path = os.path.join(HERE, modname + ".py")
        if not os.path.exists(path):
            print("SKIP", pid, "（模块未写）")
            continue
        m = importlib.import_module(modname)
        page = {
            "id": pid,
            "title": m.TITLE,
            "subtitle": m.SUBTITLE,
            "badges": _base.badges(bad),
            "goal": m.GOAL,
            "sections": m.SECTIONS,
            "teacher": m.TEACHER,
            "script": m.SCRIPT,
            "extra_css": getattr(m, "EXTRA_CSS", ""),
        }
        html = _base.render(page)
        out = os.path.join(OUT, pid + ".html")
        with open(out, "w", encoding="utf-8", newline="\n") as f:
            f.write(html)
        print("OK", pid, len(html), "bytes")


if __name__ == "__main__":
    main()
