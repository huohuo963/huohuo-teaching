# -*- coding: utf-8 -*-
TITLE = "图形的相似"
SUBTITLE = "形状相同、对应角相等、对应边成比例；再把线段的比、比例性质与黄金分割一次理顺。"

SECTION_01 = r"""
<section id="s1">
  <div class="sec-head"><span class="sec-no">01</span><h2>形状相同：三边同乘 k，三角不变</h2></div>
  <p class="sec-sub">拖动放大倍数 k，3-4-5 直角三角形整体放大。四个动作：看角、看边、看比值、看 k＝1。</p>
  <div class="stage sim-stage"><svg id="scaleStage" viewBox="0 0 680 420" role="img" aria-label="3-4-5 直角三角形按 k 放大"></svg></div>
  <div class="slider-row">
    <label for="scaleK">放大倍数 k</label>
    <input id="scaleK" type="range" min="1" max="3" step="1" value="2" aria-label="放大倍数">
    <span class="slider-val" id="scaleKVal">k＝2</span>
  </div>
  <p class="note" id="scaleNote"></p>
</section>
"""

SECTION_02 = r"""
<section id="s2">
  <div class="sec-head"><span class="sec-no">02</span><h2>相似多边形：角都相等，边都成比例</h2></div>
  <p class="sec-sub">两个条件缺一不可。点两组图形对照：正方形一组相似，矩形一组只满足角相等。</p>
  <div class="sim-choice" id="pairChoices">
    <button class="opt" data-pair="square">正方形 4 与 8</button>
    <button class="opt" data-pair="rect">矩形 4×2 与 6×2</button>
  </div>
  <div class="stage sim-stage"><svg id="pairStage" viewBox="0 0 680 300" role="img" aria-label="两组多边形对照"></svg></div>
  <table class="sim-ratio">
    <thead><tr><th>检查项</th><th>这一组的数据</th><th>结论</th></tr></thead>
    <tbody>
      <tr><td>对应角</td><td id="pairAngle">四个角都是 90°</td><td><span class="sim-flag" id="pairAngleFlag">相等</span></td></tr>
      <tr><td>对应边</td><td id="pairSide">4/8＝4/8＝4/8＝4/8</td><td><span class="sim-flag" id="pairSideFlag">成比例</span></td></tr>
    </tbody>
  </table>
  <p class="note" id="pairNote"></p>
</section>
"""

SECTION_03 = r"""
<section id="s3">
  <div class="sec-head"><span class="sec-no">03</span><h2>线段的比与成比例线段</h2></div>
  <p class="sec-sub">四条线段 a、b、c、d，若 a/b＝c/d，就叫成比例线段。点两组数据，先算比值，再算交叉积。</p>
  <div class="sim-choice" id="segChoices">
    <button class="opt" data-seg="236">a＝2，b＝3，c＝4，d＝6</button>
    <button class="opt" data-seg="235">a＝2，b＝3，c＝4，d＝5</button>
  </div>
  <div class="stage sim-stage"><svg id="segStage" viewBox="0 0 680 280" role="img" aria-label="四条线段"></svg></div>
  <div class="sim-keyrow">
    <div class="sim-key"><small>a/b</small><b id="segAB">2/3</b></div>
    <div class="sim-key"><small>c/d</small><b id="segCD">4/6</b></div>
    <div class="sim-key"><small>ad 与 bc</small><b id="segCross">12 与 12</b></div>
  </div>
  <p class="note" id="segNote"></p>
</section>
"""

SECTION_04 = r"""
<section id="s4">
  <div class="sec-head"><span class="sec-no">04</span><h2>比例的基本性质：a/b＝c/d 等价于 ad＝bc</h2></div>
  <p class="sec-sub">按步看依据，不跳步。每一步都可以用等式的性质复述出来。</p>
  <div class="sim-steps" id="propSteps">
    <div class="sim-step is-on"><span class="sn">1</span><div><b>已知</b><p>a/b＝c/d，且 b≠0、d≠0。</p><div class="basis">依据：分母不能为 0，所以 b、d 都不为 0。</div></div></div>
    <div class="sim-step"><span class="sn">2</span><div><b>两边同乘 bd</b><p>(a/b)·bd＝(c/d)·bd，约分得 ad＝bc。</p><div class="basis">依据：等式两边同乘同一个不为 0 的数，等式仍成立。</div></div></div>
    <div class="sim-step"><span class="sn">3</span><div><b>反过来</b><p>若 ad＝bc，且 b、d≠0，两边同除 bd，得 a/b＝c/d。</p><div class="basis">依据：等式两边同除同一个不为 0 的数，等式仍成立。</div></div></div>
  </div>
  <div class="ctrl" style="margin-top:10px"><button class="btn" id="propNext" type="button">下一步</button><span class="hint" id="propCount">第 1 / 3 步</span></div>
  <div class="conclusion">例：2/3＝4/6，交叉相乘得 2×6＝3×4＝12。反过来 2×6＝3×4，也能得到 2/3＝4/6。</div>
</section>
"""

