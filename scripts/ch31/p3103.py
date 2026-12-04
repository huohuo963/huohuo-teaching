# -*- coding: utf-8 -*-
TITLE = "三角形相似的判定"
SUBTITLE = "AA、SAS、SSS 各自为什么够用；再拖顶点制造「看起来像却不相似」的反例。"

SECTION_01 = r"""
<section id="s1">
  <div class="sec-head"><span class="sec-no">01</span><h2>AA：两角分别相等，就相似</h2></div>
  <p class="sec-sub">两个直角三角形，∠A＝∠D＝90°，∠B＝∠E。第三角还要不要另给条件？</p>
  <div class="stage sim-stage"><svg id="aaStage" viewBox="0 0 680 400" role="img" aria-label="AA 判定的两个三角形"></svg></div>
  <div class="conclusion">∠A＝∠D，∠B＝∠E，由三角形内角和得 ∠C＝∠F。三个角分别相等，两个三角形相似，记作 △ABC∽△DEF。</div>
  <p class="note">为什么两角就够：把 △DEF 平移到 △ABC 上，使 D 与 A 重合、DE 落在 AB 上，则 EF∥BC；由平行线分线段成比例，对应边成比例，所以相似。</p>
</section>
"""

SECTION_02 = r"""
<section id="s2">
  <div class="sec-head"><span class="sec-no">02</span><h2>SAS：两边成比例，且夹角相等</h2></div>
  <p class="sec-sub">AB/A′B′＝16/8＝2，AC/A′C′＝6/3＝2，夹角都是 60°。第三边 BC 与 B′C′ 也跟着成比例。</p>
  <div class="stage sim-stage"><svg id="sasStage" viewBox="0 0 680 400" role="img" aria-label="SAS 判定的两个三角形"></svg></div>
  <div class="sim-keyrow">
    <div class="sim-key"><small>AB : A′B′</small><b>16 : 8＝2</b></div>
    <div class="sim-key"><small>AC : A′C′</small><b>6 : 3＝2</b></div>
    <div class="sim-key"><small>BC : B′C′</small><b>14 : 7＝2</b></div>
  </div>
  <p class="note">夹角必须是两组对应边的夹角。若 60° 不是 AB 与 AC 的夹角，SAS 就不能直接用。</p>
</section>
"""

SECTION_03 = r"""
<section id="s3">
  <div class="sec-head"><span class="sec-no">03</span><h2>SSS：三组边都成比例</h2></div>
  <p class="sec-sub">3-4-5 与 6-8-10：三条边都乘 2，不需要先知道任何一个角。</p>
  <div class="stage sim-stage"><svg id="sssStage" viewBox="0 0 680 400" role="img" aria-label="SSS 判定的两个三角形"></svg></div>
  <div class="sim-keyrow">
    <div class="sim-key"><small>3 : 6</small><b>1 : 2</b></div>
    <div class="sim-key"><small>4 : 8</small><b>1 : 2</b></div>
    <div class="sim-key"><small>5 : 10</small><b>1 : 2</b></div>
  </div>
  <p class="note">三组边成比例，两个三角形的形状被完全确定，所以相似。注意：三组边要按对应关系写，不能拿最长边去比最短边。</p>
</section>
"""

SECTION_04 = r"""
<section id="s4">
  <div class="sec-head"><span class="sec-no">04</span><h2>反例：看起来像，不等于相似</h2></div>
  <p class="sec-sub">拖小三角形的顶点 C′，AB 与 A′B′ 始终相等；但另外两组边会变。只有三组边比都相等才相似。</p>
  <div class="stage sim-stage"><svg id="dragStage" viewBox="0 0 680 400" role="img" aria-label="拖动顶点验证相似"></svg></div>
  <p class="note" id="dragNote"></p>
  <div class="sim-card" style="margin-top:12px">
    <h3>SSA 为什么不能判相似</h3>
    <p>固定 AB＝6、AC＝4、∠B＝30°。满足这三个条件的 C 有两个位置，得到两个形状不同的三角形；它们不相似。</p>
    <div class="stage sim-stage"><svg id="ssaStage" viewBox="0 60 680 340" role="img" aria-label="SSA 的两个不同三角形"></svg></div>
    <p class="note">两个三角形都满足「两边和其中一边的对角」，但第三个角不同、三边比也不同，所以 SSA 不是相似判定。</p>
  </div>
</section>
"""

