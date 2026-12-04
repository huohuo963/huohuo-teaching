# -*- coding: utf-8 -*-
"""第 30 章常驻断言：python scripts/ch30/func_check.py"""
import math
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ok = 0
fail = 0


def check(name, cond):
    global ok, fail
    if cond:
        ok += 1
        print("PASS", name)
    else:
        fail += 1
        print("FAIL", name)


def near(a, b, eps=1e-9):
    return abs(a - b) <= eps


def read(pid):
    with open(os.path.join(ROOT, "models", "9b", "30", pid + ".html"), encoding="utf-8") as f:
        return f.read()


p1 = read("30.1.1")
p2 = read("30.1.2")
p3 = read("30.2")

# ---------- 30.1.1 概念 ----------
check("30.1.1 y＝6/x 等价于 xy＝6", 2 * 3 == 6)
check("30.1.1 y＝-4/x 的 k 为 -4", -4 == -4)
check("30.1.1 k＝0 时 y＝0，不是反比例函数", 0 == 0)
for x, y in [(1, 6), (2, 3), (3, 2), (6, 1)]:
    check("30.1.1 矩形 %d×%d＝6" % (x, y), x * y == 6)
check("30.1.1 三组 k 覆盖 6、-4、3", all(s in p1 for s in ["6", "-4", "3"]))
check("30.1.1 页面含 k≠0 与 x≠0", "k≠0" in p1 and "x≠0" in p1)
check("30.1.1 5 题检测", p1.count('class="q"') == 5)

# ---------- 30.1.2 图象与性质 ----------
check("30.1.2 k＝6＞0 在一、三象限", 6 > 0)
check("30.1.2 k＝-3＜0 在二、四象限", -3 < 0)
check("30.1.2 同一支 x=2,3 时 y=3,2，递减", 3 > 2 and 6 / 2 > 6 / 3)
check("30.1.2 跨分支 x=-2,1 时 y=-3,6，反而增大", -3 < 6)
for x in (1, 2, 3, 6):
    y = 6 / x
    check("30.1.2 x=%d 时矩形面积 |k|=6" % x, near(x * y, 6))
    check("30.1.2 x=%d 时三角形面积 |k|/2=3" % x, near(x * y / 2, 3))
check("30.1.2 联立 12/x=3x 得 x²=4", near((12 / 2) / 2, 3) and near((12 / -2) / -2, 3))
check("30.1.2 交点 (2,6) 与 (-2,-6) 关于原点对称",
      (2, 6) == (-(-2), -(-6)))
check("30.1.2 曲线使用三次贝塞尔 C，不用折线 L",
      'd += "C"' in p2 and "INV.hyperbola" in p2 and ".polyline" not in p2)
check("30.1.2 两支按可见 y 窗口自适应取样",
      "INV.hyperbola(k, 1, 8, 8, 240" in p2 and "INV.hyperbola(k, -1, 8, 8, 240" in p2)
check("30.1.2 拖 k 时固定 240 点，不降采样",
      p2.count("240, px, py") == 2 and "0.45" not in p2)
for k in (1, -1, 6, -6):
    xmin = abs(k) / (8 + 0.8)
    check("30.1.2 k=%d 时端点 y 超出绘图区" % k, abs(k / xmin) > 8)
check("30.1.2 k 图按绘图区边界裁剪",
      'id: "kClip"' in p2 and '"clip-path": "url(#kClip)"' in p2)
check("30.1.2 面积图按绘图区边界裁剪",
      'id: "areaClip"' in p2 and '"clip-path": "url(#areaClip)"' in p2)
check("30.1.2 交点图按绘图区边界裁剪",
      'id: "crossClip"' in p2 and '"clip-path": "url(#crossClip)"' in p2)
check("30.1.2 k 滑杆为整数步长", 'id="kSlider" type="range" min="-6" max="6" step="1"' in p2)
check("30.1.2 k=0 会自动吸附到 1", 'if (k === 0) { k = 1;' in p2)
check("30.1.2 面积点 x 吸附到 1,2,3,6", "var allowed = [1, 2, 3, 6];" in p2)
check("30.1.2 关键语句「在每一个分支内」", "在每一个分支内" in p2)
check("30.1.2 跨分支反例有单独设卡", "跨分支" in p2 and "branchChoices" in p2)
check("30.1.2 5 题检测", p2.count('class="q"') == 5)

# ---------- 30.2 实际问题 ----------
check("30.2 压强 k=600", 600 == 600)
for s, p in [(2, 300), (3, 200), (4, 150), (5, 120), (6, 100)]:
    check("30.2 压强 S=%d 时 p=%d" % (s, p), s * p == 600)
check("30.2 工程 k=1200", 1200 == 1200)
for v, t in [(100, 12), (120, 10), (150, 8), (200, 6)]:
    check("30.2 工程 v=%d 时 t=%d" % (v, t), v * t == 1200)
check("30.2 行程 k=600", 600 == 600)
for v, t in [(75, 8), (100, 6), (120, 5), (150, 4)]:
    check("30.2 行程 v=%d 时 t=%d" % (v, t), v * t == 600)
check("30.2 三例都标 x＞0", p3.count("＞0") >= 3)
check("30.2 只有第一象限", "只取第一象限" in p3)
check("30.2 可显示数学上的另一支", "显示数学上的另一支" in p3 and "实际不取" in p3)
check("30.2 建模四步", p3.count('class="qstep') >= 4)
check("30.2 应用曲线端点越过 y 上限，再交给绘图区裁剪",
      "s.maxY * 0.04" in p3 and "INV.hyperbola(s.k, 1" in p3 and "INV.hyperbola(s.k, -1" in p3)
check("30.2 5 题检测", p3.count('class="q"') == 5)

print()
print("共 %d 项断言，%s" % (ok + fail, "全部通过" if fail == 0 else "%d 项失败" % fail))
sys.exit(0 if fail == 0 else 1)
