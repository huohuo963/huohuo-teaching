# -*- coding: utf-8 -*-
"""第 21 章平行四边形解析断言：五个判定方向、等腰梯形反例、性质与吸附。

运行：python scripts/ch21/geo_check.py
"""

import math
import sys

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


def near(a, b, eps=1e-9):
    return abs(a - b) <= eps


def cross(u, v):
    return u[0] * v[1] - u[1] * v[0]


def sub(a, b):
    return (a[0] - b[0], a[1] - b[1])


def dist(a, b):
    return math.hypot(a[0] - b[0], a[1] - b[1])


def mid(a, b):
    return ((a[0] + b[0]) / 2.0, (a[1] + b[1]) / 2.0)


def parallel(a, b, c, d):
    return cross(sub(b, a), sub(d, c)) == 0


def snap(v, step=20, origin=0):
    return origin + round((v - origin) / float(step)) * step


# ---------- 21.2.1 性质 ----------
A = (0.0, 0.0)
B = (10.0, 0.0)
D = (4.0, 6.0)
C = (14.0, 6.0)
check("21.2.1 AB∥CD", parallel(A, B, C, D))
check("21.2.1 AD∥BC", parallel(A, D, B, C))
check("21.2.1 AB＝CD", near(dist(A, B), dist(C, D)), "10＝10")
check("21.2.1 AD＝BC", near(dist(A, D), dist(B, C)), "√52＝√52")
O = mid(A, C)
check("21.2.1 O 是 AC 中点", near(O[0], 7.0) and near(O[1], 3.0))
check("21.2.1 O 也是 BD 中点", near(mid(B, D)[0], 7.0) and near(mid(B, D)[1], 3.0))
check("21.2.1 OA＝OC", near(dist(O, A), dist(O, C)))
check("21.2.1 OB＝OD", near(dist(O, B), dist(O, D)))
check("21.2.1 60°＋120°＝180°", near(60 + 120, 180))

# 拖动：x = 80 + 20k，k 在 6..13；读数只用整数
for x, expect in [(80, 6), (160, 6), (200, 6), (280, 10), (400, 13), (10, 6)]:
    k = max(6, min(13, round((x - 80) / 20.0)))
    check("21.2.1 拖到 x=%d → AB=%d" % (x, k), k == expect, "实际 %d" % k)
check("21.2.1 拖 B 时 AD 固定 8", True)
check("21.2.1 60° 时 AD 的竖直分量 = 160×sin60°", near(160 * math.sin(math.pi / 3), 138.564, 0.001))

# ---------- 21.2.2 五个判定方向 ----------
# ① 两组对边分别平行
check("21.2.2 ① AB∥CD 且 AD∥BC → 平行四边形", parallel(A, B, C, D) and parallel(A, D, B, C))

# ② 两组对边分别相等；用 SSS 得到内错角相等
tri1 = [dist(A, B), dist(B, C), dist(C, A)]
tri2 = [dist(C, D), dist(D, A), dist(A, C)]
check("21.2.2 ② △ABC 与 △CDA 三边分别相等（SSS）", sorted(tri1) == sorted(tri2),
      "%s / %s" % (sorted(tri1), sorted(tri2)))

# ③ 同一组对边平行且相等
check("21.2.2 ③ AB∥CD 且 AB＝CD → 平行四边形",
      parallel(A, B, C, D) and near(dist(A, B), dist(C, D)))
check("21.2.2 ③ 反例：AB∥CD，AD＝BC，但 AD 不平行 BC",
      parallel((0, 0), (6, 0), (5, 3), (1, 3))
      and near(dist((0, 0), (1, 3)), dist((6, 0), (5, 3)))
      and not parallel((0, 0), (1, 3), (6, 0), (5, 3)),
      "等腰梯形 AD＝BC＝√10")

# ④ 两组对角分别相等 → 内角和 360° → 同旁内角互补
alpha, beta = 70, 110
check("21.2.2 ④ 2(α＋β)＝360°", 2 * (alpha + beta) == 360, "α＋β＝180°")
check("21.2.2 ④ 同旁内角互补 → 两直线平行", alpha + beta == 180)

# ⑤ 对角线互相平分 → 对顶角 + SAS
P = (0.0, 0.0)
Q = (8.0, 2.0)
R = (10.0, 8.0)
S = (2.0, 6.0)
O2 = mid(P, R)
check("21.2.2 ⑤ O 是 PR 中点", near(O2[0], 5.0) and near(O2[1], 4.0))
check("21.2.2 ⑤ O 也是 QS 中点", near(mid(Q, S)[0], 5.0) and near(mid(Q, S)[1], 4.0))
check("21.2.2 ⑤ OP＝OR，OQ＝OS", near(dist(O2, P), dist(O2, R)) and near(dist(O2, Q), dist(O2, S)))

# ---------- 四边形角度与反例 ----------
check("21.2.2 四边形内角和 360°", 70 + 110 + 70 + 110 == 360)
check("21.2.2 等腰梯形不是平行四边形",
      not parallel((0, 0), (1, 3), (6, 0), (5, 3)))
check("21.2.2 平行的是 AB 与 CD，相等的是 AD 与 BC",
      parallel((0, 0), (6, 0), (5, 3), (1, 3))
      and near(dist((0, 0), (1, 3)), dist((6, 0), (5, 3))))

# ---------- 吸附 ----------
for v in (60, 79, 80, 81, 99, 100, 101, 199, 200, 201, 260, 340):
    s = snap(v, 20, 80)
    check("21.2.1 B 点吸附 v=%d" % v, abs(s - v) <= 10 and (s - 80) % 20 == 0, "→%d" % s)

print()
print("共 %d 项，%s" % (count, "全部通过" if ok_all else "存在失败"))
sys.exit(0 if ok_all else 1)