GOAL = "AA、SAS、SSS 各看一组条件，再用拖点和 SSA 反例把「条件为什么必须这样」说清。对应课本 p29–35。"

SUMMARY = r"""
<section id="s5">
  <div class="sec-head"><span class="sec-no">05</span><h2>小结：三种判定，各管一种条件</h2></div>
  <div class="sim-grid">
    <div class="sim-card"><h3>AA</h3><p>两角分别相等 → 第三角也相等 → 相似。最常用，先找相等的角。</p></div>
    <div class="sim-card"><h3>SAS</h3><p>两边成比例，且它们的夹角相等 → 相似。夹角必须是这两边的夹角。</p></div>
    <div class="sim-card"><h3>SSS</h3><p>三组边成比例 → 相似。三组边要按对应关系写。</p></div>
  </div>
  <div class="sim-tip">易错：SSA（两边和其中一边的对角）不能判相似；对应边找错也会把比例式写反。写之前先把对应顶点按顺序排好：△ABC∽△DEF 表示 A↔D、B↔E、C↔F。</div>
</section>
"""

TEACH = r"""
<div class="teach-only">
  <h3>教师备注</h3>
  <p>AA 先让学生自己发现「第三角不用给」；SAS 特意把第三边 14 与 7 标出来，让学生看到它是被推出来的，不是另给的条件；SSS 用 3-4-5 与 6-8-10，口算即可。</p>
  <p>反例区一定要让学生亲手拖 C′：AB 相等时图形「看起来差不多」，但 A′C′ 或 B′C′ 一变，三组边比就不全相等。SSA 用两个 C 的位置说明「条件不够，形状不唯一」，比背结论有效。</p>
  <p>长春落点：2021 年第 23 题、2024 年第 23 题都以相似为工具做几何探究；判定写对，后面求线段比才不会把对应边写反。</p>
</div>
"""

QUIZ = [
    ("判定两个三角形相似，最常用的「两角法」是（　）", ["SSA", "AA", "SAS", "SSS"], 1,
     "两角分别相等，第三角由内角和自动相等，所以 AA 即可判定相似。"),
    ("两边成比例且夹角相等，用哪种判定（　）", ["AA", "SAS", "SSS", "SSA"], 1,
     "SAS：两组对应边成比例，且它们的夹角相等。"),
    ("三组边分别成比例，用哪种判定（　）", ["AA", "SAS", "SSS", "SSA"], 2,
     "SSS：三组边成比例，形状被完全确定。"),
    ("为什么 SSA 不能判定相似（　）", ["两边不够长", "夹角不是这两边的夹角", "满足条件的三角形形状可能不唯一", "三个角一定不相等"], 2,
     "SSA 中已知的是其中一边的对角，满足条件的三角形可能有两个不同形状，所以不能判定相似。"),
    ("△ABC∽△DEF，AB＝4，DE＝6，BC＝8，则 EF 等于（　）", ["10", "12", "14", "16"], 1,
     "相似比 AB/DE＝4/6＝2/3，所以 BC/EF＝2/3，8/EF＝2/3，EF＝12。"),
]

BODY = r"""
<div class="wrap">
  <header class="hero">
    <div class="eyebrow">相似 · 2024 人教版 · 九下第 31 章</div>
    <h1>三角形相似的判定</h1>
    <p class="lead">四屏：<b>AA</b>、<b>SAS</b>、<b>SSS</b>、<b>反例与 SSA</b>。每种判定都先问「为什么这些条件够」。</p>
    <div class="chips"><span class="chip">AA</span><span class="chip">SAS</span><span class="chip">SSS</span><span class="chip">SSA 反例</span><span class="chip">拖顶点验证</span><span class="chip">5 题检测</span></div>
    <div class="goal">AA、SAS、SSS 各看一组条件，再用拖点和 SSA 反例把「条件为什么必须这样」说清。对应课本 p29–35。</div>
  </header>
  __SECTIONS__
  __TEACH__
  __SUMMARY__
  __QUIZ__
  __FOOT__
</div>
__SCRIPT__
"""

