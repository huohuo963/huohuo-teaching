# -*- coding: utf-8 -*-
from _trig import frac, rad

TITLE = "解直角三角形"
SUBTITLE = "已知两个元素（至少一个不是直角），把其余三条边、两个锐角一步步求出来。"

SECTION_01 = r"""
<section id="s1">
  <div class="sec-head"><span class="sec-no">01</span><h2>五个元素，三类关系</h2></div>
  <p class="sec-sub">直角三角形除直角外有五个元素：三条边 a、b、c，两个锐角 A、B。解直角三角形，就是由已知元素求其余元素。</p>
  <div class="stage sim-stage"><svg id="elemStage" viewBox="0 0 680 340" role="img" aria-label="直角三角形的三条边与两个锐角"></svg></div>
  <div class="sim-grid">
    <div class="sim-card"><h3>三边</h3><p>a²＋b²＝c²（勾股定理）。已知两边，可求第三边。</p></div>
    <div class="sim-card"><h3>两锐角</h3><p>∠A＋∠B＝90°。已知一个锐角，可求另一个。</p></div>
  </div>
  <div class="trig-formula">
    <div class="line">sin A＝%s，cos A＝%s，tan A＝%s。</div>
    <div class="line">已知一边一角时，先看已知边是斜边还是直角边，再选含它的关系式。</div>
  </div>
</section>
""" % (frac("a", "c"), frac("b", "c"), frac("a", "b"))

SECTION_02 = r"""
<section id="s2">
  <div class="sec-head"><span class="sec-no">02</span><h2>类型一：已知两边</h2></div>
  <p class="sec-sub">例：Rt△ABC 中，∠C＝90°，BC＝5，AB＝10。求 AC、∠A、∠B。</p>
  <div class="stage sim-stage"><svg id="case1Stage" viewBox="0 0 680 360" role="img" aria-label="已知斜边 10 与直角边 5 的直角三角形"></svg></div>
  <div class="sim-steps" id="case1Steps">
    <div class="sim-step is-on"><span class="sn">1</span><div><b>先求第三边 AC</b><p>AC²＝AB²－BC²＝100－25＝75，所以 AC＝5√3。</p><div class="basis">依据：勾股定理；取正平方根，因为边长大于 0。</div></div></div>
    <div class="sim-step"><span class="sn">2</span><div><b>再求 ∠A</b><p>sin A＝BC/AB＝5/10＝1/2，所以 ∠A＝30°。</p><div class="basis">依据：正弦定义；sin 30°＝1/2。</div></div></div>
    <div class="sim-step"><span class="sn">3</span><div><b>最后求 ∠B</b><p>∠B＝90°－∠A＝60°。</p><div class="basis">依据：直角三角形两个锐角互余。</div></div></div>
    <div class="sim-step"><span class="sn">4</span><div><b>检验</b><p>5²＋(5√3)²＝25＋75＝100＝10²，三边满足勾股定理。</p><div class="basis">依据：把结果代回原三角形检验。</div></div></div>
  </div>
  <div class="ctrl" style="margin-top:10px"><button class="btn" id="case1Next" type="button">下一步</button><span class="hint" id="case1Count">第 1 / 4 步</span></div>
  <p class="note">如果已知的是两条直角边，也先用勾股定理求斜边，再选正弦或余弦求角。</p>
</section>
"""

