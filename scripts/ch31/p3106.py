# -*- coding: utf-8 -*-
TITLE = "位似"
SUBTITLE = "对应顶点连线交于位似中心、对应边平行；再把位似搬到坐标系里算坐标。"

SECTION_01 = r"""
<section id="s1">
  <div class="sec-head"><span class="sec-no">01</span><h2>位似：从中心出发，同比例放大</h2></div>
  <p class="sec-sub">拖位似中心 O，或拖 k。每个顶点都在 O 出发的同一条射线上，OA′/OA 都等于 k。</p>
  <div class="stage sim-stage"><svg id="homStage" viewBox="0 0 680 460" role="img" aria-label="位似三角形与位似中心"></svg></div>
  <div class="slider-row">
    <label for="homK">位似比 k</label>
    <input id="homK" type="range" min="1" max="3" step="1" value="2" aria-label="位似比">
    <span class="slider-val" id="homKVal">k＝2</span>
  </div>
  <p class="note" id="homNote"></p>
</section>
"""

SECTION_02 = r"""
<section id="s2">
  <div class="sec-head"><span class="sec-no">02</span><h2>位似一定相似，相似不一定位似</h2></div>
  <p class="sec-sub">点「平移像」：对应边仍然平行，但三个顶点不再落在同一条射线上，所以不位似。</p>
  <div class="sim-choice" id="homChoices">
    <button class="opt is-on" data-mode="hom">位似</button>
    <button class="opt" data-mode="trans">平移像</button>
  </div>
  <div class="stage sim-stage"><svg id="cmpStage" viewBox="0 0 680 420" role="img" aria-label="位似与平移像的对照"></svg></div>
  <p class="note" id="cmpNote"></p>
</section>
"""

SECTION_03 = r"""
<section id="s3">
  <div class="sec-head"><span class="sec-no">03</span><h2>位似中心可以在图形外、图形内、顶点上</h2></div>
  <div class="sim-grid">
    <div class="sim-card"><h3>中心在图形外</h3><p>像与原图在中心同侧，对应顶点都在从中心出发的同一条射线上；图形整体放大或缩小。</p></div>
    <div class="sim-card"><h3>中心在图形内</h3><p>中心落在图形内部时，像会从中心向四周展开；对应边仍平行，对应顶点连线仍过中心。</p></div>
    <div class="sim-card"><h3>中心在顶点上</h3><p>若位似中心正好是一个顶点，这个顶点不动，另外两个顶点沿它的射线移动，像仍经过它。</p></div>
  </div>
  <p class="note">不管中心在哪，判定位似只看两条：对应顶点连线是否交于同一点；对应边是否平行（或共线）。</p>
</section>
"""

SECTION_04 = r"""
<section id="s4">
  <div class="sec-head"><span class="sec-no">04</span><h2>坐标系中的位似：以原点为中心</h2></div>
  <p class="sec-sub">点四组 k，看坐标怎么变。规律只有一条：以原点为位似中心时，(x,y) 变成 (kx,ky)。</p>
  <div class="sim-choice" id="coordChoices">
    <button class="opt is-on" data-k="2">k＝2</button>
    <button class="opt" data-k="-1">k＝-1</button>
    <button class="opt" data-k="-2">k＝-2</button>
    <button class="opt" data-k="0.5">k＝1/2</button>
  </div>
  <div class="stage sim-stage"><svg id="coordStage" viewBox="0 0 680 520" role="img" aria-label="坐标系中的位似"></svg></div>
  <table class="sim-ratio">
    <thead><tr><th>顶点</th><th>原坐标</th><th>像坐标</th></tr></thead>
    <tbody id="coordBody"></tbody>
  </table>
  <p class="note" id="coordNote"></p>
</section>
"""

GOAL = "先认位似中心与位似比，再分位似与相似，最后把坐标变换算成 (kx,ky)。对应课本 p45–50。"

