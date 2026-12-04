# -*- coding: utf-8 -*-
TITLE = "平行线分线段成比例"
SUBTITLE = "三条平行线截两条直线，对应线段成比例；A 型、X 型都从这一条基本事实出发。"

SECTION_01 = r"""
<section id="s1">
  <div class="sec-head"><span class="sec-no">01</span><h2>基本事实：三条平行线，截出成比例的线段</h2></div>
  <p class="sec-sub">拖动第二条截线，位置变了、长度变了，但上下两段的比始终不变。先看现象，再记结论。</p>
  <div class="stage sim-stage"><svg id="factStage" viewBox="0 0 680 400" role="img" aria-label="三条平行线截两条直线"></svg></div>
  <div class="slider-row">
    <label for="factShift">移动第二条截线</label>
    <input id="factShift" type="range" min="0" max="80" step="10" value="0" aria-label="移动第二条截线">
    <span class="slider-val" id="factVal">位置 0</span>
  </div>
  <div class="sim-keyrow">
    <div class="sim-key"><small>AB/BC</small><b id="factL1">2/3</b></div>
    <div class="sim-key"><small>DE/EF</small><b id="factL2">2/3</b></div>
    <div class="sim-key"><small>结论</small><b>成比例</b></div>
  </div>
  <p class="note">三条平行线把两条截线各截成三段，上面两段的比等于下面两段的比：AB/BC＝DE/EF。换成「上段比全段」也同样成立。</p>
</section>
"""

SECTION_02 = r"""
<section id="s2">
  <div class="sec-head"><span class="sec-no">02</span><h2>A 型：DE∥BC，三角形里截出比例</h2></div>
  <p class="sec-sub">点三个位置，D、E 同时移动。看 AD/DB 与 AE/EC 是否一直相等，再看 AD/AB 与 DE/BC。</p>
  <div class="sim-choice" id="aChoices">
    <button class="opt" data-t="2">D 在 AB 的 2/5 处</button>
    <button class="opt" data-t="3">D 在 AB 的 3/5 处</button>
    <button class="opt" data-t="4">D 在 AB 的 4/5 处</button>
  </div>
  <div class="stage sim-stage"><svg id="aStage" viewBox="0 0 680 420" role="img" aria-label="A 型平行线截三角形"></svg></div>
  <div class="sim-keyrow">
    <div class="sim-key"><small>AD : DB</small><b id="aAD">2 : 3</b></div>
    <div class="sim-key"><small>AE : EC</small><b id="aAE">4 : 6</b></div>
    <div class="sim-key"><small>DE : BC</small><b id="aDE">2 : 5</b></div>
  </div>
  <p class="note" id="aNote"></p>
</section>
"""

SECTION_03 = r"""
<section id="s3">
  <div class="sec-head"><span class="sec-no">03</span><h2>X 型：AB∥CD，两条对角线截出比例</h2></div>
  <p class="sec-sub">梯形 ABCD 中 AB∥CD，对角线交于 O。看 AO/OC、BO/OD、AB/CD 三个比是不是同一个数。</p>
  <div class="stage sim-stage"><svg id="xStage" viewBox="0 0 680 420" role="img" aria-label="X 型平行线截出比例"></svg></div>
  <div class="sim-keyrow">
    <div class="sim-key"><small>AO : OC</small><b>3 : 5</b></div>
    <div class="sim-key"><small>BO : OD</small><b>3 : 5</b></div>
    <div class="sim-key"><small>AB : CD</small><b>3 : 5</b></div>
  </div>
  <p class="note">因为 AB∥CD，所以 ∠OAB＝∠OCD，∠OBA＝∠ODC，△AOB∽△COD；于是 AO/OC＝BO/OD＝AB/CD。X 型与 A 型用的是同一条基本事实。</p>
</section>
"""

GOAL = "先认基本事实，再用 A 型、X 型两类图形把「对应线段成比例」用熟。对应课本 p25–28。"

