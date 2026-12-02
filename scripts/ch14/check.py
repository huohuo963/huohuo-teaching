# -*- coding: utf-8 -*-
"""静态检查：JS 语法、重复 id、getElementById 引用、外部依赖、必备结构。"""

import glob
import os
import re
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))

ok_all = True


def extract(html, tag):
    return re.findall(r"<%s[^>]*>(.*?)</%s>" % (tag, tag), html, re.S)


for path in sorted(glob.glob(os.path.join(ROOT, "models", "8a", "14", "*.html"))):
    name = os.path.basename(path)
    html = open(path, encoding="utf-8").read()
    problems = []

    scripts = [s for s in extract(html, "script") if s.strip()]
    js = "\n;\n".join(scripts)
    js = js.replace("location.search", '""')
    tmp = os.path.join(tempfile.gettempdir(), "ch14_check.js")
    open(tmp, "w", encoding="utf-8").write(js)
    r = subprocess.run(["node", "--check", tmp], capture_output=True, text=True)
    if r.returncode != 0:
        problems.append("JS 语法：" + (r.stderr.strip().splitlines()[0] if r.stderr else "JS 语法错误"))
        print(r.stderr[:1200])

    ids = re.findall(r'\sid="([^"]+)"', html)
    dup = sorted({i for i in ids if ids.count(i) > 1})
    if dup:
        problems.append("重复 id：" + ", ".join(dup))

    # 同一 IIFE 里两块屏重复用 var 声明绘图元素，后一块会覆盖前一块的引用，
    # 前一块的图元从此不再更新（14.2.3 的 AB 残留就是这样产生的）。
    decls = re.findall(r"(?m)^    var (\w+) = (?:C6\.svg|G\.(?:line|circle|txt))\(", js)
    dup_el = sorted({n for n in decls if decls.count(n) > 1})
    if dup_el:
        problems.append("重复声明绘图元素（var 覆盖）：" + ", ".join(dup_el))

    refs = set(re.findall(r'getElementById\("([^"]+)"\)', js))
    refs |= set(re.findall(r'\$\("([^"]+)"\)', js))
    missing = sorted(r for r in refs if r not in ids)
    if missing:
        problems.append("JS 引用了不存在的 id：" + ", ".join(missing))

    if re.search(r'(src|href)="https?://', html):
        problems.append("存在外部资源引用")

    for need in ['id="quizSec"', 'id="quiz"', 'id="teacherPanel"', 'id="quizStat"']:
        if need not in html:
            problems.append("缺少 " + need)

    if problems:
        ok_all = False
        print("FAIL", name)
        for p in problems:
            print("   -", p)
    else:
        print("PASS", name, "（%d 个 id，%d 行 JS）" % (len(ids), js.count("\n") + 1))

sys.exit(0 if ok_all else 1)
