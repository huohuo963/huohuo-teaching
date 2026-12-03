# -*- coding: utf-8 -*-
"""21.3.1 矩形：由平行四边形把一个角拉到直角，讲性质与三个判定。"""

from geo import GEO_CSS, GEO_JS, ALG_CSS, ALG_JS
from _base import quiz_block, mis_block
from _quad import QUAD_CSS, QUAD_JS
from _special import SP_JS

TITLE = "矩形"
SUBTITLE = "有一个角是直角的平行四边形是矩形；四个角都是直角，对角线相等。"

GOAL = "先把平行四边形的一个角从锐角拉到 90°，看它怎样变成矩形；再分清矩形的性质（四个直角、对角线相等、斜边中线）和三个判定方向。对应课本 p75–81。"

EXTRA_CSS = GEO_CSS + ALG_CSS + QUAD_CSS + r"""
  .prop-tabs { display: flex; gap: 8px; flex-wrap: wrap; margin-top: 10px; }
  .prop-tabs button { padding: 8px 13px; border: 1px solid var(--line); border-radius: 9px; background: #fff; font-size: 13.5px; cursor: pointer; min-height: 40px; }
  .prop-tabs button:hover { border-color: var(--ochre); }
  .prop-tabs button.is-on { border-color: var(--brand); background: #fbf5e8; color: var(--brand-deep); font-weight: 600; }
"""

_QUIZ = [
    {
        "stem": "矩形具有而一般平行四边形不一定具有的性质是（　）",
        "opts": [("对边平行且相等", False), ("对角线相等", True), ("对角相等", False), ("对角线互相平分", False)],
        "fb": "对边平行且相等、对角相等、对角线互相平分都是一般平行四边形的性质；对角线相等是矩形特有的。",
    },
    {
        "stem": "矩形 ABCD 中，AC＝10，则 BD＝（　）",
        "opts": [("5", False), ("10", True), ("20", False), ("不能确定", False)],
        "fb": "矩形的对角线相等，所以 BD＝AC＝10。",
    },
    {
        "stem": "矩形 ABCD 的对角线交于点 O，AC＝8，则 OB＝（　）",
        "opts": [("2", False), ("4", True), ("8", False), ("16", False)],
        "fb": "矩形的对角线互相平分且相等，所以 OB＝½BD＝½AC＝4。",
    },
    {
        "stem": "在平行四边形 ABCD 中，下列条件不能判定它是矩形的是（　）",
        "opts": [("∠A＝90°", False), ("AC＝BD", False), ("AB＝BC", True), ("∠A＝∠B＝∠C＝90°", False)],
        "fb": "AB＝BC 说明一组邻边相等，得到的是菱形，不是矩形；其余三个都能判定矩形。",
    },
    {
        "stem": "Rt△ABC 中，∠C＝90°，AB＝12，D 是 AB 的中点，则 CD＝（　）",
        "opts": [("6", True), ("12", False), ("3", False), ("不能确定", False)],
        "fb": "直角三角形斜边上的中线等于斜边的一半，所以 CD＝½AB＝6。",
    },
]

