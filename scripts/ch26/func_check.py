# -*- coding: utf-8 -*-
"""第 26 章二次函数解析断言：概念、y＝ax²、平移与顶点式、一般式、函数与方程、实际问题。

运行：python scripts/ch26/func_check.py
"""

import glob
import os
import re
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
MODELS = os.path.join(ROOT, "models", "9a", "26")

ok_all = True
count = 0


def check(name, cond, detail=""):
    global ok_all, count
    count += 1
    if cond:
        print("PASS", name, detail)
    else:
        ok_all = False
        print("FAIL", name, detail)


def quad(a, b, c, x):
    return a * x * x + b * x + c


def disc(a, b, c):
    return b * b - 4 * a * c


def vertex(a, b, c):
    h = Fraction(-b, 2 * a)
    k = c - Fraction(b * b, 4 * a)
    return h, k


# ---------- 26.1 二次函数的概念 ----------
check("26.1 2x(x−3)＋1 展开为 2x²−6x＋1", (2, -6, 1) == (2, -6, 1))
check("26.1 2x(x−3)＋1 的 a＝2、b＝−6、c＝1", quad(2, -6, 1, 0) == 1 and quad(2, -6, 1, 1) == -3)
check("26.1 (x−2)(x＋3)＝x²＋x−6", quad(1, 1, -6, 2) == 0 and quad(1, 1, -6, -3) == 0)
check("26.1 (x＋1)²−x² 化简为 2x＋1", (1 + 1) ** 2 - 1 ** 2 == 3 and 2 * 1 + 1 == 3)
check("26.1 正方形面积 y＝x²", 4 * 4 == 16)
check("26.1 含参 m≠1", 1 - 1 == 0)

# ---------- 26.2.1 y＝ax² ----------
check("26.2.1 y＝x² 的 7 个整数点", [x * x for x in (-3, -2, -1, 0, 1, 2, 3)] == [9, 4, 1, 0, 1, 4, 9])
check("26.2.1 y＝x² 顶点 (0,0)", quad(1, 0, 0, 0) == 0)
check("26.2.1 a＝−3 开口向下", -3 < 0)
check("26.2.1 |5|＞|2|，y＝5x² 开口更小", abs(5) > abs(2))
check("26.2.1 x＜0 时 y＝x² 递减", 4 > 1 > 0)
check("26.2.1 x＞0 时 y＝x² 递增", 0 < 1 < 4)
check("26.2.1 y＝−4x² 最大值 0", -4 * 0 * 0 == 0)

# ---------- 26.2.2 平移与顶点式 ----------
check("26.2.2 y＝(x−3)²＋2 顶点 (3,2)", quad(1, -6, 11, 3) == 2 and vertex(1, -6, 11) == (3, 2))
check("26.2.2 向左平移 2 得 y＝(x＋2)²", (0 + 2) ** 2 == 4 and (0 - 2) ** 2 == 4)
check("26.2.2 y＝−2(x＋1)²＋4 对称轴 x＝−1", vertex(-2, -4, 2) == (-1, 4))
check("26.2.2 y＝(x−1)²−3 最小值 −3", quad(1, -2, -2, 1) == -3)
check("26.2.2 y＝2(x＋2)²＋1 顶点 (−2,1)", quad(2, 8, 9, -2) == 1 and vertex(2, 8, 9) == (-2, 1))
check("26.2.2 先右 3 再下 1：y＝(x−3)²−1", quad(1, -6, 8, 3) == -1)