SCRIPT = r"""
(function () {
  "use strict";
  var S = window.SIM;

  var aa = document.getElementById("aaStage");
  (function drawAA() {
    var g = S.el("g", {}, aa);
    var A = [80, 320], B = [200, 320], C = [80, 230];
    var D = [380, 320], E = [620, 320], F = [380, 140];
    S.tri(g, [A, B, C], "sim-tri--soft");
    S.tri(g, [D, E, F], "sim-tri--ghost");
    S.right(g, A, B, C, 16);
    S.right(g, D, E, F, 16);
    S.arc(g, B, A, C, 30, "α");
    S.arc(g, E, D, F, 42, "α");
    S.names(g, [A, B, C], ["A", "B", "C"], -14, 18);
    S.names(g, [D, E, F], ["D", "E", "F"], -14, 18);
    S.side(g, A, B, "4", "sim-side--big", 18);
    S.side(g, A, C, "3", "sim-side--big", -14);
    S.side(g, B, C, "5", "sim-side--big", -10);
    S.side(g, D, E, "8", "sim-side--big", 18);
    S.side(g, D, F, "6", "sim-side--big", -14);
    S.side(g, E, F, "10", "sim-side--big", -10);
  })();

  var sas = document.getElementById("sasStage");
  (function drawSAS() {
    var g = S.el("g", {}, sas);
    var A = [40, 340], B = [360, 340], C = [100, 236];
    var D = [380, 340], E = [540, 340], F = [410, 288];
    S.tri(g, [A, B, C], "sim-tri--soft");
    S.tri(g, [D, E, F], "sim-tri--ghost");
    S.arc(g, A, B, C, 34, "60°");
    S.arc(g, D, E, F, 24, "60°");
    S.names(g, [A, B, C], ["A", "B", "C"], 0, 18);
    S.names(g, [D, E, F], ["A′", "B′", "C′"], 0, 18);
    S.side(g, A, B, "16", "sim-side--big", 18);
    S.side(g, A, C, "6", "sim-side--big", -16);
    S.side(g, B, C, "14", "sim-side--big", 16);
    S.side(g, D, E, "8", "sim-side--big", 18);
    S.side(g, D, F, "3", "sim-side--big", -16);
    S.side(g, E, F, "7", "sim-side--big", 16);
  })();

  var sss = document.getElementById("sssStage");
  (function drawSSS() {
    var g = S.el("g", {}, sss);
    var A = [80, 330], B = [200, 330], C = [80, 240];
    var D = [380, 330], E = [620, 330], F = [380, 150];
    S.tri(g, [A, B, C], "sim-tri--soft");
    S.tri(g, [D, E, F], "sim-tri--ghost");
    S.right(g, A, B, C, 14);
    S.right(g, D, E, F, 14);
    S.names(g, [A, B, C], ["A", "B", "C"], -14, 18);
    S.names(g, [D, E, F], ["D", "E", "F"], -14, 18);
    S.side(g, A, B, "4", "sim-side--big", 18);
    S.side(g, A, C, "3", "sim-side--big", -14);
    S.side(g, B, C, "5", "sim-side--big", -12);
    S.side(g, D, E, "8", "sim-side--big", 18);
    S.side(g, D, F, "6", "sim-side--big", -14);
    S.side(g, E, F, "10", "sim-side--big", -12);
  })();

  var dragStage = document.getElementById("dragStage");
  var dragNote = document.getElementById("dragNote");
  var A2 = [80, 320], B2 = [240, 320], C2 = [160, 180];
  var A3 = [300, 320], B3 = [460, 320];
  var c3 = [380, 180];
  var gDrag = S.el("g", {}, dragStage);
  var dragHit = S.handle(dragStage, 380, 180, 10);
  function dist(p, q) { return Math.sqrt((p[0] - q[0]) * (p[0] - q[0]) + (p[1] - q[1]) * (p[1] - q[1])); }
  function drawDrag(cx, cy) {
    gDrag.innerHTML = "";
    c3 = [cx, cy];
    S.tri(gDrag, [A2, B2, C2], "sim-tri--soft");
    S.tri(gDrag, [A3, B3, c3], "sim-tri--ghost");
    S.names(gDrag, [A2, B2, C2], ["A", "B", "C"], 0, 18);
    S.names(gDrag, [A3, B3], ["A′", "B′"], 0, 18);
    S.txt(gDrag, c3[0], c3[1] - 14, "C′", "sim-vertex");
    S.side(gDrag, A2, B2, "16", "sim-side--big", 18);
    S.side(gDrag, A3, B3, "16", "sim-side--big", 18);
    dragHit.setAttribute("cx", cx);
    dragHit.setAttribute("cy", cy);
    var ac0 = Math.round(dist(A2, C2) / 10), bc0 = Math.round(dist(B2, C2) / 10);
    var ac1 = Math.round(dist(A3, c3) / 10), bc1 = Math.round(dist(B3, c3) / 10);
    var same = Math.abs(ac1 - ac0) <= 1 && Math.abs(bc1 - bc0) <= 1;
    dragNote.textContent = "AB＝A′B′＝16；AC＝" + ac0 + "，A′C′＝" + ac1 + "；BC＝" + bc0 + "，B′C′＝" + bc1 +
      (same ? "。三组边比都相等，SSS 成立，两三角形相似。" : "。只有 AB 这一组相等，A′C′ 或 B′C′ 变了，三组边比不全相等，所以不相似。");
  }
  S.drag(dragStage, dragHit, function (x, y) {
    x = Math.max(A3[0] + 20, Math.min(600, Math.round(x / 10) * 10));
    y = Math.max(60, Math.min(300, Math.round(y / 10) * 10));
    drawDrag(x, y);
  });
  drawDrag(380, 180);

  var ssa = document.getElementById("ssaStage");
  (function drawSSA() {
    var g = S.el("g", {}, ssa);
    var U = 44, AB = 6, AC = 4, ANG = 30;
    var B = [120, 300];
    var rad = ANG * Math.PI / 180;
    var A = [B[0] + AB * U * Math.cos(rad), B[1] - AB * U * Math.sin(rad)];
    var h = AB * U * Math.sin(rad);
    var r = AC * U;
    var dx = Math.sqrt(r * r - h * h);
    var t0 = AB * U * Math.cos(rad);
    var C1 = [B[0] + t0 - dx, B[1]];
    var C2 = [B[0] + t0 + dx, B[1]];
    S.seg(g, [B[0], B[1]], [C2[0] + 40, B[1]], "sim-seg--dash");
    S.tri(g, [B, A, C2], "sim-tri--line");
    S.tri(g, [B, A, C1], "sim-tri--soft");
    S.arc(g, B, A, C1, 46, "30°");
    S.dot(g, B[0], B[1], "sim-dot");
    S.dot(g, C1[0], C1[1], "sim-dot--soft");
    S.dot(g, C2[0], C2[1], "sim-dot--alt");
    S.txt(g, B[0] - 14, B[1] + 20, "B", "sim-vertex", "end");
    S.txt(g, A[0] + 12, A[1] - 8, "A", "sim-vertex", "start");
    S.txt(g, C1[0], C1[1] + 28, "C₁（∠C 钝角）", "sim-vertex");
    S.txt(g, C2[0], C2[1] + 28, "C₂（∠C 锐角）", "sim-vertex");
    S.txt(g, 168, 244, "AB＝6", "sim-side sim-side--big");
    S.txt(g, 304, 248, "AC₁＝4", "sim-side sim-side--big");
    S.txt(g, 424, 220, "AC₂＝4", "sim-side sim-side--big sim-side--alt");
  })();
})();
"""