SECTIONS = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>由一般到特殊：把角拉到 90°</h2></div>
    <p class="sec-sub">拖滑杆改变 ∠A，AB∥CD、AD∥BC 始终成立；当 ∠A＝90° 时，它就是矩形。</p>
    <div class="card">
      <div class="stage"><svg id="rectAngleStage" viewBox="0 0 480 340" role="img" aria-label="平行四边形的一个角变成直角"></svg></div>
      <div class="slider-row">
        <label for="rectAngle">∠A 的度数</label>
        <input type="range" id="rectAngle" min="50" max="90" step="5" value="60">
        <span class="slider-val" id="rectAngleVal">60°</span>
      </div>
      <div class="readout" id="rectAngleReadout"></div>
      <p class="quad-hint"><b>观察：</b>角没到 90° 时，对角线 AC 与 BD 不相等；一到 90°，四个角一起变成直角，两条对角线也相等。</p>
    </div>
  </section>

  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>矩形的性质：四个直角、对角线相等</h2></div>
    <p class="sec-sub">点一个按钮，图上只强调这一条性质；图中矩形是 6×8，对角线是 10。</p>
    <div class="card">
      <div class="prop-tabs" id="rectPropBar">
        <button type="button" data-mode="0" class="is-on">四个角都是直角</button>
        <button type="button" data-mode="1">对角线相等且互相平分</button>
        <button type="button" data-mode="2">斜边中线等于斜边一半</button>
      </div>
      <div class="stage"><svg id="rectPropStage" viewBox="0 0 480 340" role="img" aria-label="矩形的性质"></svg></div>
      <div class="readout" id="rectPropReadout"></div>
    </div>
  </section>

  <section id="s03">
    <div class="sec-head"><span class="sec-no">03</span><h2>矩形的三个判定方向</h2></div>
    <p class="sec-sub">定义、三个直角、对角线相等；按「下一步」看每一步的依据。</p>
    <div class="card">
      <div id="rectJudgeChain"></div>
      <p class="quad-hint"><b>注意：</b>「对角线相等」必须建立在「已经是平行四边形」上；单独一个四边形对角线相等，不一定是矩形。</p>
    </div>
  </section>

  <section id="s04">
    <div class="sec-head"><span class="sec-no">04</span><h2>四个常见错误</h2></div>
    __MIS__
  </section>

  <section id="s05">
    <div class="sec-head"><span class="sec-no">05</span><h2>小结与中考连接</h2></div>
    <div class="conclusion">
      矩形＝<b>平行四边形＋一个直角</b>。性质：<b>四个角都是直角、对角线相等且互相平分</b>；由此还得到「直角三角形斜边上的中线等于斜边的一半」。判定：<b>定义、三个角是直角、对角线相等的平行四边形</b>。
      <p class="transfer"><b>最容易丢分：</b>用「对角线相等」直接判定一个普通四边形是矩形；把矩形的对角线相等与菱形的对角线垂直混在一起；斜边中线找错斜边。</p>
      <div class="exam">
        <b>长春真题回看：</b>2024 年第 18 题在四边形 ABCD 中由 ∠A＝∠B＝90°、O 是 AB 中点、∠AOD＝∠BOC，先判定平行四边形，再判定矩形。这正是「先一般、再特殊」的顺序：先把平行四边形说清楚，再补一个直角或对角线相等。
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
  <h2>教师模式 · 21.3.1 矩形</h2>
  <p>2024 人教版八下第二十一章 21.3 第 1 课时（p75–81）。核对日期 2026-12-03。</p>

  <h3>本节目标</h3>
  <p>理解矩形是「有一个角是直角的平行四边形」；掌握矩形四个角都是直角、对角线相等且互相平分；会用三个方向判定矩形；掌握直角三角形斜边中线定理。</p>

  <h3>3 分钟开场</h3>
  <p>先在黑板上画一个平行四边形，问：怎样把它变成矩形？学生会说「把角变成直角」。接着把 ∠A 拉到 90°，问：另外三个角为什么也自动是直角？对角线又会怎样？把「一般到特殊」的顺序立起来。</p>

  <h3>板书提纲</h3>
  <ol>
    <li>定义：有一个角是直角的平行四边形叫作矩形。</li>
    <li>性质：四个角都是直角；对角线相等且互相平分。</li>
    <li>推论：直角三角形斜边上的中线等于斜边的一半。</li>
    <li>判定①：有一个角是直角的平行四边形。</li>
    <li>判定②：三个角是直角的四边形。</li>
    <li>判定③：对角线相等的平行四边形。</li>
  </ol>

  <h3>最容易错的地方</h3>
  <p>学生最容易把「对角线相等」当成矩形的独立判定，忽略「先要是平行四边形」。屏幕上判定链第 6 步明确写「在 ▱ABCD 中，AC＝BD」。另外，矩形与菱形常被混：矩形对角线相等，菱形对角线垂直；两者都有的正方形，对角线既相等又垂直。</p>

  <h3>易错点</h3>
  <ol>
    <li>忘记矩形首先是平行四边形。</li>
    <li>用对角线相等直接判定普通四边形是矩形。</li>
    <li>把对角线互相垂直当成矩形。</li>
    <li>斜边中线定理中把直角边当成斜边。</li>
  </ol>

  <h3>与中考的衔接</h3>
  <p>2024 年长春第 18 题是「先判定平行四边形，再判定矩形」的典型。要求学生写判定时按顺序：先写平行四边形的依据，再写直角或对角线相等的依据，不能跳步。</p>

  <h3>课后 1 题</h3>
  <p>矩形 ABCD 中，AB＝6，BC＝8，对角线交于 O，求 AC 与 OB。答：AC＝10，OB＝5。</p>

  <h3>离线使用</h3>
  <p>本页单文件，无网络请求；手机竖屏可用，投影模式在右上角，按 T 开教师模式。</p>
