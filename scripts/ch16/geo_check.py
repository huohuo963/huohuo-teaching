# -*- coding: utf-8 -*-
"""第 16/17 章解析式断言：不靠截图，用整数枚举核对页面里的每条公式与吸附规则。

运行：python scripts/ch16/geo_check.py
"""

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


def snap(v, step=20, origin=0):
    return origin + round((v - origin) / float(step)) * step


# ---------- 16.1.1 同底数幂相乘 ----------
for a in (2, 3, 5, 7):
    for m in range(1, 7):
        for n in range(1, 7):
            check("16.1.1 %d^%d·%d^%d" % (a, m, a, n), a ** (m + n) == a ** m * a ** n,
                  "=%d" % (a ** (m + n)))
check("16.1.1 a²+a³ 不能合并成 a⁵（a=2 反例）", 2 ** 2 + 2 ** 3 != 2 ** 5, "4+8=12≠32")

# ---------- 16.1.2 幂的乘方与积的乘方 ----------
for a in (2, 3, 5):
    for m in range(1, 6):
        for n in range(1, 6):
            check("16.1.2 (%d^%d)^%d" % (a, m, n), (a ** m) ** n == a ** (m * n),
                  "=%d" % (a ** (m * n)))
for a in (2, 3, 5):
    for b in (2, 3, 4):
        for n in range(1, 5):
            check("16.1.2 (%d·%d)^%d" % (a, b, n), (a * b) ** n == a ** n * b ** n)
check("16.1.2 (2a)² 不是 2a²", (2 * 3) ** 2 != 2 * 3 ** 2, "36≠18")

# ---------- 16.2.1 单项式乘单项式 / 乘多项式 ----------
for k1 in (2, 3, 5):
    for k2 in (2, 3, 4):
        for m in range(1, 5):
            for n in range(1, 5):
                # k1 x^m · k2 x^n = k1k2 x^(m+n)
                for x in (1, 2, 5):
                    lhs = (k1 * x ** m) * (k2 * x ** n)
                    rhs = (k1 * k2) * x ** (m + n)
                    check("16.2.1 %dx^%d·%dx^%d x=%d" % (k1, m, k2, n, x), lhs == rhs)
for k in (2, 3, 4):
    for m in range(1, 5):
        for p in range(1, 6):
            for x in (1, 2, 5):
                # kx^m(3x + p) = 3kx^(m+1) + kp x^m
                lhs = (k * x ** m) * (3 * x + p)
                rhs = 3 * k * x ** (m + 1) + k * p * x ** m
                check("16.2.1 %dx^%d(3x+%d) x=%d" % (k, m, p, x), lhs == rhs)

# ---------- 16.2.2 多项式乘多项式 ----------
for p in range(1, 6):
    for q in range(1, 6):
        for x in (0, 1, 2, 5, 7):
            check("16.2.2 (x+%d)(x+%d) x=%d" % (p, q, x),
                  (x + p) * (x + q) == x * x + (p + q) * x + p * q)
check("16.2.2 (x+2)(x+3) 中间项是 5x 不是 6", (2 + 3) == 5 and 2 * 3 == 6)

# ---------- 16.3.1 平方差 ----------
for a in range(2, 9):
    for b in range(1, a):
        check("16.3.1 (%d+%d)(%d-%d)" % (a, b, a, b), (a + b) * (a - b) == a * a - b * b,
              "=%d" % (a * a - b * b))
check("16.3.1 a²-b² 不是 (a-b)²（a=5,b=2）", 25 - 4 != 9, "21≠9")

# ---------- 16.3.2 完全平方 ----------
for a in range(1, 8):
    for b in range(1, 8):
        check("16.3.2 (%d+%d)²" % (a, b), (a + b) ** 2 == a * a + 2 * a * b + b * b)
        check("16.3.2 (%d-%d)²" % (a, b), (a - b) ** 2 == a * a - 2 * a * b + b * b)
check("16.3.2 (a+b)² 不是 a²+b²（a=3,b=2）", 25 != 13, "25≠13")

# ---------- 17.1 提公因式 ----------
for x in (-3, -1, 0, 1, 2, 5):
    check("17.1 6x²+9x=3x(2x+3) x=%d" % x, 6 * x * x + 9 * x == 3 * x * (2 * x + 3))
    check("17.1 -6x²+9x=3x(-2x+3) x=%d" % x, -6 * x * x + 9 * x == 3 * x * (-2 * x + 3))
    check("17.1 -6x²+9x=-3x(2x-3) x=%d" % x, -6 * x * x + 9 * x == -3 * x * (2 * x - 3))
check("17.1 公因式取系数最大公约数", 3 * 3 == 9 and 3 * 2 == 6)

# ---------- 17.2 公式法与十字相乘 ----------
for x in (-4, -1, 0, 1, 3, 6):
    check("17.2 x²-9=(x+3)(x-3) x=%d" % x, x * x - 9 == (x + 3) * (x - 3))
    check("17.2 x²+6x+9=(x+3)² x=%d" % x, x * x + 6 * x + 9 == (x + 3) ** 2)
    check("17.2 x²-6x+9=(x-3)² x=%d" % x, x * x - 6 * x + 9 == (x - 3) ** 2)
    check("17.2 x²+5x+6=(x+2)(x+3) x=%d" % x, x * x + 5 * x + 6 == (x + 2) * (x + 3))
pairs65 = {tuple(sorted((p, q))) for p in range(-9, 10) for q in range(-9, 10) if p * q == 6 and p + q == 5}
check("17.2 十字相乘：积 6、和 5 的整数对只有 2 和 3", pairs65 == {(2, 3)},
      "pairs=%s" % sorted(pairs65))
check("17.2 1 与 6 积对、和对不上", 1 * 6 == 6 and 1 + 6 != 5)

# ---------- 吸附规则 ----------
for step in (20, 40):
    for origin in (0, 100):
        for v in (-37, 0, 9, 19, 20, 21, 39, 59, 99, 100, 101, 137, 680):
            s = snap(v, step, origin)
            check("吸附 step=%d origin=%d v=%d" % (step, origin, v),
                  abs(s - v) <= step / 2.0 + 1e-9 and abs((s - origin) / step - round((s - origin) / step)) < 1e-9,
                  "→%d" % s)
for step in (20, 40):
    for lo, hi in ((40, 600), (60, 560), (100, 520)):
        for v in range(-50, 750, 17):
            c = max(lo, min(hi, v))
            s = snap(c, step, 0)
            check("吸附后仍在整数格点 step=%d v=%d" % (step, v),
                  abs(s / step - round(s / step)) < 1e-9, "→%d" % s)

print()
print("共 %d 项，%s" % (count, "全部通过" if ok_all else "存在失败"))
sys.exit(0 if ok_all else 1)
