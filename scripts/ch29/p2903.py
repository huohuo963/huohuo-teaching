# -*- coding: utf-8 -*-
"""29.3 正多边形和圆：中心角、内角、半径、边心距、边长。"""

from _base import quiz_block, mis_block
from _func import FUNC_CSS, FUNC_JS
from _eq25 import EQ_CSS, EQ_JS
from _circ import CIR_CSS, CIR_JS

TITLE = "正多边形和圆"
SUBTITLE = "正 n 边形的顶点把圆 n 等分，中心角是 360°÷n，内角是 (n−2)×180°÷n；半径 R、边心距 r 与边长 a 组成直角三角形。"
GOAL = "先在真圆上切换正三角形、正方形、正六边形、正八边形，确认顶点都在圆上、中心角随 n 变化；再用表格验算中心角与内角；最后在正六边形中由半中心角推出边长与边心距。对应课本 p103–106。"

EXTRA_CSS = FUNC_CSS + EQ_CSS + CIR_CSS

_QUIZ = [
    {
        "stem": "正六边形的中心角是（　）",
        "opts": [("60°", True), ("30°", False), ("120°", False), ("90°", False)],
        "fb": "中心角＝360°÷6＝60°；正六边形的 6 个中心角合起来是一个周角。",
    },
    {
        "stem": "正六边形内接于半径为 6 的圆，它的边长是（　）",
        "opts": [("6", True), ("3", False), ("12", False), ("无法确定", False)],
        "fb": "中心角 60°，OA＝OB＝6，所以 △OAB 是等边三角形，边长 AB＝6，等于半径。",
    },
    {
        "stem": "正 n 边形的中心角是（　）",
        "opts": [("360°÷n", True), ("180°÷n", False), ("(n−2)×180°÷n", False), ("180°−360°÷n", False)],
        "fb": "n 条半径把周角平均分成 n 份，所以中心角＝360°÷n；(n−2)×180°÷n 是内角。",
    },
    {
        "stem": "正五边形的内角是（　）",
        "opts": [("108°", True), ("72°", False), ("90°", False), ("120°", False)],
        "fb": "内角＝(n−2)×180°÷n＝3×180°÷5＝108°；它的中心角是 72°，两者互补。",
    },
    {
        "stem": "正八边形的中心角和内角分别是（　）",
        "opts": [("45°、135°", True), ("135°、45°", False), ("60°、120°", False), ("45°、120°", False)],
        "fb": "中心角＝360°÷8＝45°，内角＝(8−2)×180°÷8＝135°；中心角与内角相加为 180°。",
    },
]

SECTION_01 = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>正六边形与圆：中心角 60°</h2></div>
    <p class="sec-sub">切换正三角形、正方形、正六边形、正八边形，看顶点怎样落在同一圆上；半径 R 始终保持 6。</p>
    <div class="card">
      <div class="cir-stage"><svg id="polyStage" viewBox="0 0 680 480" role="img" aria-label="圆内接正多边形，半径 R 为 6"></svg></div>
      <div class="qpick" id="polyPick">
        <button type="button" data-mode="3">正三角形</button>
        <button type="button" data-mode="4">正方形</button>
        <button type="button" data-mode="6" class="is-on">正六边形</button>
        <button type="button" data-mode="8">正八边形</button>
      </div>
      <div class="ckeyrow">
        <div class="ckey"><small>边数 n</small><b id="polyN">6</b></div>
        <div class="ckey"><small>半径 R</small><b>6</b></div>
        <div class="ckey"><small>中心角 360°÷n</small><b id="polyAng">60°</b></div>
        <div class="ckey"><small>边长</small><b id="polySide">6</b></div>
      </div>
      <div class="readout" id="polyReadout"></div>
      <div class="cformula">中心角＝360°÷n<small>正 n 边形的 n 个中心角都相等，n 个中心角的和是 360°。</small></div>
      <p class="cnote"><b>记：</b>正六边形的中心角是 60°，两条半径与一条边组成等边三角形，所以正六边形的边长等于半径。</p>
    </div>
  </section>
