# -*- coding: utf-8 -*-
"""26.2.3 y＝ax²＋bx＋c 的图象和性质：配方、对称轴顶点、待定系数两条路径。"""

from _base import quiz_block, mis_block
from _func import FUNC_CSS, FUNC_JS
from _frac import FRAC_CSS
from _eq25 import EQ_CSS, EQ_JS
from _parab import PARAB_CSS, PARAB_JS

TITLE = "y＝ax²＋bx＋c 的图象和性质"
SUBTITLE = "用配方法把一般式化成顶点式，读出对称轴 x＝−b/(2a)、顶点与最值。"
GOAL = "先把 y＝x²−6x＋5 配方成 y＝(x−3)²−4，再归纳一般式的对称轴与顶点公式，最后用顶点式和一般式两条路径求同一个二次函数。对应课本 p43–45。"

EXTRA_CSS = FUNC_CSS + FRAC_CSS + EQ_CSS + PARAB_CSS

_QUIZ = [
    {
        "stem": "抛物线 y＝x²−4x＋1 的对称轴是（　）",
        "opts": [("直线 x＝2", True), ("直线 x＝−2", False), ("直线 x＝4", False), ("直线 x＝1", False)],
        "fb": "对称轴 x＝−b/(2a)＝−(−4)/(2×1)＝2，所以是直线 x＝2。",
    },
    {
        "stem": "抛物线 y＝2x²−8x＋3 的顶点坐标是（　）",
        "opts": [("(2,−5)", True), ("(2,3)", False), ("(−2,−5)", False), ("(4,3)", False)],
        "fb": "配方得 y＝2(x−2)²−5，所以顶点是 (2,−5)。",
    },
    {
        "stem": "抛物线 y＝−x²＋2x＋3 的最大值是（　）",
        "opts": [("4", True), ("3", False), ("2", False), ("−4", False)],
        "fb": "配方得 y＝−(x−1)²＋4，a＜0，开口向下，所以最大值是 4。",
    },
    {
        "stem": "把 y＝x²−6x＋5 配方，结果是（　）",
        "opts": [("y＝(x−3)²−4", True), ("y＝(x＋3)²−4", False), ("y＝(x−3)²＋4", False), ("y＝(x−6)²−4", False)],
        "fb": "x²−6x＋5＝x²−6x＋9−9＋5＝(x−3)²−4。",
    },
    {
        "stem": "已知抛物线的顶点是 (1,2)，设解析式最方便的是（　）",
        "opts": [("y＝a(x−1)²＋2", True), ("y＝ax²＋2", False), ("y＝a(x＋1)²＋2", False), ("y＝a(x−1)²−2", False)],
        "fb": "已知顶点 (h,k)，用顶点式 y＝a(x−h)²＋k 最方便；这里 h＝1，k＝2。",
    },
]

