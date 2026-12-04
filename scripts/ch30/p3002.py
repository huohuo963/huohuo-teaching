# -*- coding: utf-8 -*-
TITLE = "反比例函数的图象和性质"
SUBTITLE = "拖 k 看象限，守住「每个分支内」的增减性，再拖点验证 |k| 的面积。"

SECTION_01 = r"""
<section id="s1">
  <div class="sec-head"><span class="sec-no">01</span><h2>k 的符号决定象限</h2></div>
  <div class="sect-goal"><b>这一屏要解决</b>拖动 k，观察双曲线的两支落在哪些象限；k 不能为 0，滑到 0 会自动吸附到 1。</div>
  <div class="inv-card">
    <div class="inv-wrap"><svg id="kStage" viewBox="0 0 460 460" role="img" aria-label="反比例函数 y 等于 k 除以 x 的两支曲线"></svg></div>
    <p class="scrollhint">手机上可左右滑动查看完整图象。</p>
    <div class="inv-slider">
      <span class="mini">k</span>
      <input id="kSlider" type="range" min="-6" max="6" step="1" value="6" aria-label="拖动 k 的值">
      <span class="k-badge" id="kBadge">k＝6</span>
    </div>
    <p class="inv-note" id="kNote">k＝6＞0：图象在第一、三象限；在每一个分支内，y 随 x 增大而减小。</p>
  </div>
</section>
"""

SECTION_02 = r"""
<section id="s2">
  <div class="sec-head"><span class="sec-no">02</span><h2>增减性：先限定「同一分支」</h2></div>
  <div class="sect-goal"><b>这一屏要解决</b>「y 随 x 增大而减小」只在每个分支内成立；跨分支比较，结论会反过来。</div>
  <div class="inv-card">
    <div class="inv-choice" id="branchChoices">
      <button class="opt" data-mode="same">同一支：x＝2，3</button>
      <button class="opt" data-mode="cross">跨分支：x＝-2，1</button>
    </div>
    <div class="inv-table-wrap" style="margin-top:10px">
      <table class="inv-table" id="branchTable">
        <thead><tr><th>点</th><th>x</th><th>y＝6/x</th></tr></thead>
        <tbody></tbody>
      </table>
    </div>
    <p class="inv-note" id="branchNote">先选一组点。</p>
    <div class="inv-warn">k＞0 时，只有「在每一个分支内」才是 y 随 x 增大而减小；不能把两支连起来说「x 越大 y 越小」。</div>
  </div>
</section>
"""

SECTION_03 = r"""
<section id="s3">
  <div class="sec-head"><span class="sec-no">03</span><h2>|k| 的几何意义：拖点验证</h2></div>
  <div class="sect-goal"><b>这一屏要解决</b>点 P 在 y＝6/x 上，矩形面积恒为 6，三角形面积恒为 3；拖动 P，数值不变。</div>
  <div class="inv-card">
    <div class="inv-wrap"><svg id="areaStage" viewBox="0 0 440 400" role="img" aria-label="反比例函数上一点与两轴围成的矩形和三角形"></svg></div>
    <p class="scrollhint">手机上可左右滑动查看完整图象。</p>
    <div class="inv-choice" id="areaChoices" style="margin-top:8px">
      <button class="opt" data-x="1">x＝1</button>
      <button class="opt" data-x="2">x＝2</button>
      <button class="opt" data-x="3">x＝3</button>
      <button class="opt" data-x="6">x＝6</button>
    </div>
    <p class="inv-note" id="areaNote">P(2,3)：矩形面积＝2×3＝6，三角形面积＝6÷2＝3。</p>
    <div class="inv-warn">矩形面积＝|x·y|＝|k|；以原点、P、P 在 x 轴上的垂足为顶点的三角形面积＝|k|/2。拖动 P 时两个面积都不变。</div>
  </div>
</section>
"""

SECTION_04 = r"""
<section id="s4">
  <div class="sec-head"><span class="sec-no">04</span><h2>与一次函数交点：联立、对称</h2></div>
  <div class="sect-goal"><b>这一屏要解决</b>y＝12/x 与 y＝3x 的交点怎么求；为什么两个交点关于原点对称。</div>
  <div class="inv-grid">
    <div class="inv-card">
      <div class="inv-wrap"><svg id="crossStage" viewBox="0 0 440 440" role="img" aria-label="反比例函数与正比例函数的两个交点"></svg></div>
      <p class="scrollhint">手机上可左右滑动查看完整图象。</p>
    </div>
    <div class="inv-card">
      __STEPS__
      <div class="ctrl" style="margin-top:10px"><button class="btn" id="crossStepNext" type="button">下一步</button><span class="hint" id="crossStepCount">第 1 / 4 步</span></div>
      <p class="inv-note" id="crossNote">先联立，再回代；最后观察两个交点坐标之间有什么关系。</p>
    </div>
  </div>
</section>
"""

