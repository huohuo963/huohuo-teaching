# -*- coding: utf-8 -*-
"""构建七下第 7 章全部模型：python scripts/ch7/build.py"""

import importlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
OUT = os.path.join(ROOT, "models", "7b", "07")
sys.path.insert(0, HERE)

import _base  # noqa: E402

PAGES = [
    ("7.1.1", "p711", "9", ["对角关系 · 长春工具角", "概念型 · 5 题检测", "邻补角 · 对顶角", "单文件 · 断网可用"]),
    ("7.1.2", "p712", "10", ["垂直 · 垂线段最短", "模型型 · 5 题检测", "条件破坏：偏离垂足", "单文件 · 断网可用"]),
    ("7.1.3", "p713", "14", ["三线八角 · 截线转动", "概念型 · 5 题检测", "同位角 · 内错角 · 同旁内角", "单文件 · 断网可用"]),
    ("7.2.1", "p721", "18", ["平行公理 · 有且只有", "概念型 · 5 题检测", "同一平面内 · 推论", "单文件 · 断网可用"]),
    ("7.2.2", "p722", "20", ["S 旗舰样板 · 判定", "证明三件事 L1–L4", "判定/性质镜像表", "单文件 · 断网可用"]),
    ("7.2.3", "p723", "22", ["S 旗舰样板 · 性质", "证明三件事 L1–L4", "拐点问题 · 条件破坏", "单文件 · 断网可用"]),
    ("7.3", "p73", "29", ["命题真假 · 反例", "概念型 · 5 题检测", "定义 · 定理 · 证明", "单文件 · 断网可用"]),
    ("7.4", "p74", "33", ["平移 · 对应点连线", "模型型 · 5 题检测", "网格作图 · 坐标", "单文件 · 断网可用"]),
]


def main():
    if not os.path.isdir(OUT):
        os.makedirs(OUT)
    for pid, modname, page, bad in PAGES:
        path = os.path.join(HERE, modname + ".py")
        if not os.path.exists(path):
            print("SKIP", pid, "（模块未写）")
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
        html = _base.render(page_d)
        out = os.path.join(OUT, pid + ".html")
        with open(out, "w", encoding="utf-8", newline="\n") as f:
            f.write(html)
        print("OK", pid, len(html), "bytes")


if __name__ == "__main__":
    main()
