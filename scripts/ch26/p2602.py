# -*- coding: utf-8 -*-
"""26.2.1 y＝ax² 的图象和性质：描点画图、a 的作用、增减性与最值。"""

from _base import quiz_block, mis_block
from _func import FUNC_CSS, FUNC_JS
from _eq25 import EQ_CSS, EQ_JS
from _parab import PARAB_CSS, PARAB_JS

TITLE = "y＝ax² 的图象和性质"
SUBTITLE = "二次函数 y＝ax² 的图象是一条抛物线，顶点在原点，对称轴是 y 轴；a 决定开口方向与开口大小。"
GOAL = "先用描点法画出 y＝x²，确认图象是抛物线；再改变 a 的符号与大小，比较开口方向、开口大小；最后在对称轴两侧判断增减性与最值。对应课本 p33–35。"

EXTRA_CSS = FUNC_CSS + EQ_CSS + PARAB_CSS

_QUIZ = [
    {
        "stem": "抛物线 y＝−3x² 的开口方向是（　）",
        "opts": [("向下", True), ("向上", False), ("向左", False), ("向右", False)],
        "fb": "a＝−3＜0，所以抛物线开口向下。",
    },
    {
        "stem": "抛物线 y＝2x² 的对称轴是（　）",
        "opts": [("y 轴", True), ("x 轴", False), ("直线 x＝2", False), ("直线 y＝2", False)],
        "fb": "y＝ax² 的图象关于 y 轴对称，对称轴是 y 轴，也就是直线 x＝0。",
    },
    {
        "stem": "抛物线 y＝x² 的顶点坐标是（　）",
        "opts": [("(0,0)", True), ("(1,0)", False), ("(0,1)", False), ("(1,1)", False)],
        "fb": "当 x＝0 时 y＝0，顶点是原点 (0,0)，也是图象的最低点。",
    },
    {
        "stem": "对于 y＝x²，当 x＜0 时，y 随 x 的增大而（　）",
        "opts": [("减小", True), ("增大", False), ("不变", False), ("先增后减", False)],
        "fb": "抛物线在 y 轴左侧下降，所以 x＜0 时 y 随 x 增大而减小；x＞0 时才增大。",
    },
    {
        "stem": "比较 y＝2x² 与 y＝5x² 的开口大小，正确的是（　）",
        "opts": [("y＝5x² 的开口更小", True), ("y＝2x² 的开口更小", False), ("两抛物线开口一样大", False), ("无法比较", False)],
        "fb": "|a| 越大，开口越小；5＞2，所以 y＝5x² 的开口更小。",
    },
]