STEPS = r"""
<div class="qsteps" id="crossSteps" data-qsteps>
  <div class="qstep is-on"><span class="qn">1</span><div><b>联立</b><p>把两个解析式写成方程组：<code>y＝12/x，y＝3x</code>。</p><div class="basis">依据：交点同时满足两个函数解析式。</div></div></div>
  <div class="qstep"><span class="qn">2</span><div><b>消去 y</b><p>3x＝12/x；两边同乘 x（x≠0），得 3x²＝12。</p><div class="basis">依据：x 是横坐标，反比例函数要求 x≠0，所以可以乘 x。</div></div></div>
  <div class="qstep"><span class="qn">3</span><div><b>解 x</b><p>x²＝4，所以 x＝2 或 x＝-2。</p><div class="basis">依据：平方根有两个；不要只留正根。</div></div></div>
  <div class="qstep"><span class="qn">4</span><div><b>回代求 y</b><p>x＝2 时 y＝6；x＝-2 时 y＝-6。交点为 (2,6)、(-2,-6)。</p><div class="basis">依据：交点在直线 y＝3x 上，回代最快；两点关于原点对称。</div></div></div>
</div>
"""

GOAL = "拖 k 看象限，守分支内增减，拖点验 |k| 面积，再联立求交点。对应课本 p6–12。"

SECTION_04 = SECTION_04.replace("__STEPS__", STEPS)

SUMMARY = r"""
<section id="s5">
  <div class="sec-head"><span class="sec-no">05</span><h2>小结：三条硬规矩</h2></div>
  <div class="inv-grid">
    <div class="inv-card"><h3>象限</h3><p>k＞0：第一、三象限；k＜0：第二、四象限。图象与两轴无交点。</p></div>
    <div class="inv-card"><h3>增减</h3><p>k＞0 时，在每个分支内 y 随 x 增大而减小；k＜0 时，在每个分支内 y 随 x 增大而增大。</p></div>
    <div class="inv-card"><h3>面积</h3><p>矩形面积 |k|；三角形面积 |k|/2。面积与点的位置无关。</p></div>
    <div class="inv-card"><h3>交点</h3><p>与过原点的直线联立，两个交点关于原点对称；解方程时不要漏负根。</p></div>
  </div>
  <div class="inv-warn">最容易错的一句话：把「每个分支内」漏掉，直接说「k＞0 时 y 随 x 增大而减小」。跨分支反例：x＝-2 时 y＝-3，x＝1 时 y＝6。</div>
</section>
"""

TEACH = r"""
<div class="teach-only">
  <h3>教师备注</h3>
  <p>先让学生拖 k 说出象限变化，再把 k 固定在 6，用「同一支/跨分支」两组点制造冲突，逼出「在每个分支内」这个限定语。面积区让学生自己拖到 1、2、3、6，看到乘积始终是 6。</p>
  <p>长春落点：2023 年长春卷以两圆与坐标轴相切、AB＝3√2 求 k＝4，考 k 的几何意义；2022 年考旋转后点仍在图象上。本页先把「k 的几何意义」与「交点对称」打透，综合题只做方法迁移。</p>
</div>
"""

QUIZ = [
    ("反比例函数 y＝-3/x 的图象在（　）", ["第一、三象限", "第二、四象限", "第一、二象限", "第三、四象限"], 1,
     "k＝-3＜0，图象在第二、四象限。"),
    ("k＞0 时，反比例函数 y＝k/x 在每一个分支内（　）", ["y 随 x 增大而增大", "y 随 x 增大而减小", "y 不变", "无法判断"], 1,
     "k＞0 时，在每个分支内 y 随 x 增大而减小；注意限定「同一分支」。"),
    ("y＝6/x 上两点：x＝-3 时 y＝-2，x＝1 时 y＝6。比较这两点，x 增大时 y（　）", ["增大", "减小", "不变", "先增后减"], 0,
     "这是跨分支比较：-3＜1，但 -2＜6，y 反而增大；所以不能跨分支套用「y 随 x 增大而减小」。"),
    ("点 P 在 y＝6/x 上，过 P 作两轴垂线围成矩形，面积为（　）", ["3", "6", "12", "不能确定"], 1,
     "矩形面积＝|x·y|＝|k|＝6，与 P 的位置无关。"),
    ("y＝12/x 与 y＝3x 的交点是（　）", ["(2,6) 和 (-2,-6)", "(2,6) 和 (-3,-4)", "(3,4) 和 (-3,-4)", "(6,2) 和 (-6,-2)"], 0,
     "联立 3x＝12/x，得 x²＝4，x＝±2；回代 y＝3x 得 (2,6)、(-2,-6)。"),
]

