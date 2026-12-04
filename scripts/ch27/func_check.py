# -*- coding: utf-8 -*-
"""第 27 章旋转解析断言：旋转坐标、中心对称中点、三种对称、正方形综合。

运行：python scripts/ch27/func_check.py
"""

import glob
import math
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
MODELS = os.path.join(ROOT, "models", "9a", "27")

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


def rot(p, c, deg):
    a = math.radians(deg)
    x, y = p[0] - c[0], p[1] - c[1]
    return (round(c[0] + x * math.cos(a) - y * math.sin(a), 9),
            round(c[1] + x * math.sin(a) + y * math.cos(a), 9))


def dist(a, b):
    return math.hypot(a[0] - b[0], a[1] - b[1])


def angle_at(b, a, c):
    v1 = (a[0] - b[0], a[1] - b[1])
    v2 = (c[0] - b[0], c[1] - b[1])
    cos = (v1[0] * v2[0] + v1[1] * v2[1]) / (math.hypot(*v1) * math.hypot(*v2))
    return round(math.degrees(math.acos(max(-1, min(1, cos)))), 9)


def sym_origin(p):
    return (-p[0], -p[1])


def sym_x(p):
    return (p[0], -p[1])


def sym_y(p):
    return (-p[0], p[1])


# ---------- 27.1 旋转的概念与性质 ----------
check("27.1 (3,0) 绕原点逆时针 90° 得 (0,3)", rot((3, 0), (0, 0), 90) == (0, 3))
check("27.1 (3,0) 绕原点旋转 180° 得 (−3,0)", rot((3, 0), (0, 0), 180) == (-3, 0))
check("27.1 (3,1) 绕 (1,1) 逆时针 90° 得 (1,3)", rot((3, 1), (1, 1), 90) == (1, 3))
check("27.1 对应点到中心距离相等", abs(dist((4, 0), (0, 0)) - dist(rot((4, 0), (0, 0), 90), (0, 0))) < 1e-9)
check("27.1 A(4,0)、B(4,3) 到 O 的距离是 4、5", dist((4, 0), (0, 0)) == 4 and dist((4, 3), (0, 0)) == 5)
check("27.1 旋转 90° 后 AB 与 A′B′ 等长",
      abs(dist((4, 0), (4, 3)) - dist(rot((4, 0), (0, 0), 90), rot((4, 3), (0, 0), 90))) < 1e-9)

# ---------- 27.2 中心对称 ----------
check("27.2 A(3,2) 关于 O(1,1) 对称得 (−1,0)", rot((3, 2), (1, 1), 180) == (-1, 0))
check("27.2 O 是 AA′ 的中点", rot((3, 2), (1, 1), 180) == (-1, 0) and (3 + -1) / 2 == 1 and (2 + 0) / 2 == 1)
check("27.2 中心对称后 AB 与 A′B′ 平行且相等",
      dist((3, 0), (3, 2)) == dist(rot((3, 0), (0, 0), 180), rot((3, 2), (0, 0), 180)))
check("27.2 180° 旋转后 A(3,0) 得 (−3,0)", rot((3, 0), (0, 0), 180) == (-3, 0))

# ---------- 27.2.3 绕原点 90° / 180° ----------
check("27.3 (3,2) 绕原点逆时针 90° 得 (−2,3)", rot((3, 2), (0, 0), 90) == (-2, 3))
check("27.3 (2,1) 绕原点逆时针 90° 得 (−1,2)", rot((2, 1), (0, 0), 90) == (-1, 2))
check("27.3 90° 规则 (−y,x)", all(rot((x, y), (0, 0), 90) == (-y, x) for x, y in ((3, 2), (2, 1), (-2, 3))))
check("27.3 90° 后 OP＝OP′ 且 OP′⊥OP",
      abs(dist((3, 2), (0, 0)) - dist((-2, 3), (0, 0))) < 1e-9
      and (3 * -2 + 2 * 3) == 0)
check("27.3 180° 规则 (−x,−y)", all(rot((x, y), (0, 0), 180) == (-x, -y) for x, y in ((3, 2), (-2, 3))))

# ---------- 27.3 坐标 ----------
check("27.3 P(3,−2) 关于原点对称得 (−3,2)", sym_origin((3, -2)) == (-3, 2))
check("27.3 P(−1,4) 关于 x 轴对称得 (−1,−4)", sym_x((-1, 4)) == (-1, -4))
check("27.3 P(2,5) 关于 y 轴对称得 (−2,5)", sym_y((2, 5)) == (-2, 5))
A_PARAM, B_PARAM = (-4, 3), (4, -3)
check("27.3 A(a,3)、B(4,b) 关于原点对称：a＝−4、b＝−3",
      sym_origin(B_PARAM) == A_PARAM and A_PARAM[1] == 3 and B_PARAM[1] == -3)
check("27.3 关于原点对称横纵都变号", sym_origin((3, 2)) == (-3, -2))

# ---------- 中心对称图形 ----------
def ngon(n, r, start):
    arr = []
    for i in range(n):
        a = math.radians(start + 360 * i / n)
        arr.append((r * math.cos(a), -r * math.sin(a)))
    return arr


def side_lengths(pts):
    return [dist(pts[i], pts[(i + 1) % len(pts)]) for i in range(len(pts))]


para = [(-100, -60), (20, -60), (100, 60), (-20, 60)]
check("27.2.2 平行四边形对顶点关于中心对称",
      all(para[i][0] + para[(i + 2) % 4][0] == 0 and para[i][1] + para[(i + 2) % 4][1] == 0 for i in range(4)))
check("27.2.2 平行四边形对边相等",
      abs(dist(para[0], para[1]) - dist(para[2], para[3])) < 1e-9
      and abs(dist(para[1], para[2]) - dist(para[3], para[0])) < 1e-9)