SECTION_05 = r"""
<section id="s5">
  <div class="sec-head"><span class="sec-no">05</span><h2>黄金分割：AC²＝AB·BC</h2></div>
  <p class="sec-sub">点 C 把线段 AB 分成两段，若 AC²＝AB·BC，C 就是黄金分割点。取 AB＝10，算一算。</p>
  <div class="stage sim-stage"><svg id="goldStage" viewBox="0 0 680 260" role="img" aria-label="线段 AB 上的黄金分割点 C"></svg></div>
  <div class="sim-keyrow">
    <div class="sim-key"><small>AB</small><b>10</b></div>
    <div class="sim-key"><small>AC</small><b>5(√5−1)</b></div>
    <div class="sim-key"><small>BC</small><b>15−5√5</b></div>
  </div>
  <p class="note">验证：AC²＝[5(√5−1)]²＝25(6−2√5)＝150−50√5；AB·BC＝10(15−5√5)＝150−50√5。两边相等，所以 AC²＝AB·BC。</p>
  <p class="note">黄金比 AC/AB＝(√5−1)/2；同时 BC/AC 也等于 (√5−1)/2，长段比全段、短段比长段，比值相同。</p>
</section>
"""

GOAL = "先认相似多边形，再理成比例线段与比例性质，最后用 AB＝10 验证黄金分割。对应课本 p18–24。"

SUMMARY = r"""
<section id="s6">
  <div class="sec-head"><span class="sec-no">06</span><h2>小结：三条硬规矩</h2></div>
  <div class="sim-grid">
    <div class="sim-card"><h3>相似多边形</h3><p>对应角相等，对应边成比例，两个条件同时满足才算相似；相似比就是对应边的比。</p></div>
    <div class="sim-card"><h3>成比例线段</h3><p>a/b＝c/d 与 ad＝bc 等价；判断时先统一单位，再交叉相乘。</p></div>
    <div class="sim-card"><h3>黄金分割</h3><p>AC²＝AB·BC 时，AC/AB＝(√5−1)/2；长段比全段等于短段比长段。</p></div>
  </div>
  <div class="sim-tip">易错：只看到「角都是 90°」就判相似。矩形 4×2 与 6×2 角都相等，但 4/6 与 2/2 不相等，所以不相似。</div>
</section>
"""

TEACH = r"""
<div class="teach-only">
  <h3>教师备注</h3>
  <p>先让学生拖 k，只说现象：角没变、边都乘 k。再把「角等」与「边成比例」拆成两个检查项，用两组图形制造冲突，逼出「两个条件缺一不可」。</p>
  <p>长春落点：2023 年第 12 题以位似图形直接求周长比；2025 年第 7 题用折纸考平行线分线段成比例；2021、2024 的几何探究都把相似作为求线段比的工具。本页先把相似的定义与比例性质打牢，后面 31.2 才立得住。</p>
</div>
"""

QUIZ = [
    ("两个相似多边形的相似比是 2，则它们的对应边之比是（　）", ["1/2", "2", "4", "不能确定"], 1,
     "相似比就是对应边的比，所以对应边之比为 2。"),
    ("下列各组图形中，不一定相似的是（　）", ["两个正方形", "两个等边三角形", "两个矩形", "两个等腰直角三角形"], 2,
     "两个矩形的角都相等，但长与宽的比不一定相同，所以不一定相似；其余三组边都成比例。"),
    ("已知 a/b＝c/d，下列一定成立的是（　）", ["ab＝cd", "ad＝bc", "ac＝bd", "a＋b＝c＋d"], 1,
     "比例的基本性质：两边同乘 bd，得 ad＝bc。"),
    ("点 C 是线段 AB 的黄金分割点，且 AC＞BC，则 AC/AB 等于（　）", ["(√5−1)/2", "1/2", "(√5＋1)/2", "2"], 0,
     "黄金比为 (√5−1)/2；AC 是较长的一段。"),
    ("矩形 4×2 与矩形 6×3 是否相似（　）", ["相似，比为 2/3", "相似，比为 3/2", "不相似，角不相等", "不相似，边不成比例"], 0,
     "4/6＝2/3，2/3 也等于 2/3，四边对应成比例且角都是 90°，所以相似。"),
]