BODY = r"""
<div class="wrap">
  <header class="hero">
    <div class="eyebrow">反比例函数 · 2024 人教版 · 九下第 30 章</div>
    <h1>反比例函数的图象和性质</h1>
    <p class="lead">四屏：<b>k 定象限</b>、<b>分支内增减</b>、<b>|k| 的面积</b>、<b>与一次函数的交点</b>。曲线按 y＝k/x 平滑绘制，不是折线。</p>
    <div class="chips"><span class="chip">k 与象限</span><span class="chip">分支内增减</span><span class="chip">|k| 面积</span><span class="chip">交点对称</span><span class="chip">5 题检测</span><span class="chip">单文件 · 断网可用</span></div>
    <div class="goal">拖 k 看象限，守分支内增减，拖点验 |k| 面积，再联立求交点。对应课本 p6–12。</div>
  </header>
  __SECTIONS__
  <section id="s5"><div class="sec-head"><span class="sec-no">05</span><h2>小结：三条硬规矩</h2></div>
    <div class="inv-grid">
      <div class="inv-card"><h3>象限</h3><p>k＞0：第一、三象限；k＜0：第二、四象限。图象与两轴无交点。</p></div>
      <div class="inv-card"><h3>增减</h3><p>k＞0 时，在每个分支内 y 随 x 增大而减小；k＜0 时，在每个分支内 y 随 x 增大而增大。</p></div>
      <div class="inv-card"><h3>面积</h3><p>矩形面积 |k|；三角形面积 |k|/2。面积与点的位置无关。</p></div>
      <div class="inv-card"><h3>交点</h3><p>与过原点的直线联立，两个交点关于原点对称；解方程时不要漏负根。</p></div>
    </div>
    <div class="inv-warn">最容易错的一句话：把「每个分支内」漏掉，直接说「k＞0 时 y 随 x 增大而减小」。跨分支反例：x＝-2 时 y＝-3，x＝1 时 y＝6。</div>
  </section>
  __TEACH__
  __SUMMARY__
  __QUIZ__
  __FOOT__
</div>
__SCRIPT__
"""

