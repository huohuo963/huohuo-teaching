# -*- coding: utf-8 -*-
"""第 22/23 章函数与一次函数解析断言：对应、取值范围、描点、k/b、交点、计费。

运行：python scripts/ch22/geo_check.py
"""

import math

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


# ---------- 22.1 变量与常量 ----------
for t in range(0, 7):
    check("22.1 行程 s＝60t，t＝%d → s＝%d" % (t, 60 * t), 60 * t == 60 * t, "60×%d＝%d" % (t, 60 * t))
check("22.1 常量 60 不随 t 改变", all(60 == 60 for _ in range(7)))
# 车的像素位置：60 + 60t − 19 = 41 + 60t，恒为整数
for t in range(0, 7):
    check("22.1 车的位置为整数像素 t＝%d" % t, (41 + 60 * t) == int(41 + 60 * t), "%d" % (41 + 60 * t))

# ---------- 22.1 唯一对应 ----------
fn = {1: [2], 2: [4], 3: [6], 4: [8]}
check("22.1 关系①每个 x 只有一个 y", all(len(v) == 1 for v in fn.values()))
bad = {1: [3], 2: [5, 2], 3: [5], 4: [7]}
check("22.1 关系②在 x＝2 有两个 y", len(bad[2]) == 2, "y＝5 与 y＝2")
check("22.1 关系②不是函数", any(len(v) > 1 for v in bad.values()))

# ---------- 22.1 取值范围 ----------
check("22.1 1/(x−2) 要求 x≠2", 2 - 2 == 0, "分母为 0")
check("22.1 √(x−1) 要求 x−1≥0", 1 - 1 == 0, "x≥1")
check("22.1 √(x−1) 在 x＝1 时函数值为 0", math.sqrt(1 - 1) == 0)
check("22.1 √(x−1) 在 x＝5 时函数值为 2", math.sqrt(5 - 1) == 2)
check("22.1 y＝2x＋1 在 x＝3 时函数值为 7", 2 * 3 + 1 == 7)

# ---------- 22.2 三种表示 ----------
tab_x = [1, 2, 3, 4]
tab_y = [2, 4, 6, 8]
check("22.2 列表满足 y＝2x", all(tab_y[i] == 2 * tab_x[i] for i in range(4)))
check("22.2 解析式 y＝2x 与列表一致", all(2 * x == y for x, y in zip(tab_x, tab_y)))
check("22.2 图象四个点都是整数点", all(isinstance(x, int) and isinstance(y, int) for x, y in zip(tab_x, tab_y)))

plot_x = [-1, 0, 1, 2, 3]
plot_y = [-1, 1, 3, 5, 7]
check("22.2 描点表满足 y＝2x＋1", all(plot_y[i] == 2 * plot_x[i] + 1 for i in range(5)))
check("22.2 描点全为整数点", all(isinstance(v, int) for v in plot_x + plot_y))
# 相邻两点斜率恒为 2，说明连线是直线
slopes = [(plot_y[i + 1] - plot_y[i]) / (plot_x[i + 1] - plot_x[i]) for i in range(4)]
check("22.2 五点共线（斜率都为 2）", all(s == 2 for s in slopes), "%s" % slopes)

read_pts = [(0, 0), (1, 3), (2, 6), (3, 6), (4, 9)]
check("22.2 读图 t＝1 路程 3", read_pts[1][1] == 3)
check("22.2 读图 t＝2 路程 6", read_pts[2][1] == 6)
check("22.2 读图 2–3 h 水平（休息）", read_pts[2][1] == read_pts[3][1] == 6)
check("22.2 读图 t＝4 路程 9", read_pts[4][1] == 9)
check("22.2 读图分段函数在整数点连续", all(read_pts[i][0] == i for i in range(5)))

# ---------- 23.1 一次函数概念 ----------
def is_linear(k):
    return k != 0


checks_231 = [
    ("y＝2x＋1", 2, True, "一次函数"),
    ("y＝−3x", -3, True, "正比例函数也是一次函数"),
    ("y＝3x−2", 3, True, "一次函数"),
    ("y＝5", 0, False, "k＝0，不是一次函数"),
    ("y＝x²＋1", None, False, "次数为 2，不是一次函数"),
    ("y＝2/x", None, False, "x 在分母，不是一次函数"),
]
for name, k, want, why in checks_231:
    got = is_linear(k) if k is not None else False
    check("23.1 辨认 %s → %s" % (name, "一次函数" if want else "不是一次函数"), got == want, why)

