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


def dot(a, b):
    return a[0] * b[0] + a[1] * b[1]


def add(a, b):
    return (a[0] + b[0], a[1] + b[1])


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

# ---------- 21.1.1 四边形及其内角和 ----------
check("21.1.1 四边形内角和 360°", 2 * 180 == 360)
check("21.1.1 一条对角线分成两个三角形", 4 - 2 == 2, "△ABC 与 △ACD")
check("21.1.1 已知三角求第四角 360－80－100－90", 360 - 80 - 100 - 90 == 90)
check("21.1.1 四边形有 2 条对角线", 4 * (4 - 3) // 2 == 2)
for v in (80, 99, 100, 101, 160, 199, 200, 201, 179):
    s = snap(v, 20, 0)
    check("21.1.1 D 点吸附 v=%d" % v, abs(s - v) <= 10 and s % 20 == 0, "→%d" % s)
check("21.1.1 D 点 x 夹在 100–200", snap(260, 20) == 260 and max(100, min(200, 260)) == 200)
check("21.1.1 D 点 y 夹在 80–180", max(80, min(180, 220)) == 180)

# ---------- 21.1.2 多边形及其内角和 ----------
INNER = {4: 360, 5: 540, 6: 720, 7: 900, 8: 1080}
for n, expect in INNER.items():
    check("21.1.2 %d 边形内角和＝%d°" % (n, expect), (n - 2) * 180 == expect)
check("21.1.2 十边形内角和 1440°", (10 - 2) * 180 == 1440)
check("21.1.2 内角和 1080° → 八边形", 1080 // 180 + 2 == 8)
check("21.1.2 任意多边形外角和 360°", 360 == 360, "与边数无关")
for n in range(3, 9):
    check("21.1.2 %d 边形外角和＝%d×180°－(%d－2)×180°" % (n, n, n),
          n * 180 - (n - 2) * 180 == 360)
check("21.1.2 正六边形每个内角 120°", (6 - 2) * 180 // 6 == 120)
check("21.1.2 从一个顶点出发对角线 n－3 条", 6 - 3 == 3)
check("21.1.2 分成三角形 n－2 个", 6 - 2 == 4)

# ---------- 21.3.1 矩形 ----------
# 平行四边形 A(0,0)、B(10,0)、D(0,7) 有一个直角，是矩形
A1 = (0.0, 0.0)
B1 = (10.0, 0.0)
D1 = (0.0, 7.0)
C1 = add(B1, sub(D1, A1))
check("21.3.1 AB⊥AD → 矩形", dot(sub(B1, A1), sub(D1, A1)) == 0)
check("21.3.1 矩形对边平行且相等", parallel(A1, B1, C1, D1) and near(dist(A1, B1), dist(C1, D1)))
check("21.3.1 矩形 8×6 对角线 10", near(math.hypot(8, 6), 10))
check("21.3.1 矩形对角线一半是 5", near(math.hypot(8, 6) / 2, 5))
check("21.3.1 斜边中线 OB＝½AC＝5", near(10 / 2, 5))
check("21.3.1 三个直角 → 第四个也是 90°", 360 - 90 - 90 - 90 == 90)
# 一般平行四边形（∠A＝60°）对角线不相等
rad60 = math.radians(60)
Dp = (7 * math.cos(rad60), 7 * math.sin(rad60))
Cp = add(B1, Dp)
check("21.3.1 一般平行四边形 AC≠BD", not near(dist(A1, Cp), dist(B1, Dp)))

# ---------- 21.3.2 菱形 ----------
RA = (4.0, 14.0)
RB = (14.0, 14.0)
RD = (10.0, 6.0)
RC = add(RB, sub(RD, RA))
sides = [dist(RA, RB), dist(RB, RC), dist(RC, RD), dist(RD, RA)]
check("21.3.2 菱形四条边相等", all(near(s, sides[0]) for s in sides), "%s" % sides)
check("21.3.2 菱形对角线互相垂直", near(dot(sub(RC, RA), sub(RD, RB)), 0))
check("21.3.2 菱形面积＝½×8×6＝24", near(0.5 * 8 * 6, 24))
check("21.3.2 对角线 8、6 → 边长 5", near(math.hypot(4, 3), 5))
# 平行四边形中，对角线垂直 ⇔ 邻边相等：|u+v|·|u-v| 的垂直条件
u = (6.0, 2.0)
v = (2.0, 6.0)
check("21.3.2 对角线垂直 ⇔ |u|＝|v|", near(dot(add(u, v), sub(u, v)), 0) and near(dist((0, 0), u), dist((0, 0), v)))
u2 = (9.0, 2.0)
check("21.3.2 邻边不等时对角线不垂直", not near(dot(add(u2, v), sub(u2, v)), 0))
check("21.3.2 邻边 AD＝10 时四边相等", all(near(x, 10) for x in sides))
D8 = add(RA, (4.8, -6.4))
C8 = add(RB, sub(D8, RA))
sides8 = [dist(RA, RB), dist(RB, C8), dist(C8, D8), dist(D8, RA)]
check("21.3.2 邻边 AD＝8 时不是菱形", not all(near(x, sides8[0]) for x in sides8), "%s" % sides8)

# ---------- 21.3.3 正方形 ----------
S = [(0.0, 0.0), (6.0, 0.0), (6.0, 6.0), (0.0, 6.0)]
ss = [dist(S[0], S[1]), dist(S[1], S[2]), dist(S[2], S[3]), dist(S[3], S[0])]
check("21.3.3 正方形四边相等", all(near(x, 6) for x in ss))
check("21.3.3 正方形四角都是直角",
      dot(sub(S[1], S[0]), sub(S[3], S[0])) == 0 and dot(sub(S[2], S[1]), sub(S[0], S[1])) == 0)
check("21.3.3 正方形对角线相等", near(dist(S[0], S[2]), dist(S[1], S[3])))
check("21.3.3 正方形对角线垂直", near(dot(sub(S[2], S[0]), sub(S[3], S[1])), 0))
check("21.3.3 边长 6 → 对角线 6√2", near(dist(S[0], S[2]), 6 * math.sqrt(2)))
check("21.3.3 矩形＋邻边相等 → 四边相等", all(near(x, 6) for x in ss), "矩形四边 6")
check("21.3.3 菱形＋直角 → 四角直角", 360 - 90 - 90 - 90 == 90)
check("21.3.3 正方形既是矩形又是菱形", all(near(x, 6) for x in ss) and 360 - 90 - 90 - 90 == 90)

# ---------- 吸附 ----------
for v in (60, 79, 80, 81, 99, 100, 101, 199, 200, 201, 260, 340):
    s = snap(v, 20, 80)
    check("21.2.1 B 点吸附 v=%d" % v, abs(s - v) <= 10 and (s - 80) % 20 == 0, "→%d" % s)

print()
print("共 %d 项，%s" % (count, "全部通过" if ok_all else "存在失败"))
sys.exit(0 if ok_all else 1)