"""

SECTION_02 = r"""
  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>中心角与内角：一张表验算</h2></div>
    <p class="sec-sub">正 n 边形的中心角是 360°÷n，内角是 (n−2)×180°÷n；点「下一步」看三者的关系。</p>
    <div class="card">
      <table class="ccompare">
        <tr><th>边数 n</th><th>3</th><th>4</th><th>5</th><th>6</th><th>8</th><th>12</th></tr>
        <tr><td>中心角 360°÷n</td><td>120°</td><td>90°</td><td>72°</td><td>60°</td><td>45°</td><td>30°</td></tr>
        <tr><td>内角 (n−2)×180°÷n</td><td>60°</td><td>90°</td><td>108°</td><td>120°</td><td>135°</td><td>150°</td></tr>
      </table>
      <div class="qsteps" id="angSteps">
        <span><em>中心角</em>正 n 边形的 n 条半径把周角平均分成 n 份，每个中心角＝<b>360°÷n</b>。</span>
        <span><em>内角</em>半径 OA、OB 与边 AB 组成等腰三角形，两个底角各是（180°−中心角）÷2，所以内角＝<b>180°−360°÷n＝(n−2)×180°÷n</b>。</span>
        <span><em>半径</em>OA、OB 都是半径 R，底边 AB 是边长 a；等腰三角形的腰是 R，边心距 r 是底边 AB 上的高，也是中心角的平分线。</span>
      </div>
      <div class="readout" id="angReadout"></div>
      <div class="step-tools">
        <button class="btn btn--primary" type="button" id="angNext">下一步</button>
        <button class="btn" type="button" id="angReset">重来</button>
        <span class="step-count" id="angCount">第 0 / 3 步</span>
      </div>
      <p class="cnote"><b>验算：</b>正六边形中心角 60°、内角 120°；正五边形中心角 72°、内角 108°。每一组中心角与内角相加都等于 180°。</p>
    </div>
  </section>
"""

SECTION_03 = r"""
  <section id="s03">
    <div class="sec-head"><span class="sec-no">03</span><h2>半径、边心距、边长：正六边形的四个量</h2></div>
    <p class="sec-sub">正六边形 R＝6、a＝6；点「下一步」，用中心角的一半推出边长与边心距。</p>
    <div class="card">
      <div class="cir-stage"><svg id="hexStage" viewBox="0 0 680 480" role="img" aria-label="正六边形的半径、边心距与边长"></svg></div>
      <div class="qsteps" id="hexSteps">
        <span><em>中心角</em>正六边形被 6 条半径分成 6 个等腰三角形，中心角∠AOB＝360°÷6＝60°。</span>
        <span><em>半中心角</em>作 OM⊥AB 于 M，OM 平分∠AOB，所以∠AOM＝30°。</span>
        <span><em>边长</em>AM＝R·sin30°＝6×1/2＝3，所以 a＝2R·sin30°＝2×6×1/2＝6；也可由 △OAB 是等边三角形直接得 a＝R＝6。</span>
        <span><em>边心距</em>OM＝R·cos30°，即 r＝R·cos30°；它比半径 R 短，是中心到边的距离。</span>
      </div>
      <div class="readout" id="hexReadout"></div>
      <div class="step-tools">
        <button class="btn btn--primary" type="button" id="hexNext">下一步</button>
        <button class="btn" type="button" id="hexReset">重来</button>
        <span class="step-count" id="hexCount">第 0 / 4 步</span>
      </div>
      <p class="cnote"><b>外切正多边形：</b>以中心 O 为圆心、边心距 r 为半径的圆与正六边形的六条边都相切，它是正六边形的内切圆；反过来，正六边形也可以看作这个圆的外切正六边形。</p>
    </div>
  </section>
