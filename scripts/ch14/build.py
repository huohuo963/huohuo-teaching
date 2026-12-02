# -*- coding: utf-8 -*-
"""构建八上第 14 章全部模型：python scripts/ch14/build.py"""

import importlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
OUT = os.path.join(ROOT, "models", "8a", "14")
sys.path.insert(0, HERE)

import _base  # noqa: E402

PAGES = [
    ("14.1", "p141", "29–31", ["全等三角形及其性质 · 两个屏", "概念型 · 5 题检测", "对应边 / 对应角 / 全等符号", "单文件 · 断网可用"]),
    ("14.2.1", "p1421", "32–34", ["用 SAS 判定 · 三个屏", "判定型 · 5 题检测", "两边夹角 / 找条件 / SSA 反例", "单文件 · 断网可用"]),
    ("14.2.2", "p1422", "35–36", ["用 ASA、AAS 判定 · 三个屏", "判定型 · 5 题检测", "两角夹边 / 对边转化 / AAA 反例", "单文件 · 断网可用"]),
    ("14.2.3", "p1423", "37–41", ["用 SSS 判定与尺规作图 · 两个屏", "作图型 · 5 题检测", "三边定形 / 已知三边作三角形", "单文件 · 断网可用"]),
    ("14.2.4", "p1424", "42–45", ["用 HL 判定直角三角形全等 · 三个屏", "判定型 · 5 题检测", "斜边直角边 / 书写 / 五种判定总表", "单文件 · 断网可用"]),
    ("14.3.1", "p1431", "48–50", ["角平分线的性质 · 两个屏", "性质型 · 5 题检测", "点到两边距离 / AAS 证明", "单文件 · 断网可用"]),
    ("14.3.2", "p1432", "51–53", ["角平分线的判定 · 三个屏", "判定型 · 5 题检测", "距离相等 / 互逆 / 三条平分线", "单文件 · 断网可用"]),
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