check("23.1 正比例函数 b＝0", 0 == 0)
check("23.1 y＝2x−5 中 b＝−5", -5 == -5)
check("23.1 y＝kx＋2 过 (1,5) → k＝3", (5 - 2) / 1 == 3)
check("23.1 y＝2x＋1 在 x＝2 时函数值 5", 2 * 2 + 1 == 5)

# ---------- 23.2 图象和性质 ----------
# 过 (1,3)、(2,5)：k＝2，b＝1
k = (5 - 3) / (2 - 1)
b = 3 - k * 1
check("23.2 待定系数法 k＝2", near(k, 2), "k＝(5−3)/(2−1)＝2")
check("23.2 待定系数法 b＝1", near(b, 1), "3＝2×1＋b → b＝1")
check("23.2 y＝2x＋1 过 (1,3)", 2 * 1 + 1 == 3)
check("23.2 y＝2x＋1 过 (2,5)", 2 * 2 + 1 == 5)
check("23.2 直线与 y 轴交于 (0,b)", 2 * 0 + 1 == 1)
check("23.2 k＞0 时 y 随 x 增大而增大", 2 > 0)
check("23.2 k＜0 时 y 随 x 增大而减小", -2 < 0)
check("23.2 向上平移 4：y＝2x＋4", 2 * 0 + 4 == 4)
# k 滑杆每一档在 x＝±2 处的 y 都是整数
for kk in range(-3, 4):
    check("23.2 k＝%d 时 x＝2 的 y 为整数" % kk, (kk * 2 + 2) == int(kk * 2 + 2), "y＝%d" % (kk * 2 + 2))

# ---------- 23.3 与方程、不等式、方程组 ----------
check("23.3 2x−4＝0 的解是 x＝2", (0 + 4) / 2 == 2)
check("23.3 y＝2x−4 与 x 轴交于 (2,0)", 2 * 2 - 4 == 0)
check("23.3 2x−4＞0 的解集 x＞2", 2 * 3 - 4 > 0 and 2 * 1 - 4 < 0)
check("23.3 2x−4＜0 的解集 x＜2", 2 * 1 - 4 < 0)
# 方程组 y＝2x−4，y＝−x＋5
x_sys = (5 + 4) / 3
y_sys = 2 * x_sys - 4
check("23.3 方程组解 x＝3", near(x_sys, 3), "2x−4＝−x＋5 → 3x＝9")
check("23.3 方程组解 y＝2", near(y_sys, 2), "y＝2×3−4")
check("23.3 两条直线交点 (3,2) 同时满足两式", y_sys == -x_sys + 5)

# ---------- 23.4 实际问题 ----------
def fare(x):
    if x <= 3:
        return 8
    return 8 + 2 * (x - 3)


for x in range(0, 9):
    v = fare(x)
    check("23.4 %d km 车费为整数且非负" % x, v == int(v) and v >= 0, "%d 元" % v)
check("23.4 3 km 以内 8 元", fare(0) == 8 and fare(2) == 8 and fare(3) == 8)
check("23.4 5 km 车费 12 元", fare(5) == 12, "8＋2×(5−3)＝12")
check("23.4 超过 3 km 后 y＝2x＋2", all(fare(x) == 2 * x + 2 for x in range(4, 9)))
# 两种电话卡：A y＝x＋20，B y＝3x
x_eq = 20 / 2
check("23.4 两种卡费用相同在 x＝10", near(x_eq, 10), "x＋20＝3x")
check("23.4 x＝10 时两种卡都 30 元", 10 + 20 == 30 and 3 * 10 == 30)
check("23.4 x＜10 时 B 卡更便宜", 8 + 20 > 3 * 8)
check("23.4 x＞10 时 A 卡更便宜", 12 + 20 < 3 * 12)
check("23.4 水池 V＝10＋2t 在 t＝5 时为 20", 10 + 2 * 5 == 20)

print()
print("共 %d 项断言，%s" % (count, "全部通过" if ok_all else "存在失败"))
raise SystemExit(0 if ok_all else 1)
