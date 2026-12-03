# -*- coding: utf-8 -*-
"""26.3 二次函数与一元二次方程：交点个数与判别式、图象法解方程、图象法解不等式。"""

from _base import quiz_block, mis_block
from _func import FUNC_CSS, FUNC_JS
from _eq25 import EQ_CSS, EQ_JS
from _parab import PARAB_CSS, PARAB_JS

TITLE = "二次函数与一元二次方程"
SUBTITLE = "抛物线与 x 轴交点的横坐标，就是对应一元二次方程的根；交点个数由判别式 Δ 决定。"
GOAL = "先对照 Δ＞0、Δ＝0、Δ＜0 三种情况看交点个数，再用图象法解 x²−2x−3＝0，最后用图象读出不等式 x²−2x−3＞0 与 ＜0 的解集。对应课本 p46–50。"

EXTRA_CSS = FUNC_CSS + EQ_CSS + PARAB_CSS

_QUIZ = [
    {
        "stem": "抛物线 y＝x²−3x＋2 与 x 轴的交点个数是（　）",
        "opts": [("2 个", True), ("1 个", False), ("0 个", False), ("无法确定", False)],
        "fb": "Δ＝(−3)²−4×1×2＝9−8＝1＞0，所以与 x 轴有两个交点，横坐标是 1 和 2。",
    },
    {
        "stem": "方程 x²−4x＋4＝0 的根与抛物线 y＝x²−4x＋4 的关系是（　）",
        "opts": [("一个交点，根是 x＝2", True), ("两个交点，根是 0 和 4", False), ("没有交点", False), ("两个交点，根是 2 和 2", False)],
        "fb": "Δ＝16−16＝0，抛物线与 x 轴只有一个交点 (2,0)，方程有两个相等的实数根 x₁＝x₂＝2。",
    },
    {
        "stem": "抛物线 y＝x²＋2x＋3 与 x 轴的交点情况是（　）",
        "opts": [("没有交点", True), ("两个交点", False), ("一个交点", False), ("交于原点", False)],
        "fb": "Δ＝2²−4×1×3＝4−12＝−8＜0，所以抛物线与 x 轴没有交点。",
    },
    {
        "stem": "抛物线 y＝x²−2x−3 与 x 轴交点的坐标是（　）",
        "opts": [("(−1,0) 和 (3,0)", True), ("(1,0) 和 (−3,0)", False), ("(0,−1) 和 (0,3)", False), ("(1,0) 和 (3,0)", False)],
        "fb": "令 y＝0，x²−2x−3＝0，因式分解得 (x＋1)(x−3)＝0，所以 x＝−1 或 3，交点为 (−1,0)、(3,0)。",
    },
    {
        "stem": "不等式 x²−2x−3＞0 的解集是（　）",
        "opts": [("x＜−1 或 x＞3", True), ("−1＜x＜3", False), ("x＜−3 或 x＞1", False), ("全体实数", False)],
        "fb": "抛物线 y＝x²−2x−3 开口向上，与 x 轴交于 −1 和 3；图象在 x 轴上方对应 x＜−1 或 x＞3。",
    },
]

