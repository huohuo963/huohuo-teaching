# -*- coding: utf-8 -*-
"""28.2.1 垂直于弦的直径（垂径定理）：弦心距、半弦、半径的勾股关系。"""

from _base import quiz_block, mis_block
from _func import FUNC_CSS, FUNC_JS
from _eq25 import EQ_CSS, EQ_JS
from _circ import CIR_CSS, CIR_JS

TITLE = "垂直于弦的直径"
SUBTITLE = "垂直于弦的直径平分这条弦，并且平分弦所对的两条弧；半径、弦心距、半弦组成直角三角形。"
GOAL = "先在真圆上作出弦心距，看清「平分弦、平分两条弧」，再用滑杆改变弦心距验证 r²＝d²＋AM²，最后用 r＝5、AB＝8 求出圆心到弦的距离。对应课本 p79–82。"

EXTRA_CSS = FUNC_CSS + EQ_CSS + CIR_CSS

_QUIZ = [
    {
        "stem": "⊙O 的半径为 5，弦 AB＝8，则圆心 O 到 AB 的距离是（　）",
        "opts": [("4", False), ("3", True), ("5", False), ("6", False)],
        "fb": "作 OM⊥AB 于 M，则 AM＝MB＝4；在 Rt△OAM 中，OM²＋4²＝5²，OM＝3。",
    },
    {
        "stem": "⊙O 的半径为 10，圆心到弦 AB 的距离为 6，则 AB＝（　）",
        "opts": [("8", False), ("12", False), ("16", True), ("20", False)],
        "fb": "AM²＝10²−6²＝64，AM＝8，所以 AB＝2AM＝16。",
    },
    {
        "stem": "垂直于弦的直径（　）",
        "opts": [("只平分弦", False), ("平分弦，并且平分弦所对的两条弧", True),
                 ("只平分一条弧", False), ("与弦平行", False)],
        "fb": "垂径定理：垂直于弦的直径平分弦，并且平分弦所对的两条弧。",
    },
    {
        "stem": "在 ⊙O 中，弦 AB，OM⊥AB 于 M，下列结论不一定成立的是（　）",
        "opts": [("AM＝MB", False), ("OM⊥AB", False),
                 ("OM＝半径", True), ("OM 平分弦 AB 所对的两条弧", False)],
        "fb": "OM 是弦心距，一般小于半径；只有弦经过圆心（d＝0）时才等于半径。",
    },
    {
        "stem": "弦 AB 不是直径，OM 经过圆心且平分 AB，则（　）",
        "opts": [("AB 是直径", False), ("OM 不一定垂直 AB", False),
                 ("OM⊥AB", True), ("弧 AB 是半圆", False)],
        "fb": "由「过圆心、平分弦（弦不是直径）」可推出「垂直于弦」，这是垂径定理的推论。",
    },
]

SECTION_01 = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>一条垂线，三组结论</h2></div>
    <p class="sec-sub">点「下一步」，看垂直于弦的直径怎样平分弦、平分两条弧。</p>
    <div class="card">
      <div class="cir-stage"><svg id="perpStage" viewBox="0 0 680 480" role="img" aria-label="圆 O 中的弦 AB 与垂直于 AB 的直径"></svg></div>
      <div class="qsteps" id="perpSteps">
        <span><em>① 作垂线</em>过圆心 O 作 <b>OM⊥AB</b>，垂足为 M，OM 就是弦心距。</span>
        <span><em>② 平分弦</em>因为 OA＝OB，OM⊥AB，所以 <b>AM＝MB</b>。</span>
        <span><em>③ 平分两条弧</em>直径 CD 所在直线平分弦 AB，所以 <b>弧 AC＝弧 BC</b>，<b>弧 AD＝弧 BD</b>。</span>
        <span><em>④ 知二推三</em>过圆心、垂直于弦、平分弦（弦不是直径）、平分弦所对的优弧、平分弦所对的劣弧，任取两个作条件，可推出其余三个。</span>
      </div>
      <div class="readout" id="perpReadout"></div>
      <div class="step-tools">
        <button class="btn btn--primary" type="button" id="perpNext">下一步</button>
        <button class="btn" type="button" id="perpReset">重来</button>
        <span class="step-count" id="perpCount">第 0 / 4 步</span>
      </div>
      <div class="cformula">知二推三：过圆心 · 垂直于弦 · 平分弦（弦不是直径）· 平分弦所对的优弧 · 平分弦所对的劣弧<small>五个条件中任取两个，可推出其余三个；其中「平分弦」必须注明弦不是直径。</small></div>
    </div>
  </section>