square = [(-70, -70), (70, -70), (70, 70), (-70, 70)]
check("27.2.2 正方形四边相等", max(side_lengths(square)) - min(side_lengths(square)) < 1e-9)
tri = ngon(3, 90, 90)
check("27.2.2 等边三角形三边相等", max(side_lengths(tri)) - min(side_lengths(tri)) < 1e-9)
check("27.2.2 等边三角形顶点在外接圆 r＝90 上",
      all(abs(dist(p, (0, 0)) - 90) < 1e-9 for p in tri))
check("27.2.2 等边三角形旋转 180° 不与自身重合",
      all((round(-p[0]), round(-p[1])) not in [(round(q[0]), round(q[1])) for q in tri] for p in tri))
pent = ngon(5, 90, 90)
check("27.2.2 正五边形五边相等", max(side_lengths(pent)) - min(side_lengths(pent)) < 1e-9)
check("27.2.2 正五边形顶点在外接圆 r＝90 上",
      all(abs(dist(p, (0, 0)) - 90) < 1e-9 for p in pent))
check("27.2.2 正五边形旋转 180° 不与自身重合",
      all((round(-p[0]), round(-p[1])) not in [(round(q[0]), round(q[1])) for q in pent] for p in pent))

# ---------- 27.1.2 正方形旋转综合 ----------
A, B, D, E = (0, 0), (4, 0), (0, 4), (4, 1)
F = rot(E, A, 90)
check("27.1.2 正方形中 E(4,1) 绕 A 逆时针 90° 得 F(−1,4)", F == (-1, 4))
check("27.1.2 AE＝AF", abs(dist(A, E) - dist(A, F)) < 1e-9)
check("27.1.2 ∠EAF＝90°", abs((E[0] - A[0]) * (F[0] - A[0]) + (E[1] - A[1]) * (F[1] - A[1])) < 1e-9)
check("27.1.2 BE＝DF＝1", abs(dist(B, E) - 1) < 1e-9 and abs(dist(D, F) - 1) < 1e-9)
check("27.1.2 △AEF 是等腰直角三角形", abs(dist(A, E) - dist(A, F)) < 1e-9
      and abs((E[0] - A[0]) * (F[0] - A[0]) + (E[1] - A[1]) * (F[1] - A[1])) < 1e-9)
check("27.1.2 ∠AEF＝45°", angle_at(E, A, F) == 45)

# ---------- 生成文件结构 ----------
files = sorted(glob.glob(os.path.join(MODELS, "*.html")))
check("27 章共生成 5 页", len(files) == 5, "、".join(os.path.basename(f) for f in files))
for f in files:
    html = open(f, encoding="utf-8").read()
    name = os.path.basename(f)
    check("%s 有 5 道检测题" % name, html.count('<div class="q">') == 5, "%d 题" % html.count('<div class="q">'))
    check("%s 有教师模式" % name, 'id="teacherPanel"' in html)
    check("%s 有检测统计" % name, 'id="quizStat"' in html)
    check("%s 无外部资源" % name, not re.search(r'(src|href)="https?://', html))
    check("%s 有 4 张易错卡" % name, html.count('<div class="mis">') == 4)
    check("%s 有固定 SVG 画布" % name, 'class="rot-stage"' in html)

p2701 = open(os.path.join(MODELS, "27.1.1.html"), encoding="utf-8").read()
check("27.1.1 有旋转中心与角度两个手柄", p2701.count("R.hit(") == 2)
check("27.1.1 有三要素说明", all(k in p2701 for k in ("旋转中心", "旋转方向", "旋转角")))
p2702 = open(os.path.join(MODELS, "27.1.2.html"), encoding="utf-8").read()
check("27.1.2 有三条性质", all(k in p2702 for k in ("OA＝OA′", "∠AOA′", "全等")))
check("27.1.2 有正方形旋转证明链", "∠AEF" in p2702 and "等腰直角三角形" in p2702)
p2703 = open(os.path.join(MODELS, "27.2.1.html"), encoding="utf-8").read()
check("27.2.1 有 180° 与中点", "180°" in p2703 and "中点" in p2703)
p2704 = open(os.path.join(MODELS, "27.2.2.html"), encoding="utf-8").read()
check("27.2.2 有中心对称图形滑杆", 'id="shapeRange"' in p2704 and 'type="range"' in p2704)
check("27.2.2 有正五边形判定", "正五边形" in p2704 and "不是中心对称图形" in p2704)
check("27.2.2 圆用真正 SVG circle，半径 90", 'C6.svg("circle"' in p2704 and "r: 90" in p2704)
check("27.2.2 圆不再用十二边形近似", "ngon(12" not in p2704)
check("27.2.2 正三角形、正五边形用 r＝90 外接圆",
      "ngon(3, 90, 90)" in p2704 and "ngon(5, 90, 90)" in p2704)
p2705 = open(os.path.join(MODELS, "27.2.3.html"), encoding="utf-8").read()
check("27.2.3 有 90° 与 180° 坐标规律", "(−y,x)" in p2705 and "(−x,−y)" in p2705)
check("27.2.3 有三种对称坐标", "(x,−y)" in p2705 and "(−x,y)" in p2705 and "(−x,−y)" in p2705)
check("27.2.3 有 90° 切换按钮", 'data-mode="r90"' in p2705 and "OP′⊥OP" in p2705)
check("27.2.3 有含参 a、b", "a＝−4" in p2705 and "b＝−3" in p2705)

print()
print("共 %d 项断言，%s" % (count, "全部通过" if ok_all else "存在失败"))
raise SystemExit(0 if ok_all else 1)