SECTIONS = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>描点法画 y＝x²</h2></div>
    <p class="sec-sub">按「列表→描点→连线→看形状→找顶点」五步画图，点「下一步」逐步出现。</p>
    <div class="card">
      <div class="parab-stage"><svg id="plotStage" viewBox="0 0 680 440" role="img" aria-label="y＝x² 的图象"></svg></div>
      <table class="y-table">
        <tr><th>x</th><td>−3</td><td>−2</td><td>−1</td><td>0</td><td>1</td><td>2</td><td>3</td></tr>
        <tr><th>y＝x²</th><td>9</td><td>4</td><td>1</td><td>0</td><td>1</td><td>4</td><td>9</td></tr>
      </table>
      <div class="qsteps" id="plotSteps">
        <span><em>列表</em>取 x＝−3，−2，−1，0，1，2，3，算出对应的 y 值。</span>
        <span><em>描点</em>把 7 组对应值在坐标纸上描成 7 个点。</span>
        <span><em>连线</em>用平滑曲线按顺序连接，两边向上无限伸展。</span>
        <span><em>看形状</em>这条曲线叫<b>抛物线</b>，它关于 <b>y 轴</b>对称。</span>
        <span><em>找顶点</em>最低点是 <b>(0,0)</b>，叫抛物线的顶点，也是最小值点。</span>
      </div>
      <div class="readout" id="plotReadout"></div>
      <div class="step-tools">
        <button class="btn btn--primary" type="button" id="plotNext">下一步</button>
        <button class="btn" type="button" id="plotReset">重来</button>
        <span class="step-count" id="plotCount">第 0 / 5 步</span>
      </div>
      <p class="domain-note"><b>依据：</b>列表、描点、连线是画函数图象的基本方法；平滑曲线不能画成折线。</p>
    </div>
  </section>

  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>a 的作用：开口方向与开口大小</h2></div>
    <p class="sec-sub">点按钮切换 a 的值，比较 y＝ax² 与 y＝x²（浅色）的开口。</p>
    <div class="card">
      <div class="parab-stage"><svg id="aStage" viewBox="0 0 680 440" role="img" aria-label="y＝ax² 的开口比较"></svg></div>
      <div class="qpick" id="aPick">
        <button type="button" data-case="1" class="is-on">a＝1</button>
        <button type="button" data-case="2">a＝2</button>
        <button type="button" data-case="3">a＝3</button>
        <button type="button" data-case="-1">a＝−1</button>
        <button type="button" data-case="-2">a＝−2</button>
        <button type="button" data-case="-3">a＝−3</button>
      </div>
      <div class="eq-main" id="aExpr">y＝x²<small>a 决定开口方向与开口大小</small></div>
      <div class="readout" id="aReadout"></div>
      <p class="domain-note"><b>规律：</b>a＞0 开口向上，a＜0 开口向下；|a| 越大，开口越小。</p>
    </div>
  </section>

  <section id="s03">
    <div class="sec-head"><span class="sec-no">03</span><h2>增减性与最值：分对称轴两侧看</h2></div>
    <p class="sec-sub">点按钮切换 x＜0、x＞0、x＝0 三种情况，观察图象的升降。</p>
    <div class="card">
      <div class="parab-stage"><svg id="monoStage" viewBox="0 0 680 440" role="img" aria-label="y＝x² 的增减性"></svg></div>
      <div class="qpick" id="monoPick">
        <button type="button" data-mode="left" class="is-on">x＜0</button>
        <button type="button" data-mode="right">x＞0</button>
        <button type="button" data-mode="vertex">x＝0</button>
      </div>
      <div class="readout" id="monoReadout"></div>
      <p class="domain-note"><b>关键：</b>不能笼统说“y 随 x 增大而增大”，必须分 x＜0 与 x＞0 两段。</p>
    </div>
  </section>

  <section id="s04">
    <div class="sec-head"><span class="sec-no">04</span><h2>四个常见错误</h2></div>
    __MIS__
  </section>

  <section id="s05">
    <div class="sec-head"><span class="sec-no">05</span><h2>小结与中考连接</h2></div>
    <div class="conclusion">
      y＝ax² 的图象是<b>抛物线</b>，顶点是<b>原点 (0,0)</b>，对称轴是<b>y 轴</b>。a＞0 时开口向上，有最小值 0；a＜0 时开口向下，有最大值 0。|a| 越大，开口越小。增减性要分 x＜0 和 x＞0 两段说。
      <p class="transfer"><b>最容易丢分：</b>把 a＜0 说成开口向上；把 |a| 越大说成开口越大；把对称轴说成 x 轴；增减性不分段。</p>
      <div class="exam">
        <b>长春落点：</b>长春近五年常在选择题、填空题中直接考 y＝ax² 的开口方向、对称轴、顶点与增减性；它也是后续 y＝a(x−h)²＋k 与一般式综合题的基础，图象特征记错会连锁丢分。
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
  <h2>教师模式 · 26.2.1 y＝ax² 的图象和性质</h2>
  <p>2024 人教版九上第二十六章 26.2.1（p33–35）。核对日期 2026-12-03。</p>

  <h3>本节目标</h3>
  <p>会用描点法画 y＝ax² 的图象；理解抛物线的开口方向、对称轴、顶点与 a 的关系；会在对称轴两侧判断增减性并求最值。</p>

  <h3>3 分钟开场</h3>
  <p>先让学生取 x＝−3，−2，−1，0，1，2，3 算 y＝x²，再在坐标纸上描点。问“这些点连起来像什么”，引出抛物线；再问“它关于哪条直线对称”，引出 y 轴与顶点。</p>

  <h3>板书提纲</h3>
  <ol>
    <li>y＝ax² 的图象是抛物线，顶点 (0,0)，对称轴 y 轴。</li>
    <li>a＞0 开口向上；a＜0 开口向下。</li>
    <li>|a| 越大，开口越小。</li>
    <li>x＜0 与 x＞0 两段分别判断增减性。</li>
    <li>a＞0 最小值 0；a＜0 最大值 0。</li>
  </ol>

  <h3>最容易错的地方</h3>
  <p>学生容易把“|a| 越大开口越大”说反；也常把增减性笼统成“一直增大”。屏幕上用同一坐标纸叠加 y＝x² 与 y＝ax²，并用浅色参考曲线对比，让开口大小可见。</p>

  <h3>易错点</h3>
  <ol>
    <li>a＜0 时仍说开口向上。</li>
    <li>把 |a| 越大说成开口越大。</li>
    <li>把对称轴说成 x 轴。</li>
    <li>增减性不分 x＜0、x＞0 两段。</li>
  </ol>

  <h3>与中考的衔接</h3>
  <p>长春卷常在选择题、填空题中考查开口方向、对称轴、顶点与增减性。要求学生看到 y＝ax² 就能立刻说出这四项，并能用“|a| 越大开口越小”比较两条抛物线。</p>

  <h3>课后 1 题</h3>
  <p>说出 y＝−4x² 的开口方向、对称轴、顶点与最值。答：开口向下，对称轴 y 轴，顶点 (0,0)，最大值 0。</p>

  <h3>离线使用</h3>
  <p>本页单文件，无网络请求；手机竖屏可用，投影模式在右上角，按 T 开教师模式。</p>
