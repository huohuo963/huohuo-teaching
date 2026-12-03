# -*- coding: utf-8 -*-
"""22.1.1 变量、常量与函数的概念：行程模型、唯一对应、取值范围。"""

from geo import GEO_CSS, GEO_JS, ALG_CSS, ALG_JS
from _base import quiz_block, mis_block
from _func import FUNC_CSS, FUNC_JS

TITLE = "变量、常量与函数"
SUBTITLE = "在一个变化过程中，给定自变量的每一个值，函数值都唯一确定；还要会写自变量的取值范围。"

GOAL = "先用匀速行驶的行程问题分清变量与常量，再用「一个 x 是否只对应一个 y」判断函数，最后把分母、根号、实际意义三类取值范围看稳。对应课本 p97–106。"

EXTRA_CSS = GEO_CSS + ALG_CSS + FUNC_CSS

_QUIZ = [
    {
        "stem": "在 s＝60t 中，常量是（　）",
        "opts": [("60", True), ("t", False), ("s", False), ("s 和 t", False)],
        "fb": "60 是速度，在行驶过程中保持不变，是常量；t、s 可以取不同的值，是变量。",
    },
    {
        "stem": "下列关系式中，y 是 x 的函数的是（　）",
        "opts": [("y＝2x＋1", True), ("y²＝x", False), ("|y|＝x", False), ("x²＋y²＝4", False)],
        "fb": "y＝2x＋1 中，每一个 x 都有唯一确定的 y；其余三个式子中，一个 x 可能对应两个 y。",
    },
    {
        "stem": "函数 y＝1/(x−3) 中，自变量 x 的取值范围是（　）",
        "opts": [("x≠3", True), ("x≥3", False), ("x＞3", False), ("全体实数", False)],
        "fb": "分母不能为 0，所以 x−3≠0，即 x≠3。",
    },
    {
        "stem": "函数 y＝2x＋1 中，当 x＝3 时，函数值是（　）",
        "opts": [("7", True), ("6", False), ("5", False), ("3", False)],
        "fb": "把 x＝3 代入：y＝2×3＋1＝7。函数值是一个具体的数。",
    },
    {
        "stem": "用图象判断 y 是否为 x 的函数，正确的方法是（　）",
        "opts": [("作任意一条垂直于 x 轴的直线，与图象最多有一个交点", True), ("作任意一条垂直于 y 轴的直线，与图象最多有一个交点", False), ("图象必须是直线", False), ("图象必须过原点", False)],
        "fb": "函数的定义要求一个 x 只对应一个 y；垂直于 x 轴的直线正好固定 x，看它与图象的交点个数。",
    },
]

