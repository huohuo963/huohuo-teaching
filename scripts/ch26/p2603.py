# -*- coding: utf-8 -*-
"""26.2.2 y＝a(x−h)²＋k 的图象和性质：上下平移、左右平移、顶点式综合。"""

from _base import quiz_block, mis_block
from _func import FUNC_CSS, FUNC_JS
from _eq25 import EQ_CSS, EQ_JS
from _parab import PARAB_CSS, PARAB_JS

TITLE = "y＝a(x－h)²＋k 的图象和性质"
SUBTITLE = "把 y＝ax² 上下、左右平移，就得到 y＝a(x−h)²＋k；记住「左加右减、上加下减」。"
GOAL = "先看 k 怎样上下平移，再看 h 怎样左右平移并讲透「左加右减」，最后把两者合起来读顶点、对称轴、最值与增减性。对应课本 p36–42。"

EXTRA_CSS = FUNC_CSS + EQ_CSS + PARAB_CSS

_QUIZ = [
    {
        "stem": "抛物线 y＝(x−3)²＋2 的顶点坐标是（　）",
        "opts": [("(3,2)", True), ("(−3,2)", False), ("(3,−2)", False), ("(−3,−2)", False)],
        "fb": "顶点式中 y＝a(x−h)²＋k 的顶点是 (h,k)，这里 h＝3，k＝2，所以顶点是 (3,2)。",
    },
    {
        "stem": "把 y＝x² 的图象向左平移 2 个单位，得到的解析式是（　）",
        "opts": [("y＝(x＋2)²", True), ("y＝(x−2)²", False), ("y＝x²＋2", False), ("y＝x²−2", False)],
        "fb": "左加右减：向左平移 2 个单位，括号内加 2，所以是 y＝(x＋2)²。",
    },
    {
        "stem": "抛物线 y＝−2(x＋1)²＋4 的对称轴是（　）",
        "opts": [("直线 x＝−1", True), ("直线 x＝1", False), ("直线 x＝4", False), ("y 轴", False)],
        "fb": "顶点式中对称轴是直线 x＝h；这里 h＝−1，所以对称轴是 x＝−1。",
    },
    {
        "stem": "抛物线 y＝(x−1)²−3 的最小值是（　）",
        "opts": [("−3", True), ("3", False), ("1", False), ("−1", False)],
        "fb": "a＝1＞0，开口向上，顶点 (1,−3) 是最低点，所以最小值是 −3。",
    },
    {
        "stem": "抛物线 y＝2(x＋2)²＋1 的开口方向与顶点分别是（　）",
        "opts": [("向上，( −2,1 )", True), ("向下，( −2,1 )", False), ("向上，( 2,1 )", False), ("向下，( 2,−1 )", False)],
        "fb": "a＝2＞0，开口向上；由 y＝a(x−h)²＋k 得 h＝−2，k＝1，顶点是 (−2,1)。",
    },
]

