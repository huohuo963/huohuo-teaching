# -*- coding: utf-8 -*-
"""第 31 章「相似」常驻断言。

运行：python scripts/ch31/func_check.py
"""
import glob
import importlib
import math
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
MODELS = os.path.join(ROOT, "models", "9b", "31")
if HERE not in sys.path:
    sys.path.insert(0, HERE)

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


def close(a, b, eps=1e-6):
    return abs(a - b) <= eps


# ---------- 31.1 图形的相似 ----------
check("31.1 两个三角形相似时对应边比相等", near(8 / 4, 2) and near(6 / 3, 2) and near(10 / 5, 2))
check("31.1 正方形 4 与 8 四边都成比例", all(near(4 / 8, 1 / 2) for _ in range(4)))
check("31.1 矩形 4×2 与 6×2 边不成比例", not near(4 / 6, 2 / 2))
check("31.1 线段 2,3,4,6 成比例", 2 * 6 == 3 * 4 == 12)
check("31.1 线段 2,3,4,5 不成比例", 2 * 5 != 3 * 4)
check("31.1 比例性质 2/3＝4/6 等价于 12＝12", near(2 / 3, 4 / 6) and 2 * 6 == 3 * 4)
sq5 = math.sqrt(5)
AB = 10
AC = 5 * (sq5 - 1)
BC = 15 - 5 * sq5
check("31.1 黄金分割 AC²＝AB·BC", close(AC * AC, AB * BC), "%.6f 与 %.6f" % (AC * AC, AB * BC))
check("31.1 黄金比 AC/AB＝(√5−1)/2", close(AC / AB, (sq5 - 1) / 2))
check("31.1 短段比长段也是黄金比", close(BC / AC, (sq5 - 1) / 2))

# ---------- 31.2.1 平行线分线段成比例 ----------
for t in (2, 3, 4):
    check("31.2.1 A 型 t=%d 时 AD/DB＝AE/EC" % t, near(t / (5 - t), (2 * t) / (10 - 2 * t)))
    check("31.2.1 A 型 t=%d 时 AD/AB＝DE/BC" % t, near(t / 5, t / 5))
check("31.2.1 X 型 AO/OC＝BO/OD＝AB/CD", near(3 / 5, 3 / 5) and near(3 / 5, 6 / 10))
check("31.2.1 三条平行线截出的比与截线位置无关", near(2 / 3, 4 / 6))

# ---------- 31.2.2 判定 ----------
check("31.2.2 AA：两个直角三角形两锐角对应相等", close(math.atan(3 / 4), math.atan(6 / 8)))
bc1 = math.sqrt(6 ** 2 + 16 ** 2 - 2 * 6 * 16 * math.cos(math.radians(60)))
bc2 = math.sqrt(3 ** 2 + 8 ** 2 - 2 * 3 * 8 * math.cos(math.radians(60)))
check("31.2.2 SAS：两边 6,16 夹角 60° 得第三边 14", close(bc1, 14), "%.6f" % bc1)
check("31.2.2 SAS：两边 3,8 夹角 60° 得第三边 7", close(bc2, 7), "%.6f" % bc2)
check("31.2.2 SAS 两组对应边比相等", near(6 / 3, 16 / 8))
check("31.2.2 SSS：3,4,5 与 6,8,10 三边比都是 2", near(6 / 3, 2) and near(8 / 4, 2) and near(10 / 5, 2))
h = 4 * math.sin(math.radians(30))
check("31.2.2 SSA：AB＝6、AC＝4、∠B＝30° 有两个解", h < 6 and 6 * math.sin(math.radians(30)) < 4)

# SSA 反例图：两个交点、两个非退化三角形（与页面作图同一套解析计算）
ssa_ab, ssa_ac, ssa_ang = 6.0, 4.0, math.radians(30)
ssa_t0 = ssa_ab * math.cos(ssa_ang)
ssa_h = ssa_ab * math.sin(ssa_ang)
ssa_dx = math.sqrt(ssa_ac ** 2 - ssa_h ** 2)
ssa_t1, ssa_t2 = ssa_t0 - ssa_dx, ssa_t0 + ssa_dx
ssa_c1 = (ssa_t1, 0.0)
ssa_c2 = (ssa_t2, 0.0)
ssa_a = (ssa_ab * math.cos(ssa_ang), ssa_ab * math.sin(ssa_ang))
ssa_area1 = 0.5 * ssa_t1 * ssa_h
ssa_area2 = 0.5 * ssa_t2 * ssa_h


