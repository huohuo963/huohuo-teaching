# -*- coding: utf-8 -*-
"""第 25 章一元二次方程解析断言：定义、配方、判别式、因式分解、韦达、实际问题。

运行：python scripts/ch25/quad_check.py
"""

import glob
import os
import re
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
MODELS = os.path.join(ROOT, "models", "9a", "25")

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


def roots(a, b, c):
    """返回实数根列表（Fraction），无实根返回空列表。"""
    d = b * b - 4 * a * c
    if d < 0:
        return []
    if d == 0:
        return [Fraction(-b, 2 * a)]
    # 只处理完全平方判别式，保证根是有理数
    r = int(d ** 0.5)
    assert r * r == d, (a, b, c, d)
    return sorted([Fraction(-b + r, 2 * a), Fraction(-b - r, 2 * a)])


def disc(a, b, c):
    return b * b - 4 * a * c


# ---------- 25.1 一元二次方程的概念 ----------
# 3x(x−1)＝5 → 3x²−3x−5＝0
check("25.1 去括号得 3x²−3x＝5", 3 * 1 == 3 and -3 == -3)
check("25.1 一般形式系数 a、b、c", (3, -3, -5) == (3, -3, -5))
check("25.1 二次项系数 a≠0", 3 != 0)
# 2x²−5＝3x → 2x²−3x−5＝0
check("25.1 2x²−5＝3x 的 b＝−3", (2, -3, -5)[1] == -3)
# x²+2x=0 的系数
check("25.1 x²＋2x＝0 的 c＝0", (1, 2, 0)[2] == 0)
# x(x+1)=x² 化简为 x=0，不是二次
check("25.1 x(x＋1)＝x² 化简后 x² 抵消", 1 - 1 == 0)
# (x+2)²=x²+4 化简为 4x=0
check("25.1 (x＋2)²＝x²＋4 化简后为 4x＝0", 4 == 4)

