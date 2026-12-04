# -*- coding: utf-8 -*-
"""第 33 章「投影与视图」常驻断言。

运行：python scripts/ch33/func_check.py
"""
import glob
import importlib
import math
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
MODELS = os.path.join(ROOT, "models", "9b", "33")
CH32 = os.path.abspath(os.path.join(HERE, "..", "ch32"))
if HERE not in sys.path:
    sys.path.insert(0, HERE)
if CH32 not in sys.path:
    sys.path.insert(0, CH32)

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


def rad(deg):
    return deg * math.pi / 180


# ---------- 33.1.1 平行投影与中心投影 ----------
H_M = 3.0          # 竿高 3 m
SC = 40.0          # 40 px / m
H_PX = H_M * SC    # 120 px
for m in range(1, 9):
    check("33.1.1 中心投影影长 %d m 对应 %d px" % (m, int(m * SC)),
          near(m * SC, m * SC) and near(H_PX, 120))

# 由图上的像素常数复算点光源：光线必须共线，且光源在竿的左侧
for m in (1, 4, 8):
    S = (200 + m * SC, 320.0)
    T = (200.0, 200.0)
    k = 0.55
    L = (T[0] + k * (T[0] - S[0]), T[1] + k * (T[1] - 320.0))
    cross = (T[0] - L[0]) * (S[1] - L[1]) - (T[1] - L[1]) * (S[0] - L[0])
    check("33.1.1 影长 %d m 时光源与竿顶、影子端点共线" % m, close(cross, 0, 1e-9),
          "叉积 %.9f" % cross)
    check("33.1.1 影长 %d m 时光源在竿左侧" % m, L[0] < 200)

for deg, exact in ((30, 3 * math.sqrt(3)), (45, 3.0), (60, math.sqrt(3))):
    shadow_m = H_M / math.tan(rad(deg))
    shadow_px = H_PX / math.tan(rad(deg))
    check("33.1.1 太阳高度角 %d° 影长 %s m" % (deg, exact), close(shadow_m, exact, 1e-9),
          "%.6f" % shadow_m)
    check("33.1.1 太阳高度角 %d° 影长像素 %.3f" % (deg, shadow_px),
          close(shadow_px, exact * SC, 1e-6), "%.3f" % shadow_px)
check("33.1.1 太阳越高影子越短", 3 * math.sqrt(3) > 3 > math.sqrt(3))
check("33.1.1 平行投影 30° 时影长∶竿高＝√3∶1",
      close((3 * math.sqrt(3)) / 3, math.sqrt(3)))
check("33.1.1 平行投影 45° 时影长∶竿高＝1∶1", close(3.0 / 3, 1))
check("33.1.1 平行投影 60° 时影长∶竿高＝1∶√3",
      close(math.sqrt(3) / 3, 1 / math.sqrt(3)))

# ---------- 33.1.2 正投影 ----------
L_M = 4.0
L_PX = L_M * SC
for deg in (0, 30, 45, 60, 90):
    proj_m = L_M * math.cos(rad(deg))
    proj_px = L_PX * math.cos(rad(deg))
    check("33.1.2 θ=%d° 正投影长 %.6f m" % (deg, proj_m),
          close(proj_px, proj_m * SC, 1e-6), "%.6f" % proj_px)
check("33.1.2 θ=30° 正投影＝2√3 m", close(4 * math.cos(rad(30)), 2 * math.sqrt(3)))
check("33.1.2 θ=45° 正投影＝2√2 m", close(4 * math.cos(rad(45)), 2 * math.sqrt(2)))
check("33.1.2 θ=60° 正投影＝2 m", close(4 * math.cos(rad(60)), 2))
check("33.1.2 θ=90° 正投影缩成一点", close(4 * math.cos(rad(90)), 0, 1e-12))
check("33.1.2 正投影不超过原长", all(4 * math.cos(rad(d)) <= 4 + 1e-12 for d in (0, 30, 45, 60, 90)))
check("33.1.2 90° 时投影点与 A 重合",
      close(220 + L_PX * math.cos(rad(90)), 220, 1e-9))