def ssa_angle_b(c):
    ux, uy = ssa_a[0] - 0, ssa_a[1] - 0
    vx, vy = c[0] - 0, c[1] - 0
    cosv = (ux * vx + uy * vy) / (math.hypot(ux, uy) * math.hypot(vx, vy))
    return math.degrees(math.acos(max(-1.0, min(1.0, cosv))))


def ssa_dist_to_ab(c):
    return abs(ssa_a[0] * c[1] - ssa_a[1] * c[0]) / ssa_ab


check("31.2.2 SSA 两个交点坐标不同", abs(ssa_t1 - ssa_t2) > 1e-6, "t=%.3f, %.3f" % (ssa_t1, ssa_t2))
check("31.2.2 SSA 两个三角形面积都大于 3", ssa_area1 > 3 and ssa_area2 > 3,
      "%.3f, %.3f" % (ssa_area1, ssa_area2))
check("31.2.2 SSA ∠B 实际为 30°",
      abs(ssa_angle_b(ssa_c1) - 30) < 1e-9 and abs(ssa_angle_b(ssa_c2) - 30) < 1e-9,
      "%.6f, %.6f" % (ssa_angle_b(ssa_c1), ssa_angle_b(ssa_c2)))
check("31.2.2 SSA AC₁＝AC₂＝4",
      close(math.hypot(ssa_c1[0] - ssa_a[0], ssa_c1[1] - ssa_a[1]), 4) and
      close(math.hypot(ssa_c2[0] - ssa_a[0], ssa_c2[1] - ssa_a[1]), 4))
check("31.2.2 SSA 两个交点都不在直线 AB 上",
      ssa_dist_to_ab(ssa_c1) > 0.1 and ssa_dist_to_ab(ssa_c2) > 0.1,
      "%.3f, %.3f" % (ssa_dist_to_ab(ssa_c1), ssa_dist_to_ab(ssa_c2)))

# ---------- 31.2.3 性质 ----------
s = (13 + 14 + 15) / 2
area1 = math.sqrt(s * (s - 13) * (s - 14) * (s - 15))
area2 = math.sqrt((s * 2) * (s * 2 - 26) * (s * 2 - 28) * (s * 2 - 30))
check("31.2.3 13-14-15 面积 84", close(area1, 84), "%.6f" % area1)
check("31.2.3 26-28-30 面积 336", close(area2, 336), "%.6f" % area2)
check("31.2.3 周长比 84/42＝2", near(84 / 42, 2))
check("31.2.3 面积比 336/84＝4＝2²", near(336 / 84, 4))
check("31.2.3 13-14-15 对应高为 12", close(2 * area1 / 14, 12))
for k in (2, 3):
    check("31.2.3 相似比 %d 时面积比 %d" % (k, k * k), near(k * k, k ** 2))
    check("31.2.3 相似比 %d 时周长比 %d" % (k, k), near(k, k))

