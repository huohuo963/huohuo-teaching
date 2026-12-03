# -*- coding: utf-8 -*-
"""21.1.1 四边形及其内角和：四边形的组成，用对角线拆成两个三角形证 360°。"""

from geo import GEO_CSS, GEO_JS, ALG_CSS, ALG_JS
from _base import quiz_block, mis_block
from _quad import QUAD_CSS, QUAD_JS

TITLE = "四边形及其内角和"
SUBTITLE = "四边形有 4 条边、4 个顶点、2 条对角线；一条对角线把它拆成两个三角形，内角和就是 360°。"

GOAL = "先把四边形的边、顶点、对角线认清楚，再用一条对角线把它分成两个三角形，一步步推出四边形内角和 360°；拖动顶点，这个和始终不变。对应课本 p53–56。"

EXTRA_CSS = GEO_CSS + ALG_CSS + QUAD_CSS

_QUIZ = [
    {
        "stem": "任意四边形的内角和是（　）",
        "opts": [("180°", False), ("270°", False), ("360°", True), ("540°", False)],
        "fb": "连接一条对角线，把四边形分成两个三角形；每个三角形内角和 180°，所以四边形内角和是 180°×2＝360°。",
    },
    {
        "stem": "在四边形 ABCD 中，∠A＝80°，∠B＝100°，∠C＝90°，则 ∠D＝（　）",
        "opts": [("90°", True), ("100°", False), ("80°", False), ("110°", False)],
        "fb": "四边形内角和 360°，所以 ∠D＝360°－80°－100°－90°＝90°。",
    },
    {
        "stem": "用一条对角线把四边形分成两个三角形，这一步用到的依据是（　）",
        "opts": [("三角形内角和等于 180°", True), ("四边形内角和等于 360°", False), ("对顶角相等", False), ("两直线平行，内错角相等", False)],
        "fb": "先承认三角形内角和 180°，再把两个三角形的内角相加，才得到四边形内角和 360°；不能反过来先用四边形内角和。",
    },
    {
        "stem": "一个四边形最多可以画几条对角线（　）",
        "opts": [("1 条", False), ("2 条", True), ("3 条", False), ("4 条", False)],
        "fb": "四边形的四个顶点两两相连共有 4 条边和 2 条对角线：AC 与 BD；每个顶点出发只能连 1 条对角线。",
    },
    {
        "stem": "下列图形中，内角和是 360° 的是（　）",
        "opts": [("三角形", False), ("四边形", True), ("五边形", False), ("六边形", False)],
        "fb": "三角形 180°，四边形 360°，五边形 540°，六边形 720°；边数每多 1，内角和增加 180°。",
    },
]

SECTIONS = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>四边形：4 条边、4 个顶点、2 条对角线</h2></div>
    <p class="sec-sub">点一个按钮，图上只突出这一部分；四边形按顶点顺序记作四边形 ABCD。</p>
    <div class="card">
      <div class="quad-modes" id="quadParts">
        <button type="button" data-part="0" data-mode="0" class="is-on">四条边</button>
        <button type="button" data-part="1" data-mode="1">四个顶点</button>
        <button type="button" data-part="2" data-mode="2">两条对角线</button>
      </div>
      <div class="stage"><svg id="quadPartStage" viewBox="0 0 480 340" role="img" aria-label="四边形的边、顶点和对角线"></svg></div>
      <div class="quad-note" id="quadPartNote"></div>
    </div>
  </section>

  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>内角和 360°：把四边形拆成两个三角形</h2></div>
    <p class="sec-sub">拖 D 点改变形状，四边形始终被对角线 AC 分成 △ABC 和 △ACD；按「下一步」把证明走完。</p>
    <div class="card">
      <div class="stage"><svg id="quadSumStage" viewBox="0 0 480 340" role="img" aria-label="四边形被对角线分成两个三角形"></svg></div>
      <div class="readout" id="quadSumReadout"></div>
      <div id="quadSumChain"></div>
      <p class="quad-hint"><b>拖动规则：</b>D 点按 20px 一格吸附，顶点坐标始终是整数；形状变了，四个内角的和不变。</p>
    </div>
  </section>

  <section id="s03">
    <div class="sec-head"><span class="sec-no">03</span><h2>四个常见错误</h2></div>
    __MIS__
  </section>

  <section id="s04">
    <div class="sec-head"><span class="sec-no">04</span><h2>小结与中考连接</h2></div>
    <div class="conclusion">
      四边形有 <b>4 条边、4 个顶点、2 条对角线</b>；连接一条对角线，把它分成两个三角形，所以 <b>内角和＝180°×2＝360°</b>。这个 360° 与四边形的形状无关。
      <p class="transfer"><b>最容易丢分：</b>把四边形内角和记成 180°；以为四边形只有一条对角线；已知三个角求第四个角时忘记用 360° 去减。</p>
      <div class="exam">
        <b>长春真题回看：</b>四边形内角和是选择、填空的基础落点，常和后面的平行四边形、矩形、菱形放在同一道题里。2024 年第 18 题在四边形 ABCD 中先由 ∠A＝∠B＝90° 找到平行关系，再判定矩形；四边形内角和与同旁内角互补就是这类题的起点。
      </div>
    </div>
  </section>

  <section id="quizSec">
    <div class="sec-head"><span class="sec-no">05</span><h2>当堂检测：5 题</h2></div>
    <p class="sec-sub">选中即判对错，下面有解析。做完可重做；不计入任何记录。</p>
    __QUIZ__
    <div class="quiz__bar">
      <span id="quizStat">已答 0 / 5 · 答对 0</span>
      <button class="btn" type="button" id="quizReset">重做</button>
    </div>
  </section>