SECTIONS = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>变量与常量：谁在变，谁不变</h2></div>
    <p class="sec-sub">汽车以 60 km/h 匀速行驶，拖滑杆改变时间 t，观察路程 s 怎样跟着变。</p>
    <div class="card">
      <div class="plane-stage"><svg id="carStage" viewBox="0 0 480 240" role="img" aria-label="匀速行驶的行程示意"></svg></div>
      <div class="slider-row">
        <label for="carRange">行驶时间 t（h）</label>
        <input type="range" id="carRange" min="0" max="6" step="1" value="3">
        <span class="slider-val" id="carVal">3</span>
      </div>
      <div class="readout" id="carReadout"></div>
      <p class="domain-note"><b>分清：</b>速度 60 保持不变，是常量；时间 t 与路程 s 可以取不同的值，是变量。</p>
    </div>
  </section>

  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>唯一对应：一个 x 只能配一个 y</h2></div>
    <p class="sec-sub">拖竖线与图象相交，数一数交点个数；再切换两种对应关系，比较它们的不同。</p>
    <div class="card">
      <div class="plane-stage"><svg id="relStage" viewBox="0 0 480 300" role="img" aria-label="用竖线检验函数关系"></svg></div>
      <div class="domain-tabs" id="relModes">
        <button type="button" data-rel="fn" class="is-on">关系① 每个 x 只有一个 y</button>
        <button type="button" data-rel="not">关系② x＝2 对应两个 y</button>
      </div>
      <div class="readout" id="relReadout"></div>
      <p class="domain-note"><b>竖线检验：</b>任意一条垂直于 x 轴的直线，如果与图象最多只有一个交点，y 就是 x 的函数。</p>
    </div>
  </section>

  <section id="s03">
    <div class="sec-head"><span class="sec-no">03</span><h2>自变量取值范围：三类常见限制</h2></div>
    <p class="sec-sub">点按钮切换函数，数轴上有颜色的部分就是 x 能取的范围。</p>
    <div class="card">
      <div class="plane-stage"><svg id="domainStage" viewBox="0 0 480 180" role="img" aria-label="自变量取值范围的数轴表示"></svg></div>
      <div class="domain-tabs" id="domainModes">
        <button type="button" data-domain="all" class="is-on">y＝2x＋1</button>
        <button type="button" data-domain="hole">y＝1/(x−2)</button>
        <button type="button" data-domain="ray">y＝√(x−1)</button>
      </div>
      <div class="readout" id="domainReadout"></div>
      <ul class="rule-list">
        <li><b>分母不为 0：</b>含分式的函数，先让分母不等于 0。</li>
        <li><b>二次根号下非负：</b>√(x−1) 要有意义，必须 x−1≥0。</li>
        <li><b>符合实际意义：</b>时间、路程、人数等还要满足实际情境的限制。</li>
      </ul>
    </div>
  </section>

  <section id="s04">
    <div class="sec-head"><span class="sec-no">04</span><h2>四个常见错误</h2></div>
    __MIS__
  </section>

  <section id="s05">
    <div class="sec-head"><span class="sec-no">05</span><h2>小结与中考连接</h2></div>
    <div class="conclusion">
      函数概念抓住三句话：<b>两个变量、一个变化过程、每一个 x 的值只对应一个 y</b>。判断时先看是否「唯一确定」，再写取值范围。
      <p class="transfer"><b>最容易丢分：</b>把「一个 x 对应两个 y」的图象当成函数；取值范围只写「全体实数」；把函数值当成函数本身。</p>
      <div class="exam">
        <b>长春落点：</b>近五年长春卷常在选择题、填空题中直接考函数概念与自变量取值范围，也常在解答题的实际情境中先写函数关系式。第一步都是「分清变量、写清范围」。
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
  <h2>教师模式 · 22.1.1 变量、常量与函数</h2>
  <p>2024 人教版八下第二十二章 22.1（p97–106）。核对日期 2026-12-03。</p>

  <h3>本节目标</h3>
  <p>能在具体情境中分清变量与常量；理解函数定义中「唯一确定」的含义；会求简单函数的自变量取值范围；知道函数值是一个具体的数。</p>

  <h3>3 分钟开场</h3>
  <p>先问「汽车匀速行驶时，哪些量在变，哪些量不变」。让学生说 t、s 与 60 的区别，再把 t 从 0 拖到 6，追问「给定一个 t，s 会不会有两种可能」。把「唯一确定」四个字写在黑板上。</p>

  <h3>板书提纲</h3>
  <ol>
    <li>变量：可以取不同数值的量；常量：始终不变的量。</li>
    <li>函数：两个变量 x、y，对 x 的每一个确定的值，y 都有唯一确定的值与之对应。</li>
    <li>自变量取值范围：分母≠0；根号下≥0；符合实际意义。</li>
    <li>函数值：把自变量的值代入解析式，算出的结果。</li>
  </ol>

  <h3>最容易错的地方</h3>
  <p>学生容易把「一个 x 对应两个 y」的图象仍叫函数。屏幕上用竖线检验：关系①无论竖线移到哪里都只有一个交点；关系②在 x＝2 处有两个交点。让学生自己数，而不是背定义。</p>

  <h3>易错点</h3>
  <ol>
    <li>把变量与方程中的未知数混为一谈。</li>
    <li>忽略「唯一确定」，看到曲线就说是函数。</li>
    <li>取值范围只写「全体实数」。</li>
    <li>把函数值写成含 x 的式子。</li>
  </ol>

  <h3>与中考的衔接</h3>
  <p>长春近五年常在选择题、填空题中考查函数概念与取值范围，并在解答题的实际问题中要求先写函数关系式。要求学生养成「先写范围、再写关系」的习惯。</p>

  <h3>课后 1 题</h3>
  <p>函数 y＝√(x−2) 中，自变量 x 的取值范围是什么？当 x＝6 时函数值是多少？答：x≥2；y＝2。</p>

  <h3>离线使用</h3>
  <p>本页单文件，无网络请求；手机竖屏可用，投影模式在右上角，按 T 开教师模式。</p>