SUMMARY = r"""
<section id="s4">
  <div class="sec-head"><span class="sec-no">04</span><h2>小结：先找平行，再找对应</h2></div>
  <div class="sim-grid">
    <div class="sim-card"><h3>基本事实</h3><p>三条平行线截两条直线，所得对应线段成比例；比的顺序要跟着同一条截线走。</p></div>
    <div class="sim-card"><h3>A 型</h3><p>DE∥BC 时，AD/DB＝AE/EC，且 AD/AB＝AE/AC＝DE/BC。</p></div>
    <div class="sim-card"><h3>X 型</h3><p>AB∥CD 时，AO/OC＝BO/OD＝AB/CD；先证两个三角形相似，再写比例。</p></div>
  </div>
  <div class="sim-tip">易错：把「上段比下段」写成「上段比全段」。AD/DB 与 AD/AB 是两个不同的比，写之前先在图上标清对应线段。</div>
</section>
"""

TEACH = r"""
<div class="teach-only">
  <h3>教师备注</h3>
  <p>先拖第二条截线，让学生自己说出「比值没变」。A 型三个位置都取整数，方便学生口算；X 型先让学生找平行线，再说哪两个三角形相似，最后才写比例式。</p>
  <p>长春落点：2025 年第 7 题把直角三角形折纸与平行线分线段成比例放在一起考；2022 年第 18 题网格作图也用到按比例截线段。本页不堆题，只把「找平行—找对应—写比例」三步练顺。</p>
</div>
"""

QUIZ = [
    ("三条平行线截两条直线，所得的对应线段（　）", ["相等", "成比例", "互补", "互相垂直"], 1,
     "平行线分线段成比例的基本事实：对应线段成比例。"),
    ("DE∥BC，AD＝2，DB＝3，AE＝4，则 EC 等于（　）", ["5", "6", "7", "8"], 1,
     "AD/DB＝AE/EC，即 2/3＝4/EC，交叉相乘得 2·EC＝12，EC＝6。"),
    ("DE∥BC，AD/AB＝2/5，DE＝4，则 BC 等于（　）", ["8", "10", "12", "14"], 1,
     "AD/AB＝DE/BC，即 2/5＝4/BC，得 BC＝10。"),
    ("AB∥CD，AO＝3，OC＝5，AB＝6，则 CD 等于（　）", ["8", "10", "12", "15"], 1,
     "AO/OC＝AB/CD，即 3/5＝6/CD，得 CD＝10。"),
    ("DE∥BC 时，下列比例式不一定成立的是（　）", ["AD/AB＝AE/AC", "AD/DB＝AE/EC", "AD/AB＝DE/BC", "AD/DB＝DE/BC"], 3,
     "DE/BC 对应的是 AD/AB 或 AE/AC，不是 AD/DB；所以 AD/DB＝DE/BC 不一定成立。"),
]

