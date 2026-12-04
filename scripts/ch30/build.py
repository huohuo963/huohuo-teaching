# -*- coding: utf-8 -*-
"""生成九下第 30 章反比例函数三页（单文件、零依赖）。

用法：
  python scripts/ch30/build.py            # 构建三页
  python scripts/ch30/build.py 30.1.2     # 只构建一页
"""
import importlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
CH16 = os.path.abspath(os.path.join(HERE, "..", "ch16"))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
for p in (HERE, CH16):
    if p not in sys.path:
        sys.path.insert(0, p)

import _base  # noqa: E402
from _inverse import INV_CSS, INV_JS  # noqa: E402

PAGES = [
    {
        "id": "30.1.1", "mod": "p3001", "page": "2–5",
        "title": "反比例函数的概念",
        "subtitle": "先把 y＝k/x 认成 xy＝k：k≠0，x≠0；再用矩形面积验证乘积不变。",
        "bad": ["反比例函数 · 三个屏", "三种写法", "k≠0 · 矩形面积", "5 题检测", "单文件 · 断网可用"],
    },
    {
        "id": "30.1.2", "mod": "p3002", "page": "6–12",
        "title": "反比例函数的图象和性质",
        "subtitle": "拖 k 看象限，守住「每个分支内」的增减性，再拖点验证 |k| 的面积。",
        "bad": ["图象与性质 · 四个屏", "k 与象限", "分支内增减 · |k| 面积", "交点对称 · 5 题检测", "单文件 · 断网可用"],
    },
    {
        "id": "30.2", "mod": "p3003", "page": "13–17",
        "title": "实际问题与反比例函数",
        "subtitle": "压强、工程、行程三个情境共用一个 y＝k/x 模型；先看 x＞0，再决定只画哪一支。",
        "bad": ["实际问题 · 三个屏", "压强 / 工程 / 行程", "只有一支 · 建模四步", "5 题检测", "单文件 · 断网可用"],
    },
]


def sections_of(mod):
    names = sorted(n for n in dir(mod) if n.startswith("SECTION_"))
    html = "\n".join(getattr(mod, n) for n in names)
    if getattr(mod, "SUMMARY", ""):
        html += "\n" + mod.SUMMARY
    return html


def quiz_section(mod):
    items = []
    for stem, opts, ans, fb in mod.QUIZ:
        items.append({
            "stem": stem,
            "opts": [(t, i == ans) for i, t in enumerate(opts)],
            "fb": fb,
        })
    return (
        '<section id="quizSec">\n'
        '  <div class="sec-head"><span class="sec-no">06</span><h2>当堂检测：5 题</h2></div>\n'
        '  <p class="sec-sub">选中即判对错，下面有解析。做完可重做；不计入任何记录。</p>\n'
        + _base.quiz_block(items) +
        '\n  <div class="quiz__bar"><span id="quizStat">已答 0 / 5 · 答对 0</span>'
        '<button class="btn" type="button" id="quizReset">重做</button></div>\n'
        '</section>'
    )


def main(argv):
    only = argv[1] if len(argv) > 1 else ""
    for it in PAGES:
        if only and only != it["id"]:
            continue
        mod = importlib.import_module(it["mod"])
        page_d = {
            "id": it["id"],
            "page": it["page"],
            "title": mod.TITLE,
            "subtitle": mod.SUBTITLE,
            "badges": _base.badges(it["bad"]),
            "goal": mod.GOAL,
            "sections": sections_of(mod) + "\n" + quiz_section(mod),
            "teacher": mod.TEACH,
            "script": INV_JS + "\n" + mod.SCRIPT,
            "extra_css": INV_CSS,
            "chapter_label": "第 30 章 反比例函数",
            "chapter_crumb": "九下 · 第 30 章 反比例函数",
            "chapter_eyebrow": "反比例函数 · 2024 人教版 · 九下第 30 章",
            "book_label": "九年级下册",
        }
        html = _base.render(page_d)
        out = os.path.join(ROOT, "models", "9b", "30", it["id"] + ".html")
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w", encoding="utf-8", newline="\n") as f:
            f.write(html)
        print("OK 30", it["id"], len(html.encode("utf-8")), "bytes")


if __name__ == "__main__":
    main(sys.argv)