"""

SECTION_02 = r"""
  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>拖动弦心距：r²＝d²＋AM²</h2></div>
    <p class="sec-sub">r 固定为 5，拖动滑杆改变弦心距 d，观察半弦 AM 与弦 AB 的变化。</p>
    <div class="card">
      <div class="cir-stage"><svg id="chordStage" viewBox="0 0 680 480" role="img" aria-label="半径 5，弦心距 d 从 0 到 5 变化"></svg></div>
      <div class="slider-row">
        <label for="distRange">弦心距 d</label>
        <input type="range" id="distRange" min="0" max="5" step="1" value="3">
        <span class="slider-val" id="distVal">d＝3</span>
      </div>
      <div class="ckeyrow">
        <div class="ckey"><small>半径 r</small><b>r＝5</b></div>
        <div class="ckey"><small>弦心距 d</small><b id="kD">3</b></div>
        <div class="ckey"><small>半弦 AM</small><b id="kAM">4</b></div>
        <div class="ckey"><small>弦 AB</small><b id="kAB">8</b></div>
      </div>
      <div class="readout" id="chordReadout"></div>
      <div class="cformula">r²＝d²＋AM²　　AB＝2AM＝2√(r²−d²)<small>r＝5 时，d 取 0、3、4 分别得到 AB＝10、8、6；d＝5 时弦退化为一点。</small></div>
      <p class="cnote"><b>看：</b>d 越大，弦 AB 越短；d＝0 时弦过圆心，是直径；d＝5 时直线与圆相切，弦退化为一点。</p>
    </div>
  </section>
