# -*- coding: utf-8 -*-
"""21.3.2 菱形：由平行四边形让邻边相等，讲四边相等、对角线垂直与面积。"""

from geo import GEO_CSS, GEO_JS, ALG_CSS, ALG_JS
from _base import quiz_block, mis_block
from _quad import QUAD_CSS, QUAD_JS
from _special import SP_JS

TITLE = "菱形"
SUBTITLE = "有一组邻边相等的平行四边形是菱形；四条边相等，对角线互相垂直且平分一组对角。"

GOAL = "先让平行四边形的邻边从不等变成相等，看它怎样变成菱形；再分清菱形的性质（四边相等、对角线垂直、面积＝½×两条对角线）和三个判定方向。对应课本 p82–88。"

EXTRA_CSS = GEO_CSS + ALG_CSS + QUAD_CSS + r"""
  .prop-tabs { display: flex; gap: 8px; flex-wrap: wrap; margin-top: 10px; }
  .prop-tabs button { padding: 8px 13px; border: 1px solid var(--line); border-radius: 9px; background: #fff; font-size: 13.5px; cursor: pointer; min-height: 40px; }
  .prop-tabs button:hover { border-color: var(--ochre); }
  .prop-tabs button.is-on { border-color: var(--brand); background: #fbf5e8; color: var(--brand-deep); font-weight: 600; }
"""

_QUIZ = [
    {
        "stem": "菱形具有而一般平行四边形不一定具有的性质是（　）",
        "opts": [("对边平行", False), ("对角相等", False), ("对角线互相垂直", True), ("对角线互相平分", False)],
        "fb": "对边平行、对角相等、对角线互相平分都是一般平行四边形的性质；对角线互相垂直是菱形特有的。",
    },
    {
        "stem": "菱形 ABCD 中，AB＝5，则它的周长是（　）",
        "opts": [("10", False), ("15", False), ("20", True), ("25", False)],
        "fb": "菱形的四条边都相等，周长＝4×5＝20。",
    },
    {
        "stem": "菱形的两条对角线长分别为 6 和 8，则它的面积是（　）",
        "opts": [("12", False), ("24", True), ("48", False), ("14", False)],
        "fb": "菱形面积＝½×两条对角线长的积＝½×6×8＝24。",
    },
    {
        "stem": "菱形的两条对角线长分别为 8 和 6，则它的边长是（　）",
        "opts": [("3", False), ("4", False), ("5", True), ("10", False)],
        "fb": "菱形的对角线互相垂直平分，半对角线是 4 和 3；边长＝√(4²＋3²)＝5。",
    },
    {
        "stem": "在平行四边形 ABCD 中，下列条件不能判定它是菱形的是（　）",
        "opts": [("AB＝BC", False), ("AC⊥BD", False), ("AB＝BC＝CD＝DA", False), ("AC＝BD", True)],
        "fb": "AC＝BD 是「对角线相等」，得到的是矩形；其余三个都能判定菱形。",
    },
]

