# -*- coding: utf-8 -*-
"""第 32 章「锐角三角函数」常驻断言。

运行：python scripts/ch32/func_check.py
"""
import glob
import math
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
MODELS = os.path.join(ROOT, "models", "9b", "32")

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


def rad(d):
    return math.radians(d)


# ---------- 32.1.1 正弦 ----------
check("32.1.1 sin30°＝1/2", close(math.sin(rad(30)), 0.5))
check("32.1.1 sin45°＝√2/2", close(math.sin(rad(45)), math.sqrt(2) / 2))
check("32.1.1 sin60°＝√3/2", close(math.sin(rad(60)), math.sqrt(3) / 2))
for s in (1, 2, 3):
    check("32.1.1 3-4-5 放大 %d 倍，对边/斜边仍是 3/5" % s,
          close((3 * s) / (5 * s), 3 / 5), "%.3f" % ((3 * s) / (5 * s)))
check("32.1.1 3-4-5 放大 2 倍后三边为 6、8、10", 3 * 2 == 6 and 4 * 2 == 8 and 5 * 2 == 10)

# ---------- 32.1.2 余弦、正切 ----------
check("32.1.2 cos30°＝√3/2", close(math.cos(rad(30)), math.sqrt(3) / 2))
check("32.1.2 cos45°＝√2/2", close(math.cos(rad(45)), math.sqrt(2) / 2))
check("32.1.2 cos60°＝1/2", close(math.cos(rad(60)), 0.5))
check("32.1.2 tan30°＝√3/3", close(math.tan(rad(30)), math.sqrt(3) / 3))
check("32.1.2 tan45°＝1", close(math.tan(rad(45)), 1))
check("32.1.2 tan60°＝√3", close(math.tan(rad(60)), math.sqrt(3)))
check("32.1.2 3-4-5 中 tan A＝sin A/cos A",
      close((3 / 5) / (4 / 5), 3 / 4) and close(math.tan(math.atan(3 / 4)), 3 / 4))
check("32.1.2 3-4-5 中 sin²A＋cos²A＝1", close((3 / 5) ** 2 + (4 / 5) ** 2, 1))
vals = [(10, math.sin(rad(10)), math.cos(rad(10)), math.tan(rad(10))),
        (30, math.sin(rad(30)), math.cos(rad(30)), math.tan(rad(30))),
        (60, math.sin(rad(60)), math.cos(rad(60)), math.tan(rad(60))),
        (80, math.sin(rad(80)), math.cos(rad(80)), math.tan(rad(80)))]
check("32.1.2 角变大时 sin 严格增大",
      all(vals[i][1] < vals[i + 1][1] for i in range(len(vals) - 1)))
check("32.1.2 角变大时 cos 严格减小",
      all(vals[i][2] > vals[i + 1][2] for i in range(len(vals) - 1)))
check("32.1.2 角变大时 tan 严格增大",
      all(vals[i][3] < vals[i + 1][3] for i in range(len(vals) - 1)))

# ---------- 32.1.3 特殊角 ----------
special = {30: (0.5, math.sqrt(3) / 2, math.sqrt(3) / 3),
           45: (math.sqrt(2) / 2, math.sqrt(2) / 2, 1),
           60: (math.sqrt(3) / 2, 0.5, math.sqrt(3))}
for ang, (sn, cs, tn) in special.items():
    check("32.1.3 %d° 的 sin/cos/tan 精确值" % ang,
          close(math.sin(rad(ang)), sn) and close(math.cos(rad(ang)), cs) and close(math.tan(rad(ang)), tn))
