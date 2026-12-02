# -*- coding: utf-8 -*-
"""几何函数数值校验：角度、垂足、角平分线、外心/内心/重心、圆弧方向。

用法：python scripts/ch13/geo_check.py
把 geo.py 里的 GEO_JS 抽出来，在 node 里跑断言，不依赖浏览器。
"""

import os
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import geo  # noqa: E402

TEST_JS = r"""
var passed = 0;
function ok(cond, msg) {
  if (!cond) { console.error("FAIL " + msg); process.exit(1); }
  passed += 1;
}
function near(a, b, eps, msg) { ok(Math.abs(a - b) < (eps || 1e-9), msg + "（" + a + " vs " + b + "）"); }
function d2line(P, A, B) {
  var ab = G.sub(B, A);
  return Math.abs(G.cross(ab, G.sub(P, A))) / G.len(ab);
}

/* 1. 3-4-5 直角三角形 */
var A = [0, 0], B = [4, 0], C = [0, 3];
near(G.angle(A, B, C), 90, 1e-9, "∠A 是直角");
near(G.dist(B, C), 5, 1e-9, "斜边 BC=5");
near(G.angle(A, B, C) + G.angle(B, C, A) + G.angle(C, A, B), 180, 1e-9, "内角和 180°");
near(180 - G.angle(C, A, B), G.angle(A, B, C) + G.angle(B, C, A), 1e-9, "外角=不相邻两内角和");

/* 2. 共线判据 */
near(G.area2([0, 0], [2, 0], [5, 0]), 0, 1e-12, "三点共线面积为 0");
ok(G.area2([0, 0], [2, 0], [0, 5]) > 0, "不共线面积大于 0");

/* 3. 垂足：钝角三角形的高落在延长线上 */
var f = G.foot([-2, 3], [0, 0], [4, 0]);
near(f.t, -0.5, 1e-9, "钝角高的垂足参数 t=-0.5");
near(f.p[0], -2, 1e-9, "垂足在 AB 延长线上");
near(G.angle(f.p, [0, 0], [-2, 3]), 90, 1e-9, "高 CF 垂直于 AB");

/* 4. 角平分线：两角相等且落在 BC 上 */
var d = G.bisFoot(A, B, C).p;
near(G.angle(A, B, d), G.angle(A, d, C), 1e-9, "角平分线两角相等");
near(d[0] / 4 + d[1] / 3, 1, 1e-9, "角平分线端点 D 在 BC 上");

/* 5. 外心不存在，但垂心：直角三角形在直角顶点；一般三角形在三条高上 */
var O = G.ortho(A, B, C);
near(G.dist(O, A), 0, 1e-9, "直角三角形垂心是直角顶点");
var A2 = [0, 0], B2 = [6, 0], C2 = [2, 5];
var H = G.ortho(A2, B2, C2);
function d2alt(P, V, Q, R) {
  var u = G.sub(R, Q), d = [-u[1], u[0]];
  return Math.abs(G.cross(G.unit(d), G.sub(P, V)));
}
near(d2alt(H, A2, B2, C2), 0, 1e-9, "垂心在 A 出发的高上");
near(d2alt(H, B2, C2, A2), 0, 1e-9, "垂心在 B 出发的高上");
near(d2alt(H, C2, A2, B2), 0, 1e-9, "垂心在 C 出发的高上");

/* 6. 内心到三边距离相等；重心坐标 */
var I = G.incenter(A2, B2, C2);
near(d2line(I, A2, B2), d2line(I, B2, C2), 1e-9, "内心到 AB、BC 等距");
near(d2line(I, B2, C2), d2line(I, C2, A2), 1e-9, "内心到 BC、CA 等距");
var Gc = G.centroid(A2, B2, C2);
near(Gc[0], (A2[0] + B2[0] + C2[0]) / 3, 1e-12, "重心横坐标");
near(Gc[1], (A2[1] + B2[1] + C2[1]) / 3, 1e-12, "重心纵坐标");

/* 7. 圆弧方向：屏幕坐标 y 向下，从右到下的角应顺时针（sweep=1），从右到上应 sweep=0 */
var arcDown = G.arc([0, 0], [1, 0], [0, 1], 10);
var arcUp = G.arc([0, 0], [1, 0], [0, -1], 10);
ok(/ 0 0 1 /.test(arcDown), "向下象限的弧 sweep=1（不向内凹）");
ok(/ 0 0 0 /.test(arcUp), "向上象限的弧 sweep=0");

/* 8. 直角标记：三段组成正方形，边长 s，两边互相垂直 */
var rm = G.rightMark([0, 0], [1, 0], [0, -1], 10);
var nums = rm.match(/-?\d+(\.\d+)?/g).map(Number);
near(Math.hypot(nums[2] - nums[0], nums[3] - nums[1]), 10, 1e-9, "直角标记第一条边长 10");
near(Math.hypot(nums[4] - nums[2], nums[5] - nums[3]), 10, 1e-9, "直角标记第二条边长 10");
near((nums[2] - nums[0]) * (nums[4] - nums[2]) + (nums[3] - nums[1]) * (nums[5] - nums[3]), 0, 1e-9, "直角标记两边垂直");

console.log("PASS 几何校验 " + passed + " 项");
"""


def main():
    js = "global.window = global;\n" + geo.GEO_JS + "\n" + TEST_JS
    tmp = os.path.join(tempfile.gettempdir(), "ch13_geo_check.js")
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(js)
    r = subprocess.run(["node", tmp], capture_output=True, text=True)
    sys.stdout.write(r.stdout)
    sys.stderr.write(r.stderr)
    sys.exit(r.returncode)


if __name__ == "__main__":
    main()
