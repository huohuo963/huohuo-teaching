# -*- coding: utf-8 -*-
from _trig import frac, rad

TITLE = "特殊角的三角函数值"
SUBTITLE = "30°、45°、60° 的值从 1-2-√3 与 1-1-√2 两个三角形推出来，不靠背表。"

SECTION_01 = r"""
<section id="s1">
  <div class="sec-head"><span class="sec-no">01</span><h2>30° 与 60°：从等边三角形切一半</h2></div>
  <p class="sec-sub">等边三角形边长 2，作高把它切成两个全等的直角三角形：短直角边 1，长直角边 √3，斜边 2。</p>
  <div class="stage sim-stage"><svg id="spec30Stage" viewBox="0 0 680 380" role="img" aria-label="等边三角形切出的 30-60-90 直角三角形"></svg></div>
  <div class="trig-formula">
    <div class="line">在 Rt△ACD 中：AD＝1，AC＝2，CD＝%s。</div>
    <div class="line">sin 30°＝AD/AC＝%s，cos 30°＝CD/AC＝%s，tan 30°＝AD/CD＝%s。</div>
    <div class="line">sin 60°＝CD/AC＝%s，cos 60°＝AD/AC＝%s，tan 60°＝CD/AD＝%s。</div>
  </div>
  <p class="note">CD 的长不是另给的：由勾股定理 CD²＝AC²－AD²＝4－1＝3，所以 CD＝√3。</p>
</section>
""" % (rad("3"),
       frac("1", "2"), frac(rad("3"), "2"), frac(rad("3"), "3"),
       frac(rad("3"), "2"), frac("1", "2"), rad("3"))

SECTION_02 = r"""
<section id="s2">
  <div class="sec-head"><span class="sec-no">02</span><h2>45°：从等腰直角三角形来</h2></div>
  <p class="sec-sub">两条直角边都是 1，斜边由勾股定理得 √2；两个锐角相等，所以都是 45°。</p>
  <div class="stage sim-stage"><svg id="spec45Stage" viewBox="0 0 680 340" role="img" aria-label="等腰直角三角形中的 45 度角"></svg></div>
  <div class="trig-formula">
    <div class="line">在 Rt△ABC 中：AC＝BC＝1，AB＝%s。</div>
    <div class="line">sin 45°＝BC/AB＝%s，cos 45°＝AC/AB＝%s，tan 45°＝BC/AC＝1。</div>
  </div>
  <p class="note">45° 的正弦与余弦相等，因为两条直角边相等；tan 45°＝1，不是 √2/2。</p>
</section>
""" % (rad("2"), frac(rad("2"), "2"), frac(rad("2"), "2"))

SECTION_03 = r"""
<section id="s3">
  <div class="sec-head"><span class="sec-no">03</span><h2>特殊角表：三行九个数</h2></div>
  <p class="sec-sub">先看推导，再用表核对；表中每个数都能从上面两个三角形找回。</p>
  <table class="trig-table">
    <thead><tr><th>∠A</th><th>sin A</th><th>cos A</th><th>tan A</th></tr></thead>
    <tbody>
      <tr><td><b>30°</b></td><td>%s</td><td>%s</td><td>%s</td></tr>
      <tr><td><b>45°</b></td><td>%s</td><td>%s</td><td>1</td></tr>
      <tr><td><b>60°</b></td><td>%s</td><td>%s</td><td>%s</td></tr>
    </tbody>
  </table>
  <p class="note">观察：sin 30°＝cos 60°，cos 30°＝sin 60°；30° 与 60° 互余，正弦与余弦互换。</p>
</section>
""" % (frac("1", "2"), frac(rad("3"), "2"), frac(rad("3"), "3"),
       frac(rad("2"), "2"), frac(rad("2"), "2"),
       frac(rad("3"), "2"), frac("1", "2"), rad("3"))

SECTION_04 = r"""
<section id="s4">
  <div class="sec-head"><span class="sec-no">04</span><h2>代值计算：每步只做一件事</h2></div>
  <p class="sec-sub">先把特殊角换成数，再算乘法，最后合并。每一步都写出依据。</p>
  <div class="sim-steps" id="specSteps">
    <div class="sim-step is-on"><span class="sn">1</span><div><b>例 1：2sin 30°＋tan 45°</b><p>代值：2×1/2＋1。</p><div class="basis">依据：sin 30°＝1/2，tan 45°＝1。</div></div></div>
    <div class="sim-step"><span class="sn">2</span><div><b>先算乘法</b><p>2×1/2＝1，所以原式＝1＋1＝2。</p><div class="basis">依据：先乘除、后加减。</div></div></div>
    <div class="sim-step"><span class="sn">3</span><div><b>例 2：2cos 30°－tan 45°</b><p>代值：2×%s－1。</p><div class="basis">依据：cos 30°＝√3/2，tan 45°＝1。</div></div></div>
    <div class="sim-step"><span class="sn">4</span><div><b>约分并合并</b><p>2×√3/2＝√3，所以原式＝%s。</p><div class="basis">依据：分子分母同除以 2；√3 与 1 不是同类项，保持差的形式。</div></div></div>
  </div>
  <div class="ctrl" style="margin-top:10px"><button class="btn" id="specNext" type="button">下一步</button><span class="hint" id="specCount">第 1 / 4 步</span></div>
</section>
""" % (rad("3") + "/2", rad("3") + "−1")