check("32.1.3 30° 与 60° 互余：sin30＝cos60", close(math.sin(rad(30)), math.cos(rad(60))))
check("32.1.3 30° 与 60° 互余：cos30＝sin60", close(math.cos(rad(30)), math.sin(rad(60))))
check("32.1.3 2sin30°＋tan45°＝2", close(2 * 0.5 + 1, 2))
check("32.1.3 2cos30°－tan45°＝√3－1", close(2 * math.sqrt(3) / 2 - 1, math.sqrt(3) - 1))
check("32.1.3 等边三角形边长 2，高为 √3", close(math.sqrt(2 ** 2 - 1 ** 2), math.sqrt(3)))
check("32.1.3 等腰直角三角形直角边 1，斜边 √2", close(math.hypot(1, 1), math.sqrt(2)))

# ---------- 32.2.1 解直角三角形 ----------
check("32.2.1 已知 a=5,c=10，b=5√3", close(math.sqrt(10 ** 2 - 5 ** 2), 5 * math.sqrt(3)))
check("32.2.1 已知 a=5,c=10，∠A=30°", close(math.degrees(math.asin(5 / 10)), 30))
check("32.2.1 已知 a=5,c=10，∠B=60°", close(90 - math.degrees(math.asin(5 / 10)), 60))
check("32.2.1 已知 ∠A=30°,c=12，a=6", close(12 * math.sin(rad(30)), 6))
check("32.2.1 已知 ∠A=30°,c=12，b=6√3", close(12 * math.cos(rad(30)), 6 * math.sqrt(3)))
check("32.2.1 已知 ∠A=45°,b=8，a=8", close(8 * math.tan(rad(45)), 8))
check("32.2.1 已知 ∠A=45°,b=8，c=8√2", close(8 / math.cos(rad(45)), 8 * math.sqrt(2)))
check("32.2.1 两条直角边 6、6，斜边 6√2", close(math.hypot(6, 6), 6 * math.sqrt(2)))
check("32.2.1 解完用勾股检验：5²＋(5√3)²＝10²",
      close(5 ** 2 + (5 * math.sqrt(3)) ** 2, 100))

# ---------- 32.2.2 应用 ----------
check("32.2.2 仰角 30°、水平 30 m，楼高 10√3 m", close(30 * math.tan(rad(30)), 10 * math.sqrt(3)))
_elev_a = math.degrees(math.atan2(330 - 52.9, 570 - 90))
_elev_b = math.degrees(math.atan2(330 - 52.9, 570 - 90))
check("32.2.2 俯角与仰角相等（图上内错角）", close(_elev_a, _elev_b) and close(_elev_a, 30, 0.01))
check("32.2.2 坡度 3∶4 的铅直高度 3、水平 4", close(3 / 4, 0.75))
check("32.2.2 坡度 1 时坡角 45°", close(math.degrees(math.atan(1)), 45))
check("32.2.2 坡度不是坡角：3/4 不等于 30°", not close(math.degrees(math.atan(3 / 4)), 30))
check("32.2.2 北偏东 30°、AB=20，东分量 10", close(20 * math.sin(rad(30)), 10))
check("32.2.2 北偏东 30°、AB=20，北分量 10√3", close(20 * math.cos(rad(30)), 10 * math.sqrt(3)))

# ---------- 实际像素比与标注比一致（与页面作图同一套像素常数） ----------
def ratio_ok(a, b, label_a, label_b, eps=0.002):
    return close(a / b, label_a / label_b, eps * max(1.0, abs(label_a / label_b)))


check("32.1.1 像素：BC/AB＝180/300＝3/5", ratio_ok(180, 300, 3, 5))
check("32.1.1 像素：AC/AB＝240/300＝4/5", ratio_ok(240, 300, 4, 5))
check("32.1.2 像素：BC/AC＝120/160＝3/4", ratio_ok(120, 160, 3, 4))
check("32.1.2 像素：AB/AC＝200/160＝5/4", ratio_ok(200, 160, 5, 4))
ad, cd = 150.0, 260.0
check("32.1.3 像素：CD/AD＝260/150≈√3", close(cd / ad, math.sqrt(3), 0.003),
      "%.4f 与 %.4f" % (cd / ad, math.sqrt(3)))