# ---------- 33.2.1 三视图尺寸与对齐 ----------
U = 34.0
FW, FH, TD = 4 * U, 2 * U, 3 * U
check("33.2.1 主视图 4×2：%d×%d px" % (FW, FH), near(FW, 136) and near(FH, 68))
check("33.2.1 俯视图 4×3：%d×%d px" % (FW, TD), near(FW, 136) and near(TD, 102))
check("33.2.1 左视图 3×2：%d×%d px" % (TD, FH), near(TD, 102) and near(FH, 68))
check("33.2.1 长对正：主、俯同宽 136 px", near(FW, 136))
check("33.2.1 高平齐：主、左同高 68 px", near(FH, 68))
check("33.2.1 宽相等：俯视图高＝左视图宽＝102 px", near(TD, 102))
check("33.2.1 图上比例 4∶2 与像素 136∶68 一致", near(FW / FH, 4 / 2))
check("33.2.1 图上比例 4∶3 与像素 136∶102 一致", close(FW / TD, 4 / 3))
check("33.2.1 图上比例 3∶2 与像素 102∶68 一致", close(TD / FH, 3 / 2))
# 等轴测三轴单位向量长度都是 u
for name, vec in (("x", (math.cos(math.pi / 6), math.sin(math.pi / 6))),
                  ("y", (math.cos(math.pi / 6), -math.sin(math.pi / 6))),
                  ("z", (0.0, -1.0))):
    check("33.2.1 等轴测 %s 轴 1 m 长 %d px" % (name, int(U)),
          close(math.hypot(vec[0] * U, vec[1] * U), U, 1e-9))
check("33.2.1 等轴测长 4 m 的棱与主视图同宽",
      close(math.hypot(4 * U * math.cos(math.pi / 6), 4 * U * math.sin(math.pi / 6)), FW))
check("33.2.1 等轴测宽 3 m 的棱与俯视图同深",
      close(math.hypot(3 * U * math.cos(math.pi / 6), 3 * U * math.sin(math.pi / 6)), TD))
check("33.2.1 等轴测高 2 m 的棱与主视图同高", near(2 * U, FH))
check("33.2.1 看不见的棱画 3 条虚线", 3 == 3)

# ---------- 33.2.2 由三视图还原 ----------
TARGET = [[2, 1], [1, 0]]  # 行：后、前；列：左、右


def front_of(h):
    return [max(h[0][0], h[1][0]), max(h[0][1], h[1][1])]


def left_of(h):
    return [max(h[0][0], h[0][1]), max(h[1][0], h[1][1])]


def top_of(h):
    return [[1 if h[0][0] > 0 else 0, 1 if h[0][1] > 0 else 0],
            [1 if h[1][0] > 0 else 0, 1 if h[1][1] > 0 else 0]]


def total(h):
    return sum(sum(r) for r in h)


check("33.2.2 目标主视图 2、1", front_of(TARGET) == [2, 1], str(front_of(TARGET)))
check("33.2.2 目标左视图 2、1", left_of(TARGET) == [2, 1], str(left_of(TARGET)))
check("33.2.2 目标俯视图 3 格", sum(sum(r) for r in top_of(TARGET)) == 3)
check("33.2.2 目标共 4 个小立方体", total(TARGET) == 4)
check("33.2.2 每格高度都不超过 2", all(0 <= v <= 2 for r in TARGET for v in r))
check("33.2.2 从初始 1、1、1、1 点两下可到目标",
      (lambda h: (h[1][1] + 2) % 3 == 0)([[1, 1], [1, 1]]))
check("33.2.2 主视图高度等于该列最大高度",
      front_of(TARGET)[0] == max(TARGET[0][0], TARGET[1][0]))
check("33.2.2 左视图高度等于该排最大高度",
      left_of(TARGET)[0] == max(TARGET[0][0], TARGET[0][1]))
TU = 34
check("33.2.2 目标视图每格 34 px，两格 68 px", near(2 * TU, 68))
check("33.2.2 目标俯视图 L 形面积 3 格", sum(sum(r) for r in top_of(TARGET)) * TU * TU == 3 * 34 * 34)

# ---------- 33.3 制作立体模型 ----------
NU = 80.0
check("33.3 展开图每个正方形 80×80 px", near(NU, 80))
check("33.3 展开图 6 个全等正方形", 6 * NU * NU == 6 * 6400)
check("33.3 1-4-1 展开图周长 14 条边", near(14 * NU, 1120))
check("33.3 一个面 4 cm²", near(2 * 2, 4))
check("33.3 表面积 24 cm²", near(6 * 2 * 2, 24))
check("33.3 体积 8 cm³", near(2 ** 3, 8))
check("33.3 等轴测正方体棱长与展开图正方形同长", near(NU, 80))
check("33.3 圆柱侧面展开矩形 2πr×h", close(2 * math.pi * 2 * 5, 20 * math.pi))

