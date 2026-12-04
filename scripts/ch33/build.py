# -*- coding: utf-8 -*-
"""生成九下第 33 章投影与视图五页（单文件、零依赖）。

用法：
  python scripts/ch33/build.py            # 构建五页
  python scripts/ch33/build.py 33.2.1     # 只构建一页
"""
import importlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
CH16 = os.path.abspath(os.path.join(HERE, "..", "ch16"))
CH18 = os.path.abspath(os.path.join(HERE, "..", "ch18"))
CH19 = os.path.abspath(os.path.join(HERE, "..", "ch19"))
CH31 = os.path.abspath(os.path.join(HERE, "..", "ch31"))
CH32 = os.path.abspath(os.path.join(HERE, "..", "ch32"))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
for p in (HERE, CH16, CH18, CH19, CH31, CH32):
    if p not in sys.path:
        sys.path.insert(0, p)

import _base  # noqa: E402
from _similar import SIM_CSS, SIM_JS  # noqa: E402
from _frac import FRAC_CSS  # noqa: E402
from _rad import RAD_CSS, RAD_JS  # noqa: E402
from _trig import TRIG_CSS, TRIG_JS  # noqa: E402
from _proj import PROJ_CSS, PROJ_JS  # noqa: E402

PAGES = [
    {
        "id": "33.1.1", "mod": "p3301", "page": "71–72",
        "bad": ["投影 · 五个屏", "拖影子端点", "平行 vs 中心", "影长成比例", "单文件 · 断网可用"],
    },
    {
        "id": "33.1.2", "mod": "p3302", "page": "72–75",
        "bad": ["正投影 · 五个屏", "滑杆改倾斜角", "投影＝AB·cosθ", "三种情形", "单文件 · 断网可用"],
    },
    {
        "id": "33.2.1", "mod": "p3303", "page": "76–82",
        "bad": ["三视图 · 五个屏", "等轴测长方体", "长对正", "高平齐 · 宽相等", "单文件 · 断网可用"],
    },
    {
        "id": "33.2.2", "mod": "p3304", "page": "82–85",
        "bad": ["还原几何体 · 五个屏", "点格子搭立方体", "三视图实时更新", "虚线 · 数个数", "单文件 · 断网可用"],
    },
    {
        "id": "33.3", "mod": "p3305", "page": "86–87",
        "bad": ["制作立体模型 · 阅读实践", "正方体展开图", "制作四步", "视图与应用", "单文件 · 断网可用"],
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
            "script": RAD_JS + "\n" + SIM_JS + "\n" + TRIG_JS + "\n" + PROJ_JS + "\n" + mod.SCRIPT,
            "extra_css": FRAC_CSS + RAD_CSS + SIM_CSS + TRIG_CSS + PROJ_CSS,
            "chapter_label": "第 33 章 投影与视图",
            "chapter_crumb": "九下 · 第 33 章 投影与视图",
            "chapter_eyebrow": "投影与视图 · 2024 人教版 · 九下第 33 章",
            "book_label": "九年级下册",
        }
        html = _base.render(page_d)
        out = os.path.join(ROOT, "models", "9b", "33", it["id"] + ".html")
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w", encoding="utf-8", newline="\n") as f:
            f.write(html)
        print("OK 33", it["id"], len(html.encode("utf-8")), "bytes")


if __name__ == "__main__":
    main(sys.argv)