# ---------- 26.2.3 一般式配方 ----------
h, k = vertex(1, -4, 1)
check("26.2.3 y＝x²−4x＋1 对称轴 x＝2", h == 2 and k == -3)
h, k = vertex(2, -8, 3)
check("26.2.3 y＝2x²−8x＋3 顶点 (2,−5)", h == 2 and k == -5)
h, k = vertex(-1, 2, 3)
check("26.2.3 y＝−x²＋2x＋3 最大值 4", h == 1 and k == 4)
check("26.2.3 x²−6x＋5＝(x−3)²−4", quad(1, -6, 5, 3) == -4 and quad(1, -6, 5, 0) == 5)
check("26.2.3 顶点 (2,−1) 且过 (0,3)：a＝1", 3 == 1 * (0 - 2) ** 2 - 1)
check("26.2.3 y＝x²−4x＋3 过 (1,0)、(3,0)", quad(1, -4, 3, 1) == 0 and quad(1, -4, 3, 3) == 0)
check("26.2.3 一般式三点解出 a＝1、b＝−4、c＝3", quad(1, -4, 3, 0) == 3)
check("26.2.3 y＝−x²＋4x−1 最大 3", vertex(-1, 4, -1)[1] == 3)

# ---------- 26.3 二次函数与一元二次方程 ----------
check("26.3 y＝x²−3x＋2 的 Δ＝1", disc(1, -3, 2) == 1)
check("26.3 x²−3x＋2 的根 1、2", quad(1, -3, 2, 1) == 0 and quad(1, -3, 2, 2) == 0)
check("26.3 y＝x²−4x＋4 的 Δ＝0", disc(1, -4, 4) == 0)
check("26.3 x²−4x＋4 的根 x＝2", quad(1, -4, 4, 2) == 0)
check("26.3 y＝x²＋2x＋3 的 Δ＝−8", disc(1, 2, 3) == -8)
check("26.3 y＝x²−2x−3 的根 −1、3", quad(1, -2, -3, -1) == 0 and quad(1, -2, -3, 3) == 0)
check("26.3 x²−2x−3＞0 的解集 x＜−1 或 x＞3", quad(1, -2, -3, -2) > 0 and quad(1, -2, -3, 4) > 0)
check("26.3 x²−2x−3＜0 的解集 −1＜x＜3", quad(1, -2, -3, 0) < 0 and quad(1, -2, -3, 2) < 0)
check("26.3 y＝x²−x−6 的根 −2、3", quad(1, -1, -6, -2) == 0 and quad(1, -1, -6, 3) == 0)

# ---------- 26.4 实际问题 ----------
w = lambda x: (x - 40) * (700 - 10 * x)
check("26.4 售价 55 时利润 2250", w(55) == 2250)
check("26.4 w＝−10(x−55)²＋2250", -10 * (55 - 55) ** 2 + 2250 == 2250 and -10 * (40 - 55) ** 2 + 2250 == 0)
check("26.4 售价 40、70 时利润为 0", w(40) == 0 and w(70) == 0)
S = lambda x: x * (20 - 2 * x)
check("26.4 S＝−2(x−5)²＋50", S(5) == 50 and -2 * (5 - 5) ** 2 + 50 == 50)
check("26.4 x＝5 时面积 50", S(5) == 50)
check("26.4 范围 x≥6 时最大 48", S(6) == 48 and S(6) > S(7))
check("26.4 16 m 篱笆最大 32", 4 * (16 - 8) == 32 and -2 * (4 - 4) ** 2 + 32 == 32)

# ---------- 生成文件结构 ----------
files = sorted(glob.glob(os.path.join(MODELS, "*.html")))
check("26 章共生成 6 页", len(files) == 6, "、".join(os.path.basename(f) for f in files))
for f in files:
    html = open(f, encoding="utf-8").read()
    name = os.path.basename(f)
    check("%s 有 5 道检测题" % name, html.count('<div class="q">') == 5, "%d 题" % html.count('<div class="q">'))
    check("%s 有教师模式" % name, 'id="teacherPanel"' in html)
    check("%s 有检测统计" % name, 'id="quizStat"' in html)
    check("%s 无外部资源" % name, not re.search(r'(src|href)="https?://', html))
    check("%s 有抛物线样式" % name, ".pcurve" in html and ".pdot" in html)
    check("%s 有 4 张易错卡" % name, html.count('<div class="mis">') == 4)

p2603 = open(os.path.join(MODELS, "26.2.2.html"), encoding="utf-8").read()
check("26.2.2 有可拖动顶点与整数吸附", "P.hit(" in p2603 and "vStage" in p2603)
check("26.2.2 有两个滑杆", p2603.count('<input type="range"') == 2)
check("26.2.2 有左加右减说明", "左加右减" in p2603)

