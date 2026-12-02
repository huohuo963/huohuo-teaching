# -*- coding: utf-8 -*-
"""第 15 章几何断言检查：不靠截图，用解析式核对页面里声明的几何关系。

对应关系：
  15.1.1 轴对称：反射保距、保角、对称轴垂直平分对称点连线
  15.1.2 垂直平分线：线上点到两端等距；尺规两弧交点等距与相交条件
  15.2.1 任意斜轴反射：距离相等、连线垂直轴、中点落在轴上
  15.2.2 坐标规律：关于 x 轴 / y 轴对称的符号变化；两次对称还原
  15.3.1 等腰：等边对等角、三线合一、等角对等边、分类讨论
  15.3.2 等边与 30° 直角三角形：60°、三边比 1:√3:2
  15.sp   最短路径：AP+PB≥A′B，共线取等；造桥同理

运行：python scripts/ch15/geo_check.py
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


def close(a, b, tol=1e-6):
    return abs(a - b) <= tol


# ---------- 基础向量 ----------
def sub(a, b): return (a[0] - b[0], a[1] - b[1])
def add(a, b): return (a[0] + b[0], a[1] + b[1])
def mul(a, k): return (a[0] * k, a[1] * k)
def dot(a, b): return a[0] * b[0] + a[1] * b[1]
def cross(a, b): return a[0] * b[1] - a[1] * b[0]
def length(a): return math.sqrt(dot(a, a))
def dist(a, b): return length(sub(a, b))
def unit(a):
    l = length(a) or 1.0
    return (a[0] / l, a[1] / l)


def foot(P, A, B):
    ab = sub(B, A)
    t = dot(sub(P, A), ab) / (dot(ab, ab) or 1.0)
    return add(A, mul(ab, t))


def line_dist(P, A, B):
    ab = sub(B, A)
    return abs(cross(sub(P, A), ab)) / (length(ab) or 1.0)


def reflect(P, A, B):
    f = foot(P, A, B)
    return (2 * f[0] - P[0], 2 * f[1] - P[1])


def angle_at(V, P, Q):
    return math.degrees(math.acos(max(-1, min(1, dot(unit(sub(P, V)), unit(sub(Q, V)))))))


def on_seg(P, A, B, tol=1e-6):
    return line_dist(P, A, B) <= tol and dot(sub(P, A), sub(P, B)) <= tol


# ---------- 15.1.1 轴对称 ----------
A, B, C = (140.0, 110.0), (100.0, 300.0), (280.0, 270.0)
edges = [dist(A, B), dist(B, C), dist(C, A)]
angA = angle_at(A, B, C)
axisA, axisB = (340.0, 34.0), (340.0, 372.0)
A2, B2, C2 = reflect(A, axisA, axisB), reflect(B, axisA, axisB), reflect(C, axisA, axisB)
check("15.1.1 反射保距",
      close(dist(A2, B2), edges[0]) and close(dist(B2, C2), edges[1]) and close(dist(C2, A2), edges[2]),
      "A′B′=%.3f，B′C′=%.3f" % (dist(A2, B2), dist(B2, C2)))
check("15.1.1 反射保角", close(angle_at(A2, B2, C2), angA), "∠A′=%.3f°" % angle_at(A2, B2, C2))
for name, P, P2 in [("A", A, A2), ("B", B, B2), ("C", C, C2)]:
    m = ((P[0] + P2[0]) / 2, (P[1] + P2[1]) / 2)
    check("15.1.1 %s%s′ 被轴垂直平分" % (name, name),
          close(line_dist(m, axisA, axisB), 0) and close(dot(sub(P2, P), (0, 1)), 0))
    check("15.1.1 %s%s′ 长度" % (name, name), close(dist(P, P2), 2 * abs(340 - P[0])))

# 拖动极限：源点被 clamp 在 [60,305]×[60,340]，像点与标签应仍在 viewBox 内
worst = []
for sx in (60, 150, 305):
    for sy in (60, 200, 340):
        for P in ((sx, sy), (2 * 340 - sx, sy)):
            if not (0 <= P[0] <= 680 and 0 <= P[1] <= 400):
                worst.append(P)
check("15.1.1 拖动极限不出 viewBox", not worst, "越界点 %s" % (worst[:3],))

# ---------- 15.1.2 垂直平分线 ----------
Ab, Bb = (160.0, 300.0), (520.0, 300.0)
Mb = ((Ab[0] + Bb[0]) / 2, 300.0)
for Py in (70, 120, 200, 300, 360):
    P = (340.0, Py)
    check("15.1.2 线上点等距 y=%d" % Py, close(dist(P, Ab), dist(P, Bb)),
          "PA=%.3f，PB=%.3f" % (dist(P, Ab), dist(P, Bb)))
for P in ((430.0, 170.0), (250.0, 120.0), (600.0, 300.0)):
    check("15.1.2 偏离后不等距", abs(dist(P, Ab) - dist(P, Bb)) > 1.0,
          "差=%.3f" % abs(dist(P, Ab) - dist(P, Bb)))
check("15.1.2 中点 M 在轴上", close(line_dist(Mb, Ab, Bb), 0) and close(Mb[0], 340))

# 尺规：半径 r 与 AB 的一半比较，交点等距
for r in (80, 139, 140, 141, 180, 220):
    half = 140.0
    dy2 = r * r - half * half
    if dy2 > 1e-9:
        dy = math.sqrt(dy2)
        m1, m2 = (340.0, 210 - dy), (340.0, 210 + dy)
        check("15.1.2 r=%d 两交点等距" % r,
              close(dist(m1, (200.0, 210)), r) and close(dist(m1, (480.0, 210)), r) and
              close(dist(m2, (200.0, 210)), r) and close(dist(m2, (480.0, 210)), r),
              "MA=%.3f" % dist(m1, (200.0, 210)))
        check("15.1.2 r=%d 直线 MN⊥AB" % r, close(m1[0], 340.0) and close(m2[0], 340.0))
    elif abs(dy2) <= 1e-9:
        check("15.1.2 r=140 相切只有一个交点", True, "M=N=(340,210)")
    else:
        check("15.1.2 r=%d 两弧不相交" % r, dy2 < 0, "r<AB/2")

# ---------- 15.2.1 任意斜轴反射 ----------
O = (340.0, 200.0)
tri = [(235.0, 130.0), (195.0, 265.0), (305.0, 270.0)]
for deg in (0, 15, 30, 45, 60, 90, 120, 135, 150, 175):
    rad = math.radians(deg)
    E = (O[0] + 500 * math.cos(rad), O[1] - 500 * math.sin(rad))
    inside = True
    for P in tri:
        img = reflect(P, O, E)
        f = foot(P, O, E)
        eq = close(line_dist(P, O, E), line_dist(img, O, E), 1e-6)
        perp = close(dot(sub(img, P), sub(E, O)), 0, 1e-6) or close(dist(img, P), 0)
        mid = ((P[0] + img[0]) / 2, (P[1] + img[1]) / 2)
        onaxis = close(line_dist(mid, O, E), 0, 1e-6)
        if not (0 <= img[0] <= 680 and 0 <= img[1] <= 400):
            inside = False
        check("15.2.1 轴 %d° 距离相等" % deg, eq)
        check("15.2.1 轴 %d° 连线垂直轴" % deg, perp)
        check("15.2.1 轴 %d° 中点在轴上" % deg, onaxis)
        check("15.2.1 轴 %d° 像点在 viewBox 内" % deg, inside, "img=(%.1f,%.1f)" % img)

# ---------- 15.2.2 坐标规律 ----------
def to_px(gx, gy): return (340.0 + gx * 45.0, 210.0 - gy * 45.0)
def to_grid(P): return ((P[0] - 340.0) / 45.0, (210.0 - P[1]) / 45.0)
for gx in (-6, -3, -1, 0, 2, 4, 6):
    for gy in (-4, -1, 0, 1, 3, 4):
        P = to_px(gx, gy)
        rx = (P[0], 2 * 210.0 - P[1])
        ry = (2 * 340.0 - P[0], P[1])
        grx, gry = to_grid(rx), to_grid(ry)
        check("15.2.2 (%d,%d) 关于 x 轴" % (gx, gy), close(grx[0], gx) and close(grx[1], -gy))
        check("15.2.2 (%d,%d) 关于 y 轴" % (gx, gy), close(gry[0], -gx) and close(gry[1], gy))
        back = to_grid((rx[0], 2 * 210.0 - rx[1]))
        check("15.2.2 (%d,%d) 关于 x 轴两次对称还原" % (gx, gy), close(back[0], gx) and close(back[1], gy))
        cross_xy = to_grid((2 * 340.0 - rx[0], rx[1]))
        check("15.2.2 (%d,%d) 先 x 后 y = 关于原点对称" % (gx, gy),
              close(cross_xy[0], -gx) and close(cross_xy[1], -gy))
check("15.2.2 x 轴上点关于 x 轴对称不变", (3, -0) == (3, 0))
check("15.2.2 y 轴上点关于 y 轴对称不变", (-0, -5) == (0, -5))
for gx, gy, ax, ay in [(-3, 1, -3, -1), (-1, 3, -1, -3), (2, 2, 2, -2), (1, -1, 1, 1)]:
    check("15.2.2 四边形顶点 (%d,%d)" % (gx, gy), (gx, -gy) == (ax, ay))

# ---------- 15.3.1 等腰 ----------
Bs, Cs = (180.0, 330.0), (500.0, 330.0)
Ds = (340.0, 330.0)
for Ay in (70, 110, 200, 300):
    As_ = (340.0, float(Ay))
    check("15.3.1 A 在垂直平分线上 AB=AC y=%d" % Ay, close(dist(As_, Bs), dist(As_, Cs)),
          "%.3f/%.3f" % (dist(As_, Bs), dist(As_, Cs)))
    check("15.3.1 等边对等角 y=%d" % Ay, close(angle_at(Bs, As_, Cs), angle_at(Cs, Bs, As_), 1e-9),
          "∠B=%.3f°，∠C=%.3f°" % (angle_at(Bs, As_, Cs), angle_at(Cs, Bs, As_)))
    check("15.3.1 AD⊥BC 且 BD=DC y=%d" % Ay,
          close(dot(sub(As_, Ds), (1, 0)), 0) and close(dist(Bs, Ds), dist(Ds, Cs)))
    check("15.3.1 AD 平分顶角 y=%d" % Ay,
          close(angle_at(As_, Bs, Ds), angle_at(As_, Cs, Ds), 1e-9))

# 等角对等边：按底角构造
L = 240.0
for alpha in (20, 35, 50, 70, 85):
    rad = math.radians(alpha)
    half = L * math.cos(rad)
    h = L * math.sin(rad)
    Asp = (340.0, 340.0 - h)
    Bsp, Csp = (340.0 - half, 340.0), (340.0 + half, 340.0)
    check("15.3.1 底角 %d° 等角对等边" % alpha,
          close(angle_at(Bsp, Asp, Csp), alpha, 1e-9) and close(dist(Asp, Bsp), L) and close(dist(Asp, Csp), L),
          "AB=%.2f，AC=%.2f" % (dist(Asp, Bsp), dist(Asp, Csp)))
    check("15.3.1 底角 %d° 不出 viewBox" % alpha,
          Bsp[0] > 0 and Csp[0] < 680 and Asp[1] > 0, "B=%.1f，C=%.1f，A=%.1f" % (Bsp[0], Csp[0], Asp[1]))

# 分类讨论
check("15.3.1 3,3,7 围不成", 3 + 3 <= 7)
check("15.3.1 7,7,3 成立且周长 17", 7 + 3 > 7 and 7 + 7 + 3 == 17)
check("15.3.1 一角 40° 作顶角", close((180 - 40) / 2, 70))
check("15.3.1 一角 40° 作底角", close(180 - 80, 100))
check("15.3.1 100° 作底角不成立", 100 + 100 >= 180)

# 等边三角形判定：顶角 60° 时三边相等
for apex in (60.0,):
    rad = math.radians(apex / 2)
    half = 200 * math.sin(rad)
    h = 200 * math.cos(rad)
    Ae = (340.0, 340.0 - h)
    Be, Ce = (340.0 - half, 340.0), (340.0 + half, 340.0)
    check("15.3.1 顶角 60° ⇒ 三边相等",
          close(dist(Ae, Be), dist(Ae, Ce)) and close(dist(Ae, Be), dist(Be, Ce)),
          "%.3f/%.3f/%.3f" % (dist(Ae, Be), dist(Ae, Ce), dist(Be, Ce)))

# ---------- 15.3.2 等边与 30° 直角三角形 ----------
for side in (120, 180, 220, 300):
    h = side * math.sqrt(3) / 2
    Ae = (340.0, 340.0 - h)
    Be, Ce = (340.0 - side / 2, 340.0), (340.0 + side / 2, 340.0)
    check("15.3.2 边长 %d 三角 60°" % side,
          close(angle_at(Ae, Be, Ce), 60, 1e-9) and close(angle_at(Be, Ae, Ce), 60, 1e-9) and
          close(angle_at(Ce, Ae, Be), 60, 1e-9))
    check("15.3.2 边长 %d 三边相等" % side,
          close(dist(Ae, Be), side) and close(dist(Ae, Ce), side) and close(dist(Be, Ce), side))

for H in (160, 200, 300, 360):
    bc = H / 2
    ac = H * math.sqrt(3) / 2
    Cc, Bc, Ac = (200.0, 340.0), (200.0 + bc, 340.0), (200.0, 340.0 - ac)
    check("15.3.2 斜边 %d：BC=AB/2" % H, close(dist(Bc, Cc), bc) and close(dist(Ac, Bc), H))
    check("15.3.2 斜边 %d：∠A=30°" % H, close(angle_at(Ac, Bc, Cc), 30, 1e-9))
    check("15.3.2 斜边 %d：∠B=60°" % H, close(angle_at(Bc, Ac, Cc), 60, 1e-9))
    check("15.3.2 斜边 %d：三边比 1:√3:2" % H,
          close(bc / H, 0.5, 1e-9) and close(ac / H, math.sqrt(3) / 2, 1e-9))
    check("15.3.2 斜边 %d 不出 viewBox" % H, Ac[1] > 0 and Bc[0] < 680)

# ---------- 15.sp 最短路径 ----------
Ap = (150.0, 90.0)
Bp = (520.0, 120.0)
LY = 250.0
Ap2 = (150.0, 410.0)
x0 = 150 + (520 - 150) * (410 - LY) / (410 - 120)
best = dist(Ap2, Bp)
for x in (100, 150, 250, x0, 400, 500, 600):
    P = (x, LY)
    total = dist(Ap, P) + dist(P, Bp)
    check("15.sp 将军饮马 x=%.1f 不小于最小值" % x, total >= best - 1e-9, "%.3f vs %.3f" % (total, best))
check("15.sp 将军饮马交点取等", close(dist(Ap, (x0, LY)) + dist((x0, LY), Bp), best, 1e-9),
      "x0=%.3f" % x0)
check("15.sp 将军饮马 x0 在河岸上", 0 < x0 < 680)

Ab2 = (150.0, 120.0)
Bb2 = (520.0, 380.0)
Y1, Y2, W = 260.0, 330.0, 70.0
Aa2 = (150.0, 190.0)
xm = 150 + (520 - 150) * (330 - 190) / (380 - 190)
best2 = dist(Aa2, Bb2) + W
for x in (100, 150, 250, xm, 400, 500, 600):
    M = (x, Y1)
    N = (x, Y2)
    total = dist(Ab2, M) + W + dist(N, Bb2)
    check("15.sp 造桥选址 x=%.1f 不小于最小值" % x, total >= best2 - 1e-9, "%.3f vs %.3f" % (total, best2))
check("15.sp 造桥选址交点取等",
      close(dist(Ab2, (xm, Y1)) + W + dist((xm, Y2), Bb2), best2, 1e-9), "xm=%.3f" % xm)

print()
print("共 %d 项，%s" % (count, "全部通过" if ok_all else "存在失败"))
sys.exit(0 if ok_all else 1)