"""

SCRIPT = FUNC_JS + EQ_JS + PARAB_JS + r"""
(function () {
  "use strict";
  var $ = C6.$;
  var svg = $("plotStage");
  if (!svg) return;
  var o = { x0: 340, y0: 330, ux: 42, uy: 26, xmin: -7, xmax: 7, ymin: -3, ymax: 11, labelStepX: 1, labelStepY: 2 };
  var pl = F.plane(svg, o);
  var drawO = { xmin: -3.3, xmax: 3.3, ymin: -3, ymax: 11, px: pl.px, py: pl.py };
  var curve = C6.svg("path", { class: "pcurve fade", d: P.d(function (x) { return x * x; }, drawO) }, pl.g);
  var axis = C6.svg("line", {
    x1: pl.px(0), y1: pl.py(11), x2: pl.px(0), y2: pl.py(-3), class: "psym fade"
  }, pl.g);
  var xs = [-3, -2, -1, 0, 1, 2, 3], dots = [], i;
  for (i = 0; i < xs.length; i++) {
    dots.push(C6.svg("circle", {
      cx: pl.px(xs[i]), cy: pl.py(xs[i] * xs[i]), r: 4.5, class: "pdot fade"
    }, pl.g));
  }
  var vlab = P.label(pl.g, [pl.px(0) + 14, pl.py(0) - 10], "顶点(0,0)", "plabel fade", "start");
  var alab = P.label(pl.g, [pl.px(0) + 10, pl.py(10.2)], "对称轴 y 轴", "plabel--sm fade", "start");

  var steps = document.querySelectorAll("#plotSteps > span");
  var stage = 0, MAX = 5;
  function vis(el, on) { el.style.opacity = on ? "1" : "0"; }
  function plotDraw() {
    Q.reveal(steps, stage);
    vis(curve, stage >= 2);
    for (var k = 0; k < dots.length; k++) vis(dots[k], stage >= 1);
    vis(axis, stage >= 3);
    vis(alab, stage >= 3);
    vis(vlab, stage >= 4);
    if (stage === 0) {
      $("plotReadout").innerHTML = "<b>先列表：x 取 −3 到 3 的整数。</b><small>点「下一步」，把对应点描到坐标纸上。</small>";
    } else if (stage === 1) {
      $("plotReadout").innerHTML = "<b>7 个点已经描好。</b><small>点「下一步」，用平滑曲线把它们连起来。</small>";
    } else if (stage === 2) {
      $("plotReadout").innerHTML = "<b>连线后得到一条抛物线。</b><small>它两边向上无限伸展，不是折线。</small>";
    } else if (stage === 3) {
      $("plotReadout").innerHTML = "<b>抛物线关于 y 轴对称。</b><small>对称轴是 y 轴，也就是直线 x＝0。</small>";
    } else {
      $("plotReadout").innerHTML = "<b>最低点 (0,0) 是顶点，也是最小值点。</b><small>当 x＝0 时，y 最小＝0。</small>";
    }
    $("plotCount").textContent = "第 " + stage + " / 5 步";
    $("plotNext").disabled = stage >= MAX;
  }
  $("plotNext").addEventListener("click", function () {
    if (stage < MAX) stage += 1;
    plotDraw();
  });
  $("plotReset").addEventListener("click", function () {
    stage = 0;
    plotDraw();
  });
  plotDraw();
})();

