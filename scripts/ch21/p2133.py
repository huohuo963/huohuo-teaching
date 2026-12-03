# -*- coding: utf-8 -*-
"""21.3.3 正方形：矩形与菱形的交集，讲包含关系、性质与判定。"""

from geo import GEO_CSS, GEO_JS, ALG_CSS, ALG_JS
from _base import quiz_block, mis_block
from _quad import QUAD_CSS, QUAD_JS
from _special import SP_JS
from _rad import RAD_CSS, RAD_JS

TITLE = "正方形"
SUBTITLE = "正方形既是矩形又是菱形；它同时有四条边相等和四个直角。"

GOAL = "先把矩形、菱形、正方形的包含关系画成一张图：矩形与菱形的交集就是正方形；再用两条推导路径说明「一般到特殊」：矩形＋一组邻边相等，或菱形＋一个角是直角。对应课本 p89–95。"

EXTRA_CSS = GEO_CSS + ALG_CSS + QUAD_CSS + RAD_CSS + r"""
  .prop-tabs { display: flex; gap: 8px; flex-wrap: wrap; margin-top: 10px; }
  .prop-tabs button { padding: 8px 13px; border: 1px solid var(--line); border-radius: 9px; background: #fff; font-size: 13.5px; cursor: pointer; min-height: 40px; }
  .prop-tabs button:hover { border-color: var(--ochre); }
  .prop-tabs button.is-on { border-color: var(--brand); background: #fbf5e8; color: var(--brand-deep); font-weight: 600; }
"""

_QUIZ = [
    {
        "stem": "正方形具有而矩形不一定具有的性质是（　）",
        "opts": [("四个角都是直角", False), ("对角线相等", False), ("四条边都相等", True), ("对角线互相平分", False)],
        "fb": "矩形一定有四个直角、对角线相等且互相平分；四条边都相等是菱形特有的，正方形两者都有。",
    },
    {
        "stem": "正方形具有而菱形不一定具有的性质是（　）",
        "opts": [("四条边都相等", False), ("对角线互相垂直", False), ("四个角都是直角", True), ("对角线互相平分", False)],
        "fb": "菱形一定有四条边相等、对角线垂直且互相平分；四个角都是直角是矩形特有的，正方形两者都有。",
    },
    {
        "stem": "下列说法正确的是（　）",
        "opts": [("正方形是矩形，但不是菱形", False), ("正方形是菱形，但不是矩形", False), ("正方形既是矩形又是菱形", True), ("正方形不是平行四边形", False)],
        "fb": "正方形同时满足矩形和菱形的条件，是矩形与菱形的交集，也是特殊的平行四边形。",
    },
    {
        "stem": "在矩形 ABCD 中，AB＝BC，则四边形 ABCD 是（　）",
        "opts": [("菱形", False), ("正方形", True), ("一般平行四边形", False), ("梯形", False)],
        "fb": "矩形对边相等，又 AB＝BC，所以四条边都相等；四个角又都是直角，因此是正方形。",
    },
    {
        "stem": "在菱形 ABCD 中，∠A＝90°，则四边形 ABCD 是（　）",
        "opts": [("矩形", False), ("正方形", True), ("一般平行四边形", False), ("梯形", False)],
        "fb": "菱形四边相等，又有一个角是直角；菱形对角相等、邻角互补，所以四个角都是直角，因此是正方形。",
    },
]