SECTIONS = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>交点个数与判别式 Δ</h2></div>
    <p class="sec-sub">点按钮切换三种情况，观察抛物线与 x 轴的交点个数怎样随 Δ 的符号变化。</p>
    <div class="card">
      <div class="parab-stage"><svg id="dStage" viewBox="0 0 680 440" role="img" aria-label="抛物线与 x 轴交点三种情况"></svg></div>
      <div class="qpick" id="dPick">
        <button type="button" data-case="pos" class="is-on">Δ＞0：y＝x²−4x＋3</button>
        <button type="button" data-case="zero">Δ＝0：y＝x²−4x＋4</button>
        <button type="button" data-case="neg">Δ＜0：y＝x²−4x＋5</button>
      </div>
      <div class="readout" id="dReadout"></div>
      <table class="sign-table">
        <tr><th>判别式</th><th>方程的根</th><th>抛物线与 x 轴</th></tr>
        <tr id="rowPos"><td>Δ＞0</td><td>两个不相等实根</td><td>两个交点</td></tr>
        <tr id="rowZero"><td>Δ＝0</td><td>两个相等实根</td><td>一个交点</td></tr>
        <tr id="rowNeg"><td>Δ＜0</td><td>没有实数根</td><td>没有交点</td></tr>
      </table>
      <p class="domain-note"><b>对应：</b>交点横坐标就是方程的根；交点纵坐标一定是 0。</p>
    </div>
  </section>

  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>图象法解方程：x²−2x−3＝0</h2></div>
    <p class="sec-sub">点「下一步」，从抛物线与 x 轴的交点直接读出方程的解。</p>
    <div class="card">
      <div class="parab-stage"><svg id="eqStage" viewBox="0 0 680 480" role="img" aria-label="y＝x²−2x−3 与 x 轴的交点"></svg></div>
      <div class="qsteps" id="eqSteps">
        <span><em>画图</em>画出抛物线 y＝x²−2x−3。</span>
        <span><em>找交点</em>它与 x 轴交于 <b>(−1,0)</b> 和 <b>(3,0)</b>。</span>
        <span><em>转方程</em>交点纵坐标为 0，就是 x²−2x−3＝0。</span>
        <span><em>写解</em>所以方程的解是 <b>x₁＝−1，x₂＝3</b>。</span>
      </div>
      <div class="readout" id="eqReadout"></div>
      <div class="step-tools">
        <button class="btn btn--primary" type="button" id="eqNext">下一步</button>
        <button class="btn" type="button" id="eqReset">重来</button>
        <span class="step-count" id="eqCount">第 0 / 4 步</span>
      </div>
      <p class="domain-note"><b>依据：</b>抛物线与 x 轴交点的纵坐标是 0，横坐标满足函数值等于 0。</p>
    </div>
  </section>

  <section id="s03">
    <div class="sec-head"><span class="sec-no">03</span><h2>图象法解不等式</h2></div>
    <p class="sec-sub">点按钮切换 ＞0、＜0、＝0，观察图象在 x 轴上方、下方的部分。</p>
    <div class="card">
      <div class="parab-stage"><svg id="ineqStage" viewBox="0 0 680 480" role="img" aria-label="y＝x²−2x−3 的图象与不等式解集"></svg></div>
      <div class="qpick" id="ineqPick">
        <button type="button" data-mode="gt" class="is-on">x²−2x−3＞0</button>
        <button type="button" data-mode="lt">x²−2x−3＜0</button>
        <button type="button" data-mode="eq">x²−2x−3＝0</button>
      </div>
      <div class="readout" id="ineqReadout"></div>
      <p class="domain-note"><b>看图：</b>图象在 x 轴上方对应 y＞0，下方对应 y＜0，交点对应 y＝0。</p>
    </div>
  </section>

  <section id="s04">
    <div class="sec-head"><span class="sec-no">04</span><h2>四个常见错误</h2></div>
    __MIS__
  </section>

  <section id="s05">
    <div class="sec-head"><span class="sec-no">05</span><h2>小结与中考连接</h2></div>
    <div class="conclusion">
      抛物线 y＝ax²＋bx＋c 与 x 轴交点的横坐标，就是方程 ax²＋bx＋c＝0 的根。Δ＝b²−4ac＞0 时两个交点，Δ＝0 时一个交点，Δ＜0 时没有交点。图象在 x 轴上方对应 y＞0，下方对应 y＜0。
      <p class="transfer"><b>最容易丢分：</b>Δ＜0 仍说有两个交点；把交点纵坐标当根；不等式端点取舍写错；上方、下方与符号对应反。</p>
      <div class="exam">
        <b>长春落点：</b>长春近五年常在选择题、填空题中考查交点个数与判别式，在解答题中结合图象求根、比较函数值或求取值范围。2021 年第 24 题明确考二次函数图象与增减性，数形结合是必考思路。
      </div>
    </div>
  </section>

  <section id="quizSec">
    <div class="sec-head"><span class="sec-no">06</span><h2>当堂检测：5 题</h2></div>
    <p class="sec-sub">选中即判对错，下面有解析。做完可重做；不计入任何记录。</p>
    __QUIZ__
    <div class="quiz__bar">
      <span id="quizStat">已答 0 / 5 · 答对 0</span>
      <button class="btn" type="button" id="quizReset">重做</button>
    </div>
  </section>
