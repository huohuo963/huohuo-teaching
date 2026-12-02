# -*- coding: utf-8 -*-
"""第 19 章解析断言：有意义条件、√(a²)=|a|、化简、乘除、合并、乘法公式、吸附。

运行：python scripts/ch19/geo_check.py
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


def snap(v, step=64, origin=128):
    return origin + round((v - origin) / float(step)) * step


def has_square(n):
    if n < 4:
        return False
    k = 2
    while k * k <= n:
        if n % (k * k) == 0:
            return True
        k += 1
    return False


def simplify(n):
    best = 1
    k = 2
    while k * k <= n:
        if n % (k * k) == 0:
            best = k * k
        k += 1
    return int(round(math.sqrt(best))), n // best


# ---------- 19.1.1 有意义条件 ----------
for x in range(0, 7):
    check("19.1.1 √(x－2) x=%d" % x, (x - 2 >= 0) == (x >= 2))
    check("19.1.1 1/√(x－1) x=%d" % x, (x - 1 > 0) == (x > 1))
check("19.1.1 x=2 时 √0=0 有意义", math.sqrt(2 - 2) == 0)
check("19.1.1 x=1 时 √(x－1)=0，分母为 0", 1 - 1 == 0)

# ---------- 19.1.2 √(a²)=|a|、(√a)²=a ----------
for a in range(-6, 7):
    check("19.1.2 √(a²)=|a| a=%d" % a, math.sqrt(a * a) == abs(a))
for a in range(0, 7):
    check("19.1.2 (√a)²=a a=%d" % a, near(math.sqrt(a) ** 2, a))
check("19.1.2 √((－3)²)=3", math.sqrt((-3) ** 2) == 3)
check("19.1.2 √(a²) 对 a＜0 等于 －a", math.sqrt((-4) ** 2) == -(-4))

# ---------- 19.2.1 化简：out²·rem=n，rem 无平方因数 ----------
for n in (2, 3, 8, 12, 18, 27, 32, 50, 72, 98, 108, 147):
    out, rem = simplify(n)
    check("19.2.1 √%d 化简 = %d√%d" % (n, out, rem), out * out * rem == n and not has_square(rem),
          "值约 %.6f" % math.sqrt(n))
check("19.2.1 √32=4√2", simplify(32) == (4, 2))
check("19.2.1 √72=6√2", simplify(72) == (6, 2))
check("19.2.1 √98=7√2", simplify(98) == (7, 2))
check("19.2.1 √108=6√3", simplify(108) == (6, 3))
check("19.2.1 √8·√2=√16=4", near(math.sqrt(8) * math.sqrt(2), 4))
check("19.2.1 √8·√18=12", near(math.sqrt(8) * math.sqrt(18), 12))

# ---------- 19.2.2 除法与有理化 ----------
check("19.2.2 √12÷√3=2", near(math.sqrt(12) / math.sqrt(3), 2))
check("19.2.2 √18÷√2=3", near(math.sqrt(18) / math.sqrt(2), 3))
check("19.2.2 1/√2=√2/2", near(1 / math.sqrt(2), math.sqrt(2) / 2))
check("19.2.2 1/(√3＋1)=(√3－1)/2", near(1 / (math.sqrt(3) + 1), (math.sqrt(3) - 1) / 2))
check("19.2.2 1/(√5－2)=√5＋2", near(1 / (math.sqrt(5) - 2), math.sqrt(5) + 2))
check("19.2.2 只乘分母会改变值", not near(1 / (math.sqrt(3) + 1), 1 / 2))

# ---------- 19.3.1 同类二次根式合并 ----------
check("19.3.1 √8＋√18=5√2", near(math.sqrt(8) + math.sqrt(18), 5 * math.sqrt(2)))
check("19.3.1 √8＋√18＋√32=9√2", near(math.sqrt(8) + math.sqrt(18) + math.sqrt(32), 9 * math.sqrt(2)))
check("19.3.1 √12－√3=√3", near(math.sqrt(12) - math.sqrt(3), math.sqrt(3)))
check("19.3.1 3√5－√5=2√5", near(3 * math.sqrt(5) - math.sqrt(5), 2 * math.sqrt(5)))
check("19.3.1 √2＋√3≠√5", not near(math.sqrt(2) + math.sqrt(3), math.sqrt(5)))
check("19.3.1 √18＋√50－√8=6√2", near(math.sqrt(18) + math.sqrt(50) - math.sqrt(8), 6 * math.sqrt(2)))

# ---------- 19.3.2 乘法公式 ----------
check("19.3.2 (√3＋√2)(√3－√2)=1", near((math.sqrt(3) + math.sqrt(2)) * (math.sqrt(3) - math.sqrt(2)), 1))
check("19.3.2 (√5＋2)²=9＋4√5", near((math.sqrt(5) + 2) ** 2, 9 + 4 * math.sqrt(5)))
check("19.3.2 (√2＋1)²=3＋2√2", near((math.sqrt(2) + 1) ** 2, 3 + 2 * math.sqrt(2)))
check("19.3.2 √2(√8－√2)=2", near(math.sqrt(2) * (math.sqrt(8) - math.sqrt(2)), 2))
check("19.3.2 √(9＋16)=5 不等于 3＋4", near(math.sqrt(9 + 16), 5) and not near(math.sqrt(9 + 16), 7))
check("19.3.2 只平方两项会丢中间项", not near((math.sqrt(5) + 2) ** 2, 9))

# ---------- 吸附规则（19.1.1 数轴 X0=128，U=64） ----------
for v in (-40, 0, 63, 96, 127, 128, 129, 160, 191, 192, 255, 256, 384, 639, 640):
    s = snap(v)
    check("19.1.1 吸附 v=%d" % v,
          abs(s - v) <= 32 and (s - 128) % 64 == 0, "→%d，刻度 (x-128)/64=%d" % (s, (s - 128) // 64))

print()
print("共 %d 项，%s" % (count, "全部通过" if ok_all else "存在失败"))
sys.exit(0 if ok_all else 1)