SUMMARY = r"""
<section id="s5">
  <div class="sec-head"><span class="sec-no">05</span><h2>小结：位似比与面积比</h2></div>
  <div class="sim-grid">
    <div class="sim-card"><h3>位似的两条</h3><p>对应顶点连线交于位似中心；对应边平行（或共线）。</p></div>
    <div class="sim-card"><h3>位似比</h3><p>位似比 k 就是对应边的比，也是对应顶点到中心距离的比；k＞0 同向，k＜0 反向。</p></div>
    <div class="sim-card"><h3>面积比</h3><p>位似是特殊的相似，周长比＝|k|，面积比＝k²。</p></div>
  </div>
  <div class="sim-tip">易错：把「位似」与「相似」画等号。位似一定相似，但相似不一定位似；只把图形平移或旋转，对应边仍平行也未必位似，必须对应顶点连线共点。</div>
</section>
"""

TEACH = r"""
<div class="teach-only">
  <h3>教师备注</h3>
  <p>先拖中心 O，让学生看到三条射线始终共点；再点「平移像」，对应边仍平行但顶点连线散了，冲突一出，「位似」与「相似」的区别就清楚了。</p>
  <p>坐标位似只取 k＝2、-1、-2、1/2，四点坐标全是整数。让学生先说 k 的符号决定同向还是反向，再写 (kx,ky)。</p>
  <p>长春落点：2023 年第 12 题以位似中心在线段上给出两个位似三角形，直接求周长比；2022 年第 18 题网格作图也涉及位似。本页把「中心、位似比、坐标」三件事对齐。</p>
</div>
"""

QUIZ = [
    ("位似图形的对应顶点连线一定（　）", ["互相平行", "交于同一点", "互相垂直", "长度相等"], 1,
     "位似定义要求对应顶点连线交于位似中心。"),
    ("以原点为位似中心，k＝2，点 (3,1) 的像是（　）", ["(6,2)", "(3,2)", "(6,1)", "(1,3)"], 0,
     "以原点为中心，(x,y)→(kx,ky)，所以 (3,1)→(6,2)。"),
    ("以原点为位似中心，k＝-1，点 (2,-3) 的像是（　）", ["(2,3)", "(-2,3)", "(-2,-3)", "(2,-3)"], 1,
     "(x,y)→(-x,-y)，所以 (2,-3)→(-2,3)。"),
    ("位似比是 2 的两个位似图形，面积比是（　）", ["1 : 2", "2 : 1", "4 : 1", "1 : 4"], 2,
     "位似是特殊的相似，面积比等于位似比的平方，2²＝4。"),
    ("位似与相似的关系是（　）", ["位似一定相似，相似不一定位似", "相似一定位似", "两者无关", "位似与相似完全等价"], 0,
     "位似额外要求对应顶点连线共点；相似只要求角等、边成比例，所以位似一定相似，反过来不一定。"),
]