BODY = r"""
<div class="wrap">
  <header class="hero">
    <div class="eyebrow">相似 · 2024 人教版 · 九下第 31 章</div>
    <h1>平行线分线段成比例</h1>
    <p class="lead">三屏：<b>基本事实</b>、<b>A 型</b>、<b>X 型</b>。先找平行线，再找对应线段，最后写比例式。</p>
    <div class="chips"><span class="chip">三条平行线</span><span class="chip">A 型</span><span class="chip">X 型</span><span class="chip">对应线段</span><span class="chip">5 题检测</span><span class="chip">单文件 · 断网可用</span></div>
    <div class="goal">先认基本事实，再用 A 型、X 型两类图形把「对应线段成比例」用熟。对应课本 p25–28。</div>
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
  var factStage = document.getElementById("factStage");
  var factShift = document.getElementById("factShift");

  function cutX(p, q, y) {
    return p[0] + (q[0] - p[0]) * (y - p[1]) / (q[1] - p[1]);
  }
  function drawFact(shift) {
    factStage.innerHTML = "";
    var g = S.el("g", {}, factStage);
    var ys = [60, 160, 310], i;
    for (i = 0; i < ys.length; i++) {
      S.seg(g, [40, ys[i]], [640, ys[i]], "sim-seg--dash");
      S.txt(g, 24, ys[i] + 4, "l" + (i + 1), "sim-arc-txt");
    }
    var p1 = [110, 20], q1 = [215, 380];
    var p2 = [390 + shift, 20], q2 = [520 + shift, 380];
    S.seg(g, p1, q1, "sim-seg--brand");
    S.seg(g, p2, q2, "sim-seg--brand");
    var xs1 = ys.map(function (y) { return cutX(p1, q1, y); });
    var xs2 = ys.map(function (y) { return cutX(p2, q2, y); });
    ["A", "B", "C"].forEach(function (n, j) {
      S.dot(g, xs1[j], ys[j], j === 1 ? "sim-dot--alt" : "sim-dot");
      S.txt(g, xs1[j] - 14, ys[j] - 6, n, "sim-vertex");
    });
    ["D", "E", "F"].forEach(function (n, j) {
      S.dot(g, xs2[j], ys[j], j === 1 ? "sim-dot--alt" : "sim-dot");
      S.txt(g, xs2[j] + 14, ys[j] - 6, n, "sim-vertex");
    });
    document.getElementById("factVal").textContent = "位置 " + shift;
    document.getElementById("factL1").textContent = "2/3";
    document.getElementById("factL2").textContent = "2/3";
  }
  factShift.addEventListener("input", function () { drawFact(Number(factShift.value)); });
  drawFact(0);

  var aStage = document.getElementById("aStage");
  var A = [340, 70], B = [180, 370], C = [540, 370];
  function drawA(t) {
    aStage.innerHTML = "";
    var g = S.el("g", {}, aStage);
    var D = [A[0] + (B[0] - A[0]) * t / 5, A[1] + (B[1] - A[1]) * t / 5];
    var E = [A[0] + (C[0] - A[0]) * t / 5, A[1] + (C[1] - A[1]) * t / 5];
    S.tri(g, [A, B, C], "sim-tri--soft");
    S.seg(g, D, E, "sim-seg--brand");
    S.names(g, [A, B, C], ["A", "B", "C"], 0, -14);
    S.names(g, [D, E], ["D", "E"], -18, 4);
    S.side(g, A, D, "AD＝" + t, "sim-side--big", -18);
    S.side(g, D, B, "DB＝" + (5 - t), "sim-side--big", 18);
    S.side(g, A, E, "AE＝" + (2 * t), "sim-side--big", -18);
    S.side(g, E, C, "EC＝" + (10 - 2 * t), "sim-side--big", 18);
    S.txt(g, 340, 404, "DE∥BC，DE : BC＝" + t + " : 5", "sim-arc-txt");
    document.getElementById("aAD").textContent = t + " : " + (5 - t);
    document.getElementById("aAE").textContent = (2 * t) + " : " + (10 - 2 * t);
    document.getElementById("aDE").textContent = t + " : 5";
    document.getElementById("aNote").textContent =
      "AD/DB＝" + t + "/" + (5 - t) + "，AE/EC＝" + (2 * t) + "/" + (10 - 2 * t) +
      "，两个比都等于 " + t + "/" + (5 - t) + "；同时 AD/AB＝AE/AC＝DE/BC＝" + t + "/5。";
  }
  document.getElementById("aChoices").addEventListener("click", function (e) {
    var b = e.target.closest("button[data-t]");
    if (!b) return;
    Array.prototype.forEach.call(this.querySelectorAll("button"), function (n) { n.classList.remove("is-on"); });
    b.classList.add("is-on");
    drawA(Number(b.getAttribute("data-t")));
  });
  drawA(2);

  var xStage = document.getElementById("xStage");
  (function drawX() {
    var g = S.el("g", {}, xStage);
    var A = [250, 110], B = [430, 110], C = [490, 310], D = [190, 310], O = [340, 185];
    S.tri(g, [A, B, C, D], "sim-tri--soft");
    S.seg(g, A, C, "sim-seg");
    S.seg(g, B, D, "sim-seg");
    S.dot(g, O[0], O[1], "sim-dot--soft", 5.5);
    S.names(g, [A, B, C, D], ["A", "B", "C", "D"], 0, -14);
    S.txt(g, O[0] + 14, O[1] - 10, "O", "sim-vertex");
    S.side(g, A, O, "3", "sim-side--big", -12);
    S.side(g, O, C, "5", "sim-side--big", 12);
    S.side(g, B, O, "3", "sim-side--big", 12);
    S.side(g, O, D, "5", "sim-side--big", -12);
    S.side(g, A, B, "AB＝3", "sim-side--big", -16);
    S.side(g, D, C, "CD＝5", "sim-side--big", 20);
  })();
})();
"""