SECTIONS = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>配方：y＝x²−6x＋5 → y＝(x−3)²−4</h2></div>
    <p class="sec-sub">点「下一步」，按「取一半、加再减、写平方」把一般式化成顶点式。</p>
    <div class="card">
      <div class="parab-stage"><svg id="compStage" viewBox="0 0 680 480" role="img" aria-label="y＝x²−6x＋5 的图象"></svg></div>
      <div class="qsteps" id="compSteps">
        <span><em>看系数</em>y＝x²−6x＋5 中 a＝1，可以直接配方。</span>
        <span><em>取一半</em>一次项系数 −6 的一半是 <b>−3</b>。</span>
        <span><em>加再减</em>加上再减去 (−3)²＝9：x²−6x＋9−9＋5。</span>
        <span><em>写平方</em>前三项写成完全平方：(x−3)²−4。</span>
        <span><em>顶点式</em>所以 <b>y＝(x−3)²−4</b>。</span>
        <span><em>读图</em>顶点 <b>(3,−4)</b>，对称轴 <b>x＝3</b>，最小值 −4。</span>
      </div>
      <div class="readout" id="compReadout"></div>
      <div class="step-tools">
        <button class="btn btn--primary" type="button" id="compNext">下一步</button>
        <button class="btn" type="button" id="compReset">重来</button>
        <span class="step-count" id="compCount">第 0 / 6 步</span>
      </div>
      <p class="domain-note"><b>依据：</b>加上一次项系数一半的平方，再减去同一个数，式子的大小不变。</p>
    </div>
  </section>

  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>一般式配方：对称轴与顶点公式</h2></div>
    <p class="sec-sub">以 y＝2x²−8x＋3 为例，先把二次项系数提出来，再在括号内配方。</p>
    <div class="card">
      <div class="parab-stage"><svg id="genStage" viewBox="0 0 680 480" role="img" aria-label="y＝2x²−8x＋3 的图象"></svg></div>
      <div class="qsteps" id="genSteps">
        <span><em>提系数</em>y＝2(x²−4x)＋3，把二次项系数 2 提到括号外。</span>
        <span><em>括号内配方</em>x²−4x＝(x−2)²−4，所以 y＝2[(x−2)²−4]＋3。</span>
        <span><em>去括号</em>y＝2(x−2)²−8＋3。</span>
        <span><em>合并</em><b>y＝2(x−2)²−5</b>。</span>
        <span><em>读图</em>对称轴 <b>x＝2</b>，顶点 <b>(2,−5)</b>，a＝2＞0，最小值 −5。</span>
      </div>
      <div class="readout" id="genReadout"></div>
      <div class="step-tools">
        <button class="btn btn--primary" type="button" id="genNext">下一步</button>
        <button class="btn" type="button" id="genReset">重来</button>
        <span class="step-count" id="genCount">第 0 / 5 步</span>
      </div>
      <div class="eq-main">y＝a(x＋<span class="frac qfrac"><span class="num">b</span><span class="fracbar"></span><span class="den">2a</span></span>)²＋<span class="frac qfrac"><span class="num">4ac−b²</span><span class="fracbar"></span><span class="den">4a</span></span><small>对称轴 x＝−b/(2a)，顶点纵坐标 (4ac−b²)/(4a)</small></div>
      <p class="domain-note"><b>公式：</b>对称轴 x＝−b/(2a)；a＞0 时最小值是顶点的纵坐标，a＜0 时最大值是顶点的纵坐标。</p>
    </div>
  </section>

  <section id="s03">
    <div class="sec-head"><span class="sec-no">03</span><h2>待定系数法：两条路径求同一个函数</h2></div>
    <p class="sec-sub">点按钮切换路径。已知顶点 (2,−1) 和一点 (0,3)；也可用三点 (0,3)、(1,0)、(3,0)。</p>
    <div class="card">
      <div class="parab-stage"><svg id="fitStage" viewBox="0 0 680 440" role="img" aria-label="y＝x²−4x＋3 的图象"></svg></div>
      <div class="pmethod" id="fitPick">
        <button type="button" data-mode="vertex" class="is-on"><b>路径一：顶点式</b><em>已知顶点与一点</em></button>
        <button type="button" data-mode="general"><b>路径二：一般式</b><em>已知三个点</em></button>
      </div>
      <div class="verdict" id="fitReadout"></div>
      <p class="domain-note"><b>选择：</b>有顶点用顶点式最快；只有三个普通点用一般式。</p>
    </div>
  </section>

  <section id="s04">
    <div class="sec-head"><span class="sec-no">04</span><h2>四个常见错误</h2></div>
    __MIS__
  </section>

  <section id="s05">
    <div class="sec-head"><span class="sec-no">05</span><h2>小结与中考连接</h2></div>
    <div class="conclusion">
      一般式 y＝ax²＋bx＋c（a≠0）配方后得 y＝a(x＋b/(2a))²＋(4ac−b²)/(4a)。因此<b>对称轴 x＝−b/(2a)</b>，顶点是 (−b/(2a), (4ac−b²)/(4a))；a＞0 时顶点是最低点，a＜0 时顶点是最高点。
      <p class="transfer"><b>最容易丢分：</b>对称轴公式漏负号；顶点纵坐标算错；配方加再减漏项；已知顶点却忘记设 a。</p>
      <div class="exam">
        <b>长春落点：</b>长春近五年常在解答题中要求求二次函数解析式、顶点坐标与最值，也常在选择题中比较对称轴或最值。待定系数法是必考基本功，顶点式与一般式两条路径都要会。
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
  <h2>教师模式 · 26.2.3 y＝ax²＋bx＋c 的图象和性质</h2>
  <p>2024 人教版九上第二十六章 26.2.3（p43–45）。核对日期 2026-12-03。</p>

  <h3>本节目标</h3>
  <p>会用配方法把一般式化成顶点式；掌握对称轴 x＝−b/(2a)、顶点坐标与最值；会用顶点式和一般式两条路径求二次函数解析式。</p>

  <h3>3 分钟开场</h3>
  <p>先复习 y＝(x−3)²−4 的顶点与对称轴，再展开得到 y＝x²−6x＋5，反问“看到一般式，怎样倒回去找顶点”，引出配方。强调配方的依据是“加再减同一个数”。</p>

  <h3>板书提纲</h3>
  <ol>
    <li>配方：提系数、取一半、加再减、写平方。</li>
    <li>对称轴 x＝−b/(2a)。</li>
    <li>顶点 (−b/(2a), (4ac−b²)/(4a))。</li>
    <li>a＞0 最小值；a＜0 最大值。</li>
    <li>待定系数：有顶点用顶点式，三点用一般式。</li>
  </ol>

  <h3>最容易错的地方</h3>
  <p>学生常把对称轴写成 x＝b/(2a)，漏掉负号；也常在“加再减”时只加不减。屏幕上配方链逐步显示，并把“加 9 再减 9”单独作为一步，避免跳步。</p>

  <h3>易错点</h3>
  <ol>
    <li>对称轴公式漏负号。</li>
    <li>顶点纵坐标直接用 c，或代入 x 时算错。</li>
    <li>配方加再减漏项。</li>
    <li>已知顶点设顶点式时忘记写 a。</li>
  </ol>

  <h3>与中考的衔接</h3>
  <p>长春卷常在解答题中要求求解析式、顶点坐标与最值，也常在选择题中比较对称轴或最值。要求学生看到一般式能先算 x＝−b/(2a)，再代回求纵坐标，不硬背顶点纵坐标公式。</p>

  <h3>课后 1 题</h3>
  <p>把 y＝−x²＋4x−1 化成顶点式，并写出顶点与最大值。答：y＝−(x−2)²＋3，顶点 (2,3)，最大值 3。</p>

  <h3>离线使用</h3>
  <p>本页单文件，无网络请求；手机竖屏可用，投影模式在右上角，按 T 开教师模式。</p>