"""

SECTIONS = SECTION_01 + SECTION_02 + SECTION_03 + r"""
  <section id="s04">
    <div class="sec-head"><span class="sec-no">04</span><h2>四个常见错误</h2></div>
    __MIS__
  </section>

  <section id="s05">
    <div class="sec-head"><span class="sec-no">05</span><h2>小结与中考连接</h2></div>
    <div class="conclusion">
      正 n 边形的顶点把圆 <b>n 等分</b>，每个中心角是 <b>360°÷n</b>，每个内角是 <b>(n−2)×180°÷n</b>，两者相加为 180°。半径 R 到顶点，边心距 r 到边的中点，边长 a 的一半、r 与 R 组成直角三角形：a＝2R·sin(180°÷n)，r＝R·cos(180°÷n)。正六边形中 a＝R。
      <p class="transfer"><b>最容易丢分：</b>中心角与内角混淆；边心距与半径混淆；认为正多边形与圆没有关系；记错正六边形的边长与半径。</p>
      <div class="exam">
        <b>长春落点：</b>吉林、长春近五年常在选择题、填空题中考查正多边形的中心角、内角与边长，也常与圆的内接、外切结合。正六边形「边长＝半径」是高频结论，遇到正六边形先想 60° 与等边三角形。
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
  <h2>教师模式 · 29.3 正多边形和圆</h2>
  <p>2024 人教版九上第二十九章 29.3（p103–106）。核对日期 2026-12-04。</p>

  <h3>本节目标</h3>
  <p>理解正多边形与圆的关系，掌握中心角 360°÷n、内角 (n−2)×180°÷n，理解半径、边心距、边长之间的关系，知道正六边形边长等于半径。</p>

  <h3>3 分钟开场</h3>
  <p>先在圆上把圆周六等分，顺次连接得到正六边形；再问「为什么中心角是 60°」「为什么边长正好等于半径」。由具体图形归纳正 n 边形的中心角公式，不直接给结论。</p>

  <h3>板书提纲</h3>
  <ol>
    <li>正 n 边形的顶点把圆 n 等分，中心角＝360°÷n。</li>
    <li>内角＝(n−2)×180°÷n＝180°−中心角。</li>
    <li>半径 R 到顶点，边心距 r 到边的中点，r＜R。</li>
    <li>半中心角＝180°÷n；a＝2R·sin(180°÷n)，r＝R·cos(180°÷n)。</li>
    <li>正六边形：中心角 60°，a＝R＝6。</li>
  </ol>

  <h3>最容易错的地方</h3>
  <p>学生常把中心角与内角混为一谈，也常把边心距当成半径。屏幕上先用表格把 n＝3、4、5、6、8、12 的中心角与内角逐行验算，再在正六边形中把 OM 画出来，标清半中心角 30°。</p>

  <h3>易错点</h3>
  <ol>
    <li>中心角与内角混淆，公式张冠李戴。</li>
    <li>把边心距 r 与半径 R 混淆。</li>
    <li>认为正多边形与圆没有关系。</li>
    <li>记错正六边形的边长与半径。</li>
  </ol>

  <h3>与中考的衔接</h3>
  <p>吉林、长春近五年常在选择题、填空题中考查正多边形的中心角、内角与边长，也会与圆的内接、外切结合。正六边形「边长＝半径」是高频结论，遇到正六边形先想 60° 与等边三角形。</p>

  <h3>课后 1 题</h3>
  <p>正六边形的半径为 6，求它的中心角、边长与边心距。答：中心角 360°÷6＝60°；边长 a＝R＝6；边心距 r＝R·cos30°，比半径短，在 5 与 6 之间。</p>

  <h3>离线使用</h3>
  <p>本页单文件，无网络请求；手机竖屏可用，投影模式在右上角，按 T 开教师模式。</p>
