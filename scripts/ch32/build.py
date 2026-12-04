# -*- coding: utf-8 -*-
"""生成九下第 32 章锐角三角函数五页（单文件、零依赖）。

用法：
  python scripts/ch32/build.py            # 构建五页
  python scripts/ch32/build.py 32.1.2     # 只构建一页
"""
import importlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
CH16 = os.path.abspath(os.path.join(HERE, "..", "ch16"))
CH18 = os.path.abspath(os.path.join(HERE, "..", "ch18"))
CH19 = os.path.abspath(os.path.join(HERE, "..", "ch19"))
CH31 = os.path.abspath(os.path.join(HERE, "..", "ch31"))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
for p in (HERE, CH16, CH18, CH19, CH31):
    if p not in sys.path:
        sys.path.insert(0, p)

import _base  # noqa: E402
from _similar import SIM_CSS, SIM_JS  # noqa: E402
from _frac import FRAC_CSS  # noqa: E402
from _rad import RAD_CSS, RAD_JS  # noqa: E402
from _trig import TRIG_CSS, TRIG_JS  # noqa: E402

PAGES = [
    {
        "id": "32.1.1", "mod": "p3201", "page": "42–44",
        "title": "正弦 sin A",
        "subtitle": "在直角三角形里，∠A 的对边与斜边的比叫 sin A；三角形放大缩小，这个比不变。",
        "bad": ["正弦 · 五个屏", "拖相似三角形", "对边 ÷ 斜边", "认边四步 · 5 题检测", "单文件 · 断网可用"],
    },
    {
        "id": "32.1.2", "mod": "p3202", "page": "45–46",
        "title": "余弦 cos A、正切 tan A",
        "subtitle": "同一个直角三角形里，邻边比斜边是 cos A，对边比邻边是 tan A；三个比一起看，关系自然出来。",
        "bad": ["余弦与正切 · 四个屏", "三个比", "tan＝sin/cos", "角变大的趋势 · 5 题检测", "单文件 · 断网可用"],
    },
    {
        "id": "32.1.3", "mod": "p3203", "page": "47–48",
        "title": "特殊角的三角函数值",
        "subtitle": "30°、45°、60° 的值从 1-2-√3 与 1-1-√2 两个三角形推出来，不靠背表。",
        "bad": ["特殊角 · 五个屏", "1-2-√3", "1-1-√2", "代值计算 · 5 题检测", "单文件 · 断网可用"],
    },
    {
        "id": "32.2.1", "mod": "p3204", "page": "51–55",
        "title": "解直角三角形",
        "subtitle": "已知两个元素（至少一个不是直角），把其余三条边、两个锐角一步步求出来。",
        "bad": ["解直角三角形 · 五个屏", "五个元素", "已知两边 / 一边一角", "四步求解 · 5 题检测", "单文件 · 断网可用"],
    },
    {
        "id": "32.2.2", "mod": "p3205", "page": "56–64",
        "title": "解直角三角形的应用",
        "subtitle": "仰角俯角、坡度坡角、方位角，三张图共用一个动作：把实际情境画成直角三角形。",
        "bad": ["实际应用 · 五个屏", "仰角 / 俯角", "坡度 ≠ 坡角", "方位角 · 四步建模 · 5 题检测", "单文件 · 断网可用"],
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
            "script": RAD_JS + "\n" + SIM_JS + "\n" + TRIG_JS + "\n" + mod.SCRIPT,
            "extra_css": FRAC_CSS + RAD_CSS + SIM_CSS + TRIG_CSS,
            "chapter_label": "第 32 章 锐角三角函数",
            "chapter_crumb": "九下 · 第 32 章 锐角三角函数",
            "chapter_eyebrow": "锐角三角函数 · 2024 人教版 · 九下第 32 章",
            "book_label": "九年级下册",
        }
        html = _base.render(page_d)
        out = os.path.join(ROOT, "models", "9b", "32", it["id"] + ".html")
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w", encoding="utf-8", newline="\n") as f:
            f.write(html)
        print("OK 32", it["id"], len(html.encode("utf-8")), "bytes")


if __name__ == "__main__":
    main(sys.argv)