"""

SCRIPT = FUNC_JS + EQ_JS + PARAB_JS + r"""
(function () {
  "use strict";
  var $ = C6.$;
  var svg = $("compStage");
  if (!svg) return;
  var o = { x0: 340, y0: 340, ux: 42, uy: 26, xmin: -5, xmax: 8, ymin: -5, ymax: 8, labelStepX: 1, labelStepY: 2 };
  var pl = F.plane(svg, o);
  var drawO = { xmin: -5, xmax: 8, ymin: -5, ymax: 8, px: pl.px, py: pl.py };
  var curve = C6.svg("path", { class: "pcurve fade", d: P.d(function (x) { return x * x - 6 * x + 5; }, drawO) }, pl.g);
  var axis = C6.svg("line", { x1: pl.px(3), y1: pl.py(8), x2: pl.px(3), y2: pl.py(-5), class: "psym fade" }, pl.g);
  var vdot = C6.svg("circle", { cx: pl.px(3), cy: pl.py(-4), r: 5, class: "pdot fade" }, pl.g);
  var vlab = P.label(pl.g, [pl.px(3) + 12, pl.py(-4) - 10], "顶点 (3,−4)", "plabel fade", "start");
  var r1 = C6.svg("circle", { cx: pl.px(1), cy: pl.py(0), r: 4.5, class: "pdot--soft fade" }, pl.g);
  var r2 = C6.svg("circle", { cx: pl.px(5), cy: pl.py(0), r: 4.5, class: "pdot--soft fade" }, pl.g);
  var steps = document.querySelectorAll("#compSteps > span");
  var stage = 0, MAX = 6;

  function vis(el, on) { el.style.opacity = on ? "1" : "0"; }
  function compDraw() {
    Q.reveal(steps, stage);
    vis(curve, true);
    vis(axis, stage >= 5);
    vis(vdot, stage >= 5);
    vis(vlab, stage >= 5);
    vis(r1, stage >= 5);
    vis(r2, stage >= 5);
    if (stage === 0) {
      $("compReadout").innerHTML = "<b>先看 y＝x²−6x＋5。</b><small>点「下一步」，开始配方。</small>";
    } else if (stage < MAX) {
      $("compReadout").innerHTML = "<b>配方走到第 " + stage + " 步。</b><small>继续点「下一步」，直到写成完全平方。</small>";
    } else {
      $("compReadout").innerHTML = "<b>顶点式：y＝(x−3)²−4。</b><small>顶点 (3,−4)，对称轴 x＝3，最小值 −4；与 x 轴交于 (1,0)、(5,0)。</small>";
    }
    $("compCount").textContent = "第 " + stage + " / 6 步";
    $("compNext").disabled = stage >= MAX;
  }
  $("compNext").addEventListener("click", function () { if (stage < MAX) stage += 1; compDraw(); });
  $("compReset").addEventListener("click", function () { stage = 0; compDraw(); });
  compDraw();
})();