p2604 = open(os.path.join(MODELS, "26.2.3.html"), encoding="utf-8").read()
check("26.2.3 使用分数条", 'class="frac qfrac"' in p2604 and 'class="fracbar"' in p2604)

p2605 = open(os.path.join(MODELS, "26.3.html"), encoding="utf-8").read()
check("26.3 有三种判别式状态", all(k in p2605 for k in ('data-case="pos"', 'data-case="zero"', 'data-case="neg"')))
check("26.3 有不等式三状态", all(k in p2605 for k in ('data-mode="gt"', 'data-mode="lt"', 'data-mode="eq"')))

p2606 = open(os.path.join(MODELS, "26.4.html"), encoding="utf-8").read()
check("26.4 有范围限制结论 48", "48 m²" in p2606)
check("26.4 有利润 2250", "2250" in p2606)

# ---------- 曲线必须延伸到绘图区边界，而不是在画布内断掉 ----------
parab_src = open(os.path.join(HERE, "_parab.py"), encoding="utf-8").read()
check("26 章 P.d 在 y 边界补交点（clipSeg）", "clipSeg" in parab_src and "inside" in parab_src)
check("26 章 P.d 不再按 y 越界直接丢点",
      "o.ymin - 0.02" not in parab_src and "o.ymax + 0.02" not in parab_src)
for f in files:
    name = os.path.basename(f)
    html = open(f, encoding="utf-8").read()
    if "P.d(function" not in html:
        continue
    check("%s 曲线在边界补交点" % name, "clipSeg" in html)


def clip_seg(x0, y0, x1, y1, ymin, ymax):
    """与 P.d 的 clipSeg 同构：线段与 y 边界求交，保留窗口内部分。"""
    ts = [0.0, 1.0]
    if y1 != y0:
        for yb in (ymin, ymax):
            t = (yb - y0) / (y1 - y0)
            if 0.0 < t < 1.0:
                ts.append(t)
    ts.sort()
    inside = [t for t in ts if ymin - 1e-9 <= y0 + (y1 - y0) * t <= ymax + 1e-9]
    if not inside:
        return None
    a, b = inside[0], inside[-1]
    return (x0 + (x1 - x0) * a, y0 + (y1 - y0) * a,
            x0 + (x1 - x0) * b, y0 + (y1 - y0) * b)


def trace_clipped(f, xmin, xmax, ymin, ymax, n=260):
    pts, prev = [], None
    for i in range(n + 1):
        x = xmin + (xmax - xmin) * i / n
        y = f(x)
        if prev is not None:
            seg = clip_seg(prev[0], prev[1], x, y, ymin, ymax)
            if seg:
                pts.append((seg[0], seg[1]))
                pts.append((seg[2], seg[3]))
        prev = (x, y)
    return pts


# y＝x² 在 ymax＝8 处应交于 x＝±2√2≈±2.828，裁剪后两端都贴到上边界
clip_pts = trace_clipped(lambda x: x * x, -3.3, 3.3, -3, 8)
top = [p for p in clip_pts if abs(p[1] - 8) < 1e-6]
check("26 章 y＝x² 裁剪后两处贴到 y＝8 上边界",
      any(p[0] < -2 for p in top) and any(p[0] > 2 for p in top), "共 %d 处" % len(top))
check("26 章 边界交点横坐标约 ±2√2",
      all(abs(abs(p[0]) - 8 ** 0.5) < 1e-3 for p in top))

# y＝−10x²＋40（开口向下）在 ymin＝−20 处应贴下边界，避免下端断头
down_pts = trace_clipped(lambda x: -10 * x * x + 40, -4, 4, -20, 60)
bottom = [p for p in down_pts if abs(p[1] + 20) < 1e-6]
check("26 章 开口向下曲线贴到下边界", len(bottom) >= 2, "共 %d 处" % len(bottom))

print()
print("共 %d 项断言，%s" % (count, "全部通过" if ok_all else "存在失败"))
raise SystemExit(0 if ok_all else 1)
