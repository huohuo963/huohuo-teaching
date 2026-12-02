# -*- coding: utf-8 -*-
"""第 20 章解析断言：勾股数、逆定理、最长边、分类讨论、面积法、网格距离、吸附。

运行：python scripts/ch20/geo_check.py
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


def snap(v, step, origin=0):
    return origin + round((v - origin) / float(step)) * step


def classify(a2, b2, c2):
    arr = sorted([a2, b2, c2])
    right = arr[0] + arr[1] == arr[2]
    iso = arr[0] == arr[1] or arr[1] == arr[2]
    return arr, right, iso


# ---------- 20.1.1 勾股定理与勾股数 ----------
for a, b, c in [(3, 4, 5), (6, 8, 10), (5, 12, 13), (8, 15, 17),
                (7, 24, 25), (9, 12, 15), (12, 16, 20), (20, 21, 29)]:
    check("20.1.1 %d-%d-%d：a²＋b²＝c²" % (a, b, c), a * a + b * b == c * c,
          "%d＋%d＝%d" % (a * a, b * b, c * c))

check("20.1.1 3-4-5 斜边 5", math.isqrt(3 * 3 + 4 * 4) == 5)
check("20.1.1 8-15-17 斜边 17", math.isqrt(8 * 8 + 15 * 15) == 17)
check("20.1.1 4-5-6 不满足平方和", 4 * 4 + 5 * 5 != 6 * 6, "41≠36")

# ---------- 20.1.2 应用与分类讨论 ----------
check("20.1.2 斜边 13、直角边 5 → 另一直角边 12", math.isqrt(13 * 13 - 5 * 5) == 12)
check("20.1.2 斜边 17、直角边 8 → 另一直角边 15", math.isqrt(17 * 17 - 8 * 8) == 15)
check("20.1.2 两边 3、4 → 5（都是直角边）", math.isqrt(3 * 3 + 4 * 4) == 5)
check("20.1.2 两边 3、4 → √7（4 为斜边）", 4 * 4 - 3 * 3 == 7 and math.isqrt(7) != 7)
check("20.1.2 两边 6、8 → 10 或 √28", math.isqrt(6 * 6 + 8 * 8) == 10 and 8 * 8 - 6 * 6 == 28)
check("20.1.2 2√7 的平方是 28", near((2 * math.sqrt(7)) ** 2, 28))

# 梯子 5-12-13
check("20.1.2 梯子长 13、高 12 → 底端 5", math.isqrt(13 * 13 - 12 * 12) == 5)
check("20.1.2 梯子长 13、高 5 → 底端 12", math.isqrt(13 * 13 - 5 * 5) == 12)
check("20.1.2 顶端下滑 7、底端外移 7", (12 - 5) == (12 - 5) == 7)

# ---------- 20-rd 面积法 ----------
for a, b, c in [(3, 4, 5), (6, 8, 10), (5, 12, 13)]:
    zhao = (a + b) ** 2 == 4 * (a * b // 2) + c * c
    trap = (a + b) ** 2 == 2 * a * b + c * c
    check("20-rd 赵爽弦图 %d-%d-%d" % (a, b, c), zhao,
          "(%d＋%d)²＝%d；4×½ab＋c²＝%d" % (a, b, a + b, (a + b) ** 2))
    check("20-rd 梯形法 %d-%d-%d" % (a, b, c), trap,
          "(%d＋%d)²＝%d；2ab＋c²＝%d" % (a, b, a + b, (a + b) ** 2))
check("20-rd (a＋b)² 不能写成 a²＋b²", (3 + 4) ** 2 != 3 * 3 + 4 * 4, "49≠25")

# ---------- 20.2.1 逆定理 ----------
for a, b, c, expect in [(5, 12, 13, True), (6, 8, 10, True),
                        (4, 5, 6, False), (3, 4, 6, False)]:
    arr, right, iso = classify(a * a, b * b, c * c)
    check("20.2.1 %d-%d-%d 判断" % (a, b, c), right == expect,
          "%d＋%d＝%d，最长边平方 %d" % (arr[0], arr[1], arr[0] + arr[1], arr[2]))
check("20.2.1 逆定理先找最长边", max([5, 12, 13]) == 13)
check("20.2.1 最长边找错会得出错误结论", 5 * 5 + 13 * 13 != 12 * 12)
check("20.2.1 构造三角形三边为 a、b、c", 3 * 3 + 4 * 4 == 5 * 5)

# ---------- 20.2.2 网格 ----------
grid = {
    "默认": (10, 5, 5),
    "直角": (10, 9, 1),
    "不是直角": (10, 5, 13),
}
for name, (a2, b2, c2) in grid.items():
    arr, right, iso = classify(a2, b2, c2)
    check("20.2.2 网格 %s" % name, arr == sorted([a2, b2, c2]),
          "三边平方 %d、%d、%d" % (a2, b2, c2))
check("20.2.2 默认是等腰直角", classify(10, 5, 5)[1] and classify(10, 5, 5)[2])
check("20.2.2 直角非等腰", classify(10, 9, 1)[1] and not classify(10, 9, 1)[2])
check("20.2.2 不是直角", not classify(10, 5, 13)[1])
check("20.2.2 网格两点 (0,0)-(3,4) 距离 5", math.isqrt(3 * 3 + 4 * 4) == 5)
check("20.2.2 网格两点 (0,0)-(4,2) 平方 20", 4 * 4 + 2 * 2 == 20)
check("20.2.2 (3,1)-(1,2) 平方 5", (3 - 1) ** 2 + (1 - 2) ** 2 == 5)
check("20.2.2 (1,2)-(0,0) 平方 5", 1 * 1 + 2 * 2 == 5)

# 勾股数同乘
for k in range(1, 6):
    check("20.2.2 3-4-5 同乘 %d" % k,
          (3 * k) ** 2 + (4 * k) ** 2 == (5 * k) ** 2,
          "%d、%d、%d" % (3 * k, 4 * k, 5 * k))
check("20.2.2 4-5-6 不是勾股数", 4 * 4 + 5 * 5 != 6 * 6)

# ---------- 吸附 ----------
for v in (0, 40, 99, 100, 101, 150, 199, 200, 300, 399, 400, 480):
    s = snap(v, 100, 0)
    check("20.1.1 选择尺吸附 v=%d" % v, abs(s - v) <= 50 and s % 100 == 0, "→%d" % s)
for v in (100, 119, 120, 121, 190, 200, 259, 260, 300):
    s = 120 if abs(v - 120) < abs(v - 260) else 260
    check("20.1.2 梯子吸附 v=%d" % v, s in (120, 260), "→%d" % s)
for v in (110, 119, 120, 121, 179, 180, 239, 240, 299, 300, 300, 360, 420, 421, 500):
    s = snap(v, 60, 0)
    check("20.2.2 网格吸附 v=%d" % v, abs(s - v) <= 30 and s % 60 == 0, "→%d" % s)

# ---------- 边长显示：完全平方数显示整数，否则显示根式 ----------
for n, text in [(1, "1"), (5, "根式"), (9, "3"), (10, "根式"), (25, "5")]:
    r = math.isqrt(n)
    is_int = r * r == n
    check("20.2.2 边长 √%d 显示" % n, (text != "根式") == is_int, "→%s" % (r if is_int else "√%d" % n))

print()
print("共 %d 项，%s" % (count, "全部通过" if ok_all else "存在失败"))
sys.exit(0 if ok_all else 1)