"""

TEACHER = r"""
  <h2>教师模式 · 21.1.1 四边形及其内角和</h2>
  <p>2024 人教版八下第二十一章 21.1 第 1 课时（p53–56）。核对日期 2026-12-03。</p>

  <h3>本节目标</h3>
  <p>认识四边形的边、顶点、对角线；会用一条对角线把四边形分成两个三角形，推出四边形内角和 360°，并能用它求第四个角。</p>

  <h3>3 分钟开场</h3>
  <p>先在黑板上画一个四边形，问：它的内角和是多少？不少学生会说 180°。接着画一条对角线，问：现在看到几个三角形？两个三角形的内角加起来，正好是哪几个角？把「两个 180°」逼出来。</p>

  <h3>板书提纲</h3>
  <ol>
    <li>四边形 ABCD：四条边 AB、BC、CD、DA；四个顶点 A、B、C、D。</li>
    <li>对角线：连接不相邻两个顶点的线段，四边形有 AC、BD 两条。</li>
    <li>连接 AC，四边形被分成 △ABC 与 △ACD。</li>
    <li>∠B＋∠BAC＋∠BCA＝180°，∠D＋∠DAC＋∠ACD＝180°。</li>
    <li>两式相加，∠BAC＋∠DAC＝∠A，∠BCA＋∠ACD＝∠C，得 ∠A＋∠B＋∠C＋∠D＝360°。</li>
  </ol>

  <h3>最容易错的地方</h3>
  <p>学生常把「四边形内角和 360°」当成可以直接背的结论，证明时又反过来用 360° 去证三角形内角和，形成循环。课堂上要强调：先有三角形内角和 180°，才有四边形内角和 360°。屏幕上拖动 D 点时，两个三角形的分界线 AC 始终在，读数始终是 360°。</p>

  <h3>易错点</h3>
  <ol>
    <li>把四边形内角和记成 180°。</li>
    <li>以为四边形只有一条对角线。</li>
    <li>认为四边形和三角形一样具有稳定性。</li>
    <li>已知三个角求第四个角时，忘记用 360° 去减。</li>
  </ol>

  <h3>与中考的衔接</h3>
  <p>四边形内角和常作为综合题的第一步出现。2024 年长春第 18 题在四边形 ABCD 中用 ∠A＝∠B＝90° 找平行关系，最后判定矩形；同旁内角互补与内角和 360° 是同一套工具。要求学生写清「在 △ABC 中」「在 △ACD 中」的依据。</p>

  <h3>课后 1 题</h3>
  <p>四边形 ABCD 中，∠A＝95°，∠B＝85°，∠C＝100°，求 ∠D。答：∠D＝360°－95°－85°－100°＝80°。</p>

  <h3>离线使用</h3>
  <p>本页单文件，无网络请求；手机竖屏可用，投影模式在右上角，按 T 开教师模式。</p>