"""

SCRIPT = GEO_JS + ALG_JS + FUNC_JS + r"""
(function () {
  "use strict";
  var $ = C6.$;
  var st = $("carStage");
  if (!st) return;

  var roadY = 130;
  C6.svg("line", { x1: 60, y1: roadY, x2: 420, y2: roadY, stroke: "#d8c9ac", "stroke-width": 9, "stroke-linecap": "round" }, st);
  C6.svg("line", { x1: 60, y1: roadY, x2: 420, y2: roadY, stroke: "#b9863c", "stroke-width": 1.4, "stroke-dasharray": "8 7" }, st);
  var i;
  for (i = 0; i <= 6; i++) {
    var tx = 60 + 60 * i;
    C6.svg("line", { x1: tx, y1: roadY - 8, x2: tx, y2: roadY + 8, stroke: "#8a7a60", "stroke-width": 1.4 }, st);
    C6.svg("text", { x: tx, y: 162, "font-size": 12.5, fill: "#5f5443", "text-anchor": "middle" }, st).textContent = String(i);
  }
  C6.svg("text", { x: 240, y: 56, "font-size": 14, fill: "#5f5443", "text-anchor": "middle" }, st).textContent = "速度 60 km/h（常量）";
  C6.svg("text", { x: 240, y: 190, "font-size": 12.5, fill: "#96886f", "text-anchor": "middle" }, st).textContent = "行驶时间 t（h）";

  var carGroup = C6.svg("g", {}, st);
  C6.svg("rect", { x: 0, y: 0, width: 38, height: 22, rx: 5, fill: "#a3541f", stroke: "#83401a", "stroke-width": 1.4 }, carGroup);
  C6.svg("rect", { x: 6, y: 5, width: 12, height: 8, rx: 2, fill: "#fff8ec" }, carGroup);
  C6.svg("rect", { x: 21, y: 5, width: 10, height: 8, rx: 2, fill: "#fff8ec" }, carGroup);
  C6.svg("circle", { cx: 10, cy: 24, r: 5, fill: "#5f5443" }, carGroup);
  C6.svg("circle", { cx: 29, cy: 24, r: 5, fill: "#5f5443" }, carGroup);

  function carDraw(t) {
    carGroup.setAttribute("transform", "translate(" + (60 + 60 * t - 19) + " 98)");
    $("carVal").textContent = String(t);
    $("carReadout").innerHTML = "<b>t＝" + t + " h，s＝60×" + t + "＝" + (60 * t) + " km</b>" +
      "<small>常量：60；变量：t、s。给定一个 t，s 只有唯一确定的值，所以 s 是 t 的函数。</small>";
  }
  F.range("carRange", carDraw);
  carDraw(3);
})();