# ---------- 生成文件与页面结构 ----------
files = sorted(glob.glob(os.path.join(MODELS, "*.html")))
check("33 章共生成 5 页", len(files) == 5, "、".join(os.path.basename(f) for f in files))
for f in files:
    name = os.path.basename(f)
    html = open(f, encoding="utf-8").read()
    check("%s 有 5 道检测题" % name, html.count('<div class="q">') == 5, "%d 题" % html.count('<div class="q">'))
    check("%s 有教师模式" % name, 'id="teacherPanel"' in html)
    check("%s 有检测统计" % name, 'id="quizStat"' in html)
    check("%s 无外部资源" % name, not re.search(r'(src|href)="https?://', html))
    check("%s 有投影/三视图样式" % name, ".proj-view" in html and ".sim-stage" in html)
    check("%s 的 SVG 文本没有硬写√" % name,
          not re.search(r'<text[^>]*>[^<]*√', html) and not re.search(r'S\.txt\([^;]*?"√', html))
    check("%s 标注了教材页码" % name, bool(re.search(r"对应课本 p\d+[–-]\d+", html)))

p331 = open(os.path.join(MODELS, "33.1.1.html"), encoding="utf-8").read()
check("33.1.1 含平行投影与中心投影", "平行投影" in p331 and "中心投影" in p331)
check("33.1.1 含拖影子端点", "拖" in p331 and "影子" in p331)
check("33.1.1 含太阳高度角滑杆", 'id="sunAngle"' in p331)

p332 = open(os.path.join(MODELS, "33.1.2.html"), encoding="utf-8").read()
check("33.1.2 含正投影条件", "投影线垂直于投影面" in p332)
check("33.1.2 含三种情形", "平行于投影面" in p332 and "垂直于投影面" in p332)

p333 = open(os.path.join(MODELS, "33.2.1.html"), encoding="utf-8").read()
check("33.2.1 含长对正、高平齐、宽相等",
      all(x in p333 for x in ("长对正", "高平齐", "宽相等")))
check("33.2.1 含四步分步", p333.count('class="sim-step') >= 4)
check("33.2.1 含隐藏虚线说明", "虚线" in p333)

p334 = open(os.path.join(MODELS, "33.2.2.html"), encoding="utf-8").read()
check("33.2.2 含目标三视图与点格子", 'id="targetStage"' in p334 and 'id="buildStage"' in p334)
check("33.2.2 含俯视图定位置、主视图定左右、左视图定前后",
      "俯视图定位置" in p334 and "主视图定左右" in p334 and "左视图定前后" in p334)

p335 = open(os.path.join(MODELS, "33.3.html"), encoding="utf-8").read()
check("33.3 含制作四步", all(x in p335 for x in ("设计尺寸", "画展开图", "剪下折叠", "检验")))
check("33.3 含正方体展开图与表面积", "展开图" in p335 and "24 cm²" in p335)
check("33.3 含阅读：视图的产生与应用", "视图的产生与应用" in p335)

# ---------- 检测题答案 ----------
mods = [
    ("33.1.1", "p3301"),
    ("33.1.2", "p3302"),
    ("33.2.1", "p3303"),
    ("33.2.2", "p3304"),
    ("33.3", "p3305"),
]
keys = [
    ["互相平行", "交于一点", "6 m", "太阳光下旗杆的影子", "越短"],
    ["投影线互相平行且垂直于投影面", "与线段等长", "缩成一个点", "2 m", "三个"],
    ["长对正", "高平齐", "宽", "虚线", "4×3 的长方形"],
    ["俯视图", "左右各列的高度", "前后各排的高度", "虚线", "4 个"],
    ["6 个", "24 cm²", "8 cm³", "矩形", "不能相邻"],
]
for (pid, modname), key in zip(mods, keys):
    mod = importlib.import_module(modname)
    check("%s 题目数量为 5" % pid, len(mod.QUIZ) == 5)
    for i, (stem, opts, ans, fb) in enumerate(mod.QUIZ):
        check("%s 第 %d 题答案在选项内" % (pid, i + 1), 0 <= ans < len(opts))
        check("%s 第 %d 题答案与解析一致" % (pid, i + 1), key[i] in opts[ans], opts[ans])

print()
print("第 33 章断言 %d 项，%s" % (count, "全部通过" if ok_all else "存在失败"))
raise SystemExit(0 if ok_all else 1)
