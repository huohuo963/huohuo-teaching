# -*- coding: utf-8 -*-
"""第 24 章数据的分析解析断言：平均数、中位数、众数、方差、四分位数。

运行：python scripts/ch24/stat_check.py
"""

import glob
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
MODELS = os.path.join(ROOT, "models", "8b", "24")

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


def mean(xs):
    return sum(xs) / len(xs)


def median(xs):
    ys = sorted(xs)
    n = len(ys)
    if n % 2 == 1:
        return ys[n // 2]
    return (ys[n // 2 - 1] + ys[n // 2]) / 2


def mode(xs):
    freq = {}
    for x in xs:
        freq[x] = freq.get(x, 0) + 1
    top = max(freq.values())
    return sorted(k for k, v in freq.items() if v == top)


def variance(xs):
    m = mean(xs)
    return sum((x - m) ** 2 for x in xs) / len(xs)


def quartiles(xs):
    ys = sorted(xs)
    n = len(ys)
    q2 = median(ys)
    if n % 2 == 0:
        lower, upper = ys[:n // 2], ys[n // 2:]
    else:
        lower, upper = ys[:n // 2], ys[n // 2 + 1:]
    return median(lower), q2, median(upper)


# ---------- 24.1.1 平均数、加权平均数 ----------
data_mean = [2, 4, 6, 8, 10]
check("24.1.1 五个数的和是 30", sum(data_mean) == 30)
check("24.1.1 平均数是 6", near(mean(data_mean), 6), "30÷5＝6")
for k in range(1, 6):
    part = data_mean[:k]
    check("24.1.1 前 %d 个数的和为整数" % k, sum(part) == int(sum(part)), "%d" % sum(part))

for a in range(70, 91, 10):
    for b in range(80, 101, 10):
        total = 2 * a + 3 * b
        check("24.1.1 加权平均 %d、%d 为整数" % (a, b), total % 5 == 0 and (total / 5) == int(total / 5), "和 %d" % total)
check("24.1.1 默认加权平均 80、90 → 86", (2 * 80 + 3 * 90) / 5 == 86)
check("24.1.1 频数表平均 (2×2＋4×1＋8×1)÷4＝4", (2 * 2 + 4 * 1 + 8 * 1) / 4 == 4)
check("24.1.1 每个数加 2，平均数加 2", near(mean([x + 2 for x in data_mean]), mean(data_mean) + 2))

# ---------- 24.1.2 中位数和众数 ----------
odd = [7, 3, 11, 5, 9]
even = [8, 2, 6, 4]
check("24.1.2 奇数个中位数是 7", median(odd) == 7, "排序 3、5、7、9、11")
check("24.1.2 偶数个中位数是 5", median(even) == 5, "(4＋6)÷2＝5")
check("24.1.2 中位数先排序", sorted(odd) == [3, 5, 7, 9, 11])
mode_data = [2, 3, 3, 5, 7, 3, 2]
check("24.1.2 众数是 3", mode(mode_data) == [3], "3 出现 3 次")
check("24.1.2 众数统计次数正确", mode_data.count(3) == 3 and mode_data.count(2) == 2)
salary = [2, 2, 3, 3, 3, 11]
check("24.1.2 工资平均数是 4", mean(salary) == 4, "24÷6＝4")
check("24.1.2 工资中位数是 3", median(salary) == 3)
check("24.1.2 工资众数是 3", mode(salary) == [3])
check("24.1.2 极端值把平均数拉高", mean(salary) > median(salary))
check("24.1.2 三个并列众数", mode([2, 2, 3, 3, 4, 4]) == [2, 3, 4])

# ---------- 24.2 数据的离散程度 ----------
A = [4, 5, 6, 7, 8]
B = [2, 4, 6, 8, 10]
check("24.2 A 组平均数是 6", mean(A) == 6)
check("24.2 B 组平均数是 6", mean(B) == 6)
check("24.2 A 组方差是 2", variance(A) == 2, "平方和 10÷5＝2")
check("24.2 B 组方差是 8", variance(B) == 8, "平方和 40÷5＝8")
check("24.2 B 组波动更大", variance(B) > variance(A))
check("24.2 常数数据方差为 0", variance([2, 2, 2, 2]) == 0)
check("24.2 1、2、3、4、5 方差为 2", variance([1, 2, 3, 4, 5]) == 2)
check("24.2 3、5、7、9 方差为 5", variance([3, 5, 7, 9]) == 5)
for k in range(0, 4):
    xs = [5 - k, 5 - k, 5 + k, 5 + k]
    check("24.2 k＝%d 平均数为 5" % k, mean(xs) == 5)
    check("24.2 k＝%d 方差为 k²" % k, variance(xs) == k * k, "%d" % (k * k))

# ---------- 24.3 数据的四分位数 ----------
q8 = [1, 3, 5, 7, 9, 11, 13, 15]
q9 = [1, 3, 5, 7, 9, 11, 13, 15, 17]
q1, q2, q3 = quartiles(q8)
check("24.3 8 个数 Q₁＝4", q1 == 4)
check("24.3 8 个数 Q₂＝8", q2 == 8)
check("24.3 8 个数 Q₃＝12", q3 == 12)
check("24.3 8 个数五数概括", (min(q8), q1, q2, q3, max(q8)) == (1, 4, 8, 12, 15))
q1, q2, q3 = quartiles(q9)
check("24.3 9 个数 Q₁＝4", q1 == 4, "下半部分 1、3、5、7")
check("24.3 9 个数 Q₂＝9", q2 == 9)
check("24.3 9 个数 Q₃＝14", q3 == 14, "上半部分 11、13、15、17")
check("24.3 9 个数五数概括", (min(q9), q1, q2, q3, max(q9)) == (1, 4, 9, 14, 17))
check("24.3 箱体长度是 Q₃−Q₁", 12 - 4 == 8 and 14 - 4 == 10)
check("24.3 极差不是箱体长度", (15 - 1) != (12 - 4))

# ---------- 24.4 数据的分组 ----------
grp = [-3, -1, 1, 3, 5, 7]
check("24.4 数据已排序", grp == sorted(grp))


def ss(xs):
    m = mean(xs)
    return sum((x - m) ** 2 for x in xs)


cut_totals = []
for m in range(1, 6):
    t = ss(grp[:m]) + ss(grp[m:])
    cut_totals.append(t)
    check("24.4 m＝%d 组内离差平方和为整数" % m, t == int(t), "%d" % t)
check("24.4 五种分法的组内平方和", cut_totals == [40, 22, 16, 22, 40], "%s" % cut_totals)
check("24.4 最优切分在 m＝3", cut_totals.index(min(cut_totals)) == 2, "最小 16")
check("24.4 最优分法两组平方和各为 8", ss(grp[:3]) == 8 and ss(grp[3:]) == 8)
check("24.4 总离差平方和是 70", ss(grp) == 70)
check("24.4 组间离差平方和是 54", ss(grp) - 16 == 54, "70−16＝54")
check("24.4 组间平方和公式 3×9＋3×9", 3 * (mean(grp[:3]) - mean(grp)) ** 2 + 3 * (mean(grp[3:]) - mean(grp)) ** 2 == 54)
check("24.4 1、3 与 5、7 的组内平方和为 4", ss([1, 3]) + ss([5, 7]) == 4)

# ---------- 生成文件结构 ----------
files = sorted(glob.glob(os.path.join(MODELS, "*.html")))
check("24 章共生成 5 页", len(files) == 5, "、".join(os.path.basename(f) for f in files))
for f in files:
    html = open(f, encoding="utf-8").read()
    name = os.path.basename(f)
    check("%s 有 5 道检测题" % name, html.count('<div class="q">') == 5, "%d 题" % html.count('<div class="q">'))
    check("%s 有教师模式" % name, 'id="teacherPanel"' in html)
    check("%s 有检测统计" % name, 'id="quizStat"' in html)
    check("%s 无外部资源" % name, not re.search(r'(src|href)="https?://', html))

print()
print("共 %d 项断言，%s" % (count, "全部通过" if ok_all else "存在失败"))
raise SystemExit(0 if ok_all else 1)
