# -*- coding: utf-8 -*-
"""28.1.2 过三点的圆：点与圆的位置关系、三点定圆、直角三角形外接圆。"""

from _base import quiz_block, mis_block
from _func import FUNC_CSS, FUNC_JS
from _eq25 import EQ_CSS, EQ_JS
from _circ import CIR_CSS, CIR_JS

TITLE = "过三点的圆"
SUBTITLE = "比较 d 与 r 判断点在圆内、圆上还是圆外；不共线三点确定一个圆，外心是三边垂直平分线的交点。"
GOAL = "先拖动整数格点 P，用 d² 与 r² 比较判断位置；再作两条垂直平分线找到外心、画出外接圆；最后用 6-8-10 直角三角形看清外心在斜边中点。对应课本 p76–78。"

EXTRA_CSS = FUNC_CSS + EQ_CSS + CIR_CSS

_QUIZ = [
    {
        "stem": "⊙O 的半径为 5，点 P 到 O 的距离 d＝6，则点 P（　）",
        "opts": [("在圆外", True), ("在圆上", False), ("在圆内", False), ("无法确定", False)],
        "fb": "d＝6＞r＝5，所以点 P 在圆外。",
    },
    {
        "stem": "⊙O 的半径为 5，点 P 到 O 的距离 d＝5，则点 P（　）",
        "opts": [("在圆上", True), ("在圆外", False), ("在圆内", False), ("无法确定", False)],
        "fb": "d＝5＝r，所以点 P 在圆上。",
    },
    {
        "stem": "⊙O 的半径为 5，点 P 到 O 的距离 d＝4，则点 P（　）",
        "opts": [("在圆内", True), ("在圆上", False), ("在圆外", False), ("无法确定", False)],
        "fb": "d＝4＜r＝5，所以点 P 在圆内。",
    },
    {
        "stem": "直角三角形的两条直角边为 6、8，则其外接圆半径 R＝（　）",
        "opts": [("5", True), ("4", False), ("10", False), ("3", False)],
        "fb": "斜边 AB 是外接圆的直径，AB＝10，所以外接圆半径 R＝10÷2＝5。",
    },
    {
        "stem": "三角形的外心是（　）",
        "opts": [("三边垂直平分线的交点", True), ("三条角平分线的交点", False),
                 ("三条中线的交点", False), ("三条高的交点", False)],
        "fb": "外心到三个顶点距离相等，是三边垂直平分线的交点；三条角平分线的交点是内心。",
    },
]

SECTION_01 = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>拖动格点 P：d² 与 r² 比大小</h2></div>
    <p class="sec-sub">圆心 O(0, 0)，半径 r＝5。拖动 P，坐标取整数格点，看 d² 与 25 的大小。</p>
    <div class="card">
      <div class="cir-stage"><svg id="posStage" viewBox="0 0 680 500" role="img" aria-label="点与圆的位置关系"></svg></div>
      <div class="ckeyrow">
        <div class="ckey"><small>点 P</small><b id="posP">(3, 4)</b></div>
        <div class="ckey"><small>d²</small><b id="posD2">25</b></div>
        <div class="ckey"><small>r²</small><b id="posR2">25</b></div>
        <div class="ckey"><small>位置</small><b id="posVerdict">圆上</b></div>
      </div>
      <div class="readout" id="posReadout"></div>
      <p class="cnote"><b>判定：</b>d＜r 点在圆内；d＝r 点在圆上；d＞r 点在圆外。屏幕上用 d² 与 r²＝25 比较，省去开方。</p>
    </div>
  </section>
