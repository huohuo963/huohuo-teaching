# -*- coding: utf-8 -*-
"""23.3 一次函数与方程（组）、不等式：交点、图象上下方、两条直线。"""

from geo import GEO_CSS, GEO_JS, ALG_CSS, ALG_JS
from _base import quiz_block, mis_block
from _func import FUNC_CSS, FUNC_JS

TITLE = "一次函数与方程、不等式"
SUBTITLE = "图象与 x 轴交点的横坐标就是方程的解；图象在 x 轴上方或下方对应不等式的解集；两条直线的交点就是方程组的解。"

GOAL = "用同一条直线 y＝2x−4 串起方程、不等式，再用两条直线说明方程组的解就是交点坐标。对应课本 p134–137。"

EXTRA_CSS = GEO_CSS + ALG_CSS + FUNC_CSS

_QUIZ = [
    {
        "stem": "一次函数 y＝2x−4 的图象与 x 轴交点的坐标是（　）",
        "opts": [("(2,0)", True), ("(0,−4)", False), ("(4,0)", False), ("(0,2)", False)],
        "fb": "令 y＝0，得 2x−4＝0，x＝2，所以交点是 (2,0)。",
    },
    {
        "stem": "方程 2x−4＝0 的解是（　）",
        "opts": [("x＝2", True), ("x＝−2", False), ("x＝4", False), ("x＝0", False)],
        "fb": "2x＝4，所以 x＝2；这也是图象与 x 轴交点的横坐标。",
    },
    {
        "stem": "不等式 2x−4＞0 的解集是（　）",
        "opts": [("x＞2", True), ("x＜2", False), ("x＞−2", False), ("x＜−2", False)],
        "fb": "2x＞4，所以 x＞2；图象在 x 轴上方的部分对应 x＞2。",
    },
    {
        "stem": "方程组 y＝2x−4，y＝−x＋5 的解是（　）",
        "opts": [("x＝3，y＝2", True), ("x＝2，y＝3", False), ("x＝3，y＝−2", False), ("x＝−3，y＝2", False)],
        "fb": "令 2x−4＝−x＋5，得 3x＝9，x＝3；再得 y＝2。交点 (3,2) 就是解。",
    },
    {
        "stem": "一次函数 y＝kx＋b 的图象与 x 轴交于 (3,0)，则方程 kx＋b＝0 的解是（　）",
        "opts": [("x＝3", True), ("x＝0", False), ("x＝−3", False), ("不能确定", False)],
        "fb": "图象与 x 轴交点的横坐标，就是方程 kx＋b＝0 的解。",
    },
]