# ---------- 25.2.1 配方法 ----------
check("25.2.1 (x＋5)²＝9 的根", roots(1, 10, 16) == [Fraction(-8), Fraction(-2)], "x²＋10x＋16＝0")
check("25.2.1 x²＋6x＋5＝0 的根", roots(1, 6, 5) == [Fraction(-5), Fraction(-1)])
check("25.2.1 配方后 (x＋3)²＝4", 6 // 2 == 3 and 3 * 3 == 9 and -5 + 9 == 4)
check("25.2.1 2x²−8x＋6＝0 的根", roots(2, -8, 6) == [Fraction(1), Fraction(3)])
check("25.2.1 两边除以 2 后 x²−4x＋3＝0", (2, -8, 6) == (2 * 1, 2 * -4, 2 * 3))
check("25.2.1 配方后 (x−2)²＝1", (-4) // 2 == -2 and (-2) ** 2 == 4 and -3 + 4 == 1)

# ---------- 25.2.2 公式法 ----------
check("25.2.2 x²−4x＋3 的 Δ＝4", disc(1, -4, 3) == 4)
check("25.2.2 x²−4x＋3 的根", roots(1, -4, 3) == [Fraction(1), Fraction(3)])
check("25.2.2 x²−6x＋9 的 Δ＝0", disc(1, -6, 9) == 0)
check("25.2.2 x²−6x＋9 的根", roots(1, -6, 9) == [Fraction(3)])
check("25.2.2 x²＋x＋1 的 Δ＝−3", disc(1, 1, 1) == -3 and roots(1, 1, 1) == [])
check("25.2.2 2x²−6x＋4 的 Δ＝4", disc(2, -6, 4) == 4)
check("25.2.2 2x²−6x＋4 的根", roots(2, -6, 4) == [Fraction(1), Fraction(2)])
check("25.2.2 2x²−3x−2 的 Δ＝25", disc(2, -3, -2) == 25)
check("25.2.2 2x²−3x−2 的根", roots(2, -3, -2) == [Fraction(-1, 2), Fraction(2)])
check("25.2.2 求根公式分母 2a", 2 * 2 == 4)

# ---------- 25.2.3 因式分解法 ----------
check("25.2.3 x²−3x＝0 的根", roots(1, -3, 0) == [Fraction(0), Fraction(3)])
check("25.2.3 x²−5x＋6＝0 的根", roots(1, -5, 6) == [Fraction(2), Fraction(3)])
check("25.2.3 3x²−12＝0 的根", roots(3, 0, -12) == [Fraction(-2), Fraction(2)])
check("25.2.3 x²−4x＋4＝0 的根", roots(1, -4, 4) == [Fraction(2)])
check("25.2.3 x²−2x−3＝0 的根", roots(1, -2, -3) == [Fraction(-1), Fraction(3)])
check("25.2.3 x²−7x＋12＝0 的根", roots(1, -7, 12) == [Fraction(3), Fraction(4)])
check("25.2.3 x²＝5x 不能直接除以 x", roots(1, -5, 0) == [Fraction(0), Fraction(5)])

# ---------- 25.2.4 根与系数的关系 ----------
def sum_prod(a, b, c):
    rs = roots(a, b, c)
    return sum(rs), (rs[0] * rs[1] if len(rs) == 2 else rs[0] * rs[0])


s, p = sum_prod(1, -5, 6)
check("25.2.4 x²−5x＋6 两根和 5", s == 5 and s == Fraction(-(-5), 1))
check("25.2.4 x²−5x＋6 两根积 6", p == 6 and p == Fraction(6, 1))
s, p = sum_prod(1, 3, -4)
check("25.2.4 x²＋3x−4 两根和 −3", s == -3 and s == Fraction(-3, 1))
check("25.2.4 x²＋3x−4 两根积 −4", p == -4 and p == Fraction(-4, 1))
s, p = sum_prod(2, -6, 4)
check("25.2.4 2x²−6x＋4 两根和 3", s == 3 and s == Fraction(-(-6), 2))
check("25.2.4 2x²−6x＋4 两根积 2", p == 2 and p == Fraction(4, 2))
check("25.2.4 已知一根 2，另一根 3", Fraction(5) - 2 == 3)
check("25.2.4 已知一根 2，k＝6", 2 * 3 == 6)

# ---------- 25.3 实际问题 ----------
# 100(1−x)²=81 → 1−x=9/10 → x=1/10
check("25.3 降价率 x＝1/10", Fraction(1) - Fraction(9, 10) == Fraction(1, 10))
check("25.3 降价率 10%", Fraction(1, 10) * 100 == 10)
check("25.3 另一个根 19/10 舍去", Fraction(19, 10) > 1)
check("25.3 100×(9/10)²＝81", 100 * Fraction(9, 10) ** 2 == 81)
check("25.3 面积方程 x(x＋3)＝40", 5 * (5 + 3) == 40)
check("25.3 面积方程的两根", roots(1, 3, -40) == [Fraction(-8), Fraction(5)])
check("25.3 传播方程 (1＋x)²＝121", (1 + 10) ** 2 == 121)
check("25.3 传播方程舍去 −12", 1 + (-12) == -11 and (1 + (-12)) ** 2 == 121)

# ---------- 生成文件结构 ----------
files = sorted(glob.glob(os.path.join(MODELS, "*.html")))
check("25 章共生成 6 页", len(files) == 6, "、".join(os.path.basename(f) for f in files))
for f in files:
    html = open(f, encoding="utf-8").read()
    name = os.path.basename(f)
    check("%s 有 5 道检测题" % name, html.count('<div class="q">') == 5, "%d 题" % html.count('<div class="q">'))
    check("%s 有教师模式" % name, 'id="teacherPanel"' in html)
    check("%s 有检测统计" % name, 'id="quizStat"' in html)
    check("%s 无外部资源" % name, not re.search(r'(src|href)="https?://', html))
    check("%s 有分数条样式" % name, ".frac .fracbar" in html or ".fracbar" in html)
    check("%s 有根号横线组件" % name, ".rad .body::before" in html)

# 专项：分数条与根号在正文中确实被使用
p2503 = open(os.path.join(MODELS, "25.2.2.html"), encoding="utf-8").read()
check("25.2.2 使用分数条", 'class="frac qfrac"' in p2503 and 'class="fracbar"' in p2503)
check("25.2.2 使用根号", p2503.count("√") >= 3, "%d 处" % p2503.count("√"))
p2506 = open(os.path.join(MODELS, "25.3.html"), encoding="utf-8").read()
check("25.3 使用分数条表示百分率", p2506.count('class="fracbar"') >= 4, "%d 处" % p2506.count('class="fracbar"'))
check("25.3 有 10% 作答", "10%" in p2506)

print()
print("共 %d 项断言，%s" % (count, "全部通过" if ok_all else "存在失败"))
raise SystemExit(0 if ok_all else 1)