SCRIPT = r"""
(function () {
  var C = window.C6, INV = window.INV;
  var NS = "http://www.w3.org/2000/svg";
  var KX = 230, KY = 220, KU = 23.75, KMIN = -8, KMAX = 8;
  function px(x) { return KX + x * KU; }
  function py(y) { return KY - y * KU; }

  function grid(g, xmin, xmax, ymin, ymax, sx, sy, step) {
    for (var v = xmin; v <= xmax + 0.001; v += step) {
      if (Math.abs(v) < 0.001) continue;
      INV.el("line", { x1: sx(v), y1: sy(ymin), x2: sx(v), y2: sy(ymax), class: "graph-grid" }, g);
    }
    for (var w = ymin; w <= ymax + 0.001; w += step) {
      if (Math.abs(w) < 0.001) continue;
      INV.el("line", { x1: sx(xmin), y1: sy(w), x2: sx(xmax), y2: sy(w), class: "graph-grid" }, g);
    }
    INV.el("line", { x1: sx(xmin), y1: sy(0), x2: sx(xmax), y2: sy(0), class: "graph-axis" }, g);
    INV.el("line", { x1: sx(0), y1: sy(ymin), x2: sx(0), y2: sy(ymax), class: "graph-axis" }, g);
  }

  var stage = document.getElementById("kStage");
  function renderK(k) {
    stage.innerHTML = "";
    var g = INV.el("g", {}, stage);
    grid(g, KMIN, KMAX, KMIN, KMAX, px, py, 2);
    [-8, -4, -2, 2, 4, 8].forEach(function (t) {
      INV.label(g, px(t), py(0) + 16, String(t), "graph-tick");
      INV.label(g, px(0) - 10, py(t) + 4, String(t), "graph-tick");
    });
    INV.label(g, px(0) + 10, py(0) + 16, "O", "graph-label");
    var defs = INV.el("defs", {}, stage);
    var cp = INV.el("clipPath", { id: "kClip" }, defs);
    INV.el("rect", { x: px(-8), y: py(8), width: px(8) - px(-8), height: py(-8) - py(8) }, cp);
    var gp = INV.el("g", { "clip-path": "url(#kClip)" }, g);
    var d1 = INV.hyperbola(k, 1, 8, 8, 240, px, py, 0.8);
    var d2 = INV.hyperbola(k, -1, 8, 8, 240, px, py, 0.8);
    INV.el("path", { d: d1, class: "graph-curve" }, gp);
    INV.el("path", { d: d2, class: "graph-curve" }, gp);
    INV.el("circle", { cx: px(0), cy: py(0), r: 2.6, class: "graph-point" }, g);
    document.getElementById("kBadge").textContent = "k＝" + k;
    document.getElementById("kNote").textContent = k > 0
      ? "k＝" + k + "＞0：图象在第一、三象限；在每一个分支内，y 随 x 增大而减小。"
      : "k＝" + k + "＜0：图象在第二、四象限；在每一个分支内，y 随 x 增大而增大。";
  }

  var slider = document.getElementById("kSlider");
  slider.addEventListener("input", function () {
    var k = Number(slider.value);
    if (k === 0) { k = 1; slider.value = "1"; }
    renderK(k);
  });
  renderK(6);

  var branchData = {
    same: { rows: [[2, 3], [3, 2]], note: "同一支：x 从 2 增到 3，y 从 3 减到 2，y 随 x 增大而减小。" },
    cross: { rows: [[-2, -3], [1, 6]], note: "跨分支：x 从 -2 增到 1，y 从 -3 增到 6，反而增大；所以不能跨分支比较。" }
  };
  function renderBranch(mode) {
    var d = branchData[mode], tb = document.querySelector("#branchTable tbody");
    tb.innerHTML = "";
    d.rows.forEach(function (r, i) {
      var tr = document.createElement("tr");
      tr.innerHTML = "<td>P" + (i + 1) + "</td><td>" + r[0] + "</td><td>" + r[1] + "</td>";
      tb.appendChild(tr);
    });
    document.getElementById("branchNote").textContent = d.note;
  }
  document.getElementById("branchChoices").addEventListener("click", function (e) {
    var b = e.target.closest("button[data-mode]");
    if (!b) return;
    Array.prototype.forEach.call(this.querySelectorAll("button"), function (n) { n.classList.remove("is-pick"); });
    b.classList.add("is-pick");
    renderBranch(b.getAttribute("data-mode"));
  });
  renderBranch("same");

  var AX = 60, AY = 360, AU = 42, AVIEW = 440;
  function apx(x) { return AX + x * AU; }
  function apy(y) { return AY - y * AU; }
  var areaStage = document.getElementById("areaStage");
  var allowed = [1, 2, 3, 6];
  var areaX = 2, dragging = false;

  function renderArea(x) {
    areaX = x;
    var y = 6 / x;
    areaStage.innerHTML = "";
    var g = INV.el("g", {}, areaStage);
    grid(g, 0, 8, 0, 8, apx, apy, 1);
    [2, 4, 6, 8].forEach(function (t) {
      INV.label(g, apx(t), AY + 16, String(t), "graph-tick");
      INV.label(g, AX - 10, apy(t) + 4, String(t), "graph-tick");
    });
    var curve = INV.hyperbola(6, 1, 8, 8, 240, apx, apy, 0.8);
    var defs = INV.el("defs", {}, areaStage);
    var acp = INV.el("clipPath", { id: "areaClip" }, defs);
    INV.el("rect", { x: AX, y: apy(8), width: apx(8) - AX, height: AY - apy(8) }, acp);
    var ag = INV.el("g", { "clip-path": "url(#areaClip)" }, g);
    INV.el("path", { d: curve, class: "graph-curve" }, ag);
    var px0 = apx(x), py0 = apy(y);
    INV.el("rect", { x: AX, y: py0, width: px0 - AX, height: AY - py0, class: "area-rect" }, g);
    INV.el("polygon", { points: AX + "," + AY + " " + px0 + "," + py0 + " " + px0 + "," + AY, class: "area-tri" }, g);
    INV.el("line", { x1: px0, y1: py0, x2: px0, y2: AY, class: "area-dash" }, g);
    INV.el("line", { x1: AX, y1: py0, x2: px0, y2: py0, class: "area-dash" }, g);
    INV.el("circle", { cx: px0, cy: py0, r: 6, class: "graph-point", id: "areaP" }, g);
    INV.label(g, (AX + px0) / 2, (py0 + AY) / 2, "S＝6", "area-chip");
    INV.label(g, px0 + 8, (py0 + AY) / 2 + 4, "S△＝3", "area-chip sub");
    INV.label(g, px0 + 8, py0 - 9, "P(" + x + "," + y + ")", "graph-label");
    document.getElementById("areaNote").textContent = "P(" + x + "," + y + ")：矩形面积＝" + x + "×" + y + "＝6，三角形面积＝6÷2＝3。";
  }
  function chooseX(pxv) {
    var x = (pxv - AX) / AU;
    var best = allowed[0];
    allowed.forEach(function (a) { if (Math.abs(a - x) < Math.abs(best - x)) best = a; });
    return best;
  }
  function localX(e) {
    var r = areaStage.getBoundingClientRect();
    return (e.clientX - r.left) / r.width * AVIEW;
  }
  areaStage.addEventListener("pointerdown", function (e) {
    var target = e.target;
    if (target && target.id === "areaP") {
      dragging = true;
      try { areaStage.setPointerCapture(e.pointerId); } catch (err) {}
      e.preventDefault();
    }
  });
  areaStage.addEventListener("pointermove", function (e) {
    if (!dragging) return;
    renderArea(chooseX(localX(e)));
    e.preventDefault();
  });
  areaStage.addEventListener("pointerup", function (e) {
    if (!dragging) return;
    dragging = false;
    try { areaStage.releasePointerCapture(e.pointerId); } catch (err) {}
  });
  areaStage.addEventListener("pointercancel", function () { dragging = false; });
  document.getElementById("areaChoices").addEventListener("click", function (e) {
    var b = e.target.closest("button[data-x]");
    if (!b) return;
    Array.prototype.forEach.call(this.querySelectorAll("button"), function (n) { n.classList.remove("is-pick"); });
    b.classList.add("is-pick");
    renderArea(Number(b.getAttribute("data-x")));
  });
  renderArea(2);

  var CX = 220, CY = 220, CU = 30;
  function cpx(x) { return CX + x * CU; }
  function cpy(y) { return CY - y * CU; }
  var cross = document.getElementById("crossStage");
  (function renderCross() {
    var g = INV.el("g", {}, cross);
    grid(g, -6, 6, -6, 6, cpx, cpy, 2);
    [-6, -4, -2, 2, 4, 6].forEach(function (t) {
      INV.label(g, cpx(t), cpy(0) + 16, String(t), "graph-tick");
      INV.label(g, cpx(0) - 10, cpy(t) + 4, String(t), "graph-tick");
    });
    INV.label(g, cpx(0) + 10, cpy(0) + 16, "O", "graph-label");
    var defs = INV.el("defs", {}, cross);
    var cp = INV.el("clipPath", { id: "crossClip" }, defs);
    INV.el("rect", { x: cpx(-6), y: cpy(6), width: cpx(6) - cpx(-6), height: cpy(-6) - cpy(6) }, cp);
    var gp = INV.el("g", { "clip-path": "url(#crossClip)" }, g);
    INV.el("path", { d: INV.hyperbola(12, 1, 6, 6, 240, cpx, cpy, 0.6), class: "graph-curve" }, gp);
    INV.el("path", { d: INV.hyperbola(12, -1, 6, 6, 240, cpx, cpy, 0.6), class: "graph-curve" }, gp);
    INV.el("path", { d: "M" + cpx(-6) + " " + cpy(-18) + "L" + cpx(6) + " " + cpy(18), class: "graph-line" }, g);
    [[2, 6], [-2, -6]].forEach(function (p) {
      INV.el("circle", { cx: cpx(p[0]), cy: cpy(p[1]), r: 6, class: "graph-point" }, g);
    });
    INV.label(g, cpx(2) + 12, cpy(6) + 16, "(2,6)", "graph-label");
    INV.label(g, cpx(-2) - 16, cpy(-6) - 24, "(-2,-6)", "graph-label end");
  })();

  INV.steps("crossSteps", "crossStepNext", "crossStepCount");
})();
"""