"""

SCRIPT = FUNC_JS + EQ_JS + CIR_JS + r"""
(function () {
  "use strict";
  var $ = C6.$;
  var svg = $("polyStage");
  if (!svg) return;
  var O = [340, 240], R = 150;
  var names = { 3: "三", 4: "四", 6: "六", 8: "八" };

  CI.circle(svg, O, R, "cir");
  var poly = C6.svg("polygon", { points: "", class: "chord", fill: "none" }, svg);
  var gRad = C6.svg("g", {}, svg);
  var r1 = CI.line(gRad, O, O, "radius");
  var r2 = CI.line(gRad, O, O, "radius");
  var dotA = CI.dot(gRad, O, "cdot", 6);
  var dotB = CI.dot(gRad, O, "cdot", 6);
  var labA = CI.label(gRad, O, "A", "clabel", "middle");
  var labB = CI.label(gRad, O, "B", "clabel", "middle");
  var arc = C6.svg("path", { d: "", class: "arc-hot" }, svg);
  var angLab = CI.label(svg, O, "", "clabel--hot", "middle");
  var gSide = C6.svg("g", { class: "cfade" }, svg);
  var sideLab = CI.label(gSide, O, "", "clabel", "middle");
  CI.dot(svg, O, "cdot", 6);
  CI.label(svg, [326, 260], "O", "clabel", "end");
  CI.label(svg, [330, 164], "R＝6", "clabel", "end");

  function verts(k) {
    var arr = [], i, step = 360 / k;
    for (i = 0; i < k; i++) arr.push(CI.onCircle(O, R, 90 - i * step));
    return arr;
  }
  function ptsStr(list) {
    return list.map(function (p) { var q = CI.pt(p); return q[0] + "," + q[1]; }).join(" ");
  }

  function setN(k) {
    var V = verts(k), step = 360 / k, i;
    var A0 = V[0], B0 = V[1];
    poly.setAttribute("points", ptsStr(V));
    CI.setLine(r1, O, A0);
    CI.setLine(r2, O, B0);
    CI.setDot(dotA, A0);
    CI.setDot(dotB, B0);
    var ua = [(A0[0] - O[0]) / R, (A0[1] - O[1]) / R];
    var ub = [(B0[0] - O[0]) / R, (B0[1] - O[1]) / R];
    CI.setLabel(labA, [A0[0] + ua[0] * 16, A0[1] + ua[1] * 16 - 4], "A");
    CI.setLabel(labB, [B0[0] + ub[0] * 18, B0[1] + ub[1] * 18 + 4], "B");
    arc.setAttribute("d", CI.arcPath(O, 55, 90, 90 - step));
    CI.setLabel(angLab, CI.onCircle(O, 92, 90 - step / 2), step + "°");
    if (k === 6) {
      var mid = CI.mid(A0, B0);
      gSide.setAttribute("opacity", "1");
      CI.setLabel(sideLab, [mid[0] + 12, mid[1] - 20], "边长＝6");
    } else {
      gSide.setAttribute("opacity", "0");
    }
    $("polyN").textContent = String(k);
    $("polyAng").textContent = step + "°";
    $("polySide").textContent = k === 6 ? "6" : "—";
    if (k === 6) {
      $("polyReadout").innerHTML = "<b>正六边形：中心角 360°÷6＝60°，边长＝半径＝6。</b><small>六个顶点把圆六等分；两条半径与一条边组成等边三角形。</small>";
    } else {
      $("polyReadout").innerHTML = "<b>正" + names[k] + "边形：中心角 360°÷" + k + "＝" + step + "°。</b><small>半径 R 保持 6；" + k + " 个顶点把圆 " + k + " 等分。</small>";
    }
  }

  var box = $("polyPick");
  box.querySelectorAll("button").forEach(function (b) {
    b.addEventListener("click", function () {
      var k = parseInt(b.getAttribute("data-mode"), 10);
      Q.setPick(box, "data-mode", String(k));
      setN(k);
    });
  });
  setN(6);
})();

(function () {
  "use strict";
  var $ = C6.$;
  var steps = document.querySelectorAll("#angSteps > span");
  var stage = 0, MAX = 3;
  function draw() {
    Q.reveal(steps, stage);
    if (stage === 0) {
      $("angReadout").innerHTML = "<b>先看表格：n 从 3 到 12，中心角与内角都是整数。</b><small>点「下一步」，分别说清中心角、内角与半径的关系。</small>";
    } else if (stage === 1) {
      $("angReadout").innerHTML = "<b>中心角＝360°÷n。</b><small>n 个中心角拼成一个周角；n 越大，中心角越小。</small>";
    } else if (stage === 2) {
      $("angReadout").innerHTML = "<b>内角＝180°−360°÷n＝(n−2)×180°÷n。</b><small>中心角与内角互补；正六边形是 60° 与 120°。</small>";
    } else {
      $("angReadout").innerHTML = "<b>OA＝OB＝R，AB＝a。</b><small>△OAB 是等腰三角形，边心距 r 是底边 AB 上的高，也是中心角的平分线。</small>";
    }
    $("angCount").textContent = "第 " + stage + " / 3 步";
    $("angNext").disabled = stage >= MAX;
  }
  $("angNext").addEventListener("click", function () { if (stage < MAX) stage += 1; draw(); });
  $("angReset").addEventListener("click", function () { stage = 0; draw(); });
  draw();
})();