SECTIONS = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>上下平移：y＝x² → y＝x²＋k</h2></div>
    <p class="sec-sub">拖动滑杆改变 k，观察图象沿 y 轴方向平移，顶点与最值怎样变化。</p>
    <div class="card">
      <div class="parab-stage"><svg id="kStage" viewBox="0 0 680 440" role="img" aria-label="y＝x²＋k 的上下平移"></svg></div>
      <div class="slider-row">
        <label for="kRange">k 的值</label>
        <input type="range" id="kRange" min="-4" max="4" step="1" value="0">
        <span class="slider-val" id="kVal">k＝0</span>
      </div>
      <div class="eq-main" id="kExpr">y＝x²<small>k＝0 时与原图象重合</small></div>
      <div class="readout" id="kReadout"></div>
      <p class="domain-note"><b>上加下减：</b>k＞0 向上平移，k＜0 向下平移；开口方向与对称轴都不变。</p>
    </div>
  </section>

  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>左右平移：为什么「左加右减」</h2></div>
    <p class="sec-sub">拖动滑杆改变 h，观察 y＝(x−h)² 的顶点与对称轴怎样移动。</p>
    <div class="card">
      <div class="parab-stage"><svg id="hStage" viewBox="0 0 680 440" role="img" aria-label="y＝(x−h)² 的左右平移"></svg></div>
      <div class="slider-row">
        <label for="hRange">h 的值</label>
        <input type="range" id="hRange" min="-4" max="4" step="1" value="0">
        <span class="slider-val" id="hVal">h＝0</span>
      </div>
      <div class="ptrans" id="hTable">
        <div class="cell" id="hCellL"><small>h＜0</small><b>y＝(x＋|h|)²</b><small>向左平移</small></div>
        <div class="cell" id="hCell0"><small>h＝0</small><b>y＝x²</b><small>不平移</small></div>
        <div class="cell" id="hCellR"><small>h＞0</small><b>y＝(x−h)²</b><small>向右平移</small></div>
      </div>
      <div class="readout" id="hReadout"></div>
      <div class="pnote"><b>口诀：</b>括号内“减几向右，加几向左”。例如 y＝(x−2)² 向右 2 个单位，y＝(x＋2)² 向左 2 个单位；不要记反。</div>
    </div>
  </section>

  <section id="s03">
    <div class="sec-head"><span class="sec-no">03</span><h2>顶点式综合：顶点还能拖动</h2></div>
    <p class="sec-sub">先点预设，再直接拖动图上的顶点；顶点会吸附到整数格点。</p>
    <div class="card">
      <div class="parab-stage"><svg id="vStage" viewBox="0 0 680 440" role="img" aria-label="顶点式抛物线，顶点可拖动"></svg></div>
      <div class="qpick" id="vPick">
        <button type="button" data-case="1" class="is-on">① y＝(x−2)²＋1</button>
        <button type="button" data-case="2">② y＝−(x＋1)²＋3</button>
        <button type="button" data-case="3">③ y＝2(x−1)²−2</button>
      </div>
      <div class="eq-main" id="vExpr">y＝(x−2)²＋1<small>拖动顶点可改变 h、k</small></div>
      <div class="pkeyrow">
        <div class="pkey" id="vKeyA"><small>开口</small><b>向上</b></div>
        <div class="pkey" id="vKeyV"><small>顶点</small><b>(2,1)</b></div>
        <div class="pkey" id="vKeyS"><small>对称轴</small><b>x＝2</b></div>
        <div class="pkey" id="vKeyM"><small>最值</small><b>最小值 1</b></div>
      </div>
      <div class="readout" id="vReadout"></div>
      <p class="domain-note"><b>拖动：</b>顶点吸附到整数格点；开口大小由 a 决定，拖动只改变顶点位置。</p>
    </div>
  </section>

  <section id="s04">
    <div class="sec-head"><span class="sec-no">04</span><h2>四个常见错误</h2></div>
    __MIS__
  </section>

  <section id="s05">
    <div class="sec-head"><span class="sec-no">05</span><h2>小结与中考连接</h2></div>
    <div class="conclusion">
      y＝a(x−h)²＋k 的图象是抛物线：<b>顶点 (h,k)</b>，<b>对称轴 x＝h</b>；a＞0 开口向上，有最小值 k；a＜0 开口向下，有最大值 k。由 y＝ax² 平移得到：<b>上加下减，左加右减</b>。
      <p class="transfer"><b>最容易丢分：</b>把左加右减记反；顶点横坐标符号写反；以为上下平移会改变对称轴；把 h、k 当成开口大小。</p>
      <div class="exam">
        <b>长春落点：</b>长春近五年常在选择题、填空题中考查顶点坐标、对称轴、平移方向与最值；解答题常先求顶点式，再结合图象讨论增减性或取值范围。平移口诀与顶点符号是本节的必得分点。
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
  <h2>教师模式 · 26.2.2 y＝a(x−h)²＋k 的图象和性质</h2>
  <p>2024 人教版九上第二十六章 26.2.2（p36–42）。核对日期 2026-12-03。</p>

  <h3>本节目标</h3>
  <p>理解 y＝ax²＋k、y＝a(x−h)²、y＝a(x−h)²＋k 与 y＝ax² 的平移关系；掌握顶点式中的顶点、对称轴、最值与增减性；牢记“上加下减，左加右减”。</p>

  <h3>3 分钟开场</h3>
  <p>先让学生画 y＝x²，再问“把整条抛物线向上移 2 格，解析式怎样变”，引出 y＝x²＋2；再问“向右移 2 格呢”，先让学生猜 y＝(x＋2)² 还是 y＝(x−2)²，再拖动滑杆验证。</p>

  <h3>板书提纲</h3>
  <ol>
    <li>y＝ax²＋k：上下平移，顶点 (0,k)，对称轴 y 轴。</li>
    <li>y＝a(x−h)²：左右平移，顶点 (h,0)，对称轴 x＝h。</li>
    <li>y＝a(x−h)²＋k：顶点 (h,k)，对称轴 x＝h。</li>
    <li>口诀：上加下减，左加右减。</li>
    <li>开口由 a 决定，与 h、k 无关。</li>
  </ol>

  <h3>最容易错的地方</h3>
  <p>“左加右减”是本节最大难点。学生看到 y＝(x−2)² 常以为向左移。屏幕上把 h＝−2、0、2 三种情形做成对照表，并用滑杆连续变化，让“括号内减几，顶点向右几格”可见。</p>

  <h3>易错点</h3>
  <ol>
    <li>左加右减记反。</li>
    <li>顶点坐标符号写反，如把 y＝(x−2)²＋1 的顶点写成 (−2,1)。</li>
    <li>以为上下平移会改变对称轴。</li>
    <li>把 h、k 当成开口大小，忽略 a。</li>
  </ol>

  <h3>与中考的衔接</h3>
  <p>长春卷常在选择题、填空题中考查顶点坐标、对称轴、平移方向与最值；解答题常先求顶点式，再结合图象讨论增减性或取值范围。要求学生看到顶点式能立刻说出四项：开口、顶点、对称轴、最值。</p>

  <h3>课后 1 题</h3>
  <p>把 y＝x² 先向右平移 3 个单位，再向下平移 1 个单位，写出解析式与顶点。答：y＝(x−3)²−1，顶点 (3,−1)。</p>

  <h3>离线使用</h3>
  <p>本页单文件，无网络请求；手机竖屏可用，投影模式在右上角，按 T 开教师模式。</p>