(function () {
  "use strict";
  var $ = C6.$;
  var svg = $("aStage");
  if (!svg) return;
  var o = { x0: 340, y0: 220, ux: 42, uy: 18, xmin: -7, xmax: 7, ymin: -9, ymax: 9, labelStepX: 1, labelStepY: 3 };
  var pl = F.plane(svg, o);
  var drawO = { xmin: -3.4, xmax: 3.4, ymin: -9, ymax: 9, px: pl.px, py: pl.py };
  var muted = C6.svg("path", { class: "pcurve pcurve--muted", d: P.d(function (x) { return x * x; }, drawO) }, pl.g);
  var curve = C6.svg("path", { class: "pcurve pcurve--hot", d: "" }, pl.g);
  var vdot = C6.svg("circle", { cx: pl.px(0), cy: pl.py(0), r: 5, class: "pdot" }, pl.g);
  var box = $("aPick");

  function setA(key) {
    var a = parseInt(key, 10);
    Q.setPick(box, "data-case", key);
    P.draw(curve, function (x) { return a * x * x; }, drawO);
    $("aExpr").innerHTML = P.quad(a, 0, 0) + "<small>a 决定开口方向与开口大小</small>";
    if (a > 0) {
      $("aReadout").innerHTML = "<b>a＝" + a + "＞0：开口向上。</b><small>顶点 (0,0)，对称轴 y 轴，最小值 0；|a| 越大，开口越小。</small>";
    } else {
      $("aReadout").innerHTML = "<b>a＝" + P.num(a) + "＜0：开口向下。</b><small>顶点 (0,0)，对称轴 y 轴，最大值 0；|a| 越大，开口越小。</small>";
    }
  }
  box.querySelectorAll("button").forEach(function (b) {
    b.addEventListener("click", function () { setA(b.getAttribute("data-case")); });
  });
  setA("1");
})();

(function () {
  "use strict";
  var $ = C6.$;
  var svg = $("monoStage");
  if (!svg) return;
  var o = { x0: 340, y0: 330, ux: 42, uy: 26, xmin: -7, xmax: 7, ymin: -3, ymax: 11, labelStepX: 1, labelStepY: 2 };
  var pl = F.plane(svg, o);
  var drawO = { xmin: -3.3, xmax: 3.3, ymin: -3, ymax: 11, px: pl.px, py: pl.py };
  var top = pl.py(11), bot = pl.py(-3);
  var left = C6.svg("rect", {
    x: pl.px(-7), y: top, width: pl.px(0) - pl.px(-7), height: bot - top, class: "pzone fade", style: "opacity:1"
  }, pl.g);
  var right = C6.svg("rect", {
    x: pl.px(0), y: top, width: pl.px(7) - pl.px(0), height: bot - top, class: "pzone fade", style: "opacity:0"
  }, pl.g);
  var curve = C6.svg("path", { class: "pcurve", d: P.d(function (x) { return x * x; }, drawO) }, pl.g);
  var d1 = P.dot(pl.g, [pl.px(-2), pl.py(4)], "pdot--soft");
  var d2 = P.dot(pl.g, [pl.px(2), pl.py(4)], "pdot--soft");
  var dv = P.dot(pl.g, [pl.px(0), pl.py(0)], "pdot");
  var box = $("monoPick");

  function setMode(key) {
    left.style.opacity = key === "left" ? "1" : "0";
    right.style.opacity = key === "right" ? "1" : "0";
    Q.setPick(box, "data-mode", key);
    if (key === "left") {
      $("monoReadout").innerHTML = "<b>当 x＜0 时，图象从左到右下降。</b><small>所以 y 随 x 的增大而减小。</small>";
    } else if (key === "right") {
      $("monoReadout").innerHTML = "<b>当 x＞0 时，图象从左到右上升。</b><small>所以 y 随 x 的增大而增大。</small>";
    } else {
      $("monoReadout").innerHTML = "<b>当 x＝0 时，y 取得最小值 0。</b><small>顶点 (0,0) 是最低点，也是最小值点。</small>";
    }
  }
  box.querySelectorAll("button").forEach(function (b) {
    b.addEventListener("click", function () { setMode(b.getAttribute("data-mode")); });
  });
  setMode("left");
})();
"""

MIS = mis_block([
    ("a＜0 说成开口向上", "a 的符号决定开口方向：<b>a＞0 开口向上，a＜0 开口向下</b>；与 b、c 无关。"),
    ("|a| 越大开口越大", "恰恰相反：<b>|a| 越大，开口越小</b>；|a| 越小，开口越大。"),
    ("对称轴说成 x 轴", "y＝ax² 的图象关于 <b>y 轴</b>对称，对称轴是直线 x＝0，不是 x 轴。"),
    ("增减性不分段", "在对称轴两侧增减性相反：x＜0 时减小，x＞0 时增大，不能笼统说“一直增大”。"),
])

SECTIONS = SECTIONS.replace("__MIS__", MIS).replace("__QUIZ__", quiz_block(_QUIZ))