"""

TEACHER = r"""
  <h2>教师模式 · 26.3 二次函数与一元二次方程</h2>
  <p>2024 人教版九上第二十六章 26.3（p46–50）。核对日期 2026-12-03。</p>

  <h3>本节目标</h3>
  <p>理解抛物线与 x 轴交点个数与判别式 Δ 的对应关系；会用图象法解一元二次方程；会用图象法读出一元二次不等式的解集。</p>

  <h3>3 分钟开场</h3>
  <p>先让学生解 x²−4x＋3＝0，再画出 y＝x²−4x＋3 的图象，问“方程的根在图上是哪两个数”。把“根”与“交点横坐标”对应起来，再改变常数项，观察交点个数变化。</p>

  <h3>板书提纲</h3>
  <ol>
    <li>交点横坐标 = 方程的根，交点纵坐标 = 0。</li>
    <li>Δ＞0 两个交点；Δ＝0 一个交点；Δ＜0 没有交点。</li>
    <li>图象在 x 轴上方 → y＞0；下方 → y＜0。</li>
    <li>不等式端点：＞、＜不含交点，≥、≤含交点。</li>
  </ol>

  <h3>最容易错的地方</h3>
  <p>学生常把“没有实数根”说成“没有交点”却仍画两个交点；也常把交点纵坐标 0 当成根。屏幕上用同一坐标纸切换三种 Δ 情况，并用表格固定对应关系。</p>

  <h3>易错点</h3>
  <ol>
    <li>Δ＜0 仍说有两个交点。</li>
    <li>把交点的纵坐标 0 当成根。</li>
    <li>不等式端点取舍写错。</li>
    <li>把图象在 x 轴上方错对应成 y＜0。</li>
  </ol>

  <h3>与中考的衔接</h3>
  <p>长春卷常在选择题、填空题中考查交点个数与判别式，在解答题中结合图象求根、比较函数值或求取值范围。要求学生先算 Δ，再画草图，最后写结论，形成“数—形—数”的闭环。</p>

  <h3>课后 1 题</h3>
  <p>抛物线 y＝x²−x−6 与 x 轴交于哪两点？不等式 x²−x−6＜0 的解集是什么？答：交于 (−2,0)、(3,0)；解集是 −2＜x＜3。</p>

  <h3>离线使用</h3>
  <p>本页单文件，无网络请求；手机竖屏可用，投影模式在右上角，按 T 开教师模式。</p>
"""

SCRIPT = FUNC_JS + EQ_JS + PARAB_JS + r"""
(function () {
  "use strict";
  var $ = C6.$;
  var svg = $("dStage");
  if (!svg) return;
  var o = { x0: 340, y0: 300, ux: 42, uy: 24, xmin: -3, xmax: 7, ymin: -3, ymax: 7, labelStepX: 1, labelStepY: 1 };
  var pl = F.plane(svg, o);
  var drawO = { xmin: -3, xmax: 7, ymin: -3, ymax: 7, px: pl.px, py: pl.py };
  var curve = C6.svg("path", { class: "pcurve pcurve--hot", d: "" }, pl.g);
  var r1 = C6.svg("circle", { cx: pl.px(1), cy: pl.py(0), r: 5, class: "pdot" }, pl.g);
  var r2 = C6.svg("circle", { cx: pl.px(3), cy: pl.py(0), r: 5, class: "pdot" }, pl.g);
  var vdot = C6.svg("circle", { cx: pl.px(2), cy: pl.py(-1), r: 4.5, class: "pdot--soft" }, pl.g);
  var vlab = P.label(pl.g, [pl.px(2) + 12, pl.py(-1) + 20], "顶点", "plabel", "start");
  var box = $("dPick");
  var rows = { pos: $("rowPos"), zero: $("rowZero"), neg: $("rowNeg") };

  var data = {
    pos: { a: 1, b: -4, c: 3, d: 4, roots: [1, 3] },
    zero: { a: 1, b: -4, c: 4, d: 0, roots: [2] },
    neg: { a: 1, b: -4, c: 5, d: -4, roots: [] }
  };

  function setCase(key) {
    var q = data[key], i;
    Q.setPick(box, "data-case", key);
    P.draw(curve, function (x) { return q.a * x * x + q.b * x + q.c; }, drawO);
    for (i in rows) if (rows.hasOwnProperty(i)) rows[i].classList.toggle("is-hit", i === key);
    if (q.roots.length === 2) {
      r1.setAttribute("cx", pl.px(q.roots[0])); r1.setAttribute("cy", pl.py(0)); r1.style.opacity = "1";
      r2.setAttribute("cx", pl.px(q.roots[1])); r2.setAttribute("cy", pl.py(0)); r2.style.opacity = "1";
    } else if (q.roots.length === 1) {
      r1.setAttribute("cx", pl.px(q.roots[0])); r1.setAttribute("cy", pl.py(0)); r1.style.opacity = "1";
      r2.style.opacity = "0";
    } else {
      r1.style.opacity = "0"; r2.style.opacity = "0";
    }
    vdot.setAttribute("cx", pl.px(-q.b / (2 * q.a)));
    vdot.setAttribute("cy", pl.py(q.c - q.b * q.b / (4 * q.a)));
    vlab.setAttribute("x", pl.px(-q.b / (2 * q.a)) + 12);
    vlab.setAttribute("y", pl.py(q.c - q.b * q.b / (4 * q.a)) + 20);
    if (key === "pos") {
      $("dReadout").innerHTML = "<b>Δ＝4＞0：抛物线与 x 轴有两个交点 (1,0)、(3,0)。</b><small>方程有两个不相等的实数根 x₁＝1，x₂＝3。</small>";
    } else if (key === "zero") {
      $("dReadout").innerHTML = "<b>Δ＝0：抛物线与 x 轴只有一个交点 (2,0)。</b><small>方程有两个相等的实数根 x₁＝x₂＝2。</small>";
    } else {
      $("dReadout").innerHTML = "<b>Δ＝−4＜0：抛物线与 x 轴没有交点。</b><small>方程没有实数根。</small>";
    }
  }
  box.querySelectorAll("button").forEach(function (b) {
    b.addEventListener("click", function () { setCase(b.getAttribute("data-case")); });
  });
  setCase("pos");
})();