SECTIONS = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>由一般到特殊：让邻边相等</h2></div>
    <p class="sec-sub">AB 固定为 10，拖滑杆改变邻边 AD 的长度；当 AD 也等于 10 时，四条边就都相等了。</p>
    <div class="card">
      <div class="stage"><svg id="rhombusSideStage" viewBox="0 0 480 340" role="img" aria-label="平行四边形的邻边变得相等"></svg></div>
      <div class="slider-row">
        <label for="rhombusSide">邻边 AD 的长度</label>
        <input type="range" id="rhombusSide" min="6" max="12" step="1" value="8">
        <span class="slider-val" id="rhombusSideVal">8</span>
      </div>
      <div class="readout" id="rhombusSideReadout"></div>
      <p class="quad-hint"><b>观察：</b>邻边不等时，对角线只是普通相交；邻边相等时，两条对角线互相垂直，四个三角形全等。</p>
    </div>
  </section>

  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>菱形的性质：四边相等、对角线垂直</h2></div>
    <p class="sec-sub">点一个按钮，图上只强调这一条；图中菱形对角线是 8 和 6，边长是 5。</p>
    <div class="card">
      <div class="prop-tabs" id="rhombusPropBar">
        <button type="button" data-mode="0" class="is-on">四条边都相等</button>
        <button type="button" data-mode="1">对角线垂直且平分</button>
        <button type="button" data-mode="2">面积＝½×两条对角线</button>
      </div>
      <div class="stage"><svg id="rhombusPropStage" viewBox="0 0 480 340" role="img" aria-label="菱形的性质"></svg></div>
      <div class="readout" id="rhombusPropReadout"></div>
    </div>
  </section>

  <section id="s03">
    <div class="sec-head"><span class="sec-no">03</span><h2>菱形的三个判定方向</h2></div>
    <p class="sec-sub">定义、四条边相等、对角线互相垂直；按「下一步」看每一步的依据。</p>
    <div class="card">
      <div id="rhombusJudgeChain"></div>
      <p class="quad-hint"><b>注意：</b>「对角线互相垂直」必须建立在「已经是平行四边形」上；单独一个四边形对角线垂直，不一定是菱形。</p>
    </div>
  </section>

  <section id="s04">
    <div class="sec-head"><span class="sec-no">04</span><h2>四个常见错误</h2></div>
    __MIS__
  </section>

  <section id="s05">
    <div class="sec-head"><span class="sec-no">05</span><h2>小结与中考连接</h2></div>
    <div class="conclusion">
      菱形＝<b>平行四边形＋一组邻边相等</b>。性质：<b>四条边相等、对角线互相垂直且互相平分、每条对角线平分一组对角</b>；面积＝<b>½×两条对角线的积</b>。判定：<b>定义、四条边相等、对角线互相垂直的平行四边形</b>。
      <p class="transfer"><b>最容易丢分：</b>用「对角线垂直」直接判定普通四边形是菱形；把菱形对角线垂直与矩形对角线相等混在一起；面积误用「对角线相加」。</p>
      <div class="exam">
        <b>长春真题回看：</b>2021 年第 18 题在菱形 ABCD 中用对角线交点 O 求线段；2022 年第 19 题先用「对角线互相平分」判定平行四边形，再判定菱形；2023 年第 15 题由 AE∥BD、BE∥AC 得 AOBE 是平行四边形，再证菱形；2025 年第 18 题在平行四边形基础上讨论菱形。菱形的判定几乎每年都出现。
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
  <h2>教师模式 · 21.3.2 菱形</h2>
  <p>2024 人教版八下第二十一章 21.3 第 2 课时（p82–88）。核对日期 2026-12-03。</p>

  <h3>本节目标</h3>
  <p>理解菱形是「有一组邻边相等的平行四边形」；掌握四条边相等、对角线互相垂直且平分一组对角；会求菱形面积；会用三个方向判定菱形。</p>

  <h3>3 分钟开场</h3>
  <p>先画一个邻边不相等的平行四边形，问：怎样把它变成菱形？学生会说「让邻边相等」。接着把 AD 拉到 10，问：现在四条边有什么关系？对角线又有什么变化？让学生用尺子或手势比一比两条对角线是否垂直。</p>

  <h3>板书提纲</h3>
  <ol>
    <li>定义：有一组邻边相等的平行四边形叫作菱形。</li>
    <li>性质：四条边相等；对角线互相垂直且互相平分；每条对角线平分一组对角。</li>
    <li>面积：S＝½×AC×BD。</li>
    <li>判定①：有一组邻边相等的平行四边形。</li>
    <li>判定②：四条边相等的四边形。</li>
    <li>判定③：对角线互相垂直的平行四边形。</li>
  </ol>

  <h3>最容易错的地方</h3>
  <p>菱形与矩形常被混：菱形对角线垂直，矩形对角线相等；正方形两者都有。判定时同样要强调「先平行四边形，再垂直」。面积公式要写清是两条对角线积的一半，不是相加。</p>

  <h3>易错点</h3>
  <ol>
    <li>以为菱形的对角线相等。</li>
    <li>面积用两条对角线相加。</li>
    <li>用对角线垂直直接判定普通四边形是菱形。</li>
    <li>把菱形当成四个角都是直角的矩形。</li>
  </ol>

  <h3>与中考的衔接</h3>
  <p>2021 年第 18 题、2022 年第 19 题、2023 年第 15 题、2025 年第 18 题都涉及菱形。最稳定的套路是「先判定平行四边形，再补邻边相等或对角线垂直」。要求学生写清每一步依据，不要把菱形性质当判定用。</p>

  <h3>课后 1 题</h3>
  <p>菱形 ABCD 的对角线 AC＝10，BD＝24，求边长和面积。答：半对角线是 5 和 12，边长＝13；面积＝½×10×24＝120。</p>

  <h3>离线使用</h3>
  <p>本页单文件，无网络请求；手机竖屏可用，投影模式在右上角，按 T 开教师模式。</p>