(function () {
  "use strict";
  var $ = C6.$;
  var svg = $("genStage");
  if (!svg) return;
  var o = { x0: 340, y0: 310, ux: 42, uy: 24, xmin: -5, xmax: 8, ymin: -7, ymax: 8, labelStepX: 1, labelStepY: 2 };
  var pl = F.plane(svg, o);
  var drawO = { xmin: -5, xmax: 8, ymin: -7, ymax: 8, px: pl.px, py: pl.py };
  var curve = C6.svg("path", { class: "pcurve fade", d: P.d(function (x) { return 2 * x * x - 8 * x + 3; }, drawO) }, pl.g);
  var axis = C6.svg("line", { x1: pl.px(2), y1: pl.py(8), x2: pl.px(2), y2: pl.py(-7), class: "psym fade" }, pl.g);
  var vdot = C6.svg("circle", { cx: pl.px(2), cy: pl.py(-5), r: 5, class: "pdot fade" }, pl.g);
  var vlab = P.label(pl.g, [pl.px(2) + 12, pl.py(-5) - 10], "顶点 (2,−5)", "plabel fade", "start");
  var steps = document.querySelectorAll("#genSteps > span");
  var stage = 0, MAX = 5;

  function vis(el, on) { el.style.opacity = on ? "1" : "0"; }
  function genDraw() {
    Q.reveal(steps, stage);
    vis(curve, true);
    vis(axis, stage >= 4);
    vis(vdot, stage >= 4);
    vis(vlab, stage >= 4);
    if (stage === 0) {
      $("genReadout").innerHTML = "<b>先看 y＝2x²−8x＋3。</b><small>点「下一步」，先把二次项系数提出来。</small>";
    } else if (stage < MAX) {
      $("genReadout").innerHTML = "<b>一般式配方走到第 " + stage + " 步。</b><small>继续点「下一步」，直到括号内出现完全平方。</small>";
    } else {
      $("genReadout").innerHTML = "<b>顶点式：y＝2(x−2)²−5。</b><small>对称轴 x＝2，顶点 (2,−5)，开口向上，最小值 −5。</small>";
    }
    $("genCount").textContent = "第 " + stage + " / 5 步";
    $("genNext").disabled = stage >= MAX;
  }
  $("genNext").addEventListener("click", function () { if (stage < MAX) stage += 1; genDraw(); });
  $("genReset").addEventListener("click", function () { stage = 0; genDraw(); });
  genDraw();
})();