(function () {
  "use strict";
  var $ = C6.$;
  var svg = $("eqStage");
  if (!svg) return;
  var o = { x0: 340, y0: 310, ux: 42, uy: 26, xmin: -4, xmax: 6, ymin: -5, ymax: 7, labelStepX: 1, labelStepY: 2 };
  var pl = F.plane(svg, o);
  var drawO = { xmin: -4, xmax: 6, ymin: -5, ymax: 7, px: pl.px, py: pl.py };
  var curve = C6.svg("path", { class: "pcurve fade", d: P.d(function (x) { return x * x - 2 * x - 3; }, drawO) }, pl.g);
  var r1 = C6.svg("circle", { cx: pl.px(-1), cy: pl.py(0), r: 5, class: "pdot fade" }, pl.g);
  var r2 = C6.svg("circle", { cx: pl.px(3), cy: pl.py(0), r: 5, class: "pdot fade" }, pl.g);
  var vdot = C6.svg("circle", { cx: pl.px(1), cy: pl.py(-4), r: 4.5, class: "pdot--soft fade" }, pl.g);
  var l1 = P.label(pl.g, [pl.px(-1) - 8, pl.py(0) + 20], "(−1,0)", "plabel fade", "end");
  var l2 = P.label(pl.g, [pl.px(3) + 8, pl.py(0) + 20], "(3,0)", "plabel fade", "start");
  var steps = document.querySelectorAll("#eqSteps > span");
  var stage = 0, MAX = 4;

  function vis(el, on) { el.style.opacity = on ? "1" : "0"; }
  function eqDraw() {
    Q.reveal(steps, stage);
    vis(curve, true);
    vis(r1, stage >= 2);
    vis(r2, stage >= 2);
    vis(l1, stage >= 2);
    vis(l2, stage >= 2);
    vis(vdot, stage >= 1);
    if (stage === 0) {
      $("eqReadout").innerHTML = "<b>先画出 y＝x²−2x−3。</b><small>点「下一步」，找它与 x 轴的交点。</small>";
    } else if (stage === 1) {
      $("eqReadout").innerHTML = "<b>抛物线已经画好。</b><small>点「下一步」，看它与 x 轴交在哪里。</small>";
    } else if (stage === 2) {
      $("eqReadout").innerHTML = "<b>交点是 (−1,0) 和 (3,0)。</b><small>交点纵坐标为 0，说明 x＝−1 和 x＝3 时函数值为 0。</small>";
    } else if (stage === 3) {
      $("eqReadout").innerHTML = "<b>令 y＝0，就得到 x²−2x−3＝0。</b><small>点「下一步」，写出方程的解。</small>";
    } else {
      $("eqReadout").innerHTML = "<b>方程的解：x₁＝−1，x₂＝3。</b><small>它们正好是两个交点的横坐标。</small>";
    }
    $("eqCount").textContent = "第 " + stage + " / 4 步";
    $("eqNext").disabled = stage >= MAX;
  }
  $("eqNext").addEventListener("click", function () { if (stage < MAX) stage += 1; eqDraw(); });
  $("eqReset").addEventListener("click", function () { stage = 0; eqDraw(); });
  eqDraw();
})();