SECTIONS = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>与方程：交点横坐标就是解</h2></div>
    <p class="sec-sub">拖滑杆改变 x，读出 y；当 y＝0 时，就找到了方程 2x−4＝0 的解。</p>
    <div class="card">
      <div class="plane-stage"><svg id="eqStage" viewBox="0 0 480 350" role="img" aria-label="一次函数与一元一次方程"></svg></div>
      <div class="slider-row">
        <label for="eqRange">x 的值</label>
        <input type="range" id="eqRange" min="0" max="4" step="1" value="3">
        <span class="slider-val" id="eqVal">3</span>
      </div>
      <div class="readout" id="eqReadout"></div>
      <p class="domain-note"><b>对应：</b>令 y＝0，函数 y＝2x−4 就变成方程 2x−4＝0；交点的横坐标就是方程的解。</p>
    </div>
  </section>

  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>与不等式：看图象在 x 轴的上方还是下方</h2></div>
    <p class="sec-sub">点按钮切换 y＞0、y＝0、y＜0，图上会高亮对应的部分。</p>
    <div class="card">
      <div class="plane-stage"><svg id="ineqStage" viewBox="0 0 480 350" role="img" aria-label="一次函数与一元一次不等式"></svg></div>
      <div class="ineq-bar" id="ineqModes">
        <button type="button" data-ineq="gt" class="is-on">y＞0</button>
        <button type="button" data-ineq="eq">y＝0</button>
        <button type="button" data-ineq="lt">y＜0</button>
      </div>
      <div class="readout" id="ineqReadout"></div>
      <p class="domain-note"><b>对应：</b>图象在 x 轴上方的点的横坐标，满足 2x−4＞0；下方则满足 2x−4＜0。</p>
    </div>
  </section>

  <section id="s03">
    <div class="sec-head"><span class="sec-no">03</span><h2>与方程组：两条直线的交点</h2></div>
    <p class="sec-sub">按钮切换两条直线；交点 (3,2) 就是方程组的解。</p>
    <div class="card">
      <div class="plane-stage"><svg id="sysStage" viewBox="0 0 480 350" role="img" aria-label="两条直线的交点与二元一次方程组"></svg></div>
      <div class="line-bar" id="sysModes">
        <button type="button" data-line="1">只看 l₁</button>
        <button type="button" data-line="2">只看 l₂</button>
        <button type="button" data-line="both" class="is-on">两条都看</button>
      </div>
      <div class="readout" id="sysReadout"></div>
      <p class="domain-note"><b>对应：</b>两条直线交点的坐标，同时满足两个解析式，所以就是方程组的解。</p>
    </div>
  </section>

  <section id="s04">
    <div class="sec-head"><span class="sec-no">04</span><h2>四个常见错误</h2></div>
    __MIS__
  </section>

  <section id="s05">
    <div class="sec-head"><span class="sec-no">05</span><h2>小结与中考连接</h2></div>
    <div class="conclusion">
      三个「一次」用一张图统一：<b>方程看 x 轴交点，不等式看图象上下方，方程组看两条直线的交点</b>。图象法是「读」，解析法是「算」，两者要互相验证。
      <p class="transfer"><b>最容易丢分：</b>不等式解集方向写反；方程组解不写成有序数对；只读图不验证；把交点纵坐标当成方程的解。</p>
      <div class="exam">
        <b>长春落点：</b>长春近五年常在选择题、填空题中把方程、不等式与一次函数图象放在一起考；解答题常用两条直线的交点求方程组的解，再解释实际意义。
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
  <h2>教师模式 · 23.3 一次函数与方程、不等式</h2>
  <p>2024 人教版八下第二十三章 23.3（p134–137）。核对日期 2026-12-03。</p>

  <h3>本节目标</h3>
  <p>理解一次函数图象与 x 轴交点的横坐标就是对应一元一次方程的解；理解图象在 x 轴上方/下方与不等式解集的关系；理解两条直线交点坐标就是二元一次方程组的解。</p>

  <h3>3 分钟开场</h3>
  <p>先问「方程 2x−4＝0 的解是多少」，学生算出 x＝2。再画 y＝2x−4 的图象，问「图象与 x 轴交在哪里」，把「解」与「交点横坐标」对上。</p>

  <h3>板书提纲</h3>
  <ol>
    <li>方程：kx＋b＝0 的解 ⇔ 图象与 x 轴交点的横坐标。</li>
    <li>不等式：kx＋b＞0 ⇔ 图象在 x 轴上方部分的横坐标范围。</li>
    <li>方程组：两条直线交点 (x,y) 就是方程组的解。</li>
    <li>图象法读数，解析法验算。</li>
  </ol>

  <h3>最容易错的地方</h3>
  <p>学生容易把交点的纵坐标当成方程的解。屏幕上始终把交点标成 (2,0)，强调「方程的解是横坐标 2」。不等式方向也常写反，用「上方对应大于」帮助学生建立图象直觉。</p>

  <h3>易错点</h3>
  <ol>
    <li>把交点纵坐标当成方程的解。</li>
    <li>不等式解集方向写反。</li>
    <li>方程组解不写成 x＝…，y＝… 的形式。</li>
    <li>只读图，不用解析式验证。</li>
  </ol>

  <h3>与中考的衔接</h3>
  <p>长春卷常把一次函数图象与方程、不等式综合在选择题、填空题中，解答题则用两条直线交点求方程组。要求学生先写出「交点坐标」，再回到方程或不等式作答。</p>

  <h3>课后 1 题</h3>
  <p>一次函数 y＝−2x＋6 的图象与 x 轴交于何处？方程 −2x＋6＝0 的解是什么？答：交于 (3,0)；解是 x＝3。</p>

  <h3>离线使用</h3>
  <p>本页单文件，无网络请求；手机竖屏可用，投影模式在右上角，按 T 开教师模式。</p>