"""

SECTION_02 = r"""
  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>三点定圆：外心在哪里</h2></div>
    <p class="sec-sub">点「下一步」，作两条垂直平分线，交点 O 就是外心，再画出外接圆。</p>
    <div class="card">
      <div class="cir-stage"><svg id="circumStage" viewBox="0 0 680 480" role="img" aria-label="三点定圆与外接圆"></svg></div>
      <div class="qsteps" id="circumSteps">
        <span><em>第 1 步</em>作弦 AB、AC 的垂直平分线。<em>依据</em>到线段两端距离相等的点，在这条线段的垂直平分线上。</span>
        <span><em>第 2 步</em>两条垂直平分线交于点 O。<em>依据</em>O 在 AB 的垂直平分线上，所以 OA＝OB；O 在 AC 的垂直平分线上，所以 OA＝OC。</span>
        <span><em>第 3 步</em>得 OA＝OB＝OC。<em>依据</em>O 到三个顶点距离相等，O 就是△ABC 的外心。</span>
        <span><em>第 4 步</em>以 O 为圆心、OA 为半径作圆，圆经过 A、B、C，这就是△ABC 的外接圆。</span>
      </div>
      <div class="readout" id="circumReadout"></div>
      <div class="step-tools">
        <button class="btn btn--primary" type="button" id="circumNext">下一步</button>
        <button class="btn" type="button" id="circumReset">重来</button>
        <span class="step-count" id="circumCount">第 1 / 4 步</span>
      </div>
      <p class="cnote"><b>记：</b>不共线的三点确定一个圆；三点共线时两条垂直平分线平行，作不出圆。</p>
    </div>
  </section>
"""

SECTION_03 = r"""
  <section id="s03">
    <div class="sec-head"><span class="sec-no">03</span><h2>直角三角形：外心在斜边中点</h2></div>
    <p class="sec-sub">直角边 6、8，斜边 10。点「下一步」，看外心 O 与半径 5。</p>
    <div class="card">
      <div class="cir-stage"><svg id="rtStage" viewBox="0 0 680 520" role="img" aria-label="直角三角形的外接圆"></svg></div>
      <div class="qsteps" id="rtSteps">
        <span><em>第 1 步</em>直角三角形的外心在斜边 AB 的中点 O。<em>依据</em>直角三角形斜边上的中线等于斜边的一半。</span>
        <span><em>第 2 步</em>OA＝OB＝OC＝5。<em>依据</em>AB＝10，O 是 AB 的中点，所以 OA＝OB＝5，OC 也是 5。</span>
        <span><em>第 3 步</em>以 O 为圆心、5 为半径作圆，即外接圆。<em>依据</em>AB 是直径，直径所对的∠ACB＝90°。</span>
      </div>
      <div class="readout" id="rtReadout"></div>
      <div class="step-tools">
        <button class="btn btn--primary" type="button" id="rtNext">下一步</button>
        <button class="btn" type="button" id="rtReset">重来</button>
        <span class="step-count" id="rtCount">第 1 / 3 步</span>
      </div>
      <p class="cnote"><b>记：</b>直角三角形外接圆半径 R＝斜边的一半；斜边就是外接圆的直径。</p>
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
      点与圆的位置关系由 d 与 r 的大小决定：d＜r 在圆内，d＝r 在圆上，d＞r 在圆外。不共线三点确定一个圆，外心是三边垂直平分线的交点，外心到三个顶点距离相等。直角三角形的外心在斜边中点，外接圆半径等于斜边的一半。
      <p class="transfer"><b>最容易丢分：</b>d 与 r 比反；把外心当成角平分线交点；三点共线也硬作圆；内切圆与外接圆混淆。</p>
      <div class="exam">
        <b>长春落点：</b>吉林、长春近五年常在填空、选择中直接用 d 与 r 判断位置，或给出直角三角形求外接圆半径；2024 年长春卷以半圆直径、垂径为背景。外心与半径这两句话，是后面切线长与内切圆的基础。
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
  <h2>教师模式 · 28.1.2 过三点的圆</h2>
  <p>2024 人教版九上第二十八章 28.1.2（p76–78）。核对日期 2026-12-04。</p>

  <h3>本节目标</h3>
  <p>会用 d 与 r 判断点与圆的位置关系；理解不共线三点确定一个圆；知道外心是三边垂直平分线的交点；会求直角三角形外接圆半径。</p>

  <h3>3 分钟开场</h3>
  <p>先画圆与圆心 O，问「点 P 离 O 多远就在圆内、圆上、圆外」。让学生用刻度说出 d 与 r 的关系，再拖动屏幕上的格点验证。</p>

  <h3>板书提纲</h3>
  <ol>
    <li>d＜r 点在圆内；d＝r 点在圆上；d＞r 点在圆外。</li>
    <li>不共线三点确定一个圆；圆心在两条垂直平分线的交点上。</li>
    <li>外心：三边垂直平分线的交点，到三个顶点距离相等。</li>
    <li>直角三角形外心在斜边中点，R＝斜边的一半。</li>
  </ol>

  <h3>最容易错的地方</h3>
  <p>学生常把 d 与 r 的比较方向写反，也常把外心与内心混在一起。屏幕上先只看 d² 与 25，避免开方；再用 6-8-10 的图把「斜边中点」钉住。</p>

  <h3>易错点</h3>
  <ol>
    <li>d 与 r 比反，圆内圆外说错。</li>
    <li>以为外心是三条角平分线的交点。</li>
    <li>三点共线也硬作圆。</li>
    <li>内切圆与外接圆混淆。</li>
  </ol>

  <h3>与中考的衔接</h3>
  <p>吉林、长春近五年常在填空、选择中直接用 d 与 r 判断位置，或给出直角三角形求外接圆半径；2024 年长春卷以半圆直径、垂径为背景。外心与半径这两句话，是后面切线长与内切圆的基础。</p>

  <h3>课后 1 题</h3>
  <p>⊙O 的半径为 5，点 P 到 O 的距离 d＝3，点 P 在哪里？答：d＜r，点 P 在圆内。</p>

  <h3>离线使用</h3>
  <p>本页单文件，无网络请求；手机竖屏可用，投影模式在右上角，按 T 开教师模式。</p>