"""

JUDGE_STEPS = [
    ("定义：有一组邻边相等的平行四边形是菱形", "依据：菱形的定义"),
    ("四条边都相等的四边形 ABCD，AB＝BC＝CD＝DA", "依据：已知条件"),
    ("AB＝CD，BC＝DA → 四边形 ABCD 是平行四边形", "依据：两组对边分别相等"),
    ("又 AB＝BC，即一组邻边相等", "依据：已知四条边相等"),
    ("所以四边形 ABCD 是菱形", "依据：菱形的定义"),
    ("在 ▱ABCD 中，AC⊥BD，交于 O", "依据：已知对角线互相垂直"),
    ("OA＝OC，OB＝OD", "依据：平行四边形的对角线互相平分"),
    ("∠AOB＝∠AOD＝90°，OA 公共，OB＝OD", "依据：AC⊥BD；对角线互相平分"),
    ("△AOB≌△AOD（SAS）→ AB＝AD", "依据：两边及其夹角分别相等；全等三角形对应边相等"),
    ("▱ABCD 有一组邻边相等，所以是菱形", "依据：菱形的定义"),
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

  /* ---------- 屏 1：邻边相等 ---------- */
  var st = $("rhombusSideStage");
  if (!st) return;

  var A = [80, 280], B = [280, 280];
  var s = 8;
  var rhDyn = C6.svg("g", {}, st);

  function rhDraw() {
    Q.clear(rhDyn);
    var D = [A[0] + 12 * s, A[1] - 16 * s];
    var C = [B[0] + D[0] - A[0], B[1] + D[1] - A[1]];
    var isRh = s === 10;
    var O = G.mid(A, C);

    Q.poly(rhDyn, [A, B, C, D], { fill: "#fbf5e8", stroke: "#83401a", "stroke-width": 2.2 });
    G.line(rhDyn, A, C, { stroke: "#a3541f", "stroke-width": 1.7 });
    G.line(rhDyn, B, D, { stroke: "#a3541f", "stroke-width": 1.7 });
    G.circle(rhDyn, O, 4, { fill: "#83401a", stroke: "#fffdf8", "stroke-width": 1.4 });

    G.txt(rhDyn, [G.mid(A, B)[0], 304], "10", { "font-size": 17, "font-weight": 600 });
    G.txt(rhDyn, [G.mid(A, D)[0] - 14, G.mid(A, D)[1]], String(s), { "font-size": 17, "font-weight": 600 });

    var marksG = C6.svg("g", { opacity: isRh ? "1" : "0" }, rhDyn);
    Q.tick(marksG, A, B, 1, "#2f6f8f");
    Q.tick(marksG, B, C, 1, "#2f6f8f");
    Q.tick(marksG, C, D, 1, "#2f6f8f");
    Q.tick(marksG, D, A, 1, "#2f6f8f");
    Q.rightAt(marksG, O, A, B, 11, "#4f6b3a");

    var c = [(A[0] + B[0] + C[0] + D[0]) / 4, (A[1] + B[1] + C[1] + D[1]) / 4];
    G.vertexLabel(rhDyn, A, c, "A", { "font-size": 18 });
    G.vertexLabel(rhDyn, B, c, "B", { "font-size": 18 });
    G.vertexLabel(rhDyn, C, c, "C", { "font-size": 18 });
    G.vertexLabel(rhDyn, D, c, "D", { "font-size": 18 });

    $("rhombusSideVal").textContent = String(s);
    if (isRh) {
      $("rhombusSideReadout").innerHTML = "<b>AB＝AD＝10：菱形</b><small>四条边都相等；两条对角线互相垂直，并且互相平分。</small>";
    } else {
      $("rhombusSideReadout").innerHTML = "<b>AB＝10，AD＝" + s + "：一般平行四边形</b><small>对边仍然平行且相等；邻边不等，对角线不垂直。</small>";
    }
  }

  var range = $("rhombusSide");
  range.addEventListener("input", function () {
    s = parseInt(range.value, 10);
    rhDraw();
  });
  rhDraw();

  /* ---------- 屏 2：菱形的性质 ---------- */
  var st2 = $("rhombusPropStage");
  if (!st2) return;

  var AO = [160, 190], BO = [240, 130], CO = [320, 190], DO = [240, 250];
  var O2 = [240, 190];
  var propBase = C6.svg("g", {}, st2);
  var gSide = C6.svg("g", {}, st2);
  var gDiag = C6.svg("g", {}, st2);
  var gArea = C6.svg("g", {}, st2);

  Q.poly(gArea, [AO, BO, CO, DO], { fill: "#f1e4ca", stroke: "none" });
  Q.poly(propBase, [AO, BO, CO, DO], { fill: "none", stroke: "#83401a", "stroke-width": 2.2 });
  var pc = [(AO[0] + BO[0] + CO[0] + DO[0]) / 4, (AO[1] + BO[1] + CO[1] + DO[1]) / 4];
  G.vertexLabel(propBase, AO, pc, "A", { "font-size": 18 });
  G.vertexLabel(propBase, BO, pc, "B", { "font-size": 18 });
  G.vertexLabel(propBase, CO, pc, "C", { "font-size": 18 });
  G.vertexLabel(propBase, DO, pc, "D", { "font-size": 18 });

  Q.tick(gSide, AO, BO, 1, "#2f6f8f");
  Q.tick(gSide, BO, CO, 1, "#2f6f8f");
  Q.tick(gSide, CO, DO, 1, "#2f6f8f");
  Q.tick(gSide, DO, AO, 1, "#2f6f8f");
  function sideLabel(P, R, txt) {
    var m = G.mid(P, R), out = G.unit(G.sub(m, O2));
    G.txt(gSide, [m[0] + out[0] * 15, m[1] + out[1] * 15], txt,
      { "font-size": 15, fill: "#2f6f8f", "font-weight": 600, "text-anchor": "middle" });
  }
  sideLabel(AO, BO, "5");
  sideLabel(BO, CO, "5");
  sideLabel(CO, DO, "5");
  sideLabel(DO, AO, "5");

  G.line(gDiag, AO, CO, { stroke: "#a3541f", "stroke-width": 1.8 });
  G.line(gDiag, BO, DO, { stroke: "#a3541f", "stroke-width": 1.8 });
  G.circle(gDiag, O2, 4.2, { fill: "#83401a", stroke: "#fffdf8", "stroke-width": 1.4 });
  G.txt(gDiag, [O2[0] + 11, O2[1] - 8], "O", { "font-size": 15, "font-weight": 600 });
  Q.rightAt(gDiag, O2, AO, BO, 11, "#4f6b3a");
  G.txt(gDiag, G.mid(AO, O2), "4", { "font-size": 14, fill: "#2f6f8f" });
  G.txt(gDiag, G.mid(CO, O2), "4", { "font-size": 14, fill: "#2f6f8f" });
  G.txt(gDiag, G.mid(BO, O2), "3", { "font-size": 14, fill: "#2f6f8f" });
  G.txt(gDiag, G.mid(DO, O2), "3", { "font-size": 14, fill: "#2f6f8f" });
  G.txt(gArea, [O2[0] + 6, O2[1] + 38], "面积 24", { "font-size": 14, fill: "#83401a", "font-weight": 600 });

  var PROP_TEXT = [
    "<b>四条边都相等</b><small>AB＝BC＝CD＝DA＝5；菱形首先是平行四边形，所以对边仍然平行。</small>",
    "<b>对角线互相垂直且互相平分</b><small>AC⊥BD，AO＝OC＝4，BO＝OD＝3；每条对角线平分一组对角。</small>",
    "<b>面积＝½×两条对角线的积</b><small>S＝½×AC×BD＝½×8×6＝24。四个小直角三角形的面积和也是 24。</small>"
  ];
  function setProp(mode) {
    gSide.setAttribute("opacity", mode === 0 ? "1" : "0.16");
    gDiag.setAttribute("opacity", mode === 1 ? "1" : "0.16");
    gArea.setAttribute("opacity", mode === 2 ? "1" : "0.1");
    $("rhombusPropReadout").innerHTML = PROP_TEXT[mode];
  }
  document.querySelectorAll("#rhombusPropBar button").forEach(function (b) {
    b.addEventListener("click", function () {
      document.querySelectorAll("#rhombusPropBar button").forEach(function (x) {
        x.classList.toggle("is-on", x === b);
      });
      setProp(parseInt(b.getAttribute("data-mode"), 10));
    });
  });
  setProp(0);

  G.chain({
    root: $("rhombusJudgeChain"),
    steps: JUDGE_STEPS_JS
  });
})();
""".replace("JUDGE_STEPS_JS", _chain_js(JUDGE_STEPS))

MIS = mis_block([
    ("以为菱形的对角线相等", "菱形的对角线<b>互相垂直</b>；对角线相等是矩形的特征。正方形两种都有。"),
    ("面积用两条对角线相加", "菱形面积＝<b>½×两条对角线的积</b>；例如对角线 8 和 6，面积是 24，不是 14。"),
    ("用对角线垂直直接判定菱形", "「对角线互相垂直」必须和「平行四边形」一起用；普通四边形对角线垂直，不一定是菱形。"),
    ("把菱形当成矩形", "菱形的四个角不一定相等，更不一定都是直角；矩形才有四个直角。"),
])

SECTIONS = SECTIONS.replace("__MIS__", MIS).replace("__QUIZ__", quiz_block(_QUIZ))