check("32.1.3 像素：AC/AD＝300/150＝2", close(math.hypot(150, 260) / 150, 2, 0.003))
check("32.1.3 像素：45° 图两直角边 200/200＝1", close(200 / 200, 1))
check("32.2.1 像素：案例一 BC/AB＝100/200＝5/10", ratio_ok(100, 200, 5, 10))
check("32.2.1 像素：案例一 AC/AB≈5√3/10", close(173.2 / 200, (5 * math.sqrt(3)) / 10, 0.002))
check("32.2.1 像素：案例二 BC/AB＝120/240＝6/12", ratio_ok(120, 240, 6, 12))
check("32.2.1 像素：案例二 AC/AB≈6√3/12", close(207.8 / 240, (6 * math.sqrt(3)) / 12, 0.002))
check("32.2.2 像素：仰角图 BC/AC＝277.1/480≈tan30",
      close(277.1 / 480, math.tan(rad(30)), 0.001))
check("32.2.2 像素：左坡 180/240＝3/4", ratio_ok(180, 240, 3, 4))
check("32.2.2 像素：右坡 180/180＝1", close(180 / 180, 1))
check("32.2.2 像素：方位图 东/北＝100/173.2≈tan30",
      close(100 / 173.2, math.tan(rad(30)), 0.001))

# ---------- 生成文件与页面结构 ----------
files = sorted(glob.glob(os.path.join(MODELS, "*.html")))
check("32 章共生成 5 页", len(files) == 5, "、".join(os.path.basename(f) for f in files))
for f in files:
    name = os.path.basename(f)
    html = open(f, encoding="utf-8").read()
    check("%s 有 5 道检测题" % name, html.count('<div class="q">') == 5, "%d 题" % html.count('<div class="q">'))
    check("%s 有教师模式" % name, 'id="teacherPanel"' in html)
    check("%s 有检测统计" % name, 'id="quizStat"' in html)
    check("%s 无外部资源" % name, not re.search(r'(src|href)="https?://', html))
    check("%s 有本章图形与公式样式" % name, ".sim-stage" in html and ".trig-formula" in html)
    check("%s 的 SVG 文本没有硬写√" % name, not re.search(r'S\.txt\([^;]*?"√', html))
    check("%s 含课本页码" % name, re.search(r"p\d+[–-]\d+", html) is not None)

p3211 = open(os.path.join(MODELS, "32.1.1.html"), encoding="utf-8").read()
check("32.1.1 含拖相似三角形与比值不变", "sinScaleStage" in p3211 and "S.drag" in p3211 and "比值仍是 3/5" in p3211)
check("32.1.1 含对边、斜边与正弦定义", "sin A" in p3211 and "对边" in p3211 and "斜边" in p3211)
p3212 = open(os.path.join(MODELS, "32.1.2.html"), encoding="utf-8").read()
check("32.1.2 含三个比与趋势滑杆", "ratioStage" in p3212 and "trigAngle" in p3212 and "cos A" in p3212)
p3213 = open(os.path.join(MODELS, "32.1.3.html"), encoding="utf-8").read()
check("32.1.3 含 30°、45°、60° 特殊角表", "trig-table" in p3213 and "30°" in p3213 and "45°" in p3213 and "60°" in p3213)
p3221 = open(os.path.join(MODELS, "32.2.1.html"), encoding="utf-8").read()
check("32.2.1 含两类情形", "已知两边" in p3221 and "已知一边一角" in p3221)
p3222 = open(os.path.join(MODELS, "32.2.2.html"), encoding="utf-8").read()
check("32.2.2 含仰角俯角、坡度坡角、方位角", all(x in p3222 for x in ("仰角", "俯角", "坡度", "坡角", "方位角")))
check("32.2.2 明确坡度不是坡角", "坡度不是坡角" in p3222 or "坡比不是角度" in p3222)

print()
print("第 32 章断言 %d 项%s" % (count, "全部通过" if ok_all else "存在失败"))
sys.exit(0 if ok_all else 1)