"""

SECTION_03 = r"""
  <section id="s03">
    <div class="sec-head"><span class="sec-no">03</span><h2>例题：r＝5，AB＝8，求圆心到 AB 的距离</h2></div>
    <p class="sec-sub">按「作垂线—连半径—用勾股」三步走，每一步都写依据。</p>
    <div class="card">
      <div class="cir-stage"><svg id="exStage" viewBox="0 0 680 420" role="img" aria-label="半径 5、弦长 8 的垂径定理例题"></svg></div>
      <div class="qsteps" id="exSteps">
        <span><em>① 作垂线</em>过圆心 O 作 <b>OM⊥AB</b>，垂足为 M，OM 就是要求的距离。</span>
        <span><em>② 连半径</em>连接 OA，则 OA＝5；由垂径定理，<b>AM＝MB＝4</b>。</span>
        <span><em>③ 用勾股</em>在 Rt△OAM 中，<b>OM²＋4²＝5²</b>，所以 OM²＝9，<b>OM＝3</b>。</span>
      </div>
      <div class="readout" id="exReadout"></div>
      <div class="step-tools">
        <button class="btn btn--primary" type="button" id="exNext">下一步</button>
        <button class="btn" type="button" id="exReset">重来</button>
        <span class="step-count" id="exCount">第 0 / 3 步</span>
      </div>
      <p class="cnote"><b>依据：</b>垂径定理给出 AM＝AB/2＝4；再在直角三角形中用勾股定理求弦心距。</p>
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
      垂直于弦的直径平分这条弦，并且平分弦所对的两条弧。把半径、弦心距、半弦放进同一个直角三角形，就有 r²＝d²＋AM²，弦长 AB＝2AM。
      <p class="transfer"><b>最容易丢分：</b>不连半径导致用不上勾股；把垂足 M 当成圆心；忘记「平分弦」要求弦不是直径；用「知二推三」时漏掉条件。</p>
      <div class="exam">
        <b>长春落点：</b>吉林、长春近五年常在圆的选择、填空中考垂径定理与弦心距，常与半径、弦长组成 3-4-5 型计算；也常把垂径定理放进坐标系或实际问题中。先把辅助线和勾股关系练熟。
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
  <h2>教师模式 · 28.2.1 垂直于弦的直径</h2>
  <p>2024 人教版九上第二十八章 28.2.1（p79–82）。核对日期 2026-12-04。</p>

  <h3>本节目标</h3>
  <p>理解垂径定理及其推论；会作弦心距、连半径，用 r²＝d²＋AM² 求弦长或弦心距；记住「知二推三」的条件。</p>

  <h3>3 分钟开场</h3>
  <p>在圆上任画一条弦，问「怎样找到这条弦的中点」。引导学生过圆心作垂线，观察垂足恰好是弦的中点，再引出垂径定理。</p>

  <h3>板书提纲</h3>
  <ol>
    <li>垂径定理：垂直于弦的直径平分弦，并且平分弦所对的两条弧。</li>
    <li>辅助线：过圆心作弦的垂线，垂足为 M；连接半径 OA。</li>
    <li>勾股关系：r²＝d²＋AM²，AB＝2AM。</li>
    <li>知二推三：过圆心、垂直于弦、平分弦（弦不是直径）、平分优弧、平分劣弧。</li>
  </ol>

  <h3>例题讲解</h3>
  <p>r＝5，AB＝8。先作 OM⊥AB，得 AM＝4；再连 OA＝5；最后 OM²＋4²＝5²，OM＝3。每一步都让学生说出依据。</p>

  <h3>最容易错的地方</h3>
  <p>学生常只画弦不连半径，或者把垂足 M 当成圆心。屏幕上先隐藏 OM 和 OA，让学生自己补辅助线，再逐步显示。</p>

  <h3>易错点</h3>
  <ol>
    <li>不连半径，无法构造直角三角形。</li>
    <li>把垂足 M 当成圆心。</li>
    <li>忽略「平分弦」中弦不是直径的条件。</li>
    <li>用「知二推三」时漏掉「过圆心」或「垂直于弦」。</li>
  </ol>

  <h3>与中考的衔接</h3>
  <p>吉林、长春近五年常在圆的选择、填空中考垂径定理与弦心距，常与半径、弦长组成 3-4-5 型计算；也常把垂径定理放进坐标系或实际问题中。</p>

  <h3>课后 1 题</h3>
  <p>⊙O 的半径为 13，弦 AB＝24，求圆心到 AB 的距离。答：AM＝12，OM²＝13²−12²＝25，OM＝5。</p>

  <h3>离线使用</h3>
  <p>本页单文件，无网络请求；手机竖屏可用，投影模式在右上角，按 T 开教师模式。</p>