"""

SCRIPT = FUNC_JS + EQ_JS + PARAB_JS + r"""
(function () {
  "use strict";
  var $ = C6.$;
  var svg = $("kStage");
  if (!svg) return;
  var o = { x0: 340, y0: 260, ux: 42, uy: 26, xmin: -6, xmax: 6, ymin: -5, ymax: 9, labelStepX: 1, labelStepY: 2 };
  var pl = F.plane(svg, o);
  var drawO = { xmin: -3.3, xmax: 3.3, ymin: -5, ymax: 9, px: pl.px, py: pl.py };
  var muted = C6.svg("path", { class: "pcurve pcurve--muted", d: P.d(function (x) { return x * x; }, drawO) }, pl.g);
  var curve = C6.svg("path", { class: "pcurve", d: "" }, pl.g);
  var axis = C6.svg("line", { x1: pl.px(0), y1: pl.py(9), x2: pl.px(0), y2: pl.py(-5), class: "psym" }, pl.g);
  var vdot = C6.svg("circle", { cx: pl.px(0), cy: pl.py(0), r: 5, class: "pdot" }, pl.g);
  var vlab = P.label(pl.g, [pl.px(0) + 12, pl.py(0) - 10], "顶点 (0,0)", "plabel", "start");
  var range = $("kRange");

  function setK(k) {
    P.draw(curve, function (x) { return x * x + k; }, drawO);
    vdot.setAttribute("cy", pl.py(k));
    vlab.setAttribute("x", pl.px(0) + 12);
    vlab.setAttribute("y", pl.py(k) - 10);
    vlab.textContent = "顶点 (0," + P.num(k) + ")";
    $("kVal").textContent = "k＝" + P.num(k);
    $("kExpr").innerHTML = P.quad(1, 0, k) + (k === 0 ? "<small>k＝0 时与原图象重合</small>" : "<small>顶点 (0," + P.num(k) + ")，对称轴 y 轴</small>");
    if (k > 0) {
      $("kReadout").innerHTML = "<b>k＝" + k + "＞0：图象向上平移 " + k + " 个单位。</b><small>顶点 (0," + k + ")，对称轴仍是 y 轴，最小值 " + k + "。</small>";
    } else if (k < 0) {
      $("kReadout").innerHTML = "<b>k＝" + P.num(k) + "＜0：图象向下平移 " + Math.abs(k) + " 个单位。</b><small>顶点 (0," + P.num(k) + ")，对称轴仍是 y 轴，最小值 " + P.num(k) + "。</small>";
    } else {
      $("kReadout").innerHTML = "<b>k＝0：图象就是 y＝x²。</b><small>顶点 (0,0)，对称轴 y 轴，最小值 0。</small>";
    }
  }
  range.addEventListener("input", function () { setK(parseInt(range.value, 10)); });
  setK(parseInt(range.value, 10));
})();

