# -*- coding: utf-8 -*-
"""第 14 章几何断言检查：不靠截图，用解析式核对页面里声明的几何关系。

对应关系：
  14.1  平移 / 旋转 / 翻折保距
  14.2.1 SAS 第三边、SSA 两解
  14.2.2 ASA/AAS 内角和与正弦定理
  14.2.3 SSS 两圆交点、围不成条件
  14.2.4 HL 勾股关系
  14.3.1 / 14.3.2 角平分线距离、判定、内心到三边等距

运行：python scripts/ch14/geo_check.py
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


def rot(P, O, deg):
    r = math.radians(deg)
    c, s = math.cos(r), math.sin(r)
    x, y = P[0] - O[0], P[1] - O[1]
    return (O[0] + x * c - y * s, O[1] + x * s + y * c)


def reflect(P, A, B):
    f = foot(P, A, B)
    return (2 * f[0] - P[0], 2 * f[1] - P[1])


def apex(B, C, c, b, u):
    """p1423 的两圆交点：BC=a、AB=c、AC=b，返回上方交点。"""
    a = dist(B, C) / u
    if a <= 1e-9:
        return None
    x = (a * a + c * c - b * b) / (2 * a)
    h2 = c * c - x * x
    if h2 <= 1e-9:
        return None
    h = math.sqrt(h2)
    ux = unit(sub(C, B))
    m = add(B, mul(ux, x * u))
    return add(m, mul((ux[1], -ux[0]), h * u))


# ---------- 14.1 三种变换保距 ----------
A, B, C = (110, 120), (60, 290), (200, 290)
tri_edges = [dist(A, B), dist(B, C), dist(C, A)]
for name, f in [
    ("14.1 平移保距", lambda P: add(P, (320, 30))),
    ("14.1 旋转 180° 保距", lambda P: rot(P, (350, 210), 180)),
    ("14.1 翻折保距", lambda P: reflect(P, (350, -40), (350, 460))),
]:
    A2, B2, C2 = f(A), f(B), f(C)
    ok = (close(dist(A2, B2), tri_edges[0]) and
          close(dist(B2, C2), tri_edges[1]) and
          close(dist(C2, A2), tri_edges[2]))
    check(name, ok, "三边 %.3f/%.3f/%.3f" % (dist(A2, B2), dist(B2, C2), dist(C2, A2)))
    # 对应顶点同色只是视觉；解析上再验角度不变
    ang0 = math.degrees(math.acos(max(-1, min(1, dot(unit(sub(B, A)), unit(sub(C, A)))))))
    ang1 = math.degrees(math.acos(max(-1, min(1, dot(unit(sub(B2, A2)), unit(sub(C2, A2)))))))
    check(name + " 保角", close(ang0, ang1, 1e-6), "∠A=%.3f°" % ang1)

# ---------- 14.2.1 SAS 第三边 ----------
b, c = 150.0, 160.0
for theta in (30, 60, 70, 110, 150):
    bc = math.sqrt(b * b + c * c - 2 * b * c * math.cos(math.radians(theta)))
    A1, B1 = (280, 350), (120, 350)
    Cc = (A1[0] + b * math.cos(math.radians(180 - theta)), A1[1] - b * math.sin(math.radians(180 - theta)))
    check("14.2.1 SAS θ=%d° 第三边" % theta,
          close(dist(B1, Cc), bc, 1e-6),
          "BC=%.3f（余弦定理 %.3f）" % (dist(B1, Cc), bc))
    check("14.2.1 SAS θ=%d° 两边不变" % theta,
          close(dist(A1, B1), c) and close(dist(A1, Cc), b))

# ---------- 14.2.1 SSA 两解 ----------
u = 40.0
AB, AC = 8 * u, 5 * u
ang = 30.0
proj = AB * math.cos(math.radians(ang))
h = AB * math.sin(math.radians(ang))
half = math.sqrt(AC * AC - h * h)
t1, t2 = proj - half, proj + half
for idx, t in ((1, t1), (2, t2)):
    # 在 △ABC 中由余弦定理反验 AC
    ac2 = AB * AB + t * t - 2 * AB * t * math.cos(math.radians(ang))
    check("14.2.1 SSA 解 %d" % idx,
          close(math.sqrt(ac2), AC, 1e-6),
          "BC=%.3f，AC=%.3f" % (t, math.sqrt(ac2)))
check("14.2.1 SSA 两解不同", abs(t2 - t1) > 1.0, "BC₁=%.3f，BC₂=%.3f" % (t1, t2))

# ---------- 14.2.2 ASA / AAS ----------
side = 300.0
angB, angC = 55.0, 65.0
angA = 180 - angB - angC
check("14.2.2 内角和", close(angA, 60.0), "∠A=%.1f°" % angA)
AB2 = side * math.sin(math.radians(angC)) / math.sin(math.radians(angA))
AC2 = side * math.sin(math.radians(angB)) / math.sin(math.radians(angA))
Bp = (120.0, 340.0)
Ap = (Bp[0] + AB2 * math.cos(math.radians(angB)), Bp[1] - AB2 * math.sin(math.radians(angB)))
Cp = (Bp[0] + side, Bp[1])
check("14.2.2 ASA 两边", close(dist(Ap, Bp), AB2) and close(dist(Ap, Cp), AC2),
      "AB=%.3f，AC=%.3f" % (dist(Ap, Bp), dist(Ap, Cp)))
# 反验三个角
def angle_at(V, P, Q):
    return math.degrees(math.acos(max(-1, min(1, dot(unit(sub(P, V)), unit(sub(Q, V)))))))
check("14.2.2 反验 ∠B", close(angle_at(Bp, Ap, Cp), angB, 1e-6), "%.3f°" % angle_at(Bp, Ap, Cp))
check("14.2.2 反验 ∠C", close(angle_at(Cp, Bp, Ap), angC, 1e-6), "%.3f°" % angle_at(Cp, Bp, Ap))
check("14.2.2 反验 ∠A", close(angle_at(Ap, Bp, Cp), angA, 1e-6), "%.3f°" % angle_at(Ap, Bp, Cp))

# ---------- 14.2.3 SSS ----------
for a, bb, cc, uu, ok in [(3, 4, 5, 34, True), (5, 5, 5, 34, True), (3, 4, 8, 34, False)]:
    Bs = (120.0, 340.0)
    Cs = (Bs[0] + a * uu, Bs[1])
    As = apex(Bs, Cs, cc, bb, uu)
    if not ok:
        check("14.2.3 %d/%d/%d 围不成" % (a, bb, cc), As is None, "apex=%s" % (As,))
        continue
    check("14.2.3 %d/%d/%d 三边" % (a, bb, cc),
          As is not None and close(dist(As, Bs), cc * uu, 1e-6) and
          close(dist(As, Cs), bb * uu, 1e-6) and close(dist(Bs, Cs), a * uu, 1e-6),
          "AB=%.2f，AC=%.2f，BC=%.2f" % (dist(As, Bs), dist(As, Cs), dist(Bs, Cs)) if As else "")
    check("14.2.3 %d/%d/%d A 在上方" % (a, bb, cc), As is not None and As[1] < Bs[1])

# ---------- 14.2.4 HL ----------
leg = 180.0
for H in (220, 250, 300, 320):
    other = math.sqrt(H * H - leg * leg)
    check("14.2.4 HL 斜边 %d" % H,
          close(other * other + leg * leg, H * H, 1e-6),
          "另一直角边=%.3f" % other)

# ---------- 14.3.1 / 14.3.2 角平分线 ----------
for name, O, ang_deg, t in [
    ("14.3.1", (140.0, 330.0), 50.0, 230.0),
    ("14.3.2", (130.0, 340.0), 46.0, 250.0),
]:
    aa = (O[0] + 340 * math.cos(0), O[1])
    bb = (O[0] + 340 * math.cos(math.radians(ang_deg)), O[1] - 340 * math.sin(math.radians(ang_deg)))
    d = (math.cos(math.radians(ang_deg / 2)), -math.sin(math.radians(ang_deg / 2)))
    P = add(O, mul(d, t))
    check(name + " 平分线上的点等距",
          close(line_dist(P, O, aa), line_dist(P, O, bb), 1e-6),
          "PM=%.3f，PN=%.3f" % (line_dist(P, O, aa), line_dist(P, O, bb)))
    P2 = add(O, mul((math.cos(math.radians(ang_deg / 2 - 12)), -math.sin(math.radians(ang_deg / 2 - 12))), t))
    check(name + " 偏离后不等距",
          abs(line_dist(P2, O, aa) - line_dist(P2, O, bb)) > 2.0,
          "差=%.3f" % abs(line_dist(P2, O, aa) - line_dist(P2, O, bb)))

# 垂足与垂直标记
O, Aa, ang_deg = (140.0, 330.0), (620.0, 330.0), 50.0
Bb = (O[0] + 340 * math.cos(math.radians(ang_deg)), O[1] - 340 * math.sin(math.radians(ang_deg)))
P = add(O, mul((math.cos(math.radians(25)), -math.sin(math.radians(25))), 230))
M = foot(P, O, Aa)
N = foot(P, O, Bb)
check("14.3.1 垂足在边上", 0 <= (M[0] - O[0]) / (Aa[0] - O[0]) <= 1 and
      0 <= dot(sub(N, O), sub(Bb, O)) / dot(sub(Bb, O), sub(Bb, O)) <= 1)
check("14.3.1 PM⊥OA", close(dot(sub(P, M), sub(Aa, O)), 0, 1e-6))
check("14.3.1 PN⊥OB", close(dot(sub(P, N), sub(Bb, O)), 0, 1e-6))

# ---------- 14.3.2 内心到三边等距 / 在三条平分线上 ----------
At, Bt, Ct = (340.0, 70.0), (140.0, 330.0), (560.0, 330.0)
sa, sb, sc = dist(Bt, Ct), dist(Ct, At), dist(At, Bt)
s = sa + sb + sc
I = ((sa * At[0] + sb * Bt[0] + sc * Ct[0]) / s,
     (sa * At[1] + sb * Bt[1] + sc * Ct[1]) / s)
d1, d2, d3 = line_dist(I, Bt, Ct), line_dist(I, Ct, At), line_dist(I, At, Bt)
check("14.3.2 内心到三边等距", close(d1, d2, 1e-6) and close(d2, d3, 1e-6),
      "%.3f / %.3f / %.3f" % (d1, d2, d3))
# I 在角平分线上：到两边距离相等即等价，再验 I 在 AD 上（叉积为 0）
D = add(Bt, mul(sub(Ct, Bt), sc / (sb + sc)))
check("14.3.2 I 在 A 的平分线上", close(abs(cross(sub(D, At), sub(I, At))), 0, 1e-6))
E = add(At, mul(sub(Ct, At), sc / (sa + sc)))
check("14.3.2 I 在 B 的平分线上", close(abs(cross(sub(E, Bt), sub(I, Bt))), 0, 1e-6))
F = add(At, mul(sub(Bt, At), sb / (sa + sb)))
check("14.3.2 I 在 C 的平分线上", close(abs(cross(sub(F, Ct), sub(I, Ct))), 0, 1e-6))

# 判定：到两边等距且在角内的点，落在平分线上
Q = add(O, mul((math.cos(math.radians(ang_deg / 2)), -math.sin(math.radians(ang_deg / 2))), 180))
dq1, dq2 = line_dist(Q, O, Aa), line_dist(Q, O, Bb)
thQ = math.degrees(math.atan2(-(Q[1] - O[1]), Q[0] - O[0]))
check("14.3.2 判定：等距 → 在平分线方向",
      abs(dq1 - dq2) < 1e-6 and abs(thQ - ang_deg / 2) < 1e-6,
      "θ=%.3f°" % thQ)

print()
print("共 %d 项，%s" % (count, "全部通过" if ok_all else "存在失败"))
sys.exit(0 if ok_all else 1)
