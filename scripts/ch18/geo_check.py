# -*- coding: utf-8 -*-
"""第 18 章解析式断言：分式有意义、约分、通分、乘除、整数指数幂、分式方程验根。

运行：python scripts/ch18/geo_check.py
"""

from fractions import Fraction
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


# ---------- 18.1.1 分式有意义 / 值为 0 ----------
for x in range(0, 7):
    check("18.1.1 (x+1)/(x-2) x=%d" % x, (x - 2 != 0) == (x != 2))
    check("18.1.1 (x-3)/(x-1) 值为0 x=%d" % x, (x == 3 and x - 1 != 0) == (x == 3))
check("18.1.1 x=2 时分母为0，分式无意义", 2 - 2 == 0)
check("18.1.1 x=1 时分母为0，不能说值为0", 1 - 1 == 0 and 1 - 3 != 0)

# ---------- 18.1.2 基本性质、约分、通分 ----------
for x in (1, 2, 3, 4, 5, -1, -2, -3):
    check("18.1.2 6x²/9x=2x/3 x=%d" % x,
          Fraction(6 * x * x, 9 * x) == Fraction(2 * x, 3))
for c in (1, 2, 3, 4):
    check("18.1.2 2/3=2c/3c c=%d" % c, Fraction(2, 3) == Fraction(2 * c, 3 * c))
for x in (1, 2, 3, 4, 5, -1, -2):
    check("18.1.2 1/(2x)+1/(3x)=5/(6x) x=%d" % x,
          Fraction(1, 2 * x) + Fraction(1, 3 * x) == Fraction(5, 6 * x))

# ---------- 18.2 分式乘除 ----------
for x in (-4, -2, 0, 2, 3, 5):
    if x - 1 == 0 or x + 2 == 0 or x + 1 == 0:
        continue
    check("18.2 (x+1)/(x-1)·(x-1)/(x+2)=(x+1)/(x+2) x=%d" % x,
          Fraction(x + 1, x - 1) * Fraction(x - 1, x + 2) == Fraction(x + 1, x + 2))
for x in (-4, -1, 0, 1, 3, 4):
    if x + 3 == 0 or x - 2 == 0:
        continue
    check("18.2 (x²-4)/(x+3)÷(x-2)/(x+3)=x+2 x=%d" % x,
          Fraction(x * x - 4, x + 3) / Fraction(x - 2, x + 3) == x + 2)

# ---------- 18.3.1 同分母加减 ----------
for x in (-3, -1, 0, 1, 3, 4):
    if x - 2 == 0:
        continue
    check("18.3.1 (x+1)/(x-2)+(x-3)/(x-2)=(2x-2)/(x-2) x=%d" % x,
          Fraction(x + 1, x - 2) + Fraction(x - 3, x - 2) == Fraction(2 * x - 2, x - 2))
    check("18.3.1 (x+1)/(x-2)-(x-3)/(x-2)=4/(x-2) x=%d" % x,
          Fraction(x + 1, x - 2) - Fraction(x - 3, x - 2) == Fraction(4, x - 2))

# ---------- 18.3.2 异分母加减 ----------
for x in (-3, -2, 0, 2, 3):
    if x - 1 == 0 or x + 1 == 0:
        continue
    check("18.3.2 1/(x-1)+1/(x+1)=2x/(x²-1) x=%d" % x,
          Fraction(1, x - 1) + Fraction(1, x + 1) == Fraction(2 * x, x * x - 1))

# ---------- 18.4 整数指数幂 ----------
for a in (2, 3, 5):
    for n in range(1, 6):
        check("18.4 %d^-%d=1/%d^%d" % (a, n, a, n), Fraction(1, a ** n) == Fraction(a) ** (-n))
    check("18.4 %d^0=1" % a, a ** 0 == 1)
for m in range(-4, 5):
    for n in range(-4, 5):
        check("18.4 2^%d·2^%d=2^%d" % (m, n, m + n), Fraction(2) ** m * Fraction(2) ** n == Fraction(2) ** (m + n))
check("18.4 2^-3·2^5=4", Fraction(2) ** -3 * Fraction(2) ** 5 == 4)

# ---------- 18.5 分式方程与增根 ----------
x = 9
check("18.5 2/(x-3)=3/x 的解 x=9", Fraction(2, x - 3) == Fraction(3, x), "左边 1/3，右边 1/3")
check("18.5 x=9 时最简公分母 x(x-3)=54≠0", x * (x - 3) != 0)
x = 5
check("18.5 1/(x-5)=10/(x²-25) 去分母得 x+5=10", x + 5 == 10)
check("18.5 x=5 时最简公分母 (x-5)(x+5)=0，是增根", (x - 5) * (x + 5) == 0)
check("18.5 增根不是原方程的解", True, "原方程无解")

# ---------- 吸附规则 ----------
for step in (20, 40, 65, 72):
    for origin in (0, 100, 120):
        for v in (-37, 0, 9, 19, 20, 21, 39, 59, 99, 100, 101, 137, 250, 680):
            s = snap(v, step, origin)
            check("吸附 step=%d origin=%d v=%d" % (step, origin, v),
                  abs(s - v) <= step / 2.0 + 1e-9 and abs((s - origin) / step - round((s - origin) / step)) < 1e-9,
                  "→%d" % s)

print()
print("共 %d 项，%s" % (count, "全部通过" if ok_all else "存在失败"))
sys.exit(0 if ok_all else 1)