SECTION_03 = r"""
<section id="s3">
  <div class="sec-head"><span class="sec-no">03</span><h2>类型二：已知一边一角</h2></div>
  <p class="sec-sub">例：Rt△ABC 中，∠C＝90°，∠A＝30°，AB＝12。求 BC、AC、∠B。</p>
  <div class="stage sim-stage"><svg id="case2Stage" viewBox="0 0 680 360" role="img" aria-label="已知角 A 30 度与斜边 12 的直角三角形"></svg></div>
  <div class="sim-steps" id="case2Steps">
    <div class="sim-step is-on"><span class="sn">1</span><div><b>求对边 BC</b><p>sin A＝BC/AB，所以 BC＝AB·sin A＝12×1/2＝6。</p><div class="basis">依据：正弦定义；等式两边同乘 AB。</div></div></div>
    <div class="sim-step"><span class="sn">2</span><div><b>求邻边 AC</b><p>cos A＝AC/AB，所以 AC＝AB·cos A＝12×√3/2＝6√3。</p><div class="basis">依据：余弦定义；12×√3/2 先约去 2。</div></div></div>
    <div class="sim-step"><span class="sn">3</span><div><b>求 ∠B</b><p>∠B＝90°－30°＝60°。</p><div class="basis">依据：两个锐角互余。</div></div></div>
    <div class="sim-step"><span class="sn">4</span><div><b>检验</b><p>6²＋(6√3)²＝36＋108＝144＝12²。</p><div class="basis">依据：勾股定理；也可用 ∠B＝60° 反查 sin 60°。</div></div></div>
  </div>
  <div class="ctrl" style="margin-top:10px"><button class="btn" id="case2Next" type="button">下一步</button><span class="hint" id="case2Count">第 1 / 4 步</span></div>
</section>
"""

SECTION_04 = r"""
<section id="s4">
  <div class="sec-head"><span class="sec-no">04</span><h2>选关系的口诀与易错</h2></div>
  <div class="sim-grid">
    <div class="sim-mini"><b>有斜用弦</b><p>已知或要求的边里有斜边，优先用 sin 或 cos。</p></div>
    <div class="sim-mini"><b>无斜用切</b><p>两条边都是直角边，优先用 tan。</p></div>
    <div class="sim-mini"><b>求对边</b><p>用 sin：对边＝斜边×sin A，或斜边＝对边÷sin A。</p></div>
    <div class="sim-mini"><b>求邻边</b><p>用 cos：邻边＝斜边×cos A，或斜边＝邻边÷cos A。</p></div>
  </div>
  <div class="trig-warn">
    <div class="item"><b>错误 1：把 sin A 当成一条边。</b> 已知 AB＝12、∠A＝30° 时，BC＝12×sin 30°＝6，不是 BC＝sin 30°。</div>
    <div class="item"><b>错误 2：关系式选错。</b> 已知斜边求邻边，应该用 cos；用 tan 会把斜边和直角边混在一起。</div>
    <div class="item"><b>错误 3：角度与边长直接加减。</b> 只有两个锐角可以相加得 90°；边长不能和角度相加。</div>
  </div>
</section>
"""

GOAL = "先认五个元素与三类关系，再分「已知两边」「已知一边一角」两类按步求解，每步写依据。对应课本 p51–55。"

SUMMARY = r"""
<section id="s5">
  <div class="sec-head"><span class="sec-no">05</span><h2>小结：先选关系，再代入</h2></div>
  <div class="sim-grid">
    <div class="sim-card"><h3>已知两边</h3><p>先用勾股定理求第三边；再用 sin 或 cos 求锐角；最后用互余求另一个角。</p></div>
    <div class="sim-card"><h3>已知一边一角</h3><p>有斜边用 sin/cos，求对边用 sin，求邻边用 cos；求出另一边后用勾股检验。</p></div>
    <div class="sim-card"><h3>检验</h3><p>三边满足 a²＋b²＝c²，两锐角相加 90°，答案不能比斜边长。</p></div>
  </div>
  <div class="sim-tip">易错：解直角三角形不是“看到数字就乘”，先判断已知边是斜边还是直角边，再决定用 sin、cos 还是 tan。</div>
</section>
"""

TEACH = r"""
<div class="teach-only">
  <h3>教师备注</h3>
  <p>先让学生把五个元素标在图上，再问“已知哪两个、要求哪一个”。不要急着代公式，先判断已知边是不是斜边。</p>
  <p>两类情形各用一道题走完四步；每一步都写依据，尤其是“为什么用 sin”“为什么两角相加等于 90°”。</p>
  <p>长春卷近五年常在第 5、6 题直接考“仰角 + 斜边求高度”，本质就是已知一边一角求对边；本页把选择关系练熟，应用页才不慌。</p>
</div>
"""