(function () {
  "use strict";
  var $ = C6.$;
  var svg = $("ineqStage");
  if (!svg) return;
  var o = { x0: 340, y0: 310, ux: 42, uy: 26, xmin: -4, xmax: 6, ymin: -5, ymax: 7, labelStepX: 1, labelStepY: 2 };
  var pl = F.plane(svg, o);
  var drawO = { xmin: -4, xmax: 6, ymin: -5, ymax: 7, px: pl.px, py: pl.py };
  var top = pl.py(7), bot = pl.py(-5);
  var zl = C6.svg("rect", { x: pl.px(-4), y: top, width: pl.px(-1) - pl.px(-4), height: bot - top, class: "pzone fade", style: "opacity:1" }, pl.g);
  var zm = C6.svg("rect", { x: pl.px(-1), y: top, width: pl.px(3) - pl.px(-1), height: bot - top, class: "pzone fade", style: "opacity:0" }, pl.g);
  var zr = C6.svg("rect", { x: pl.px(3), y: top, width: pl.px(6) - pl.px(3), height: bot - top, class: "pzone fade", style: "opacity:1" }, pl.g);
  C6.svg("path", { class: "pcurve", d: P.d(function (x) { return x * x - 2 * x - 3; }, drawO) }, pl.g);
  C6.svg("circle", { cx: pl.px(-1), cy: pl.py(0), r: 5, class: "pdot" }, pl.g);
  C6.svg("circle", { cx: pl.px(3), cy: pl.py(0), r: 5, class: "pdot" }, pl.g);
  C6.svg("circle", { cx: pl.px(1), cy: pl.py(-4), r: 4.5, class: "pdot--soft" }, pl.g);
  var box = $("ineqPick");

  function setMode(key) {
    Q.setPick(box, "data-mode", key);
    zl.style.opacity = key === "gt" ? "1" : "0";
    zr.style.opacity = key === "gt" ? "1" : "0";
    zm.style.opacity = key === "lt" ? "1" : "0";
    if (key === "gt") {
      $("ineqReadout").innerHTML = "<b>图象在 x 轴上方时，x＜−1 或 x＞3。</b><small>所以 x²−2x−3＞0 的解集是 x＜−1 或 x＞3。</small>";
    } else if (key === "lt") {
      $("ineqReadout").innerHTML = "<b>图象在 x 轴下方时，−1＜x＜3。</b><small>所以 x²−2x−3＜0 的解集是 −1＜x＜3。</small>";
    } else {
      $("ineqReadout").innerHTML = "<b>图象与 x 轴交于 (−1,0)、(3,0)。</b><small>所以 x²−2x−3＝0 的解是 x＝−1 或 x＝3。</small>";
    }
  }
  box.querySelectorAll("button").forEach(function (b) {
    b.addEventListener("click", function () { setMode(b.getAttribute("data-mode")); });
  });
  setMode("gt");
})();
"""

MIS = mis_block([
    ("Δ＜0 仍说两个交点", "Δ＜0 时方程没有实数根，抛物线与 x 轴<b>没有交点</b>，不能凭想象画两个交点。"),
    ("把交点纵坐标当根", "交点的坐标是 (x,0)，<b>横坐标 x</b> 才是方程的根，纵坐标 0 不是根。"),
    ("不等式端点取舍写错", "＞0、＜0 <b>不含</b>交点；≥0、≤0 <b>含</b>交点。写解集时注意端点。"),
    ("上方下方与符号对应反", "图象在 x 轴<b>上方</b>对应 y＞0，在 x 轴<b>下方</b>对应 y＜0。"),
])

SECTIONS = SECTIONS.replace("__MIS__", MIS).replace("__QUIZ__", quiz_block(_QUIZ))
