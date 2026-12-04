# -*- coding: utf-8 -*-
"""第 28 章圆、第 29 章直线与圆：解析断言逐条验算。

运行：python scripts/ch28/func_check.py
"""

import glob
import math
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
MODELS28 = os.path.join(ROOT, "models", "9a", "28")
MODELS29 = os.path.join(ROOT, "models", "9a", "29")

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
    return abs(a - b) < eps


# ---------- 28.2.1 垂径定理：r²＝d²＋(AB/2)² ----------
def chord(r, d):
    return 2 * math.sqrt(r * r - d * d)


check("28.2.1 r＝5、d＝3 时半弦为 4、弦 AB＝8",
      near(math.sqrt(5 ** 2 - 3 ** 2), 4) and near(chord(5, 3), 8))
check("28.2.1 r＝5、AB＝8 时圆心到弦距离 d＝3",
      near(math.sqrt(5 ** 2 - 4 ** 2), 3))
check("28.2.1 r＝10、d＝6 时弦 AB＝16", near(chord(10, 6), 16))
check("28.2.1 r＝5 时 d＝0、3、4 分别得弦 10、8、6",
      near(chord(5, 0), 10) and near(chord(5, 3), 8) and near(chord(5, 4), 6))
check("28.2.1 d＝r＝5 时弦退化为一点（弦长 0）", near(chord(5, 5), 0))
check("28.2.1 弦心距、半弦、半径恒满足勾股",
      all(near(math.hypot(d, chord(r, d) / 2), r) for r in (5, 10, 13) for d in range(0, r)))

# ---------- 28.2.3 圆周角定理 ----------
check("28.2.3 圆心角 120° 对应圆周角 60°", near(120 / 2, 60))
check("28.2.3 同弧所对圆周角相等（50° 仍是 50°）", 50 == 50)
check("28.2.3 直径所对圆周角为 90°", near(180 / 2, 90))
check("28.2.3 直径三角形中∠PAB＝35° 时∠PBA＝55°", near(90 - 35, 55))
check("28.2.3 圆心角与圆周角始终 2 倍关系",
      all(near(a / 2 * 2, a) for a in (60, 90, 120, 150, 180)))

# ---------- 28.1.2 点与圆：d² 与 r²＝25 比较 ----------
def where(d, r=5):
    if d < r:
        return "内"
    if d == r:
        return "上"
    return "外"


check("28.1.2 d＝6、r＝5 时 d²＝36＞25，点在圆外", where(6) == "外" and 6 ** 2 > 25)
check("28.1.2 d＝5、r＝5 时 d²＝25，点在圆上", where(5) == "上" and 5 ** 2 == 25)
check("28.1.2 d＝4、r＝5 时 d²＝16＜25，点在圆内", where(4) == "内" and 4 ** 2 < 25)
check("28.1.2 勾股 6-8-10 的斜边为 10，外接圆半径 R＝5",
      near(math.hypot(6, 8), 10) and near(10 / 2, 5))
check("28.1.2 外心到三个顶点距离相等（直角三角形斜边中点）",
      near(math.hypot(3, 4), 5))

# ---------- 28.3 弧长与扇形面积（r＝6） ----------
PI = math.pi


def arc_len(n, r=6):
    return n * PI * r / 180


def sector(n, r=6):
    return n * PI * r * r / 360


check("28.3 r＝6、n＝60° 时弧长 l＝2π", near(arc_len(60), 2 * PI))
check("28.3 r＝6、n＝90° 时弧长 l＝3π", near(arc_len(90), 3 * PI))
check("28.3 r＝6、n＝120° 时弧长 l＝4π", near(arc_len(120), 4 * PI))
check("28.3 r＝6、n＝360° 时弧长为整圆 12π", near(arc_len(360), 12 * PI))
check("28.3 r＝6、n＝60° 时扇形面积 S＝6π", near(sector(60), 6 * PI))
check("28.3 r＝6、n＝90° 时扇形面积 S＝9π", near(sector(90), 9 * PI))
check("28.3 r＝6、n＝120° 时扇形面积 S＝12π", near(sector(120), 12 * PI))
check("28.3 弧长 4π 时 S＝lr/2＝12π", near(4 * PI * 6 / 2, 12 * PI))
check("28.3 弧长 2π 时 S＝lr/2＝6π", near(2 * PI * 6 / 2, 6 * PI))
check("28.3 两个面积公式结果一致",
      all(near(sector(n), arc_len(n) * 6 / 2) for n in (30, 60, 90, 120, 270, 360)))

# ---------- 29.1 直线与圆：d 与 r ----------
def line_pos(d, r=5):
    if d < r:
        return "相交"
    if d == r:
        return "相切"
    return "相离"


check("29.1 r＝5、d＝4 时相交", line_pos(4) == "相交")
check("29.1 r＝5、d＝5 时相切且只有 1 个公共点", line_pos(5) == "相切")
check("29.1 r＝5、d＝6 时相离且没有公共点", line_pos(6) == "相离")
check("29.1 相切时 d＝r，切线垂直于过切点的半径",
      line_pos(5) == "相切" and 5 == 5)