QUIZ = [
    ("在 Rt△ABC 中，∠C＝90°，a＝5，c＝10，则 ∠A 等于（　）", ["30°", "45°", "60°", "90°"], 0,
     "sin A＝a/c＝5/10＝1/2，所以 ∠A＝30°。"),
    ("在 Rt△ABC 中，∠C＝90°，a＝5，c＝10，则 b 等于（　）", ["5", "5√2", "5√3", "10"], 2,
     "b²＝c²－a²＝100－25＝75，所以 b＝5√3。"),
    ("在 Rt△ABC 中，∠C＝90°，∠A＝45°，b＝8，则 a 等于（　）", ["4", "8", "8√2", "16"], 1,
     "tan A＝a/b，所以 a＝b·tan 45°＝8×1＝8。"),
    ("已知两条直角边求斜边，应该用（　）", ["勾股定理", "正弦", "余弦", "正切"], 0,
     "两条直角边与斜边满足 a²＋b²＝c²，直接用勾股定理。"),
    ("已知斜边 c 与锐角 A，求对边 a，应该用（　）", ["a＝c·sin A", "a＝c·cos A", "a＝c·tan A", "a＝c÷sin A"], 0,
     "sin A＝a/c，所以 a＝c·sin A。"),
]

SCRIPT = r"""
(function () {
  "use strict";
  var S = window.SIM;

  var elem = document.getElementById("elemStage");
  (function drawElem() {
    var g = S.el("g", {}, elem);
    var A = [110, 300], C = [390, 300], B = [390, 120];
    S.tri(g, [A, B, C], "sim-tri--soft");
    S.right(g, C, A, B, 16);
    S.txt(g, A[0] - 14, A[1] + 20, "A", "sim-vertex", "end");
    S.txt(g, B[0] + 12, B[1] - 6, "B", "sim-vertex", "start");
    S.txt(g, C[0] + 4, C[1] + 22, "C", "sim-vertex", "start");
    S.side(g, B, C, "a", "sim-side--big", -16);
    S.side(g, A, C, "b", "sim-side--big", 18);
    S.side(g, A, B, "c", "sim-side--big", 18);
    S.txt(g, 540, 150, "∠C＝90°", "sim-side--big");
    S.txt(g, 540, 180, "∠A＋∠B＝90°", "sim-side--big");
  })();

  var c1 = document.getElementById("case1Stage");
  (function drawCase1() {
    var g = S.el("g", {}, c1);
    var A = [100, 320], C = [273.2, 320], B = [273.2, 220];
    S.tri(g, [A, B, C], "sim-tri--soft");
    S.right(g, C, A, B, 14);
    S.arc(g, A, B, C, 34, "30°");
    S.arc(g, B, A, C, 30, "60°");
    S.txt(g, A[0] - 14, A[1] + 20, "A", "sim-vertex", "end");
    S.txt(g, B[0] + 12, B[1] - 6, "B", "sim-vertex", "start");
    S.txt(g, C[0] + 4, C[1] + 22, "C", "sim-vertex", "start");
    S.side(g, B, C, "5", "sim-side--big", -16);
    S.side(g, A, B, "10", "sim-side--big", 18);
    S.side(g, A, C, "b", "sim-side--big", 18);
  })();

  var c2 = document.getElementById("case2Stage");
  (function drawCase2() {
    var g = S.el("g", {}, c2);
    var A = [100, 320], C = [307.8, 320], B = [307.8, 200];
    S.tri(g, [A, B, C], "sim-tri--soft");
    S.right(g, C, A, B, 14);
    S.arc(g, A, B, C, 36, "30°");
    S.arc(g, B, A, C, 30, "60°");
    S.txt(g, A[0] - 14, A[1] + 20, "A", "sim-vertex", "end");
    S.txt(g, B[0] + 12, B[1] - 6, "B", "sim-vertex", "start");
    S.txt(g, C[0] + 4, C[1] + 22, "C", "sim-vertex", "start");
    S.side(g, B, C, "6", "sim-side--big", -16);
    S.side(g, A, B, "12", "sim-side--big", 18);
    S.side(g, A, C, "AC", "sim-side", 18);
  })();

  S.steps("case1Steps", "case1Next", "case1Count");
  S.steps("case2Steps", "case2Next", "case2Count");
})();
"""