"""

SCRIPT = FUNC_JS + EQ_JS + CIR_JS + r"""
(function () {
  "use strict";
  var $ = C6.$;
  var svg = $("perpStage");
  if (!svg) return;
  var O = [340, 240], r = 150;
  CI.circle(svg, O, r, "cir");
  var yM = 300, half = Math.sqrt(r * r - 60 * 60);
  var M = [340, yM], A = [340 - half, yM], B = [340 + half, yM];
  var angA = CI.angle(O, A), angB = CI.angle(O, B);

  var gChord = C6.svg("g", {}, svg);
  CI.line(gChord, A, B, "chord");

  var gEqual = C6.svg("g", { class: "cfade", opacity: "0" }, svg);
  CI.line(gEqual, [(A[0] + M[0]) / 2, yM - 7], [(A[0] + M[0]) / 2, yM + 7], "cdash");
  CI.line(gEqual, [(M[0] + B[0]) / 2, yM - 7], [(M[0] + B[0]) / 2, yM + 7], "cdash");

  var gPerp = C6.svg("g", { class: "cfade", opacity: "0" }, svg);
  CI.line(gPerp, O, M, "radius");
  CI.dot(gPerp, M, "cdot", 5);
  CI.label(gPerp, [M[0] - 12, M[1] + 20], "M", "clabel", "end");
  C6.svg("path", { d: "M" + M[0] + " " + (M[1] - 11) + " L" + (M[0] + 11) + " " + (M[1] - 11)
    + " L" + (M[0] + 11) + " " + M[1], class: "cright" }, gPerp);

  var gArc = C6.svg("g", { class: "cfade", opacity: "0" }, svg);
  var C = [340, 90], D = [340, 390];
  CI.line(gArc, C, D, "cdash");
  C6.svg("path", { d: CI.arcPath(O, r, angA, 90), class: "arc-hot" }, gArc);
  C6.svg("path", { d: CI.arcPath(O, r, 90, angB - 360), class: "arc-hot" }, gArc);
  C6.svg("path", { d: CI.arcPath(O, r, angA, 270), class: "arc-soft" }, gArc);
  C6.svg("path", { d: CI.arcPath(O, r, 270, angB), class: "arc-soft" }, gArc);
  CI.label(gArc, [C[0] + 14, C[1] - 8], "C", "clabel", "start");
  CI.label(gArc, [D[0] + 14, D[1] + 20], "D", "clabel", "start");
  CI.label(gArc, [452, 116], "弧 AC＝弧 BC", "clabel--sm", "start");
  CI.label(gArc, [452, 392], "弧 AD＝弧 BD", "clabel--sm", "start");

  CI.dot(svg, O, "cdot", 6);
  CI.label(svg, [O[0] - 10, O[1] + 22], "O", "clabel", "end");
  CI.dot(svg, A, "cdot", 6);
  CI.dot(svg, B, "cdot", 6);
  CI.label(svg, [A[0] - 10, A[1] + 22], "A", "clabel", "end");
  CI.label(svg, [B[0] + 10, B[1] + 22], "B", "clabel", "start");

  var steps = document.querySelectorAll("#perpSteps > span");
  var stage = 0, MAX = 4;
  function draw() {
    Q.reveal(steps, stage);
    gPerp.setAttribute("opacity", stage >= 1 ? "1" : "0");
    gEqual.setAttribute("opacity", stage >= 2 ? "1" : "0");
    gArc.setAttribute("opacity", stage >= 3 ? "1" : "0");
    if (stage === 0) {
      $("perpReadout").innerHTML = "<b>先看弦 AB 与圆心 O。</b><small>要研究弦与直径的关系，先过圆心作弦的垂线。</small>";
    } else if (stage === 1) {
      $("perpReadout").innerHTML = "<b>作 OM⊥AB，垂足为 M。</b><small>OM 叫弦心距；它垂直于弦，并且经过圆心。</small>";
    } else if (stage === 2) {
      $("perpReadout").innerHTML = "<b>AM＝MB。</b><small>因为 OA＝OB，OM⊥AB，所以 M 是 AB 的中点。</small>";
    } else if (stage === 3) {
      $("perpReadout").innerHTML = "<b>弧 AC＝弧 BC，弧 AD＝弧 BD。</b><small>直径 CD 所在直线把弦 AB 和两条弧都平分。</small>";
    } else {
      $("perpReadout").innerHTML = "<b>知二推三。</b><small>五个条件中任取两个，可推出其余三个；「平分弦」要注明弦不是直径。</small>";
    }
    $("perpCount").textContent = "第 " + stage + " / 4 步";
    $("perpNext").disabled = stage >= MAX;
  }
  $("perpNext").addEventListener("click", function () { if (stage < MAX) stage += 1; draw(); });
  $("perpReset").addEventListener("click", function () { stage = 0; draw(); });
  draw();
})();