(function () {
  "use strict";
  var $ = C6.$;
  var svg = $("relStage");
  if (!svg) return;

  var plane = F.plane(svg, {
    x0: 70, y0: 250, ux: 70, uy: 28,
    xmin: 0, xmax: 5, ymin: 0, ymax: 8,
    labelStepX: 1, labelStepY: 1
  });

  var fnG = C6.svg("g", { class: "fade" }, svg);
  F.seg(fnG, [plane.px(0), plane.py(0)], [plane.px(4), plane.py(8)]);
  F.dot(fnG, [plane.px(1), plane.py(2)]);
  F.dot(fnG, [plane.px(2), plane.py(4)]);
  F.dot(fnG, [plane.px(3), plane.py(6)]);
  F.dot(fnG, [plane.px(4), plane.py(8)]);
  F.text(fnG, [plane.px(4) + 18, plane.py(8) - 6], "(4,8)", "plane-label--sm");

  var badG = C6.svg("g", { class: "fade" }, svg);
  F.path(badG, [
    [plane.px(1), plane.py(3)], [plane.px(2), plane.py(5)],
    [plane.px(2), plane.py(2)], [plane.px(3), plane.py(5)],
    [plane.px(4), plane.py(7)]
  ]);
  F.dot(badG, [plane.px(1), plane.py(3)]);
  F.dot(badG, [plane.px(2), plane.py(5)]);
  F.dot(badG, [plane.px(2), plane.py(2)]);
  F.dot(badG, [plane.px(3), plane.py(5)]);
  F.dot(badG, [plane.px(4), plane.py(7)], "dot--soft");
  F.text(badG, [plane.px(2) + 24, plane.py(5) - 4], "(2,5)", "plane-label--sm");
  F.text(badG, [plane.px(2) + 24, plane.py(2) + 14], "(2,2)", "plane-label--sm");

  var guideG = C6.svg("g", {}, svg);
  var guideLine = C6.svg("line", { x1: 0, y1: 0, x2: 0, y2: 0, class: "guide" }, guideG);
  var guideHit = G.circle(svg, [0, 0], 14, { fill: "transparent", "data-snap": "1", stroke: "none" });

  var mode = "fn", k = 2;

  function relDraw() {
    var x = plane.px(k);
    guideLine.setAttribute("x1", x);
    guideLine.setAttribute("x2", x);
    guideLine.setAttribute("y1", plane.py(0));
    guideLine.setAttribute("y2", plane.py(8));
    guideHit.setAttribute("cx", x);
    guideHit.setAttribute("cy", plane.py(0));
    fnG.style.opacity = mode === "fn" ? "1" : "0.1";
    badG.style.opacity = mode === "fn" ? "0.1" : "1";
    if (mode === "fn") {
      $("relReadout").innerHTML = "<b>竖线在 x＝" + k + "，与图象只有 1 个交点。</b>" +
        "<small>无论竖线移到哪里，交点都不超过 1 个，所以关系①中 y 是 x 的函数。</small>";
    } else if (k === 2) {
      $("relReadout").innerHTML = "<b>竖线在 x＝2，与图象有 2 个交点：(2,5) 和 (2,2)。</b>" +
        "<small>一个 x 对应两个 y，所以关系②中 y 不是 x 的函数。</small>";
    } else {
      $("relReadout").innerHTML = "<b>竖线在 x＝" + k + "，只有 1 个交点。</b>" +
        "<small>但竖线移到 x＝2 时会出现 2 个交点，所以整体上 y 不是 x 的函数。</small>";
    }
  }

  G.drag(svg, guideHit, function (p) {
    k = Math.max(1, Math.min(4, Math.round((p.x - plane.x0) / plane.ux)));
    relDraw();
  });

  var relBtns = $("relModes").querySelectorAll("button");
  relBtns.forEach(function (b) {
    b.addEventListener("click", function () {
      relBtns.forEach(function (x) { x.classList.toggle("is-on", x === b); });
      mode = b.getAttribute("data-rel");
      relDraw();
    });
  });
  relDraw();
})();