"""

SCRIPT = GEO_JS + ALG_JS + FUNC_JS + r"""
(function () {
  "use strict";
  var $ = C6.$;
  var svg = $("eqStage");
  if (!svg) return;

  var plane = F.plane(svg, {
    x0: 90, y0: 190, ux: 60, uy: 30,
    xmin: -1, xmax: 5, ymin: -5, ymax: 5,
    labelStepX: 1, labelStepY: 1
  });
  F.seg(svg, [plane.px(0), plane.py(-4)], [plane.px(4), plane.py(4)]);
  F.openDot(svg, [plane.px(2), plane.py(0)], 6);
  F.text(svg, [plane.px(2) + 24, plane.py(0) - 12], "(2,0)", "plane-label--sm");

  var markG = C6.svg("g", {}, svg);
  var mv = C6.svg("line", { x1: 0, y1: 0, x2: 0, y2: 0, class: "guide" }, markG);
  var mh = C6.svg("line", { x1: 0, y1: 0, x2: 0, y2: 0, class: "guide" }, markG);
  var markDot = F.dot(markG, [0, 0]);

  function eqDraw(x) {
    var y = 2 * x - 4;
    var mx = plane.px(x), my = plane.py(y);
    mv.setAttribute("x1", mx);
    mv.setAttribute("x2", mx);
    mv.setAttribute("y1", plane.py(0));
    mv.setAttribute("y2", my);
    mh.setAttribute("x1", plane.px(0));
    mh.setAttribute("x2", mx);
    mh.setAttribute("y1", my);
    mh.setAttribute("y2", my);
    markDot.setAttribute("cx", mx);
    markDot.setAttribute("cy", my);
    $("eqVal").textContent = String(x);
    if (y === 0) {
      $("eqReadout").innerHTML = "<b>x＝2 时 y＝0：图象与 x 轴交于 (2,0)。</b><small>所以方程 2x−4＝0 的解是 x＝2。</small>";
    } else if (y > 0) {
      $("eqReadout").innerHTML = "<b>x＝" + x + " 时 y＝" + y + "，图象在 x 轴上方。</b><small>这一段对应 y＞0，也就是 2x−4＞0。</small>";
    } else {
      $("eqReadout").innerHTML = "<b>x＝" + x + " 时 y＝" + F.num(y) + "，图象在 x 轴下方。</b><small>这一段对应 y＜0，也就是 2x−4＜0。</small>";
    }
  }

  F.range("eqRange", eqDraw);
  eqDraw(3);
})();

(function () {
  "use strict";
  var $ = C6.$;
  var svg = $("ineqStage");
  if (!svg) return;

  var plane = F.plane(svg, {
    x0: 90, y0: 190, ux: 60, uy: 30,
    xmin: -1, xmax: 5, ymin: -5, ymax: 5,
    labelStepX: 1, labelStepY: 1
  });
  F.seg(svg, [plane.px(0), plane.py(-4)], [plane.px(4), plane.py(4)], "curve--muted");
  var above = F.seg(svg, [plane.px(2), plane.py(0)], [plane.px(4), plane.py(4)], "curve--hot");
  var below = F.seg(svg, [plane.px(0), plane.py(-4)], [plane.px(2), plane.py(0)], "curve--hot");
  above.classList.add("fade");
  below.classList.add("fade");
  F.dot(svg, [plane.px(2), plane.py(0)]);
  F.text(svg, [plane.px(2) + 24, plane.py(0) - 12], "(2,0)", "plane-label--sm");

  function ineqShow(key) {
    above.style.opacity = key === "gt" ? "1" : (key === "eq" ? "0.22" : "0.1");
    below.style.opacity = key === "lt" ? "1" : (key === "eq" ? "0.22" : "0.1");
    if (key === "gt") {
      $("ineqReadout").innerHTML = "<b>y＞0，即 2x−4＞0，解集是 x＞2。</b><small>对应图象在 x 轴上方的部分。</small>";
    } else if (key === "eq") {
      $("ineqReadout").innerHTML = "<b>y＝0，即 2x−4＝0，解是 x＝2。</b><small>对应图象与 x 轴的交点 (2,0)。</small>";
    } else {
      $("ineqReadout").innerHTML = "<b>y＜0，即 2x−4＜0，解集是 x＜2。</b><small>对应图象在 x 轴下方的部分。</small>";
    }
  }

  var btns = $("ineqModes").querySelectorAll("button");
  btns.forEach(function (b) {
    b.addEventListener("click", function () {
      btns.forEach(function (x) { x.classList.toggle("is-on", x === b); });
      ineqShow(b.getAttribute("data-ineq"));
    });
  });
  ineqShow("gt");
})();