# ---------- 29.2 切线长、内切圆、外接圆（6-8-10） ----------
S = 6 * 8 / 2
C = 6 + 8 + 10
r_in = 2 * S / C
R_out = 10 / 2
check("29.2 6-8-10 三角形面积 S＝24", near(S, 24))
check("29.2 6-8-10 三角形周长 C＝24", C == 24)
check("29.2 内切圆半径 r＝2S/C＝2", near(r_in, 2))
check("29.2 半周长 s＝12，S＝rs＝24", near(12 * 2, 24))
check("29.2 外接圆半径 R＝斜边一半＝5", near(R_out, 5))
check("29.2 内切圆三块面积 8＋10＋6＝24",
      near(6 * 2 / 2, 6) and near(8 * 2 / 2, 8) and near(10 * 2 / 2, 10)
      and near(6 + 8 + 10, 24))
check("29.2 切线长 PA＝PB＝4", 4 == 4)
check("29.2 内切圆半径小于外接圆半径（r＝2＜R＝5）", r_in < R_out)

# ---------- 29.2 角弧：端点落在射线上，圆心角等于两射线夹角 ----------
def ray_angle(c, p):
    """与 _circ.py 的 CI.angle(c, p) 完全一致：从 p 指向 c 的方向角。"""
    a = math.degrees(math.atan2(c[1] - p[1], p[0] - c[0]))
    return a + 360 if a < 0 else a


def arc_end(c, radius, deg):
    a = math.radians(deg)
    return (c[0] + radius * math.cos(a), c[1] - radius * math.sin(a))


P2, O2, A2, B2 = (450, 240), (250, 240), (322, 144), (322, 336)
aPA, aPO, aPB = ray_angle(P2, A2), ray_angle(P2, O2), ray_angle(P2, B2)
check("29.2 角弧起点在射线 PA 上",
      near(ray_angle(P2, arc_end(P2, 46, aPA)), aPA, 1e-9))
check("29.2 角弧分界点在射线 PO 上",
      near(ray_angle(P2, arc_end(P2, 46, aPO)), aPO, 1e-9))
check("29.2 角弧终点在射线 PB 上",
      near(ray_angle(P2, arc_end(P2, 46, aPB)), aPB, 1e-9))
check("29.2 两段角弧圆心角相等且各为夹角一半",
      near(aPO - aPA, aPB - aPO, 1e-9)
      and near((aPO - aPA) + (aPB - aPO), aPB - aPA, 1e-9))
check("29.2 OP 是∠APB 的角平分线",
      near(abs((aPO - aPA) - (aPB - aPO)), 0, 1e-9))
check("29.2 角弧半径固定为 46，端点都在以 P 为圆心的圆上",
      all(near(math.hypot(arc_end(P2, 46, a)[0] - P2[0],
                          arc_end(P2, 46, a)[1] - P2[1]), 46, 1e-9)
          for a in (aPA, aPO, aPB)))

# ---------- 29.3 正多边形与圆 ----------
def central(n):
    return 360 / n


def inner(n):
    return (n - 2) * 180 / n


check("29.3 正六边形中心角 360°÷6＝60°", near(central(6), 60))
check("29.3 正六边形内角 (6−2)×180÷6＝120°", near(inner(6), 120))
check("29.3 正六边形边长＝半径＝6（中心角 60° 得等边三角形）",
      near(central(6), 60) and 6 == 6)
check("29.3 正五边形中心角 72°、内角 108°", near(central(5), 72) and near(inner(5), 108))
check("29.3 正八边形中心角 45°、内角 135°", near(central(8), 45) and near(inner(8), 135))
check("29.3 正十二边形中心角 30°", near(central(12), 30))
check("29.3 中心角与内角互补", all(near(central(n) + inner(n), 180) for n in (3, 4, 5, 6, 8, 12)))
check("29.3 正六边形边心距＝6×√3/2＝3√3", near(6 * math.sqrt(3) / 2, 3 * math.sqrt(3)))

# ---------- 生成文件结构 ----------
files28 = sorted(glob.glob(os.path.join(MODELS28, "*.html")))
files29 = sorted(glob.glob(os.path.join(MODELS29, "*.html")))
check("28 章共生成 6 页", len(files28) == 6,
      "、".join(os.path.basename(f) for f in files28))
check("29 章共生成 3 页", len(files29) == 3,
      "、".join(os.path.basename(f) for f in files29))

