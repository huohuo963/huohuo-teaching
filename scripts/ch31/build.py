# -*- coding: utf-8 -*-
"""生成九下第 31 章相似六页（单文件、零依赖）。

用法：
  python scripts/ch31/build.py            # 构建六页
  python scripts/ch31/build.py 31.2.2     # 只构建一页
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
from _similar import SIM_CSS, SIM_JS  # noqa: E402

PAGES = [
    {
        "id": "31.1", "mod": "p3101", "page": "18–24",
        "title": "图形的相似",
        "subtitle": "形状相同、对应角相等、对应边成比例；再把线段的比、比例性质与黄金分割一次理顺。",
        "bad": ["图形的相似 · 五个屏", "相似多边形", "成比例线段 · 比例性质", "黄金分割 · 5 题检测", "单文件 · 断网可用"],
    },
    {
        "id": "31.2.1", "mod": "p3102", "page": "25–28",
        "title": "平行线分线段成比例",
        "subtitle": "三条平行线截两条直线，对应线段成比例；A 型、X 型都从这一条基本事实出发。",
        "bad": ["平行线分线段 · 三个屏", "基本事实", "A 型 · X 型", "对应线段 · 5 题检测", "单文件 · 断网可用"],
    },
    {
        "id": "31.2.2", "mod": "p3103", "page": "29–35",
        "title": "三角形相似的判定",
        "subtitle": "AA、SAS、SSS 各自为什么够用；再拖顶点制造「看起来像却不相似」的反例。",
        "bad": ["相似判定 · 四个屏", "AA · SAS · SSS", "SSA 反例", "拖顶点验证 · 5 题检测", "单文件 · 断网可用"],
    },
    {
        "id": "31.2.3", "mod": "p3104", "page": "36–39",
        "title": "相似三角形的性质",
        "subtitle": "对应线段比等于相似比，周长比等于相似比，面积比等于相似比的平方；全部现场算。",
        "bad": ["相似性质 · 四个屏", "对应线段比", "周长比 · 面积比", "现场计算 · 5 题检测", "单文件 · 断网可用"],
    },
    {
        "id": "31.3", "mod": "p3105", "page": "40–44",
        "title": "相似三角形的应用",
        "subtitle": "测高、影长、平面镜三个情境共用一个相似模型；先找相似，再列比例。",
        "bad": ["相似应用 · 三个屏", "测高 / 影长 / 平面镜", "建模四步", "单位检验 · 5 题检测", "单文件 · 断网可用"],
    },
    {
        "id": "31.4", "mod": "p3106", "page": "45–50",
        "title": "位似",
        "subtitle": "对应顶点连线交于位似中心、对应边平行；再把位似搬到坐标系里算坐标。",
        "bad": ["位似 · 五个屏", "位似中心 · 位似比", "位似与相似 · 坐标位似", "面积比 · 5 题检测", "单文件 · 断网可用"],
    },
]


def sections_of(mod):
    names = sorted(n for n in dir(mod) if n.startswith("SECTION_"))
    html = "\n".join(getattr(mod, n) for n in names)
    if getattr(mod, "SUMMARY", ""):
        html += "\n" + mod.SUMMARY
    return html, len(names) + (1 if getattr(mod, "SUMMARY", "") else 0)


def quiz_section(mod, no):
    items = []
    for stem, opts, ans, fb in mod.QUIZ:
        items.append({
            "stem": stem,
            "opts": [(t, i == ans) for i, t in enumerate(opts)],
            "fb": fb,
        })
    return (
        '<section id="quizSec">\n'
        '  <div class="sec-head"><span class="sec-no">%02d</span><h2>当堂检测：5 题</h2></div>\n'
        '  <p class="sec-sub">选中即判对错，下面有解析。做完可重做；不计入任何记录。</p>\n' % no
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
        body, nsec = sections_of(mod)
        page_d = {
            "id": it["id"],
            "page": it["page"],
            "title": mod.TITLE,
            "subtitle": mod.SUBTITLE,
            "badges": _base.badges(it["bad"]),
            "goal": mod.GOAL,
            "sections": body + "\n" + quiz_section(mod, nsec + 1),
            "teacher": mod.TEACH,
            "script": SIM_JS + "\n" + mod.SCRIPT,
            "extra_css": SIM_CSS,
            "chapter_label": "第 31 章 相似",
            "chapter_crumb": "九下 · 第 31 章 相似",
            "chapter_eyebrow": "相似 · 2024 人教版 · 九下第 31 章",
            "book_label": "九年级下册",
        }
        html = _base.render(page_d)
        out = os.path.join(ROOT, "models", "9b", "31", it["id"] + ".html")
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w", encoding="utf-8", newline="\n") as f:
            f.write(html)
        print("OK 31", it["id"], len(html.encode("utf-8")), "bytes")


if __name__ == "__main__":
    main(sys.argv)