(function () {
  "use strict";
  var $ = C6.$;
  var svg = $("domainStage");
  if (!svg) return;

  var baseX = 150, unit = 45, lineY = 96;
  C6.svg("line", { x1: baseX - 90, y1: lineY, x2: baseX + 270, y2: lineY, stroke: "#8a7a60", "stroke-width": 1.6 }, svg);
  var x;
  for (x = -2; x <= 6; x++) {
    var px = baseX + unit * x;
    C6.svg("line", { x1: px, y1: lineY - 6, x2: px, y2: lineY + 6, stroke: "#8a7a60", "stroke-width": 1.4 }, svg);
    C6.svg("text", { x: px, y: lineY + 24, "font-size": 12.5, fill: "#5f5443", "text-anchor": "middle" }, svg).textContent = F.num(x);
  }
  C6.svg("text", { x: baseX + 290, y: lineY + 5, "font-size": 14, fill: "#5f5443" }, svg).textContent = "x";

  var dAll = C6.svg("g", { class: "fade" }, svg);
  C6.svg("line", { x1: baseX - 90, y1: lineY, x2: baseX + 270, y2: lineY, stroke: "#a3541f", "stroke-width": 5, "stroke-linecap": "round" }, dAll);

  var dHole = C6.svg("g", { class: "fade" }, svg);
  C6.svg("line", { x1: baseX - 90, y1: lineY, x2: baseX + 2 * unit - 6, y2: lineY, stroke: "#a3541f", "stroke-width": 5, "stroke-linecap": "round" }, dHole);
  C6.svg("line", { x1: baseX + 2 * unit + 6, y1: lineY, x2: baseX + 270, y2: lineY, stroke: "#a3541f", "stroke-width": 5, "stroke-linecap": "round" }, dHole);
  F.openDot(dHole, [baseX + 2 * unit, lineY], 6);
  F.text(dHole, [baseX + 2 * unit, lineY - 16], "x≠2", "plane-label");

  var dRay = C6.svg("g", { class: "fade" }, svg);
  C6.svg("line", { x1: baseX + unit, y1: lineY, x2: baseX + 270, y2: lineY, stroke: "#a3541f", "stroke-width": 5, "stroke-linecap": "round" }, dRay);
  F.dot(dRay, [baseX + unit, lineY]);
  F.text(dRay, [baseX + unit + 28, lineY - 16], "x≥1", "plane-label");

  function domainShow(which) {
    dAll.style.opacity = which === "all" ? "1" : "0.08";
    dHole.style.opacity = which === "hole" ? "1" : "0.08";
    dRay.style.opacity = which === "ray" ? "1" : "0.08";
    if (which === "all") {
      $("domainReadout").innerHTML = "<b>y＝2x＋1：x 取全体实数。</b><small>没有分母、没有根号，也没有实际限制。</small>";
    } else if (which === "hole") {
      $("domainReadout").innerHTML = "<b>y＝1/(x−2)：x≠2。</b><small>分母 x−2 不能为 0，所以把 x＝2 挖去。</small>";
    } else {
      $("domainReadout").innerHTML = "<b>y＝√(x−1)：x≥1。</b><small>被开方数 x−1 非负，所以从 1 开始向右取。</small>";
    }
  }

  var domainBtns = $("domainModes").querySelectorAll("button");
  domainBtns.forEach(function (b) {
    b.addEventListener("click", function () {
      domainBtns.forEach(function (x) { x.classList.toggle("is-on", x === b); });
      domainShow(b.getAttribute("data-domain"));
    });
  });
  domainShow("all");
})();
"""

MIS = mis_block([
    ("把变量当成未知数", "变量是在变化过程中可以取不同数值的量；未知数是方程中待求的数，两者不是一回事。"),
    ("忽略「唯一确定」", "函数要求每一个 x 的值只对应一个 y；一个 x 对应两个 y，就不是函数。"),
    ("取值范围只写「全体实数」", "先看分母是否为 0、根号下是否非负，再看是否符合实际意义。"),
    ("把函数值写成函数", "函数值是一个具体的数，例如 x＝3 时 y＝7；它不是整个关系式。"),
])

SECTIONS = SECTIONS.replace("__MIS__", MIS).replace("__QUIZ__", quiz_block(_QUIZ))
