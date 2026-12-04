# -*- coding: utf-8 -*-
"""静态检查（第 16、17、18、19、20 章）：JS 语法、重复 id、引用、外部依赖、必备结构、
拖动吸附标记、整数滑杆、正文不得出现 0.x 例子长度。"""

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


def visible_text(html):
    txt = re.sub(r"<style[^>]*>.*?</style>", " ", html, flags=re.S)
    txt = re.sub(r"<script[^>]*>.*?</script>", " ", txt, flags=re.S)
    txt = re.sub(r"<[^>]+>", " ", txt)
    return txt


def check_file(path):
    global ok_all
    name = os.path.basename(path)
    html = open(path, encoding="utf-8").read()
    problems = []

    scripts = [s for s in extract(html, "script") if s.strip()]
    js = "\n;\n".join(scripts)
    js = js.replace("location.search", '""')
    tmp = os.path.join(tempfile.gettempdir(), "ch16_check.js")
    open(tmp, "w", encoding="utf-8").write(js)
    r = subprocess.run(["node", "--check", tmp], capture_output=True, text=True)
    if r.returncode != 0:
        problems.append("JS 语法：" + (r.stderr.strip().splitlines()[0] if r.stderr else "JS 语法错误"))
        print(r.stderr[:1200])

    ids = re.findall(r'\sid="([^"]+)"', html)
    dup = sorted({i for i in ids if ids.count(i) > 1})
    if dup:
        problems.append("重复 id：" + ", ".join(dup))

    # 同一 IIFE 里两块屏重复用 var 声明绘图元素，后一块会覆盖前一块的引用。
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

    # 所有透明拖动手柄必须带整数步长的 data-snap。
    # 手柄既可能写在静态 HTML 里，也可能是 JS 运行时用 G.circle(...) 创建。
    handles = 0
    handle_tags = []
    for m in re.finditer(r"<circle\b[^>]*>", html):
        if 'fill="transparent"' in m.group(0):
            handle_tags.append(m.group(0))
    for m in re.finditer(r'G\.circle\([^\n]*?fill:\s*"transparent"[^\n]*?\)', js):
        handle_tags.append(m.group(0))
    for tag in handle_tags:
        handles += 1
        sm = re.search(r'data-snap="([^"]*)"', tag) or re.search(r'"data-snap":\s*"([^"]*)"', tag)
        if not sm:
            problems.append("拖动手柄缺少 data-snap：" + tag[:110])
        else:
            try:
                if int(sm.group(1)) <= 0:
                    problems.append("data-snap 必须是正整数：" + sm.group(1))
            except ValueError:
                problems.append("data-snap 不是整数：" + sm.group(1))

    # 滑杆 min/max/step 必须是整数
    ranges = 0
    for m in re.finditer(r"<input\b[^>]*type=\"range\"[^>]*>", html):
        tag = m.group(0)
        ranges += 1
        for attr in ("min", "max", "step"):
            am = re.search(attr + r'="([^"]*)"', tag)
            if not am:
                problems.append("range 缺少整数 " + attr + "：" + tag[:110])
                continue
            try:
                if float(am.group(1)) != int(float(am.group(1))):
                    problems.append("range 的 " + attr + " 不是整数：" + am.group(1))
            except ValueError:
                problems.append("range 的 " + attr + " 不是数字：" + am.group(1))

    # 正文（去 style/script/tag）不得出现 0.x 或 2.5 这类小数例子长度。
    # 节次号（16.1、17.2）整数部分 ≥ 13，不当作长度。
    # 第 32 章是三角比，读数本身就要保留小数（如 sin30°＝0.5、tan36.9°），
    # 不适用“例子长度必须整数”的规则；其数值由 func_check 与交互探针单独校验。
    text = visible_text(html)
    bad_dec = []
    if not name.startswith("32."):
        for raw in re.findall(r"\d+\.\d+", text):
            try:
                v = float(raw)
            except ValueError:
                continue
            if v < 1 or (v < 13 and v != int(v)):
                bad_dec.append(raw)
    if bad_dec:
        problems.append("正文出现小数例子长度：" + ", ".join(sorted(set(bad_dec))[:6]))

    if problems:
        ok_all = False
        print("FAIL", name)
        for p in problems:
            print("   -", p)
    else:
        print("PASS", name, "（%d 个 id，%d 行 JS，%d 个手柄，%d 个滑杆）" % (len(ids), js.count("\n") + 1, handles, ranges))


paths = []
for ch in ("16", "17", "18"):
    paths += sorted(glob.glob(os.path.join(ROOT, "models", "8a", ch, "*.html")))
paths += sorted(glob.glob(os.path.join(ROOT, "models", "8b", "19", "*.html")))
paths += sorted(glob.glob(os.path.join(ROOT, "models", "8b", "20", "*.html")))
paths += sorted(glob.glob(os.path.join(ROOT, "models", "8b", "21", "*.html")))
paths += sorted(glob.glob(os.path.join(ROOT, "models", "8b", "22", "*.html")))
paths += sorted(glob.glob(os.path.join(ROOT, "models", "8b", "23", "*.html")))
paths += sorted(glob.glob(os.path.join(ROOT, "models", "8b", "24", "*.html")))
paths += sorted(glob.glob(os.path.join(ROOT, "models", "9a", "25", "*.html")))
paths += sorted(glob.glob(os.path.join(ROOT, "models", "9a", "26", "*.html")))
paths += sorted(glob.glob(os.path.join(ROOT, "models", "9a", "27", "*.html")))
paths += sorted(glob.glob(os.path.join(ROOT, "models", "9a", "28", "*.html")))
paths += sorted(glob.glob(os.path.join(ROOT, "models", "9a", "29", "*.html")))
paths += sorted(glob.glob(os.path.join(ROOT, "models", "9b", "30", "*.html")))
paths += sorted(glob.glob(os.path.join(ROOT, "models", "9b", "31", "*.html")))
paths += sorted(glob.glob(os.path.join(ROOT, "models", "9b", "32", "*.html")))
paths += sorted(glob.glob(os.path.join(ROOT, "models", "9b", "33", "*.html")))
paths += sorted(glob.glob(os.path.join(ROOT, "models", "9b", "34", "*.html")))
if not paths:
    print("FAIL 没有找到 models/8a/16、17、18、models/8b/19、20、21、22、23、24 或 models/9a/25、26、27、28、29 下的页面")
    sys.exit(1)
for p in paths:
    check_file(p)

print()
print("全部通过" if ok_all else "存在失败")
sys.exit(0 if ok_all else 1)