"""

_JS4 = r"""
(function () {
  "use strict";
  var $ = C6.$;
  var svg = $("posStage");
  if (!svg) return;
  var pl = F.plane(svg, { x0: 340, y0: 250, ux: 30, uy: 30, xmin: -10, xmax: 10, ymin: -7, ymax: 7 });
  var O = [340, 250], r = 150;
  CI.circle(svg, O, r, "cir");
  CI.dot(svg, O, "cdot", 6);
  CI.label(svg, [O[0] - 10, O[1] + 20], "O", "clabel", "end");
  var P0 = [430, 130];
  var rad = CI.line(svg, O, P0, "cdash");
  var dotP = CI.dot(svg, P0, "cdot", 7);
  var labP = CI.label(svg, [442, 121], "P", "clabel", "start");
  var labD = CI.label(svg, [388, 194], "d", "clabel--sm", "middle");
  var handle = CI.hit(svg, P0, 1);

  function setPoint(x, y) {
    var px = 340 + x * 30, py = 250 - y * 30;
    var d2 = x * x + y * y;
    CI.setLine(rad, O, [px, py]);
    CI.setDot(dotP, [px, py]);
    CI.setLabel(labP, [px + 12, py - 9]);
    CI.setLabel(labD, [Math.round((340 + px) / 2) + 6, Math.round((250 + py) / 2) - 6]);
    handle.setAttribute("cx", px);
    handle.setAttribute("cy", py);
    $("posP").textContent = "(" + F.num(x) + ", " + F.num(y) + ")";
    $("posD2").textContent = String(d2);
    $("posR2").textContent = "25";
    var v;
    if (d2 < 25) {
      v = "圆内";
      $("posReadout").innerHTML = "<b>d²＝" + d2 + "＜r²＝25，点 P 在圆内。</b><small>也就是 d＜r＝5；P 离圆心比半径近。</small>";
    } else if (d2 === 25) {
      v = "圆上";
      $("posReadout").innerHTML = "<b>d²＝25＝r²，点 P 在圆上。</b><small>也就是 d＝r＝5；P 到圆心的距离正好等于半径。</small>";
    } else {
      v = "圆外";
      $("posReadout").innerHTML = "<b>d²＝" + d2 + "＞r²＝25，点 P 在圆外。</b><small>也就是 d＞r＝5；P 离圆心比半径远。</small>";
    }
    $("posVerdict").textContent = v;
  }

  var active = false;
  handle.addEventListener("pointerdown", function (ev) {
    active = true;
    if (ev.preventDefault) ev.preventDefault();
  });
  svg.addEventListener("pointermove", function (ev) {
    if (!active) return;
    var p = C6.pt(svg, ev);
    var x = Math.round((p.x - 340) / 30);
    var y = Math.round((250 - p.y) / 30);
    x = Math.max(-10, Math.min(10, x));
    y = Math.max(-7, Math.min(7, y));
    setPoint(x, y);
  });
  svg.addEventListener("pointerup", function () { active = false; });
  svg.addEventListener("pointercancel", function () { active = false; });
  setPoint(3, 4);
})();
"""

_JS5 = r"""
(function () {
  "use strict";
  var $ = C6.$;
  var svg = $("circumStage");
  if (!svg) return;
  F.plane(svg, { x0: 340, y0: 250, ux: 30, uy: 30, xmin: -10, xmax: 10, ymin: -7, ymax: 7 });
  var O = [340, 250], r = 150;
  var A = [220, 340], B = [460, 340], C = [430, 130];
  var gCir = C6.svg("g", { class: "cfade", opacity: "0" }, svg);
  CI.circle(gCir, O, r, "cir");
  CI.line(svg, A, B, "chord");
  CI.line(svg, B, C, "chord");
  CI.line(svg, C, A, "chord");
  CI.dot(svg, A, "cdot", 6);
  CI.dot(svg, B, "cdot", 6);
  CI.dot(svg, C, "cdot", 6);
  CI.label(svg, [A[0] - 12, A[1] + 22], "A", "clabel", "end");
  CI.label(svg, [B[0] + 12, B[1] + 22], "B", "clabel", "start");
  CI.label(svg, [C[0] + 14, C[1] - 8], "C", "clabel", "start");

  var gBis = C6.svg("g", { class: "cfade", opacity: "0" }, svg);
  CI.line(gBis, [340, 40], [340, 460], "cdash");
  CI.line(gBis, [190, 100], [490, 400], "cdash");

  var gO = C6.svg("g", { class: "cfade", opacity: "0" }, svg);
  CI.dot(gO, O, "cdot", 6);
  CI.label(gO, [O[0] - 12, O[1] + 20], "O", "clabel", "end");

  var gR = C6.svg("g", { class: "cfade", opacity: "0" }, svg);
  CI.line(gR, O, A, "radius");
  CI.line(gR, O, B, "radius");
  CI.line(gR, O, C, "radius");
  CI.label(gR, [372, 232], "R", "clabel--sm", "start");

  var steps = document.querySelectorAll("#circumSteps > span");
  var stage = 1, MAX = 4;
  function draw() {
    Q.reveal(steps, stage);
    gBis.setAttribute("opacity", stage >= 1 ? "1" : "0");
    gO.setAttribute("opacity", stage >= 2 ? "1" : "0");
    gR.setAttribute("opacity", stage >= 3 ? "1" : "0");
    gCir.setAttribute("opacity", stage >= 4 ? "1" : "0");
    if (stage === 1) {
      $("circumReadout").innerHTML = "<b>先作两条垂直平分线。</b><small>依据：到线段两端距离相等的点，在这条线段的垂直平分线上。</small>";
    } else if (stage === 2) {
      $("circumReadout").innerHTML = "<b>两条垂直平分线交于 O。</b><small>O 在 AB 的垂直平分线上，所以 OA＝OB；O 在 AC 的垂直平分线上，所以 OA＝OC。</small>";
    } else if (stage === 3) {
      $("circumReadout").innerHTML = "<b>OA＝OB＝OC，O 是外心。</b><small>外心到三个顶点距离相等；这是三条垂直平分线交于一点的依据。</small>";
    } else {
      $("circumReadout").innerHTML = "<b>以 O 为圆心、OA 为半径作圆。</b><small>圆经过 A、B、C 三点，是△ABC 的外接圆；不共线三点确定一个圆。</small>";
    }
    $("circumCount").textContent = "第 " + stage + " / 4 步";
    $("circumNext").disabled = stage >= MAX;
  }
  $("circumNext").addEventListener("click", function () { if (stage < MAX) stage += 1; draw(); });
  $("circumReset").addEventListener("click", function () { stage = 1; draw(); });
  draw();
})();
"""

_JS6 = r"""
(function () {
  "use strict";
  var $ = C6.$;
  var svg = $("rtStage");
  if (!svg) return;
  F.plane(svg, { x0: 200, y0: 450, ux: 40, uy: 40, xmin: -1, xmax: 11, ymin: -1, ymax: 10 });
  var C = [200, 450], A = [440, 450], B = [200, 130], O = [320, 290];
  var gRtCir = C6.svg("g", { class: "cfade", opacity: "0" }, svg);
  CI.circle(gRtCir, O, 200, "cir");
  CI.line(svg, C, A, "chord");
  CI.line(svg, C, B, "chord");
  CI.line(svg, A, B, "chord");
  CI.rightAngle(svg, C, 0, 90, 18);
  CI.dot(svg, C, "cdot", 6);
  CI.dot(svg, A, "cdot", 6);
  CI.dot(svg, B, "cdot", 6);
  CI.label(svg, [C[0] - 14, C[1] + 22], "C", "clabel", "end");
  CI.label(svg, [A[0] + 14, A[1] + 22], "A", "clabel", "start");
  CI.label(svg, [B[0] - 14, B[1] - 4], "B", "clabel", "end");
  CI.label(svg, [320, 434], "6", "clabel--sm", "middle");
  CI.label(svg, [176, 292], "8", "clabel--sm", "end");
  CI.label(svg, [356, 242], "10", "clabel--sm", "start");

  var gRtO = C6.svg("g", { class: "cfade", opacity: "0" }, svg);
  CI.dot(gRtO, O, "cdot", 6);
  CI.label(gRtO, [O[0] - 12, O[1] + 22], "O", "clabel", "end");

  var gRtR = C6.svg("g", { class: "cfade", opacity: "0" }, svg);
  CI.line(gRtR, O, A, "radius");
  CI.line(gRtR, O, B, "radius");
  CI.line(gRtR, O, C, "radius");
  CI.label(gRtR, [236, 354], "5", "clabel--sm", "middle");

  var steps = document.querySelectorAll("#rtSteps > span");
  var stage = 1, MAX = 3;
  function draw() {
    Q.reveal(steps, stage);
    gRtO.setAttribute("opacity", stage >= 1 ? "1" : "0");
    gRtR.setAttribute("opacity", stage >= 2 ? "1" : "0");
    gRtCir.setAttribute("opacity", stage >= 3 ? "1" : "0");
    if (stage === 1) {
      $("rtReadout").innerHTML = "<b>外心在斜边 AB 的中点 O。</b><small>依据：直角三角形斜边上的中线等于斜边的一半，所以 OA＝OB＝OC。</small>";
    } else if (stage === 2) {
      $("rtReadout").innerHTML = "<b>OA＝OB＝OC＝5。</b><small>AB＝10，O 是 AB 的中点，所以 OA＝OB＝5；OC 也是 5，三个顶点到 O 一样远。</small>";
    } else {
      $("rtReadout").innerHTML = "<b>以 O 为圆心、5 为半径作圆。</b><small>圆经过 A、B、C，AB 恰好是直径；直径所对的∠ACB＝90°。</small>";
    }
    $("rtCount").textContent = "第 " + stage + " / 3 步";
    $("rtNext").disabled = stage >= MAX;
  }
  $("rtNext").addEventListener("click", function () { if (stage < MAX) stage += 1; draw(); });
  $("rtReset").addEventListener("click", function () { stage = 1; draw(); });
  draw();
})();
"""

MIS = mis_block([
    ("d 与 r 比反了", "d 是点到圆心的距离：d＜r 在圆内，d＝r 在圆上，d＞r 在圆外；把比较方向写反，结论就全反了。"),
    ("以为外心是三条角平分线的交点", "外心是三边垂直平分线的交点，到三个顶点距离相等；三条角平分线的交点是内心，到三边距离相等。"),
    ("三点共线也硬作圆", "三点在同一直线上时，两条垂直平分线平行，没有交点，作不出圆；不共线三点才确定一个圆。"),
    ("内切圆与外接圆混淆", "外接圆经过三个顶点，圆心是外心；内切圆与三边相切，圆心是内心，半径是内心到边的距离。"),
])

SECTIONS = SECTIONS.replace("__MIS__", MIS).replace("__QUIZ__", quiz_block(_QUIZ))

SCRIPT = FUNC_JS + EQ_JS + CIR_JS + _JS4 + _JS5 + _JS6