(function () {
  "use strict";
  var $ = C6.$;
  var svg = $("fitStage");
  if (!svg) return;
  var o = { x0: 340, y0: 300, ux: 42, uy: 26, xmin: -4, xmax: 7, ymin: -4, ymax: 7, labelStepX: 1, labelStepY: 2 };
  var pl = F.plane(svg, o);
  var drawO = { xmin: -4, xmax: 7, ymin: -4, ymax: 7, px: pl.px, py: pl.py };
  C6.svg("path", { class: "pcurve", d: P.d(function (x) { return x * x - 4 * x + 3; }, drawO) }, pl.g);
  C6.svg("line", { x1: pl.px(2), y1: pl.py(7), x2: pl.px(2), y2: pl.py(-4), class: "psym" }, pl.g);
  C6.svg("circle", { cx: pl.px(2), cy: pl.py(-1), r: 5, class: "pdot" }, pl.g);
  C6.svg("circle", { cx: pl.px(1), cy: pl.py(0), r: 4.5, class: "pdot--soft" }, pl.g);
  C6.svg("circle", { cx: pl.px(3), cy: pl.py(0), r: 4.5, class: "pdot--soft" }, pl.g);
  C6.svg("circle", { cx: pl.px(0), cy: pl.py(3), r: 4.5, class: "pdot--soft" }, pl.g);
  P.label(pl.g, [pl.px(2) + 12, pl.py(-1) - 10], "顶点 (2,−1)", "plabel", "start");
  var box = $("fitPick");

  var info = {
    "vertex": "<b>路径一：设顶点式 y＝a(x−2)²−1。</b><br>代入点 (0,3)：3＝a(0−2)²−1＝4a−1。<br>解得 4a＝4，a＝1。<br>所以 y＝(x−2)²−1，展开得 <b>y＝x²−4x＋3</b>。",
    "general": "<b>路径二：设一般式 y＝ax²＋bx＋c。</b><br>代入 (0,3)：c＝3。<br>代入 (1,0)：a＋b＋3＝0。<br>代入 (3,0)：9a＋3b＋3＝0。<br>解得 a＝1，b＝−4，c＝3，所以 <b>y＝x²−4x＋3</b>。"
  };
  function setMode(key) {
    Q.setPick(box, "data-mode", key);
    $("fitReadout").innerHTML = info[key];
  }
  box.querySelectorAll("button").forEach(function (b) {
    b.addEventListener("click", function () { setMode(b.getAttribute("data-mode")); });
  });
  setMode("vertex");
})();
"""

MIS = mis_block([
    ("对称轴漏负号", "对称轴是 <b>x＝−b/(2a)</b>，负号不能丢；例如 y＝x²−4x＋1 的对称轴是 x＝2。"),
    ("顶点纵坐标算错", "求出对称轴 x＝−b/(2a) 后，把它<b>代回原函数</b>求 y，比硬背顶点纵坐标公式更稳。"),
    ("配方加再减漏项", "加上一次项系数一半的平方后，必须<b>再减去同一个数</b>，否则式子的值就变了。"),
    ("设顶点式忘记 a", "已知顶点只能确定 h、k，还要设 <b>y＝a(x−h)²＋k</b>，再用一个点求出 a。"),
])

SECTIONS = SECTIONS.replace("__MIS__", MIS).replace("__QUIZ__", quiz_block(_QUIZ))