BODY = r"""
<div class="wrap">
  <header class="hero">
    <div class="eyebrow">相似 · 2024 人教版 · 九下第 31 章</div>
    <h1>图形的相似</h1>
    <p class="lead">五屏：<b>形状相同</b>、<b>相似多边形</b>、<b>成比例线段</b>、<b>比例性质</b>、<b>黄金分割</b>。</p>
    <div class="chips"><span class="chip">对应角相等</span><span class="chip">对应边成比例</span><span class="chip">ad＝bc</span><span class="chip">黄金比</span><span class="chip">5 题检测</span><span class="chip">单文件 · 断网可用</span></div>
    <div class="goal">先认相似多边形，再理成比例线段与比例性质，最后用 AB＝10 验证黄金分割。对应课本 p18–24。</div>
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
  var scaleStage = document.getElementById("scaleStage");
  var scaleK = document.getElementById("scaleK");

  function drawScale(k) {
    scaleStage.innerHTML = "";
    var g = S.el("g", {}, scaleStage);
    var A0 = [60, 360], B0 = [180, 360], C0 = [60, 270];
    var A = A0, B = [60 + 120 * k, 360], C = [60, 360 - 90 * k];
    S.tri(g, [A0, B0, C0], "sim-tri--soft");
    S.right(g, A0, B0, C0, 16);
    S.txt(g, 44, 360, "A", "sim-vertex", "end");
    S.txt(g, 52, 264, "C", "sim-vertex", "end");
    S.side(g, A0, B0, "4", "sim-side--big", -16);
    S.side(g, A0, C0, "3", "sim-side--big", 14);
    S.side(g, B0, C0, "5", "sim-side--big", -14);
    S.tri(g, [A, B, C], "sim-tri--ghost");
    if (k > 1) {
      S.txt(g, B[0] + 16, 382, "B′", "sim-vertex", "start");
      S.txt(g, C[0] - 14, C[1] - 6, "C′", "sim-vertex", "end");
      S.side(g, A, B, String(4 * k), "sim-side sim-side--alt", -16);
      S.txt(g, 46, 360 - 68 * k, String(3 * k), "sim-side sim-side--alt", "end");
      S.side(g, B, C, String(5 * k), "sim-side sim-side--alt", 16);
    }
    S.txt(g, 640, 404, "形状不变，只改大小", "sim-arc-txt", "end");
    document.getElementById("scaleKVal").textContent = "k＝" + k;
    document.getElementById("scaleNote").textContent =
      "AB＝4 → A′B′＝" + (4 * k) + "；AC＝3 → A′C′＝" + (3 * k) +
      "；BC＝5 → B′C′＝" + (5 * k) + "。三个角的大小都没有变（含 90° 的角），对应角相等；" +
      (k === 1 ? "k＝1 时两图完全重合，全等也是相似。" : "三边同时乘 " + k + "，对应边成比例。");
  }
  scaleK.addEventListener("input", function () { drawScale(Number(scaleK.value)); });
  drawScale(2);

  var pairStage = document.getElementById("pairStage");
  function rect(g, x, y, w, h, cls) {
    return S.el("rect", { x: x, y: y, width: w, height: h, rx: 2, class: cls }, g);
  }
  function drawPair(mode) {
    pairStage.innerHTML = "";
    var g = S.el("g", {}, pairStage);
    if (mode === "square") {
      rect(g, 90, 110, 80, 80, "sim-tri--soft");
      rect(g, 300, 30, 160, 160, "sim-tri--ghost");
      S.side(g, [90, 190], [170, 190], "4", "sim-side--big", 16);
      S.side(g, [170, 110], [170, 190], "4", "sim-side--big", 14);
      S.side(g, [300, 190], [460, 190], "8", "sim-side--big", 16);
      S.side(g, [460, 30], [460, 190], "8", "sim-side--big", 14);
      document.getElementById("pairAngle").textContent = "四个角都是 90°";
      document.getElementById("pairSide").textContent = "4/8＝4/8＝4/8＝4/8";
      setFlag("pairAngleFlag", true, "相等");
      setFlag("pairSideFlag", true, "成比例");
      document.getElementById("pairNote").textContent = "两个条件都满足，所以正方形 4 与正方形 8 相似，相似比 1/2。";
    } else {
      rect(g, 70, 130, 120, 60, "sim-tri--soft");
      rect(g, 300, 130, 180, 60, "sim-tri--ghost");
      S.side(g, [70, 190], [190, 190], "4", "sim-side--big", 16);
      S.side(g, [190, 130], [190, 190], "2", "sim-side--big", 14);
      S.side(g, [300, 190], [480, 190], "6", "sim-side--big", 16);
      S.side(g, [480, 130], [480, 190], "2", "sim-side--big", 14);
      document.getElementById("pairAngle").textContent = "四个角都是 90°";
      document.getElementById("pairSide").textContent = "4/6＝2/3，2/2＝1";
      setFlag("pairAngleFlag", true, "相等");
      setFlag("pairSideFlag", false, "不成比例");
      document.getElementById("pairNote").textContent = "角都相等，但 4/6 与 2/2 不相等，对应边不成比例，所以这两个矩形不相似。";
    }
  }
  function setFlag(id, ok, text) {
    var n = document.getElementById(id);
    n.textContent = text;
    n.className = "sim-flag " + (ok ? "sim-flag--ok" : "sim-flag--bad");
  }
  document.getElementById("pairChoices").addEventListener("click", function (e) {
    var b = e.target.closest("button[data-pair]");
    if (!b) return;
    Array.prototype.forEach.call(this.querySelectorAll("button"), function (n) { n.classList.remove("is-on"); });
    b.classList.add("is-on");
    drawPair(b.getAttribute("data-pair"));
  });
  drawPair("square");

  var segStage = document.getElementById("segStage");
  var segData = { "236": [2, 3, 4, 6], "235": [2, 3, 4, 5] };
  function drawSeg(mode) {
    segStage.innerHTML = "";
    var g = S.el("g", {}, segStage), d = segData[mode], u = 46, i, y, x2;
    ["a", "b", "c", "d"].forEach(function (name, j) {
      y = 50 + j * 56;
      x2 = 70 + d[j] * u;
      S.seg(g, [70, y], [x2, y], "sim-seg--brand");
      S.dot(g, 70, y, "sim-dot");
      S.dot(g, x2, y, "sim-dot--alt");
      S.txt(g, 54, y + 4, name, "sim-vertex");
      S.txt(g, x2 + 22, y + 4, String(d[j]), "sim-side--big");
    });
    document.getElementById("segAB").textContent = d[0] + "/" + d[1];
    document.getElementById("segCD").textContent = d[2] + "/" + d[3];
    document.getElementById("segCross").textContent = (d[0] * d[3]) + " 与 " + (d[1] * d[2]);
    if (mode === "236") {
      document.getElementById("segNote").textContent = "a/b＝2/3，c/d＝4/6＝2/3，比值相等；ad＝2×6＝12，bc＝3×4＝12，交叉积也相等。所以 a、b、c、d 是成比例线段。";
    } else {
      document.getElementById("segNote").textContent = "a/b＝2/3，c/d＝4/5，比值不相等；ad＝2×5＝10，bc＝3×4＝12，交叉积不相等。所以这四条线段不成比例。";
    }
  }
  document.getElementById("segChoices").addEventListener("click", function (e) {
    var b = e.target.closest("button[data-seg]");
    if (!b) return;
    Array.prototype.forEach.call(this.querySelectorAll("button"), function (n) { n.classList.remove("is-on"); });
    b.classList.add("is-on");
    drawSeg(b.getAttribute("data-seg"));
  });
  drawSeg("236");

  S.steps("propSteps", "propNext", "propCount");

  var goldStage = document.getElementById("goldStage");
  (function drawGold() {
    var g = S.el("g", {}, goldStage);
    var A = [120, 170], B = [520, 170], C = [120 + 400 * (Math.sqrt(5) - 1) / 2, 170];
    S.seg(g, A, B, "sim-seg--brand");
    S.dot(g, A[0], A[1], "sim-dot");
    S.dot(g, B[0], B[1], "sim-dot");
    S.dot(g, C[0], C[1], "sim-dot--soft", 6);
    S.txt(g, A[0], A[1] + 26, "A", "sim-vertex");
    S.txt(g, B[0], B[1] + 26, "B", "sim-vertex");
    S.txt(g, C[0], C[1] + 26, "C", "sim-vertex");
    S.side(g, A, C, "AC", "sim-side--big", -22);
    S.side(g, C, B, "BC", "sim-side--big", -22);
    S.seg(g, [C[0], C[1] - 18], [C[0], C[1] + 18], "sim-height");
    S.txt(g, (A[0] + B[0]) / 2, 218, "AB＝10", "sim-arc-txt");
    S.txt(g, 120, 60, "长段 AC 与全段 AB 的比是黄金比 (√5−1)/2", "sim-side--big", "start");
  })();
})();
"""