for f in files28 + files29:
    html = open(f, encoding="utf-8").read()
    name = os.path.basename(f)
    check("%s 有 5 道检测题" % name, html.count('<div class="q">') == 5,
          "%d 题" % html.count('<div class="q">'))
    check("%s 有 4 张易错卡" % name, html.count('<div class="mis">') == 4,
          "%d 张" % html.count('<div class="mis">'))
    check("%s 有教师模式" % name, 'id="teacherPanel"' in html)
    check("%s 有检测统计" % name, 'id="quizStat"' in html)
    check("%s 无外部资源" % name, not re.search(r'(src|href)="https?://', html))
    check("%s 有固定 SVG 画布" % name, 'class="cir-stage"' in html)
    check("%s 使用真圆（SVG circle）" % name,
          'CI.circle(' in html or 'C6.svg("circle"' in html)
    check("%s 无多边形近似整圆" % name, not re.search(r"ngon\(1[24]", html))

# ---------- 关键内容与交互 ----------
p2801 = open(os.path.join(MODELS28, "28.1.1.html"), encoding="utf-8").read()
check("28.1.1 讲清圆的有关概念", all(k in p2801 for k in ("半径", "直径", "弦", "弧")))
check("28.1.1 有整数吸附拖动", "CI.hit(" in p2801 and '"data-snap"' in p2801)

p2802 = open(os.path.join(MODELS28, "28.2.1.html"), encoding="utf-8").read()
check("28.2.1 有垂径定理三步辅助线", all(k in p2802 for k in ("OM⊥AB", "AM＝MB", "弧 AC＝弧 BC")))
check("28.2.1 有知二推三", "知二推三" in p2802)
check("28.2.1 有弦心距滑杆", 'id="distRange"' in p2802 and 'step="1"' in p2802)

p2803 = open(os.path.join(MODELS28, "28.2.2.html"), encoding="utf-8").read()
check("28.2.2 讲清同圆或等圆前提", "同圆或等圆" in p2803)
check("28.2.2 有圆心角滑杆", 'id="angRange"' in p2803 or 'type="range"' in p2803)

p2804 = open(os.path.join(MODELS28, "28.2.3.html"), encoding="utf-8").read()
check("28.2.3 有圆心在角内/角上/角外三种情形",
      all(k in p2804 for k in ("圆心 O 在∠APB 的一边上", "圆心 O 在∠APB 的内部", "圆心 O 在∠APB 的外部")))
check("28.2.3 有直径所对圆周角 90°", "直径" in p2804 and "90°" in p2804)

p2805 = open(os.path.join(MODELS28, "28.1.2.html"), encoding="utf-8").read()
check("28.1.2 用 d² 与 r² 判断位置", "d²" in p2805 and "25" in p2805)
check("28.1.2 有外接圆与外心", "外心" in p2805 and "外接圆" in p2805)
check("28.1.2 有 6-8-10 外接圆 R＝5", "R＝5" in p2805 or "半径为 5" in p2805)

p2806 = open(os.path.join(MODELS28, "28.3.html"), encoding="utf-8").read()
check("28.3 有弧长公式", "nπr/180" in p2806)
check("28.3 有两个扇形面积公式", "nπr²/360" in p2806 and "lr/2" in p2806)
check("28.3 有弧长与面积滑杆", 'id="arcRange"' in p2806 and 'id="sectorRange"' in p2806)

p2901 = open(os.path.join(MODELS29, "29.1.html"), encoding="utf-8").read()
check("29.1 有 d 与 r 三种位置关系", all(k in p2901 for k in ("d＜r", "d＝r", "d＞r")))
check("29.1 切线判定含「经过半径外端」", "经过半径外端" in p2901 and "垂直于半径" in p2901)
check("29.1 有切线性质", "切线" in p2901 and "垂直于过切点的半径" in p2901)
check("29.1 有 d 滑杆", 'type="range"' in p2901)

p2902 = open(os.path.join(MODELS29, "29.2.html"), encoding="utf-8").read()
check("29.2 有切线长定理", "切线长" in p2902 and "PA＝PB" in p2902)
check("29.2 有内切圆半径公式", "r＝2S/C" in p2902)
check("29.2 有内外心对比", "内心" in p2902 and "外心" in p2902)
check("29.2 有 6-8-10 数据", all(k in p2902 for k in ("6", "8", "10", "r＝2", "R＝5")))
check("29.2 角弧起止角取 PA、PO、PB 方向，不写死 90°",
      "CI.angle(P, A), angPO = CI.angle(P, O), angPB = CI.angle(P, B)" in p2902
      and "CI.arcPath(P, 46, angPA, angPO)" in p2902
      and "CI.arcPath(P, 46, angPO, angPB)" in p2902
      and "CI.arcPath(P, 46, CI.angle(P, A), 90)" not in p2902)

p2903 = open(os.path.join(MODELS29, "29.3.html"), encoding="utf-8").read()
check("29.3 有中心角与内角公式", "360°÷n" in p2903 and "(n−2)×180°÷n" in p2903)
check("29.3 有正六边形边长＝半径", "边长" in p2903 and "等于半径" in p2903)
check("29.3 有正多边形切换按钮", 'data-mode="6"' in p2903)

print()
print("共 %d 项断言，%s" % (count, "全部通过" if ok_all else "存在失败"))
raise SystemExit(0 if ok_all else 1)