"""

STEP_ROWS = [
    ("四边形 ABCD 中，连接对角线 AC", "依据：作辅助线"),
    ("四边形被分成 △ABC 和 △ACD", "依据：一条对角线把四边形分成两个三角形"),
    ("∠B＋∠BAC＋∠BCA＝180°", "依据：三角形内角和等于 180°"),
    ("∠D＋∠DAC＋∠ACD＝180°", "依据：三角形内角和等于 180°"),
    ("两式相加：∠B＋∠D＋∠BAC＋∠DAC＋∠BCA＋∠ACD＝360°", "依据：等式两边分别相加"),
    ("∠BAC＋∠DAC＝∠A，∠BCA＋∠ACD＝∠C", "依据：角的和差"),
    ("所以 ∠A＋∠B＋∠C＋∠D＝360°", "依据：四边形内角和定理"),
]


def _chain_js(rows):
    out = []
    for expr, basis in rows:
        out.append('{ expr: "%s", basis: "%s" }' % (expr, basis))
    return "[\n        " + ",\n        ".join(out) + "\n      ]"


SCRIPT = GEO_JS + ALG_JS + QUAD_JS + r"""
(function () {
  "use strict";
  var $ = C6.$;

  /* ---------- 屏 1：四边形的组成 ---------- */
  var st = $("quadPartStage");
  if (!st) return;

  var A = [70, 270], B = [310, 270], C = [390, 110], D = [150, 110];
  var center = [(A[0] + B[0] + C[0] + D[0]) / 4, (A[1] + B[1] + C[1] + D[1]) / 4];

  var baseG = C6.svg("g", {}, st);
  Q.poly(baseG, [A, B, C, D], { fill: "#fbf5e8", stroke: "#83401a", "stroke-width": 2.2 });

  var gEdge = C6.svg("g", { opacity: "1" }, st);
  G.line(gEdge, A, B, { stroke: "#cd6a2e", "stroke-width": 6, "stroke-linecap": "round" });
  G.line(gEdge, B, C, { stroke: "#cd6a2e", "stroke-width": 6, "stroke-linecap": "round" });
  G.line(gEdge, C, D, { stroke: "#cd6a2e", "stroke-width": 6, "stroke-linecap": "round" });
  G.line(gEdge, D, A, { stroke: "#cd6a2e", "stroke-width": 6, "stroke-linecap": "round" });

  var gVert = C6.svg("g", { opacity: "0.12" }, st);
  [A, B, C, D].forEach(function (P) {
    G.circle(gVert, P, 7, { fill: "#a3541f", stroke: "#fffdf8", "stroke-width": 2 });
  });

  var gDiag = C6.svg("g", { opacity: "0.12" }, st);
  G.line(gDiag, A, C, { stroke: "#2f6f8f", "stroke-width": 2.6, "stroke-dasharray": "8 6" });
  G.line(gDiag, B, D, { stroke: "#2f6f8f", "stroke-width": 2.6, "stroke-dasharray": "8 6" });

  var gLabel = C6.svg("g", {}, st);
  G.vertexLabel(gLabel, A, center, "A", { "font-size": 18 });
  G.vertexLabel(gLabel, B, center, "B", { "font-size": 18 });
  G.vertexLabel(gLabel, C, center, "C", { "font-size": 18 });
  G.vertexLabel(gLabel, D, center, "D", { "font-size": 18 });

  var partNote = $("quadPartNote");
  var PART_TEXT = [
    "<b>四条边：</b>AB、BC、CD、DA。每相邻两条边的公共端点就是四边形的顶点。",
    "<b>四个顶点：</b>A、B、C、D。四边形按顶点的顺序记作四边形 ABCD。",
    "<b>两条对角线：</b>AC 与 BD。连接不相邻两个顶点的线段叫作对角线。"
  ];
  function setPart(mode) {
    gEdge.setAttribute("opacity", mode === 0 ? "1" : "0.12");
    gVert.setAttribute("opacity", mode === 1 ? "1" : "0.12");
    gDiag.setAttribute("opacity", mode === 2 ? "1" : "0.12");
    partNote.innerHTML = PART_TEXT[mode];
  }
  document.querySelectorAll("#quadParts button").forEach(function (b) {
    b.addEventListener("click", function () {
      document.querySelectorAll("#quadParts button").forEach(function (x) {
        x.classList.toggle("is-on", x === b);
      });
      setPart(parseInt(b.getAttribute("data-part"), 10));
    });
  });
  setPart(0);

  /* ---------- 屏 2：内角和 360° ---------- */
  var st2 = $("quadSumStage");
  if (!st2) return;

  var A2 = [70, 250], B2 = [310, 250], C2 = [390, 110];
  var dx = 160, dy = 120;

  var sumDyn = C6.svg("g", {}, st2);
  var sumUi = C6.svg("g", {}, st2);
  var sumHit = G.circle(sumUi, [0, 0], 15, { fill: "transparent", "data-snap": "20", stroke: "none" });

  function sumDraw() {
    Q.clear(sumDyn);
    var D2 = [dx, dy];

    Q.poly(sumDyn, [A2, B2, C2], { fill: "#fbf5e8", stroke: "#83401a", "stroke-width": 2.2 });
    Q.poly(sumDyn, [A2, C2, D2], { fill: "#f1e4ca", stroke: "#83401a", "stroke-width": 2.2 });
    G.line(sumDyn, A2, C2, { stroke: "#2f6f8f", "stroke-width": 2.2, "stroke-dasharray": "8 6" });

    Q.angleArc(sumDyn, A2, B2, C2, 26, 1, "#4f6b3a");
    Q.angleArc(sumDyn, A2, C2, D2, 40, 2, "#4f6b3a");
    Q.angleArc(sumDyn, C2, B2, A2, 26, 1, "#4f6b3a");
    Q.angleArc(sumDyn, C2, A2, D2, 40, 2, "#4f6b3a");
    Q.angleArc(sumDyn, B2, A2, C2, 30, 1, "#4f6b3a");
    Q.angleArc(sumDyn, D2, C2, A2, 30, 2, "#4f6b3a");

    G.txt(sumDyn, [G.mid(A2, C2)[0] - 34, G.mid(A2, C2)[1] - 12], "△ABC", { "font-size": 13, fill: "#83401a" });
    G.txt(sumDyn, [G.mid(A2, C2)[0] + 40, G.mid(A2, C2)[1] + 22], "△ACD", { "font-size": 13, fill: "#83401a" });
    G.circle(sumDyn, D2, 5, { fill: "#a3541f", stroke: "#fffdf8", "stroke-width": 1.6 });

    var c2 = [(A2[0] + B2[0] + C2[0] + D2[0]) / 4, (A2[1] + B2[1] + C2[1] + D2[1]) / 4];
    G.vertexLabel(sumDyn, A2, c2, "A", { "font-size": 18 });
    G.vertexLabel(sumDyn, B2, c2, "B", { "font-size": 18 });
    G.vertexLabel(sumDyn, C2, c2, "C", { "font-size": 18 });
    G.vertexLabel(sumDyn, D2, c2, "D", { "font-size": 18 });

    sumHit.setAttribute("cx", D2[0]);
    sumHit.setAttribute("cy", D2[1]);

    $("quadSumReadout").innerHTML = "<b>∠A＋∠B＋∠C＋∠D＝360°</b>" +
      "<small>△ABC 内角和 180°，△ACD 内角和 180°；两个 180° 相加，正好是四边形四个内角的和。</small>";
  }

  G.drag(st2, sumHit, function (p) {
    dx = Math.max(100, Math.min(200, Math.round(p.x / 20) * 20));
    dy = Math.max(80, Math.min(180, Math.round(p.y / 20) * 20));
    sumDraw();
  });
  sumDraw();

  G.chain({
    root: $("quadSumChain"),
    steps: CHAIN_STEPS
  });
})();
""".replace("CHAIN_STEPS", _chain_js(STEP_ROWS))

MIS = mis_block([
    ("把四边形内角和记成 180°", "180° 是<b>三角形</b>内角和；四边形要用一条对角线分成两个三角形，所以是 180°×2＝<b>360°</b>。"),
    ("以为四边形只有一条对角线", "四边形有 <b>2 条</b>对角线：AC 与 BD；从一个顶点出发只能连 1 条。"),
    ("认为四边形和三角形一样稳定", "三角形具有稳定性，四边形<b>具有不稳定性</b>；四条边长确定，形状仍可能改变。"),
    ("求第四个角时漏看一个角", "四边形有四个内角；已知三个角时，用 <b>360° 减去这三个角的和</b>，才是第四个角。"),
])

SECTIONS = SECTIONS.replace("__MIS__", MIS).replace("__QUIZ__", quiz_block(_QUIZ))