(function () {
  "use strict";
  var $ = C6.$;
  var svg = $("hStage");
  if (!svg) return;
  var o = { x0: 340, y0: 330, ux: 42, uy: 24, xmin: -6, xmax: 6, ymin: -1, ymax: 11, labelStepX: 1, labelStepY: 2 };
  var pl = F.plane(svg, o);
  var drawO = { xmin: -6, xmax: 6, ymin: -1, ymax: 11, px: pl.px, py: pl.py };
  var muted = C6.svg("path", { class: "pcurve pcurve--muted", d: P.d(function (x) { return x * x; }, drawO) }, pl.g);
  var curve = C6.svg("path", { class: "pcurve", d: "" }, pl.g);
  var axis = C6.svg("line", { x1: pl.px(0), y1: pl.py(11), x2: pl.px(0), y2: pl.py(-1), class: "psym" }, pl.g);
  var vdot = C6.svg("circle", { cx: pl.px(0), cy: pl.py(0), r: 5, class: "pdot" }, pl.g);
  var vlab = P.label(pl.g, [pl.px(0) + 12, pl.py(0) - 10], "顶点 (0,0)", "plabel", "start");
  var range = $("hRange");
  var cells = [$("hCellL"), $("hCell0"), $("hCellR")];

  function setH(h) {
    P.draw(curve, function (x) { return (x - h) * (x - h); }, drawO);
    vdot.setAttribute("cx", pl.px(h));
    axis.setAttribute("x1", pl.px(h));
    axis.setAttribute("x2", pl.px(h));
    vlab.setAttribute("x", pl.px(h) + 12);
    vlab.setAttribute("y", pl.py(0) - 10);
    vlab.textContent = "顶点 (" + P.num(h) + ",0)";
    $("hVal").textContent = "h＝" + P.num(h);
    for (var i = 0; i < cells.length; i++) cells[i].classList.remove("is-hit");
    if (h < 0) {
      cells[0].classList.add("is-hit");
      $("hReadout").innerHTML = "<b>h＝" + P.num(h) + "＜0：括号内是 x＋" + Math.abs(h) + "。</b><small>图象向左平移 " + Math.abs(h) + " 个单位，顶点 (" + P.num(h) + ",0)，对称轴 x＝" + P.num(h) + "。</small>";
    } else if (h > 0) {
      cells[2].classList.add("is-hit");
      $("hReadout").innerHTML = "<b>h＝" + h + "＞0：括号内是 x−" + h + "。</b><small>图象向右平移 " + h + " 个单位，顶点 (" + h + ",0)，对称轴 x＝" + h + "。</small>";
    } else {
      cells[1].classList.add("is-hit");
      $("hReadout").innerHTML = "<b>h＝0：括号内就是 x。</b><small>图象不平移，顶点 (0,0)，对称轴 y 轴。</small>";
    }
  }
  range.addEventListener("input", function () { setH(parseInt(range.value, 10)); });
  setH(parseInt(range.value, 10));
})();