SECTIONS = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>包含关系：正方形＝矩形 ∩ 菱形</h2></div>
    <p class="sec-sub">点一个按钮，看正方形是怎样从矩形或菱形「再特殊一步」得到的。</p>
    <div class="card">
      <div class="prop-tabs" id="sqVennBar">
        <button type="button" data-mode="rect" class="is-on">矩形＋一组邻边相等</button>
        <button type="button" data-mode="rh">菱形＋一个角是直角</button>
        <button type="button" data-mode="both">既是矩形又是菱形</button>
      </div>
      <div class="stage"><svg id="sqVennStage" viewBox="0 0 480 320" role="img" aria-label="矩形、菱形、正方形的包含关系"></svg></div>
      <div class="readout" id="sqVennReadout"></div>
    </div>
  </section>

  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>正方形的性质：四边相等、四角直角、对角线</h2></div>
    <p class="sec-sub">点一个按钮，图上只强调这一条；图中正方形边长 6，对角线是 6√2。</p>
    <div class="card">
      <div class="prop-tabs" id="sqPropBar">
        <button type="button" data-mode="0" class="is-on">四条边都相等</button>
        <button type="button" data-mode="1">四个角都是直角</button>
        <button type="button" data-mode="2">对角线相等且垂直</button>
      </div>
      <div class="stage"><svg id="sqPropStage" viewBox="0 0 480 340" role="img" aria-label="正方形的性质"></svg></div>
      <div class="readout" id="sqPropReadout"></div>
    </div>
  </section>

  <section id="s03">
    <div class="sec-head"><span class="sec-no">03</span><h2>正方形的判定：两条推导路径</h2></div>
    <p class="sec-sub">从矩形出发、从菱形出发，各走一遍；按「下一步」看每一步的依据。</p>
    <div class="card">
      <div id="sqJudgeChain"></div>
      <p class="quad-hint"><b>抓住交集：</b>正方形必须同时满足「四个角都是直角」和「四条边都相等」；只满足一边，得到的是矩形或菱形。</p>
    </div>
  </section>

  <section id="s04">
    <div class="sec-head"><span class="sec-no">04</span><h2>四个常见错误</h2></div>
    __MIS__
  </section>

  <section id="s05">
    <div class="sec-head"><span class="sec-no">05</span><h2>小结与中考连接</h2></div>
    <div class="conclusion">
      正方形＝<b>矩形 ∩ 菱形</b>。性质：<b>四条边相等、四个角都是直角、对角线相等且互相垂直、互相平分，每条对角线平分一组对角</b>。判定：<b>一组邻边相等的矩形、一个角是直角的菱形、对角线相等且垂直的平行四边形</b>。
      <p class="transfer"><b>最容易丢分：</b>只凭「四条边相等」就判定正方形（那只是菱形）；只凭「四个角是直角」就判定正方形（那只是矩形）；说「正方形不是平行四边形」。</p>
      <div class="exam">
        <b>长春真题回看：</b>长春卷近五年常在「先判定平行四边形，再判定矩形或菱形」之后，最后一步落到正方形。2024 年第 18 题判定矩形，2022 年第 19 题、2023 年第 15 题判定菱形；把这章的包含关系理顺，最后一问才有落脚点。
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
  <h2>教师模式 · 21.3.3 正方形</h2>
  <p>2024 人教版八下第二十一章 21.3 第 3 课时（p89–95）。核对日期 2026-12-03。</p>

  <h3>本节目标</h3>
  <p>理解正方形是矩形与菱形的交集；掌握正方形的性质；会用「矩形＋邻边相等」「菱形＋一个角是直角」两条路径判定正方形；能说清平行四边形、矩形、菱形、正方形的包含关系。</p>

  <h3>3 分钟开场</h3>
  <p>先在黑板上画三个框：平行四边形、矩形、菱形。问：正方形放在哪里？学生若说「单独一个框」，就把矩形与菱形画成相交的两个圈，让正方形落在交集里。再追问：从矩形到正方形，只差哪一步？从菱形到正方形，又差哪一步？</p>

  <h3>板书提纲</h3>
  <ol>
    <li>正方形：既是矩形又是菱形，是特殊的平行四边形。</li>
    <li>性质：四边相等；四角都是直角；对角线相等、垂直、互相平分，每条对角线平分一组对角。</li>
    <li>判定①：一组邻边相等的矩形。</li>
    <li>判定②：一个角是直角的菱形。</li>
    <li>判定③：对角线相等且互相垂直的平行四边形。</li>
    <li>包含关系：正方形 ⊂ 矩形 ⊂ 平行四边形，正方形 ⊂ 菱形 ⊂ 平行四边形。</li>
  </ol>

  <h3>最容易错的地方</h3>
  <p>学生常把正方形与矩形、菱形并列成三个互不相干的图形。屏幕上用两个相交的圆表示矩形与菱形，正方形只出现在交集里；再配合两条推导路径，让「一般到特殊」的方向可见。判定时强调必须同时满足两组条件。</p>

  <h3>易错点</h3>
  <ol>
    <li>以为正方形不是平行四边形。</li>
    <li>说「正方形是矩形但不是菱形」或反过来。</li>
    <li>四条边相等就判定正方形。</li>
    <li>以为正方形对角线只垂直、不相等。</li>
  </ol>

  <h3>与中考的衔接</h3>
  <p>长春卷常在「先判定平行四边形，再判定矩形或菱形」之后落到正方形。2024 年第 18 题判定矩形，2022 年第 19 题、2023 年第 15 题判定菱形。要求学生能把「矩形＋邻边相等」「菱形＋直角」作为最后一步写出来。</p>

  <h3>课后 1 题</h3>
  <p>正方形 ABCD 的边长是 6，求它的对角线和面积。答：对角线＝6√2；面积＝6×6＝36。</p>

  <h3>离线使用</h3>
  <p>本页单文件，无网络请求；手机竖屏可用，投影模式在右上角，按 T 开教师模式。</p>