"""

JUDGE_STEPS = [
    ("定义：有一个角是直角的平行四边形是矩形", "依据：矩形的定义"),
    ("三个角是直角的四边形 ABCD，∠A＝∠B＝∠C＝90°", "依据：已知条件"),
    ("∠D＝360°－90°×3＝90°", "依据：四边形内角和 360°"),
    ("∠A＋∠B＝180° → AD∥BC；∠B＋∠C＝180° → AB∥CD", "依据：同旁内角互补，两直线平行"),
    ("四边形 ABCD 是平行四边形，又有一个角是直角，所以是矩形", "依据：矩形的定义"),
    ("在 ▱ABCD 中，AC＝BD", "依据：已知对角线相等"),
    ("AB＝DC，BC＝CB，AC＝DB → △ABC≌△DCB（SSS）", "依据：三边分别相等的两个三角形全等"),
    ("∠ABC＝∠DCB；又 ∠ABC＋∠DCB＝180°，所以各为 90°", "依据：全等三角形对应角相等；同旁内角互补"),
    ("▱ABCD 有一个角是直角，所以是矩形", "依据：矩形的定义"),
]


def _chain_js(rows):
    out = []
    for expr, basis in rows:
        out.append('{ expr: "%s", basis: "%s" }' % (expr, basis))
    return "[\n        " + ",\n        ".join(out) + "\n      ]"


SCRIPT = GEO_JS + ALG_JS + QUAD_JS + SP_JS + r"""
(function () {
  "use strict";
  var $ = C6.$;

  /* ---------- 屏 1：把角拉到 90° ---------- */
  var st = $("rectAngleStage");
  if (!st) return;

  var A = [70, 280], B = [290, 280], side = 150;
  var theta = 60;
  var angDyn = C6.svg("g", {}, st);

  function angDraw() {
    Q.clear(angDyn);
    var rad = theta * Math.PI / 180;
    var D = [A[0] + side * Math.cos(rad), A[1] - side * Math.sin(rad)];
    var C = [B[0] + D[0] - A[0], B[1] + D[1] - A[1]];
    var isRect = theta === 90;

    Q.poly(angDyn, [A, B, C, D], { fill: "#fbf5e8", stroke: "#83401a", "stroke-width": 2.2 });
    G.line(angDyn, A, C, { stroke: "#a3541f", "stroke-width": 1.7 });
    G.line(angDyn, B, D, { stroke: "#a3541f", "stroke-width": 1.7 });

    Q.angleArc(angDyn, A, B, D, 38, 1, "#4f6b3a");
    G.txt(angDyn, G.arcLabel(A, B, D, 56), theta + "°", { "font-size": 15, fill: "#4f6b3a", "font-weight": 600 });

    var marksG = C6.svg("g", { opacity: isRect ? "1" : "0" }, angDyn);
    Q.rightAt(marksG, A, B, D, 13);
    Q.rightAt(marksG, B, A, C, 13);
    Q.rightAt(marksG, C, B, D, 13);
    Q.rightAt(marksG, D, A, C, 13);
    Q.tick(marksG, A, C, 1, "#2f6f8f");
    Q.tick(marksG, B, D, 1, "#2f6f8f");

    var c = [(A[0] + B[0] + C[0] + D[0]) / 4, (A[1] + B[1] + C[1] + D[1]) / 4];
    G.vertexLabel(angDyn, A, c, "A", { "font-size": 18 });
    G.vertexLabel(angDyn, B, c, "B", { "font-size": 18 });
    G.vertexLabel(angDyn, C, c, "C", { "font-size": 18 });
    G.vertexLabel(angDyn, D, c, "D", { "font-size": 18 });

    $("rectAngleVal").textContent = theta + "°";
    if (isRect) {
      $("rectAngleReadout").innerHTML = "<b>∠A＝90°：矩形</b><small>四个角都是直角；对角线 AC＝BD。它是「平行四边形＋一个直角」得到的特殊平行四边形。</small>";
    } else {
      $("rectAngleReadout").innerHTML = "<b>∠A＝" + theta + "°：一般平行四边形</b><small>AB∥CD，AD∥BC 仍然成立；但四个角不是直角，对角线 AC≠BD。</small>";
    }
  }

  var range = $("rectAngle");
  range.addEventListener("input", function () {
    theta = parseInt(range.value, 10);
    angDraw();
  });
  angDraw();

  /* ---------- 屏 2：矩形的性质 ---------- */
  var st2 = $("rectPropStage");
  if (!st2) return;

  var P = [90, 260], Q2 = [250, 260], R = [250, 140], S = [90, 140];
  var O = [170, 200];
  var propBase = C6.svg("g", {}, st2);
  var propRight = C6.svg("g", {}, st2);
  var propDiag = C6.svg("g", {}, st2);
  var propMid = C6.svg("g", {}, st2);

  Q.poly(propBase, [P, Q2, R, S], { fill: "#fbf5e8", stroke: "#83401a", "stroke-width": 2.2 });
  var pc = [(P[0] + Q2[0] + R[0] + S[0]) / 4, (P[1] + Q2[1] + R[1] + S[1]) / 4];
  G.vertexLabel(propBase, P, pc, "A", { "font-size": 18 });
  G.vertexLabel(propBase, Q2, pc, "B", { "font-size": 18 });
  G.vertexLabel(propBase, R, pc, "C", { "font-size": 18 });
  G.vertexLabel(propBase, S, pc, "D", { "font-size": 18 });
  G.txt(propBase, [G.mid(P, Q2)[0], 284], "8", { "font-size": 17, "font-weight": 600 });
  G.txt(propBase, [268, G.mid(Q2, R)[1]], "6", { "font-size": 17, "font-weight": 600 });

  Q.rightAt(propRight, P, Q2, S, 13);
  Q.rightAt(propRight, Q2, P, R, 13);
  Q.rightAt(propRight, R, Q2, S, 13);
  Q.rightAt(propRight, S, P, R, 13);

  G.line(propDiag, P, R, { stroke: "#a3541f", "stroke-width": 1.8 });
  G.line(propDiag, Q2, S, { stroke: "#a3541f", "stroke-width": 1.8 });
  G.circle(propDiag, O, 4.5, { fill: "#83401a", stroke: "#fffdf8", "stroke-width": 1.5 });
  G.txt(propDiag, [O[0] + 12, O[1] - 9], "O", { "font-size": 16, "font-weight": 600 });
  G.txt(propDiag, G.mid(P, O), "5", { "font-size": 15, fill: "#2f6f8f", "font-weight": 600 });
  G.txt(propDiag, G.mid(Q2, O), "5", { "font-size": 15, fill: "#2f6f8f", "font-weight": 600 });
  G.txt(propDiag, G.mid(R, O), "5", { "font-size": 15, fill: "#2f6f8f", "font-weight": 600 });
  G.txt(propDiag, G.mid(S, O), "5", { "font-size": 15, fill: "#2f6f8f", "font-weight": 600 });

  G.line(propMid, O, Q2, { stroke: "#2f6f8f", "stroke-width": 4, "stroke-linecap": "round" });
  G.txt(propMid, [G.mid(O, Q2)[0] + 28, G.mid(O, Q2)[1] + 4], "OB＝5", { "font-size": 14, fill: "#2f6f8f", "font-weight": 600 });

  var PROP_TEXT = [
    "<b>四个角都是直角</b><small>∠A＝∠B＝∠C＝∠D＝90°；矩形首先是平行四边形，所以对边仍然平行且相等。</small>",
    "<b>对角线相等且互相平分</b><small>AC＝BD＝10；O 是两条对角线的中点，OA＝OB＝OC＝OD＝5。</small>",
    "<b>斜边中线等于斜边的一半</b><small>在 Rt△ABC 中，∠B＝90°，O 是斜边 AC 的中点；OB＝½AC＝5。</small>"
  ];
  function setProp(mode) {
    propRight.setAttribute("opacity", mode === 0 ? "1" : "0.16");
    propDiag.setAttribute("opacity", mode === 1 ? "1" : "0.16");
    propMid.setAttribute("opacity", mode === 2 ? "1" : "0.12");
    $("rectPropReadout").innerHTML = PROP_TEXT[mode];
  }
  document.querySelectorAll("#rectPropBar button").forEach(function (b) {
    b.addEventListener("click", function () {
      document.querySelectorAll("#rectPropBar button").forEach(function (x) {
        x.classList.toggle("is-on", x === b);
      });
      setProp(parseInt(b.getAttribute("data-mode"), 10));
    });
  });
  setProp(0);

  G.chain({
    root: $("rectJudgeChain"),
    steps: JUDGE_STEPS_JS
  });
})();
""".replace("JUDGE_STEPS_JS", _chain_js(JUDGE_STEPS))

MIS = mis_block([
    ("忘记矩形首先是平行四边形", "矩形的定义是「有一个角是直角的<b>平行四边形</b>」；写判定要先说明它是平行四边形。"),
    ("用对角线相等直接判定矩形", "「对角线相等」必须和「平行四边形」一起用；普通四边形对角线相等，不一定是矩形。"),
    ("把对角线互相垂直当成矩形", "对角线互相垂直是<b>菱形</b>的特征；矩形的对角线特征是<b>相等</b>。"),
    ("斜边中线找错斜边", "直角三角形斜边上的中线等于<b>斜边</b>的一半；先找准直角所对的边，不能拿直角边去算。"),
])

SECTIONS = SECTIONS.replace("__MIS__", MIS).replace("__QUIZ__", quiz_block(_QUIZ))