(function () {
  "use strict";
  var $ = C6.$;
  var svg = $("vStage");
  if (!svg) return;
  var o = { x0: 340, y0: 300, ux: 42, uy: 24, xmin: -6, xmax: 6, ymin: -4, ymax: 8, labelStepX: 1, labelStepY: 2 };
  var pl = F.plane(svg, o);
  var drawO = { xmin: -6, xmax: 6, ymin: -4, ymax: 8, px: pl.px, py: pl.py };
  var curve = C6.svg("path", { class: "pcurve pcurve--hot", d: "" }, pl.g);
  var axis = C6.svg("line", { x1: pl.px(0), y1: pl.py(8), x2: pl.px(0), y2: pl.py(-4), class: "psym" }, pl.g);
  var vdot = C6.svg("circle", { cx: pl.px(0), cy: pl.py(0), r: 5, class: "pdot" }, pl.g);
  var vlab = P.label(pl.g, [pl.px(0) + 12, pl.py(0) - 10], "顶点", "plabel", "start");
  var handle = P.hit(pl.g, [pl.px(0), pl.py(0)], 1);
  var box = $("vPick");
  var curA = 1, curH = 2, curK = 1;

  function setState(a, h, k, custom) {
    curA = a; curH = h; curK = k;
    P.draw(curve, function (x) { return a * (x - h) * (x - h) + k; }, drawO);
    axis.setAttribute("x1", pl.px(h));
    axis.setAttribute("x2", pl.px(h));
    vdot.setAttribute("cx", pl.px(h));
    vdot.setAttribute("cy", pl.py(k));
    vlab.setAttribute("x", pl.px(h) + 12);
    vlab.setAttribute("y", pl.py(k) - 10);
    vlab.textContent = "顶点 (" + P.num(h) + "," + P.num(k) + ")";
    handle.setAttribute("cx", pl.px(h));
    handle.setAttribute("cy", pl.py(k));
    $("vExpr").innerHTML = P.vertex(a, h, k) + "<small>拖动顶点可改变 h、k</small>";
    $("vKeyA").querySelector("b").textContent = a > 0 ? "向上" : "向下";
    $("vKeyV").querySelector("b").textContent = P.vertexName(h, k);
    $("vKeyS").querySelector("b").textContent = "x＝" + P.num(h);
    $("vKeyM").querySelector("b").textContent = (a > 0 ? "最小值 " : "最大值 ") + P.num(k);
    var side = a > 0 ? "减小" : "增大";
    var side2 = a > 0 ? "增大" : "减小";
    $("vReadout").innerHTML = "<b>a＝" + P.num(a) + "，" + (a > 0 ? "开口向上" : "开口向下") + "；顶点 (" + P.num(h) + "," + P.num(k) + ")。</b><small>对称轴 x＝" + P.num(h) + "；x＜" + P.num(h) + " 时 y 随 x 增大而" + side + "，x＞" + P.num(h) + " 时 y 随 x 增大而" + side2 + "。</small>";
    if (!custom) Q.setPick(box, "data-case", String(a === 1 && h === 2 && k === 1 ? 1 : (a === -1 && h === -1 && k === 3 ? 2 : 3)));
    else Q.setPick(box, "data-case", "");
  }

  var presets = { "1": [1, 2, 1], "2": [-1, -1, 3], "3": [2, 1, -2] };
  box.querySelectorAll("button").forEach(function (b) {
    b.addEventListener("click", function () {
      var p = presets[b.getAttribute("data-case")];
      setState(p[0], p[1], p[2], false);
    });
  });

  var active = false;
  handle.addEventListener("pointerdown", function (ev) {
    active = true;
    if (ev.preventDefault) ev.preventDefault();
  });
  svg.addEventListener("pointermove", function (ev) {
    if (!active) return;
    var q = C6.pt(svg, ev);
    var h = Math.round((q.x - o.x0) / o.ux);
    var k = Math.round((o.y0 - q.y) / o.uy);
    h = Math.max(-5, Math.min(5, h));
    k = Math.max(-3, Math.min(7, k));
    setState(curA, h, k, true);
  });
  svg.addEventListener("pointerup", function () { active = false; });
  svg.addEventListener("pointercancel", function () { active = false; });

  setState(1, 2, 1, false);
})();
"""

MIS = mis_block([
    ("左加右减记反", "括号内“减几向右，加几向左”：y＝(x−2)² 向右 2 个单位，y＝(x＋2)² 向左 2 个单位。"),
    ("顶点坐标符号写反", "y＝a(x−h)²＋k 的顶点是 <b>(h,k)</b>；例如 y＝(x−2)²＋1 的顶点是 (2,1)，不是 (−2,1)。"),
    ("以为上下平移改变对称轴", "y＝x²＋k 只是上下平移，<b>对称轴仍是 y 轴</b>；左右平移才改变对称轴。"),
    ("把 h、k 当成开口大小", "开口方向与开口大小只由 <b>a</b> 决定；h、k 只决定顶点位置。"),
])

SECTIONS = SECTIONS.replace("__MIS__", MIS).replace("__QUIZ__", quiz_block(_QUIZ))