"""

JUDGE_STEPS = [
    ("正方形＝既是矩形又是菱形", "依据：正方形的定义"),
    ("矩形 ABCD 中，AB＝BC", "依据：矩形再补一组邻边相等"),
    ("矩形对边相等，所以 AB＝CD，AD＝BC；又 AB＝BC，得四条边都相等", "依据：矩形对边相等；等量代换"),
    ("矩形 ABCD 是菱形；又已经是矩形，所以是正方形", "依据：菱形定义；正方形定义"),
    ("菱形 ABCD 中，∠A＝90°", "依据：菱形再补一个直角"),
    ("菱形的对角相等、邻角互补，所以 ∠B＝∠D＝90°，∠C＝90°", "依据：菱形对角相等；邻角互补"),
    ("菱形 ABCD 是矩形；又已经是菱形，所以是正方形", "依据：矩形定义；正方形定义"),
    ("对角线相等且互相垂直的平行四边形也是正方形", "依据：对角线相等的平行四边形是矩形，互相垂直的平行四边形是菱形"),
]


def _chain_js(rows):
    out = []
    for expr, basis in rows:
        out.append('{ expr: "%s", basis: "%s" }' % (expr, basis))
    return "[\n        " + ",\n        ".join(out) + "\n      ]"


SCRIPT = GEO_JS + ALG_JS + QUAD_JS + SP_JS + RAD_JS + r"""
(function () {
  "use strict";
  var $ = C6.$;

  /* ---------- 屏 1：包含关系 ---------- */
  var st = $("sqVennStage");
  if (!st) return;

  var vennBase = C6.svg("g", {}, st);
  C6.svg("rect", { x: 40, y: 32, width: 400, height: 264, rx: 18, fill: "#fbf5e8", stroke: "#e0d5be", "stroke-width": 2 }, vennBase);
  G.txt(vennBase, [64, 58], "平行四边形", { "font-size": 16, fill: "#5f5443", "text-anchor": "start" });

  var vennRect = C6.svg("g", {}, st);
  C6.svg("circle", { cx: 200, cy: 168, r: 96, fill: "rgba(163,84,31,.10)", stroke: "#a3541f", "stroke-width": 2 }, vennRect);
  G.txt(vennRect, [150, 102], "矩形", { "font-size": 20, fill: "#83401a", "font-weight": 600 });

  var vennRh = C6.svg("g", {}, st);
  C6.svg("circle", { cx: 280, cy: 168, r: 96, fill: "rgba(47,111,143,.10)", stroke: "#2f6f8f", "stroke-width": 2 }, vennRh);
  G.txt(vennRh, [330, 102], "菱形", { "font-size": 20, fill: "#2f6f8f", "font-weight": 600 });

  var vennSq = C6.svg("g", {}, st);
  C6.svg("ellipse", { cx: 240, cy: 168, rx: 56, ry: 84, fill: "#fffdf8", stroke: "#b9863c", "stroke-width": 2 }, vennSq);
  G.txt(vennSq, [240, 174], "正方形", { "font-size": 18, fill: "#83401a", "font-weight": 600 });

  var VENN_TEXT = {
    rect: "<b>矩形 ＋ 一组邻边相等 → 正方形</b><small>矩形对边相等，邻边再相等，四条边就都相等；四个角本来就是直角，所以是正方形。</small>",
    rh: "<b>菱形 ＋ 一个角是直角 → 正方形</b><small>菱形四边相等；有一个直角后，对角相等、邻角互补，其余三个角也都是直角，所以是正方形。</small>",
    both: "<b>正方形＝矩形 ∩ 菱形</b><small>四个角都是直角，四条边都相等；它是矩形与菱形的交集，也是最特殊的平行四边形。</small>"
  };
  function setVenn(mode) {
    vennRect.setAttribute("opacity", mode === "rh" ? "0.45" : "1");
    vennRh.setAttribute("opacity", mode === "rect" ? "0.45" : "1");
    vennSq.setAttribute("opacity", "1");
    $("sqVennReadout").innerHTML = VENN_TEXT[mode];
  }
  document.querySelectorAll("#sqVennBar button").forEach(function (b) {
    b.addEventListener("click", function () {
      document.querySelectorAll("#sqVennBar button").forEach(function (x) {
        x.classList.toggle("is-on", x === b);
      });
      setVenn(b.getAttribute("data-mode"));
    });
  });
  setVenn("rect");

  /* ---------- 屏 2：正方形的性质 ---------- */
  var st2 = $("sqPropStage");
  if (!st2) return;

  var A = [120, 250], B = [240, 250], C = [240, 130], D = [120, 130];
  var O = [180, 190];
  var sqBase = C6.svg("g", {}, st2);
  var gSqSide = C6.svg("g", {}, st2);
  var gSqRight = C6.svg("g", {}, st2);
  var gSqDiag = C6.svg("g", {}, st2);

  Q.poly(sqBase, [A, B, C, D], { fill: "#fbf5e8", stroke: "#83401a", "stroke-width": 2.2 });
  var pc = [(A[0] + B[0] + C[0] + D[0]) / 4, (A[1] + B[1] + C[1] + D[1]) / 4];
  G.vertexLabel(sqBase, A, pc, "A", { "font-size": 18 });
  G.vertexLabel(sqBase, B, pc, "B", { "font-size": 18 });
  G.vertexLabel(sqBase, C, pc, "C", { "font-size": 18 });
  G.vertexLabel(sqBase, D, pc, "D", { "font-size": 18 });

  Q.tick(gSqSide, A, B, 1, "#2f6f8f");
  Q.tick(gSqSide, B, C, 1, "#2f6f8f");
  Q.tick(gSqSide, C, D, 1, "#2f6f8f");
  Q.tick(gSqSide, D, A, 1, "#2f6f8f");
  G.txt(gSqSide, [G.mid(A, B)[0], 274], "6", { "font-size": 16, "font-weight": 600 });
  G.txt(gSqSide, [G.mid(B, C)[0] + 16, G.mid(B, C)[1]], "6", { "font-size": 16, "font-weight": 600 });
  G.txt(gSqSide, [G.mid(C, D)[0], 106], "6", { "font-size": 16, "font-weight": 600 });
  G.txt(gSqSide, [G.mid(D, A)[0] - 16, G.mid(D, A)[1]], "6", { "font-size": 16, "font-weight": 600 });

  Q.rightAt(gSqRight, A, B, D, 12);
  Q.rightAt(gSqRight, B, A, C, 12);
  Q.rightAt(gSqRight, C, B, D, 12);
  Q.rightAt(gSqRight, D, A, C, 12);

  G.line(gSqDiag, A, C, { stroke: "#a3541f", "stroke-width": 1.8 });
  G.line(gSqDiag, B, D, { stroke: "#a3541f", "stroke-width": 1.8 });
  G.circle(gSqDiag, O, 4.2, { fill: "#83401a", stroke: "#fffdf8", "stroke-width": 1.4 });
  G.txt(gSqDiag, [O[0] + 11, O[1] - 8], "O", { "font-size": 15, "font-weight": 600 });
  Q.rightAt(gSqDiag, O, A, B, 10, "#4f6b3a");
  Q.angleArc(gSqDiag, A, B, C, 26, 1, "#4f6b3a");
  G.txt(gSqDiag, G.arcLabel(A, B, C, 42), "45°", { "font-size": 12.5, fill: "#4f6b3a" });
  Q.angleArc(gSqDiag, B, A, D, 26, 1, "#4f6b3a");
  G.txt(gSqDiag, G.arcLabel(B, A, D, 42), "45°", { "font-size": 12.5, fill: "#4f6b3a" });

  var SQ_TEXT = [
    "<b>四条边都相等</b><small>AB＝BC＝CD＝DA＝6；正方形首先是一个菱形。</small>",
    "<b>四个角都是直角</b><small>∠A＝∠B＝∠C＝∠D＝90°；正方形首先是一个矩形。</small>",
    "<b>对角线相等且互相垂直</b><small>AC＝BD＝6" + R.rad(2) + "，AC⊥BD；对角线互相平分，并且每条对角线平分一组对角（45°）。</small>"
  ];
  function setSq(mode) {
    gSqSide.setAttribute("opacity", mode === 0 ? "1" : "0.16");
    gSqRight.setAttribute("opacity", mode === 1 ? "1" : "0.16");
    gSqDiag.setAttribute("opacity", mode === 2 ? "1" : "0.16");
    $("sqPropReadout").innerHTML = SQ_TEXT[mode];
  }
  document.querySelectorAll("#sqPropBar button").forEach(function (b) {
    b.addEventListener("click", function () {
      document.querySelectorAll("#sqPropBar button").forEach(function (x) {
        x.classList.toggle("is-on", x === b);
      });
      setSq(parseInt(b.getAttribute("data-mode"), 10));
    });
  });
  setSq(0);

  G.chain({
    root: $("sqJudgeChain"),
    steps: JUDGE_STEPS_JS
  });
})();
""".replace("JUDGE_STEPS_JS", _chain_js(JUDGE_STEPS))

MIS = mis_block([
    ("以为正方形不是平行四边形", "正方形是<b>特殊的平行四边形</b>：它同时是矩形和菱形，当然满足两组对边分别平行。"),
    ("说正方形是矩形但不是菱形", "正方形<b>既是矩形又是菱形</b>：四个角都是直角（矩形），四条边都相等（菱形）。"),
    ("四条边相等就判定正方形", "四条边相等只能判定<b>菱形</b>；还要再有一个角是直角，才是正方形。"),
    ("正方形对角线只垂直、不相等", "正方形对角线<b>既相等又垂直</b>，并且互相平分；只垂直是菱形，只相等是矩形。"),
])

SECTIONS = SECTIONS.replace("__MIS__", MIS).replace("__QUIZ__", quiz_block(_QUIZ))