(function () {
  "use strict";
  var $ = C6.$;
  var svg = $("chordStage");
  if (!svg) return;
  var O = [340, 240], R = 150, SC = 30, MAXD = 5;
  CI.circle(svg, O, R, "cir");

  var lineAB = CI.line(svg, [190, 240], [490, 240], "chord");
  var lineOM = CI.line(svg, O, O, "radius");
  var lineOA = CI.line(svg, O, O, "radius");
  var rightM = C6.svg("path", { d: "", class: "cright" }, svg);
  var dotA = CI.dot(svg, [190, 240], "cdot", 6);
  var dotB = CI.dot(svg, [490, 240], "cdot", 6);
  var dotM = CI.dot(svg, O, "cdot", 5);
  var labA = CI.label(svg, [180, 262], "A", "clabel", "end");
  var labB = CI.label(svg, [500, 262], "B", "clabel", "start");
  var labM = CI.label(svg, [352, 262], "M", "clabel", "start");
  CI.dot(svg, O, "cdot", 6);
  CI.label(svg, [O[0] - 10, O[1] + 22], "O", "clabel", "end");
  var handle = CI.hit(svg, [340, 330], 1);

  var AMTXT = ["5", "2√6", "√21", "4", "3", "0"];
  var ABTXT = ["10", "4√6", "2√21", "8", "6", "0"];
  var AM2 = [25, 24, 21, 16, 9, 0];

  function raD(c, s) {
    s = s || 11;
    return "M" + CI.round(c[0]) + " " + CI.round(c[1] - s)
      + " L" + CI.round(c[0] + s) + " " + CI.round(c[1] - s)
      + " L" + CI.round(c[0] + s) + " " + CI.round(c[1]);
  }

  function setD(d) {
    d = CI.clamp(d, 0, MAXD);
    $("distRange").value = String(d);
    var y = O[1] + SC * d;
    var halfPx = SC * Math.sqrt(25 - d * d);
    var A = [O[0] - halfPx, y], B = [O[0] + halfPx, y], M = [O[0], y];
    CI.setLine(lineAB, A, B);
    CI.setLine(lineOM, O, M);
    CI.setLine(lineOA, O, A);
    CI.setDot(dotA, A);
    CI.setDot(dotB, B);
    CI.setDot(dotM, M);
    CI.setLabel(labA, [A[0] - 10, A[1] + 22]);
    CI.setLabel(labB, [B[0] + 10, B[1] + 22]);
    CI.setLabel(labM, [M[0] + 12, M[1] + 22]);
    rightM.setAttribute("d", raD(M));
    var midShow = (d > 0 && d < MAXD) ? "1" : "0";
    rightM.setAttribute("opacity", midShow);
    dotM.setAttribute("opacity", midShow);
    labM.setAttribute("opacity", midShow);
    lineOM.setAttribute("opacity", d === 0 ? "0" : "1");
    var hp = CI.pt(M);
    handle.setAttribute("cx", hp[0]);
    handle.setAttribute("cy", hp[1]);

    $("distVal").textContent = "d＝" + d;
    $("kD").textContent = String(d);
    $("kAM").textContent = AMTXT[d];
    $("kAB").textContent = ABTXT[d];
    if (d === 0) {
      $("chordReadout").innerHTML = "<b>d＝0：弦 AB 经过圆心，是直径。</b><small>AM＝5，AB＝10；r²＝d²＋AM²，即 25＝0＋25。</small>";
    } else if (d === MAXD) {
      $("chordReadout").innerHTML = "<b>d＝5：弦退化为一点，AB＝0。</b><small>此时直线与圆只有一个公共点；r²＝d²＋AM²，即 25＝25＋0。</small>";
    } else {
      $("chordReadout").innerHTML = "<b>d＝" + d + "，AM＝" + AMTXT[d] + "，AB＝" + ABTXT[d] + "。</b><small>r²＝d²＋AM²，即 25＝" + (d * d) + "＋" + AM2[d] + "；弦心距越大，弦越短。</small>";
    }
  }

  $("distRange").addEventListener("input", function () {
    setD(parseInt(this.value, 10));
  });

  var active = false;
  handle.addEventListener("pointerdown", function (ev) {
    active = true;
    if (ev.preventDefault) ev.preventDefault();
  });
  svg.addEventListener("pointermove", function (ev) {
    if (!active) return;
    var p = C6.pt(svg, ev);
    setD(CI.clamp(Math.round((p.y - O[1]) / SC), 0, MAXD));
  });
  svg.addEventListener("pointerup", function () { active = false; });
  svg.addEventListener("pointercancel", function () { active = false; });
  setD(3);
})();