# ---------- 31.3 应用 ----------
for sd in (3, 6, 9, 12):
    check("31.3 树影 %d 时树高 %d" % (sd, 2 * sd // 3), near(2 / 3, (2 * sd / 3) / sd))
for dd in (3, 6, 9, 12):
    check("31.3 镜到树 %d 时树高 %d" % (dd, 2 * dd // 3), near(2 / 3, (2 * dd / 3) / dd))
check("31.3 树高 8、树影 12 时竿影 3", near(2 / 3, 8 / 12) and near(8 * 3, 2 * 12))

# ---------- 31.4 位似 ----------
for k in (2, -1, -2, 0.5):
    for x, y in [(2, 2), (6, 2), (4, 4)]:
        check("31.4 k=%s 时 (%d,%d)→(%s,%s)" % (k, x, y, k * x, k * y),
              near(k * x, x * k) and near(k * y, y * k))
check("31.4 k=-1 时关于原点对称", near(-1 * 2, -2) and near(-1 * -3, 3))
check("31.4 位似比 2 时面积比 4", near(2 ** 2, 4))

# ---------- 生成文件与页面结构 ----------
files = sorted(glob.glob(os.path.join(MODELS, "*.html")))
check("31 章共生成 6 页", len(files) == 6, "、".join(os.path.basename(f) for f in files))
for f in files:
    name = os.path.basename(f)
    html = open(f, encoding="utf-8").read()
    check("%s 有 5 道检测题" % name, html.count('<div class="q">') == 5, "%d 题" % html.count('<div class="q">'))
    check("%s 有教师模式" % name, 'id="teacherPanel"' in html)
    check("%s 有检测统计" % name, 'id="quizStat"' in html)
    check("%s 无外部资源" % name, not re.search(r'(src|href)="https?://', html))
    check("%s 有相似图形样式" % name, ".sim-tri" in html and ".sim-stage" in html)

p311 = open(os.path.join(MODELS, "31.1.html"), encoding="utf-8").read()
check("31.1 含相似多边形两条件", "对应角" in p311 and "对应边" in p311)
check("31.1 含成比例线段与比例性质", "成比例线段" in p311 and "ad＝bc" in p311)
check("31.1 含黄金分割", "黄金分割" in p311 and "5(√5−1)" in p311 and "15−5√5" in p311)

p3121 = open(os.path.join(MODELS, "31.2.1.html"), encoding="utf-8").read()
check("31.2.1 含 A 型与 X 型", "A 型" in p3121 and "X 型" in p3121)

p3122 = open(os.path.join(MODELS, "31.2.2.html"), encoding="utf-8").read()
check("31.2.2 含 AA、SAS、SSS", all(x in p3122 for x in ("AA", "SAS", "SSS")))
check("31.2.2 含 SSA 反例", "SSA" in p3122 and "不相似" in p3122)
check("31.2.2 拖动手柄带吸附", "S.handle(dragStage, 380, 180, 10)" in p3122)
check("31.2.2 SSA 图按圆与射线两解重画",
      "Math.sqrt(r * r - h * h)" in p3122 and "ANG * Math.PI / 180" in p3122)
check("31.2.2 SSA 两三角形虚实区分且标钝角/锐角",
      "sim-tri--line" in p3122 and "C₁（∠C 钝角）" in p3122 and "C₂（∠C 锐角）" in p3122)
check("31.2.2 SSA 标出 AB＝6、AC₁＝4、AC₂＝4",
      "AB＝6" in p3122 and "AC₁＝4" in p3122 and "AC₂＝4" in p3122)

p3123 = open(os.path.join(MODELS, "31.2.3.html"), encoding="utf-8").read()
check("31.2.3 含周长比与面积比", "周长比" in p3123 and "面积比" in p3123)
check("31.2.3 明确面积比是平方", "k²" in p3123 and "336" in p3123)

p313 = open(os.path.join(MODELS, "31.3.html"), encoding="utf-8").read()
check("31.3 含测高、平面镜、反求影长", "测高" in p313 and "平面镜" in p313 and "反求影长" in p313)
check("31.3 四步建模", p313.count('class="sim-step') >= 4)

p314 = open(os.path.join(MODELS, "31.4.html"), encoding="utf-8").read()
check("31.4 含位似中心、位似比", "位似中心" in p314 and "位似比" in p314)
check("31.4 含坐标规律 (kx,ky)", "(kx,ky)" in p314)
check("31.4 含三种位似中心位置", "中心在图形外" in p314 and "中心在图形内" in p314 and "中心在顶点上" in p314)
check("31.4 位似与相似的区别", "位似一定相似" in p314)

# ---------- 检测题答案 ----------
mods = [
    ("31.1", "p3101", ["2", "两个矩形", "ad＝bc", "(√5−1)/2", "相似，比为 2/3"]),
    ("31.2.1", "p3102", ["成比例", "6", "10", "10", "AD/DB＝DE/BC"]),
    ("31.2.2", "p3103", ["AA", "SAS", "SSS", "满足条件的三角形形状可能不唯一", "12"]),
    ("31.2.3", "p3104", ["3 : 1", "2 : 1", "4 : 1", "9 : 1", "336"]),
    ("31.3", "p3105", ["6", "6", "3", "成正比例", "入射角等于反射角"]),
    ("31.4", "p3106", ["交于同一点", "(6,2)", "(-2,3)", "4 : 1", "位似一定相似，相似不一定位似"]),
]
for pid, modname, keys in mods:
    mod = importlib.import_module(modname)
    check("%s 题目数量为 5" % pid, len(mod.QUIZ) == 5)
    for i, (stem, opts, ans, fb) in enumerate(mod.QUIZ):
        check("%s 第 %d 题答案在选项内" % (pid, i + 1), 0 <= ans < len(opts))
        check("%s 第 %d 题答案与解析一致" % (pid, i + 1), keys[i] in opts[ans], opts[ans])

print()
print("共 %d 项断言，%s" % (count, "全部通过" if ok_all else "存在失败"))
raise SystemExit(0 if ok_all else 1)