(function () {
  "use strict";
  var $ = C6.$;
  var svg = $("sysStage");
  if (!svg) return;

  var plane = F.plane(svg, {
    x0: 80, y0: 230, ux: 55, uy: 22,
    xmin: -1, xmax: 6, ymin: -5, ymax: 6,
    labelStepX: 1, labelStepY: 2
  });
  var l1 = C6.svg("g", { class: "fade" }, svg);
  F.seg(l1, [plane.px(0), plane.py(-4)], [plane.px(5), plane.py(6)]);
  F.text(l1, [plane.px(5) - 30, plane.py(6) - 12], "l₁", "plane-label");

  var l2 = C6.svg("g", { class: "fade" }, svg);
  F.seg(l2, [plane.px(0), plane.py(5)], [plane.px(5), plane.py(0)]);
  F.text(l2, [plane.px(5) - 30, plane.py(0) + 24], "l₂", "plane-label");

  var inter = C6.svg("g", { class: "fade" }, svg);
  F.dot(inter, [plane.px(3), plane.py(2)]);
  F.text(inter, [plane.px(3) + 28, plane.py(2) - 10], "(3,2)", "plane-label");

  function sysShow(key) {
    l1.style.opacity = key === "2" ? "0.1" : "1";
    l2.style.opacity = key === "1" ? "0.1" : "1";
    inter.style.opacity = key === "both" ? "1" : "0.1";
    if (key === "both") {
      $("sysReadout").innerHTML = "<b>交点 (3,2) 同时满足两个解析式。</b><small>所以方程组 y＝2x−4，y＝−x＋5 的解是 x＝3，y＝2。</small>";
    } else if (key === "1") {
      $("sysReadout").innerHTML = "<b>只看 l₁：y＝2x−4 上的每个点都是它的一个解。</b><small>一条直线对应无数组解，需要另一条直线才能确定唯一的交点。</small>";
    } else {
      $("sysReadout").innerHTML = "<b>只看 l₂：y＝−x＋5 上的每个点都是它的一个解。</b><small>两条直线的公共点才是方程组的解。</small>";
    }
  }

  var btns = $("sysModes").querySelectorAll("button");
  btns.forEach(function (b) {
    b.addEventListener("click", function () {
      btns.forEach(function (x) { x.classList.toggle("is-on", x === b); });
      sysShow(b.getAttribute("data-line"));
    });
  });
  sysShow("both");
})();
"""

MIS = mis_block([
    ("把交点纵坐标当成方程的解", "方程 kx＋b＝0 的解是图象与 x 轴交点的<b>横坐标</b>，不是纵坐标。"),
    ("不等式解集方向写反", "k＞0 时，图象在 x 轴上方的部分对应 <b>x＞−b/k</b>；先看图象上下，再写方向。"),
    ("方程组解不写有序数对", "方程组的解要写成 <b>x＝…，y＝…</b> 的形式，对应交点坐标。"),
    ("只读图不验证", "图象法读数后，把交点坐标代回两个解析式验算，避免看错刻度。"),
])

SECTIONS = SECTIONS.replace("__MIS__", MIS).replace("__QUIZ__", quiz_block(_QUIZ))