(function () {
  "use strict";
  var $ = C6.$;
  var svg = $("exStage");
  if (!svg) return;
  var O = [340, 220], R = 120;
  CI.circle(svg, O, R, "cir");
  var M = [340, 292], A = [244, 292], B = [436, 292];
  CI.line(svg, A, B, "chord");

  var gOA = C6.svg("g", { class: "cfade", opacity: "0" }, svg);
  CI.line(gOA, O, A, "radius");

  var gOM = C6.svg("g", { class: "cfade", opacity: "0" }, svg);
  CI.line(gOM, O, M, "radius");
  CI.dot(gOM, M, "cdot", 5);
  CI.label(gOM, [M[0] - 12, M[1] + 20], "M", "clabel", "end");
  C6.svg("path", { d: "M" + M[0] + " " + (M[1] - 11) + " L" + (M[0] + 11) + " " + (M[1] - 11)
    + " L" + (M[0] + 11) + " " + M[1], class: "cright" }, gOM);

  CI.dot(svg, O, "cdot", 6);
  CI.label(svg, [O[0] - 10, O[1] + 22], "O", "clabel", "end");
  CI.dot(svg, A, "cdot", 6);
  CI.dot(svg, B, "cdot", 6);
  CI.label(svg, [A[0] - 10, A[1] + 22], "A", "clabel", "end");
  CI.label(svg, [B[0] + 10, B[1] + 22], "B", "clabel", "start");

  var steps = document.querySelectorAll("#exSteps > span");
  var stage = 0, MAX = 3;
  function draw() {
    Q.reveal(steps, stage);
    gOM.setAttribute("opacity", stage >= 1 ? "1" : "0");
    gOA.setAttribute("opacity", stage >= 2 ? "1" : "0");
    if (stage === 0) {
      $("exReadout").innerHTML = "<b>已知 r＝5，AB＝8，求圆心 O 到 AB 的距离。</b><small>先补辅助线：过圆心作弦的垂线。</small>";
    } else if (stage === 1) {
      $("exReadout").innerHTML = "<b>作 OM⊥AB 于 M。</b><small>M 是垂足，OM 就是要求的弦心距。</small>";
    } else if (stage === 2) {
      $("exReadout").innerHTML = "<b>连 OA，AM＝4。</b><small>由垂径定理，M 是 AB 的中点，所以 AM＝MB＝8÷2＝4。</small>";
    } else {
      $("exReadout").innerHTML = "<b>OM＝3。</b><small>在 Rt△OAM 中，OM²＋4²＝5²，OM²＝25−16＝9，所以 OM＝3。</small>";
    }
    $("exCount").textContent = "第 " + stage + " / 3 步";
    $("exNext").disabled = stage >= MAX;
  }
  $("exNext").addEventListener("click", function () { if (stage < MAX) stage += 1; draw(); });
  $("exReset").addEventListener("click", function () { stage = 0; draw(); });
  draw();
})();
"""

MIS = mis_block([
    ("不连半径", "只画弦心距，不连接 OA，就得不到直角三角形，勾股定理用不上。垂径定理题先补两条辅助线：<b>作 OM⊥AB</b>、<b>连 OA</b>。"),
    ("把垂足当成圆心", "M 是垂足，也是弦 AB 的中点，但它一般不是圆心；OM 是弦心距，O 才是圆心。"),
    ("「平分弦」漏掉「弦不是直径」", "垂径定理的推论中，已知「过圆心」和「平分弦」时，必须注明<b>弦不是直径</b>，才能推出垂直于弦；直径被任意过圆心的直线平分，却不一定垂直。"),
    ("「知二推三」漏条件", "五个条件：过圆心、垂直于弦、平分弦、平分优弧、平分劣弧。任取两个作条件可推其余三个，但不能把「平分弦所对的一条弧」当成两条弧都平分。"),
])

SECTIONS = SECTIONS.replace("__MIS__", MIS).replace("__QUIZ__", quiz_block(_QUIZ))