SECTION_05 = r"""
<section id="s5">
  <div class="sec-head"><span class="sec-no">05</span><h2>易错：三组值不要对调</h2></div>
  <div class="trig-warn">
    <div class="item"><b>错误 1：sin 60°＝1/2。</b> 1/2 是 sin 30°；60° 的对边更长，sin 60°＝√3/2。</div>
    <div class="item"><b>错误 2：tan 45°＝√2/2。</b> tan 45°＝对边/邻边＝1/1＝1；√2/2 是 sin 45° 与 cos 45°。</div>
    <div class="item"><b>错误 3：tan 30°＝√3。</b> tan 30°＝1/√3＝√3/3；tan 60° 才是 √3。</div>
  </div>
</section>
"""

GOAL = "从等边三角形与等腰直角三角形推出 30°、45°、60° 的九个值，再按步代值计算。对应课本 p47–48；非特殊角用计算器（教材第 4 课时）。"

SUMMARY = r"""
<section id="s6">
  <div class="sec-head"><span class="sec-no">06</span><h2>小结：两个三角形，一张表</h2></div>
  <div class="sim-grid">
    <div class="sim-card"><h3>30° 与 60°</h3><p>来自边长 1、√3、2 的直角三角形；sin 30°＝1/2，cos 30°＝√3/2，tan 60°＝√3。</p></div>
    <div class="sim-card"><h3>45°</h3><p>来自边长 1、1、√2 的等腰直角三角形；sin 45°＝cos 45°＝√2/2，tan 45°＝1。</p></div>
    <div class="sim-card"><h3>互余关系</h3><p>30° 与 60° 互余：sin 30°＝cos 60°，cos 30°＝sin 60°。</p></div>
  </div>
  <div class="sim-tip">易错：先把角写清楚，再代值；sin 60° 与 cos 60° 最容易对调，做完用“60° 的对边更长”检查一遍。</div>
</section>
"""

TEACH = r"""
<div class="teach-only">
  <h3>教师备注</h3>
  <p>不要先发表格。先画等边三角形，让学生用勾股定理算出高 √3，再在半个三角形里指认 30° 的对边、邻边、斜边；表格是推完后的整理。</p>
  <p>45° 同理：两条直角边相等，斜边 √2，sin 与 cos 自然相等。可以让同桌互相说“为什么 tan 45°＝1”。</p>
  <p>代值计算只做两道，重点在“先代值、再运算、最后合并”，不扩展成复杂根式运算题海。长春卷近年常在选择题里直接给仰角与斜边，特殊角算得准，后面应用才快。</p>
</div>
"""

QUIZ = [
    ("sin 30° 的值是（　）", ["1/2", "√2/2", "√3/2", "1"], 0, "30° 的对边是斜边的一半，所以 sin 30°＝1/2。"),
    ("cos 45° 的值是（　）", ["1/2", "√2/2", "√3/2", "1"], 1, "等腰直角三角形中，邻边与斜边的比是 1/√2＝√2/2。"),
    ("tan 60° 的值是（　）", ["√3/3", "1", "√3", "2"], 2, "tan 60°＝对边/邻边＝√3/1＝√3。"),
    ("2sin 30°＋cos 60° 的值是（　）", ["1", "3/2", "2", "5/2"], 1, "2×1/2＋1/2＝1＋1/2＝3/2。"),
    ("在 Rt△ABC 中，∠C＝90°，∠A＝30°，AB＝4，则 BC 等于（　）", ["1", "2", "2√3", "4"], 1, "BC＝AB·sin 30°＝4×1/2＝2。"),
]

SCRIPT = r"""
(function () {
  "use strict";
  var S = window.SIM;

  var s30 = document.getElementById("spec30Stage");
  (function draw30() {
    var g = S.el("g", {}, s30);
    var A = [120, 320], B = [420, 320], C = [270, 60], D = [270, 320];
    S.tri(g, [A, B, C], "sim-tri--ghost");
    S.tri(g, [A, C, D], "sim-tri--soft");
    S.seg(g, C, D, "sim-height");
    S.right(g, D, A, C, 14);
    S.arc(g, A, D, C, 42, "60°");
    S.arc(g, C, D, A, 34, "30°");
    S.txt(g, A[0] - 14, A[1] + 20, "A", "sim-vertex", "end");
    S.txt(g, B[0] + 14, B[1] + 20, "B", "sim-vertex", "start");
    S.txt(g, C[0], C[1] - 12, "C", "sim-vertex");
    S.txt(g, D[0] + 4, D[1] + 20, "D", "sim-vertex", "start");
    S.side(g, A, C, "2", "sim-side--big", -16);
    S.side(g, A, D, "1", "sim-side--big", 20);
    S.side(g, C, D, "CD", "sim-side", -14);
  })();

  var s45 = document.getElementById("spec45Stage");
  (function draw45() {
    var g = S.el("g", {}, s45);
    var A = [120, 300], C = [320, 300], B = [320, 100];
    S.tri(g, [A, B, C], "sim-tri--soft");
    S.right(g, C, A, B, 16);
    S.arc(g, A, B, C, 34, "45°");
    S.arc(g, B, A, C, 34, "45°");
    S.txt(g, A[0] - 14, A[1] + 20, "A", "sim-vertex", "end");
    S.txt(g, B[0] + 12, B[1] - 6, "B", "sim-vertex", "start");
    S.txt(g, C[0] + 4, C[1] + 22, "C", "sim-vertex", "start");
    S.side(g, A, C, "1", "sim-side--big", 20);
    S.side(g, B, C, "1", "sim-side--big", 16);
  })();

  S.steps("specSteps", "specNext", "specCount");
})();
"""