(function () {
  "use strict";
  var $ = C6.$;
  var svg = $("hexStage");
  if (!svg) return;
  var O = [340, 240], R = 150;
  var V = [], i;
  for (i = 0; i < 6; i++) V.push(CI.onCircle(O, R, 90 - i * 60));
  var A = V[0], B = V[1];
  var M = CI.mid(A, B);
  function ptsStr(list) {
    return list.map(function (p) { var q = CI.pt(p); return q[0] + "," + q[1]; }).join(" ");
  }

  CI.circle(svg, O, R, "cir");
  C6.svg("polygon", { points: ptsStr(V), class: "chord", fill: "none" }, svg);

  var gAng = C6.svg("g", { class: "cfade", opacity: "0" }, svg);
  C6.svg("path", { d: CI.sectorPath(O, R, 90, 30), class: "sector" }, gAng);
  C6.svg("path", { d: CI.arcPath(O, 55, 90, 30), class: "arc-soft" }, gAng);
  CI.label(gAng, [388, 178], "60°", "clabel--hot", "start");

  var gMid = C6.svg("g", { class: "cfade", opacity: "0" }, svg);
  CI.line(gMid, O, M, "diameter");
  C6.svg("path", { d: CI.arcPath(O, 88, 90, 60), class: "arc-soft" }, gMid);
  CI.label(gMid, [350, 150], "30°", "clabel--hot", "start");
  CI.dot(gMid, M, "cdot", 5);
  CI.label(gMid, [424, 160], "M", "clabel", "start");

  var gSide = C6.svg("g", { class: "cfade", opacity: "0" }, svg);
  CI.line(gSide, A, B, "chord--hot");
  CI.label(gSide, [418, 106], "a＝6", "clabel", "start");

  var gApo = C6.svg("g", { class: "cfade", opacity: "0" }, svg);
  CI.rightAngle(gApo, M, CI.angle(M, O), CI.angle(M, A), 10);
  CI.label(gApo, [357, 206], "r", "clabel", "end");

  CI.line(svg, O, A, "radius");
  CI.dot(svg, O, "cdot", 6);
  CI.label(svg, [326, 260], "O", "clabel", "end");
  CI.dot(svg, A, "cdot", 6);
  CI.dot(svg, B, "cdot", 6);
  CI.label(svg, [332, 76], "A", "clabel", "end");
  CI.label(svg, [486, 160], "B", "clabel", "start");
  CI.label(svg, [330, 162], "R＝6", "clabel", "end");

  var steps = document.querySelectorAll("#hexSteps > span");
  var stage = 0, MAX = 4;
  function draw() {
    Q.reveal(steps, stage);
    gAng.setAttribute("opacity", stage >= 1 ? "1" : "0");
    gMid.setAttribute("opacity", stage >= 2 ? "1" : "0");
    gSide.setAttribute("opacity", stage >= 3 ? "1" : "0");
    gApo.setAttribute("opacity", stage >= 4 ? "1" : "0");
    if (stage === 0) {
      $("hexReadout").innerHTML = "<b>正六边形的半径 R＝6，边长 a＝6。</b><small>点「下一步」，先看中心角，再把它分成两半。</small>";
    } else if (stage === 1) {
      $("hexReadout").innerHTML = "<b>∠AOB＝360°÷6＝60°。</b><small>6 条半径把圆六等分，每个中心角都是 60°。</small>";
    } else if (stage === 2) {
      $("hexReadout").innerHTML = "<b>OM⊥AB，OM 平分∠AOB，所以∠AOM＝30°。</b><small>M 是 AB 的中点，OM 就是边心距。</small>";
    } else if (stage === 3) {
      $("hexReadout").innerHTML = "<b>AM＝6×1/2＝3，所以 a＝2AM＝6。</b><small>△OAB 中 OA＝OB＝6 且∠AOB＝60°，是等边三角形，a＝R。</small>";
    } else {
      $("hexReadout").innerHTML = "<b>r＝OM＝R·cos30°，比 R 短。</b><small>边心距是中心到边的距离；以 r 为半径、O 为圆心的圆与六条边都相切。</small>";
    }
    $("hexCount").textContent = "第 " + stage + " / 4 步";
    $("hexNext").disabled = stage >= MAX;
  }
  $("hexNext").addEventListener("click", function () { if (stage < MAX) stage += 1; draw(); });
  $("hexReset").addEventListener("click", function () { stage = 0; draw(); });
  draw();
})();
"""

MIS = mis_block([
    ("中心角与内角混淆", "中心角在<b>圆心</b>处，是相邻两条半径的夹角，等于 <b>360°÷n</b>；内角在多边形的<b>顶点</b>处，等于 <b>(n−2)×180°÷n</b>。两者相加为 180°。"),
    ("边心距与半径混淆", "半径 R 是中心到<b>顶点</b>的距离；边心距 r 是中心到<b>边的中点</b>的距离，r 是直角三角形的一条直角边，所以 <b>r＜R</b>。"),
    ("认为正多边形与圆没有关系", "正 n 边形的顶点把圆 n 等分，它既有外接圆（过所有顶点），又有内切圆（与各边相切），两个圆同心，圆心就是正多边形的中心。"),
    ("记错正六边形的边长与半径", "正六边形中心角 60°，两条半径与一条边组成<b>等边三角形</b>，所以 <b>边长＝半径</b>；不是半径的一半，也不是半径的 2 倍。"),
])

SECTIONS = SECTIONS.replace("__MIS__", MIS).replace("__QUIZ__", quiz_block(_QUIZ))
