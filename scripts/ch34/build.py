# -*- coding: utf-8 -*-
"""构建九下第 34 章随机事件的概率：python scripts/ch34/build.py"""

import importlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
CH16 = os.path.abspath(os.path.join(HERE, "..", "ch16"))
CH18 = os.path.abspath(os.path.join(HERE, "..", "ch18"))
CH19 = os.path.abspath(os.path.join(HERE, "..", "ch19"))
CH22 = os.path.abspath(os.path.join(HERE, "..", "ch22"))
CH25 = os.path.abspath(os.path.join(HERE, "..", "ch25"))
CH29 = os.path.abspath(os.path.join(HERE, "..", "ch29"))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
for p in (HERE, CH16, CH18, CH19, CH22, CH25, CH29):
    if p not in sys.path:
        sys.path.insert(0, p)

import _base  # noqa: E402

PAGES = [
    {
        "dir": "34", "id": "34.1.1", "mod": "p3401", "page": "98–101",
        "label": "第 34 章 随机事件的概率",
        "crumb": "九下 · 第 34 章 随机事件的概率",
        "eyebrow": "随机事件的概率 · 2024 人教版 · 九下第 34 章",
        "bad": ["随机事件 · 三个屏", "必然 / 不可能 / 随机", "固定序列摸球 · 5 题检测", "单文件 · 断网可用"],
    },
    {
        "dir": "34", "id": "34.1.2", "mod": "p3402", "page": "102–105",
        "label": "第 34 章 随机事件的概率",
        "crumb": "九下 · 第 34 章 随机事件的概率",
        "eyebrow": "随机事件的概率 · 2024 人教版 · 九下第 34 章",
        "bad": ["概率 · 三个屏", "转盘 · P(A)=m/n", "等可能前提 · 5 题检测", "单文件 · 断网可用"],
    },
    {
        "dir": "34", "id": "34.2.1", "mod": "p3403", "page": "109–111",
        "label": "第 34 章 随机事件的概率",
        "crumb": "九下 · 第 34 章 随机事件的概率",
        "eyebrow": "随机事件的概率 · 2024 人教版 · 九下第 34 章",
        "bad": ["列表法 · 三个屏", "有放回 9 种 / 不放回 6 种", "逐行生成 · 5 题检测", "单文件 · 断网可用"],
    },
    {
        "dir": "34", "id": "34.2.2", "mod": "p3404", "page": "112–116",
        "label": "第 34 章 随机事件的概率",
        "crumb": "九下 · 第 34 章 随机事件的概率",
        "eyebrow": "随机事件的概率 · 2024 人教版 · 九下第 34 章",
        "bad": ["树状图 · 三个屏", "2→4→8 逐层生成", "恰好两次正面 · 5 题检测", "单文件 · 断网可用"],
    },
    {
        "dir": "34", "id": "34.3", "mod": "p3405", "page": "117–122",
        "label": "第 34 章 随机事件的概率",
        "crumb": "九下 · 第 34 章 随机事件的概率",
        "eyebrow": "随机事件的概率 · 2024 人教版 · 九下第 34 章",
        "bad": ["频率估计概率 · 三个屏", "固定序列 2000 次", "频率折线 · 5 题检测", "单文件 · 断网可用"],
    },
]


def main():
    only = sys.argv[1] if len(sys.argv) > 1 else ""
    for it in PAGES:
        if only and not (it["id"].startswith(only) or it["dir"] == only):
            continue
        m = importlib.import_module(it["mod"])
        out_dir = os.path.join(ROOT, "models", "9b", it["dir"])
        if not os.path.isdir(out_dir):
            os.makedirs(out_dir)
        page_d = {
            "id": it["id"],
            "page": it["page"],
            "title": m.TITLE,
            "subtitle": m.SUBTITLE,
            "badges": _base.badges(it["bad"]),
            "goal": m.GOAL,
            "sections": m.SECTIONS,
            "teacher": m.TEACHER,
            "script": m.SCRIPT,
            "extra_css": getattr(m, "EXTRA_CSS", ""),
            "chapter_label": it["label"],
            "chapter_crumb": it["crumb"],
            "chapter_eyebrow": it["eyebrow"],
            "book_label": "九年级下册",
        }
        html = _base.render(page_d)
        out = os.path.join(out_dir, it["id"] + ".html")
        with open(out, "w", encoding="utf-8", newline="\n") as f:
            f.write(html)
        print("OK", it["dir"], it["id"], len(html), "bytes")


if __name__ == "__main__":
    main()