BODY = r"""
<div class="wrap">
  <header class="hero">
    <div class="eyebrow">相似 · 2024 人教版 · 九下第 31 章</div>
    <h1>位似</h1>
    <p class="lead">四屏：<b>位似中心与位似比</b>、<b>位似与相似</b>、<b>中心的位置</b>、<b>坐标位似</b>。</p>
    <div class="chips"><span class="chip">位似中心</span><span class="chip">位似比</span><span class="chip">对应边平行</span><span class="chip">(kx,ky)</span><span class="chip">面积比 k²</span><span class="chip">5 题检测</span></div>
    <div class="goal">先认位似中心与位似比，再分位似与相似，最后把坐标变换算成 (kx,ky)。对应课本 p45–50。</div>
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
  var homStage = document.getElementById("homStage");
  var homK = document.getElementById("homK");
  var A = [130, 320], B = [210, 320], C = [165, 280];
  var O = [70, 400];
  var gHom = S.el("g", {}, homStage);
  var homHit = S.handle(homStage, O[0], O[1], 10);

  function drawHom(k, ox, oy) {
    k = Number(k);
    if (!isFinite(k)) k = 2;
    ox = Number(ox);
    oy = Number(oy);
    if (!isFinite(ox)) ox = 70;
    if (!isFinite(oy)) oy = 400;
    gHom.innerHTML = "";
    var o = [ox, oy];
    var P = [A, B, C].map(function (p) {
      return [ox + k * (p[0] - ox), oy + k * (p[1] - oy)];
    });
    S.tri(gHom, [A, B, C], "sim-tri--soft");
    S.tri(gHom, P, "sim-tri--ghost");
    [A, B, C].forEach(function (p, i) {
      S.seg(gHom, o, P[i], "sim-ray--brand");
    });
    S.dot(gHom, ox, oy, "sim-dot--alt", 5.5);
    S.txt(gHom, ox - 10, oy + 18, "O", "sim-vertex");
    S.txt(gHom, A[0] + 12, A[1] + 18, "A", "sim-vertex");
    S.txt(gHom, B[0] + 14, B[1] + 18, "B", "sim-vertex");
    S.txt(gHom, C[0] + 12, C[1] + 12, "C", "sim-vertex");
    S.txt(gHom, P[0][0] + 14, P[0][1] + 18, "A′", "sim-vertex");
    S.txt(gHom, P[1][0] + 14, P[1][1] + 18, "B′", "sim-vertex");
    S.txt(gHom, P[2][0] + 14, P[2][1] + 12, "C′", "sim-vertex");
    homHit.setAttribute("cx", ox);
    homHit.setAttribute("cy", oy);
    document.getElementById("homKVal").textContent = "k＝" + k;
    document.getElementById("homNote").textContent =
      "OA′/OA＝OB′/OB＝OC′/OC＝" + k + "；对应边 AB∥A′B′、BC∥B′C′、CA∥C′A′。位似中心 O 在图形外，像与原图在 O 同侧。";
  }
  homK.addEventListener("input", function () { drawHom(Number(homK.value), O[0], O[1]); });
  S.drag(homStage, homHit, function (x, y) {
    O = [S.snap(Math.max(40, Math.min(220, x)), 10), S.snap(Math.max(300, Math.min(400, y)), 10)];
    drawHom(Number(homK.value), O[0], O[1]);
  });
  drawHom(2, O[0], O[1]);

  var cmpStage = document.getElementById("cmpStage");
  var cmpO = [100, 380], cA = [170, 300], cB = [300, 300], cC = [230, 220];
  function drawCmp(trans) {
    cmpStage.innerHTML = "";
    var g = S.el("g", {}, cmpStage);
    var P = [cA, cB, cC].map(function (p) {
      return [cmpO[0] + 2 * (p[0] - cmpO[0]), cmpO[1] + 2 * (p[1] - cmpO[1])];
    });
    var T = P.map(function (p) { return [p[0], p[1] + (trans ? 50 : 0)]; });
    S.tri(g, [cA, cB, cC], "sim-tri--soft");
    S.tri(g, T, "sim-tri--ghost");
    [cA, cB, cC].forEach(function (p, i) {
      S.seg(g, cmpO, [cmpO[0] + 2.1 * (p[0] - cmpO[0]), cmpO[1] + 2.1 * (p[1] - cmpO[1])], "sim-ray");
    });
    S.dot(g, cmpO[0], cmpO[1], "sim-dot--alt", 5.5);
    S.txt(g, cmpO[0] - 12, cmpO[1] + 16, "O", "sim-vertex");
    S.names(g, [cA, cB, cC], ["A", "B", "C"], 0, -12);
    S.names(g, T, ["A′", "B′", "C′"], 0, -12);
    document.getElementById("cmpNote").textContent = trans
      ? "对应边仍然平行，但三条射线只经过原来的 A、B、C，平移后的 A′、B′、C′ 都不在射线上；顶点连线不共点，所以这两个图形相似但不位似。"
      : "A′、B′、C′ 都落在 O 出发的射线上，对应边平行，所以这两个图形位似；位似是特殊的相似。";
  }
  document.getElementById("homChoices").addEventListener("click", function (e) {
    var b = e.target.closest("button[data-mode]");
    if (!b) return;
    Array.prototype.forEach.call(this.querySelectorAll("button"), function (n) { n.classList.remove("is-on"); });
    b.classList.add("is-on");
    drawCmp(b.getAttribute("data-mode") === "trans");
  });
  drawCmp(false);

  var coordStage = document.getElementById("coordStage");
  var OX = 340, OY = 260, UU = 18;
  var baseP = [[2, 2], [6, 2], [4, 4]];
  function sx(x) { return OX + x * UU; }
  function sy(y) { return OY - y * UU; }
  function drawCoord(k) {
    coordStage.innerHTML = "";
    var g = S.el("g", {}, coordStage), i;
    for (i = -12; i <= 12; i += 4) {
      if (i === 0) continue;
      S.seg(g, [sx(i), sy(-13)], [sx(i), sy(13)], "sim-grid-line");
      S.seg(g, [sx(-14), sy(i)], [sx(14), sy(i)], "sim-grid-line");
    }
    S.seg(g, [sx(-14), sy(0)], [sx(14), sy(0)], "sim-seg--brand");
    S.seg(g, [sx(0), sy(-13)], [sx(0), sy(13)], "sim-seg--brand");
    S.txt(g, sx(14) + 6, sy(0) + 4, "x", "sim-arc-txt");
    S.txt(g, sx(0) + 10, sy(13) - 6, "y", "sim-arc-txt");
    S.txt(g, sx(0) - 12, sy(0) + 16, "O", "sim-vertex");
    for (i = -12; i <= 12; i += 4) {
      if (i === 0) continue;
      S.txt(g, sx(i), sy(0) + 16, String(i), "sim-arc-txt");
      S.txt(g, sx(0) - 14, sy(i) + 4, String(i), "sim-arc-txt");
    }
    var P = baseP.map(function (p) { return [sx(p[0]), sy(p[1])]; });
    var Q = baseP.map(function (p) { return [sx(k * p[0]), sy(k * p[1])]; });
    S.tri(g, P, "sim-tri--soft");
    S.tri(g, Q, "sim-tri--ghost");
    baseP.forEach(function (p, j) {
      S.seg(g, [sx(0), sy(0)], Q[j], "sim-ray");
      S.dot(g, Q[j][0], Q[j][1], "sim-dot--alt");
    });
    S.names(g, P, ["P", "Q", "R"], 0, 18);
    S.names(g, Q, ["P′", "Q′", "R′"], 0, -12);
    var rows = "", names = ["P", "Q", "R"];
    baseP.forEach(function (p, j) {
      rows += "<tr><td>" + names[j] + "</td><td>(" + p[0] + "," + p[1] + ")</td><td><b>(" +
        (k * p[0]) + "," + (k * p[1]) + ")</b></td></tr>";
    });
    document.getElementById("coordBody").innerHTML = rows;
    document.getElementById("coordNote").textContent =
      "k＝" + (k === 0.5 ? "1/2" : k) + "：每个坐标都乘 k，(" + baseP[0][0] + "," + baseP[0][1] + ")→(" +
      (k * baseP[0][0]) + "," + (k * baseP[0][1]) + ")。" +
      (k > 0 ? "k＞0，像与原图在原点同侧；" : "k＜0，像与原图在原点两侧；") +
      "位似比是 |k|。";
  }
  document.getElementById("coordChoices").addEventListener("click", function (e) {
    var b = e.target.closest("button[data-k]");
    if (!b) return;
    Array.prototype.forEach.call(this.querySelectorAll("button"), function (n) { n.classList.remove("is-on"); });
    b.classList.add("is-on");
    drawCoord(Number(b.getAttribute("data-k")));
  });
  drawCoord(2);
})();
"""
