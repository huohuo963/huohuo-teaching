# -*- coding: utf-8 -*-
"""28.2.2 弧、弦、圆心角关系：同圆或等圆中，圆心角相等则弧等、弦等。"""

from _base import quiz_block, mis_block
from _func import FUNC_CSS, FUNC_JS
from _eq25 import EQ_CSS, EQ_JS
from _circ import CIR_CSS, CIR_JS

TITLE = "弧、弦、圆心角关系"
SUBTITLE = "在同圆或等圆中，相等的圆心角所对的弧相等、弦相等；前提是「同圆或等圆」。"
GOAL = "先在同一个圆中比较两个相等的圆心角，看它们所对的弧与弦；再用滑杆改变圆心角，体会弧、弦随圆心角增大而增大；最后辨析「同圆或等圆」这一前提。对应课本 p83–85。"

EXTRA_CSS = FUNC_CSS + EQ_CSS + CIR_CSS

_QUIZ = [
    {
        "stem": "在同圆或等圆中，如果圆心角 ∠AOB＝∠COD，那么（　）",
        "opts": [("只有弧 AB＝弧 CD", False), ("弧 AB＝弧 CD，弦 AB＝弦 CD", True),
                 ("只有弦 AB＝弦 CD", False), ("无法确定", False)],
        "fb": "同圆或等圆中，相等的圆心角所对的弧相等、弦相等，两者同时成立。",
    },
    {
        "stem": "下列说法正确的是（　）",
        "opts": [("在任意两个圆中，相等的弦所对的弧相等", False),
                 ("圆心角越大，所对弦越短", False),
                 ("相等的圆心角所对的弧一定是等弧", False),
                 ("在同圆或等圆中，相等的弦所对的圆心角相等", True)],
        "fb": "只有同圆或等圆中，相等的弦才对应相等的圆心角；不同圆不能直接比较弧。",
    },
    {
        "stem": "半径为 6 的圆中，圆心角为 60° 的弧所对的弦长为（　）",
        "opts": [("3", False), ("6", True), ("12", False), ("9", False)],
        "fb": "OA＝OB＝6，∠AOB＝60°，所以 △OAB 是等边三角形，AB＝6。",
    },
    {
        "stem": "在 ⊙O 中，∠AOB＝∠COD，下列结论不一定成立的是（　）",
        "opts": [("AB＝CD", False), ("弧 AB＝弧 CD", False),
                 ("AB∥CD", True), ("△AOB≌△COD", False)],
        "fb": "相等的圆心角能推出弦等、弧等和两个三角形全等，但两弦不一定平行。",
    },
    {
        "stem": "在 ⊙O 中，圆心角 ∠AOB＝120°，则弦 AB 所对的劣弧与优弧（　）",
        "opts": [("劣弧等于优弧", False), ("劣弧大于优弧", False),
                 ("劣弧小于优弧", True), ("无法比较", False)],
        "fb": "120° 所对的是劣弧，另一条是 240° 的优弧；圆心角小于 180° 时，所对弧是劣弧。",
    },
]

SECTION_01 = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>同一个圆中，相等的圆心角</h2></div>
    <p class="sec-sub">点「下一步」，依次看圆心角、弧、弦的对应关系。</p>
    <div class="card">
      <div class="cir-stage"><svg id="angStage" viewBox="0 0 680 480" role="img" aria-label="同圆中两个相等的圆心角及其所对的弧与弦"></svg></div>
      <div class="qsteps" id="angSteps">
        <span><em>① 两个圆心角</em>在同一个圆 O 中，<b>∠AOB＝∠COD</b>。</span>
        <span><em>② 所对的弧</em>相等的圆心角所对的弧相等，所以 <b>弧 AB＝弧 CD</b>。</span>
        <span><em>③ 所对的弦</em>相等的圆心角所对的弦相等，所以 <b>弦 AB＝弦 CD</b>。</span>
        <span><em>④ 前提</em>这些结论只在<b>同圆或等圆</b>中成立；不同圆不能直接比较弧长与弦长。</span>
      </div>
      <div class="readout" id="angReadout"></div>
      <div class="step-tools">
        <button class="btn btn--primary" type="button" id="angNext">下一步</button>
        <button class="btn" type="button" id="angReset">重来</button>
        <span class="step-count" id="angCount">第 0 / 4 步</span>
      </div>
      <div class="cformula">同圆或等圆中：圆心角相等 ⇔ 弧相等 ⇔ 弦相等<small>这里的弧指圆心角所对的弧；比较时必须先说明「在同圆或等圆中」。</small></div>
    </div>
  </section>
"""

SECTION_02 = r"""
  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>拖动圆心角：弧与弦一起变</h2></div>
    <p class="sec-sub">r 固定为 6，拖动滑杆改变圆心角 n，观察弧 AB 与弦 AB 的变化。</p>
    <div class="card">
      <div class="cir-stage"><svg id="sweepStage" viewBox="0 0 680 480" role="img" aria-label="半径 6，圆心角从 30° 到 180° 变化"></svg></div>
      <div class="slider-row">
        <label for="angRange">圆心角 n</label>
        <input type="range" id="angRange" min="30" max="180" step="15" value="90">
        <span class="slider-val" id="angVal">n＝90°</span>
      </div>
      <div class="ckeyrow">
        <div class="ckey"><small>圆心角</small><b id="kAng">90°</b></div>
        <div class="ckey"><small>弧 AB</small><b id="kArc">随 n 增大</b></div>
        <div class="ckey"><small>弦 AB</small><b id="kChord">随 n 增大</b></div>
        <div class="ckey"><small>前提</small><b>同圆 r＝6</b></div>
      </div>
      <div class="readout" id="sweepReadout"></div>
      <div class="cformula">r 不变时，圆心角 n 越大，所对的弧越长、弦越长<small>比较弧长、弦长必须在同圆或等圆中；不同圆的半径不同，不能直接说「弧相等」。</small></div>
    </div>
  </section>
"""

SECTION_03 = r"""
  <section id="s03">
    <div class="sec-head"><span class="sec-no">03</span><h2>辨析：别丢掉「同圆或等圆」</h2></div>
    <p class="sec-sub">逐条判断，点击看依据。</p>
    <div class="card">
      <div class="qline">下列说法是否正确？</div>
      <div class="qpick" id="pickBox">
        <button type="button" data-case="1">① 在同圆中，弦相等则圆心角相等</button>
        <button type="button" data-case="2">② 任意两个圆中，弦相等则弧相等</button>
        <button type="button" data-case="3">③ 相等的圆心角所对的弧是等弧</button>
        <button type="button" data-case="4">④ 圆心角越大，所对弦越短</button>
      </div>
      <div class="readout" id="pickReadout"></div>
      <p class="cnote"><b>辨析：</b>看到「弦等」「弧等」「圆心角等」的互推，先找「在同圆或等圆中」；没有这个前提，结论就可能不成立。</p>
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
      在同圆或等圆中，相等的圆心角所对的弧相等、弦相等；反过来，相等的弧所对的圆心角相等，相等的弦所对的圆心角相等。离开「同圆或等圆」，这些互推都不能直接使用。
      <p class="transfer"><b>最容易丢分：</b>忽略「同圆或等圆」；把圆心角和圆周角混为一谈；优弧、劣弧不分；由弦等直接推出弧等却不说明前提。</p>
      <div class="exam">
        <b>长春落点：</b>吉林、长春近五年常在圆的选择、填空中考圆心角、弧、弦的对应关系，并把它与圆周角、垂径定理结合。判断时必须先看是否同圆或等圆。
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
  <h2>教师模式 · 28.2.2 弧、弦、圆心角关系</h2>
  <p>2024 人教版九上第二十八章 28.2.2（p83–85）。核对日期 2026-12-04。</p>

  <h3>本节目标</h3>
  <p>理解同圆或等圆中圆心角、弧、弦的对应关系；会用「圆心角相等 ⇒ 弧等、弦等」进行推理；判断题先检查前提。</p>

  <h3>3 分钟开场</h3>
  <p>在同一个圆上画两个相等的圆心角，问「它们所对的弧一样长吗？弦一样长吗？」让学生先观察，再给出结论和前提。</p>

  <h3>板书提纲</h3>
  <ol>
    <li>同圆或等圆中，∠AOB＝∠COD ⇒ 弧 AB＝弧 CD。</li>
    <li>同圆或等圆中，∠AOB＝∠COD ⇒ 弦 AB＝弦 CD。</li>
    <li>反过来：同圆或等圆中，弧等或弦等也能推出圆心角等。</li>
    <li>前提：同圆或等圆；不同圆不能直接比较弧长、弦长。</li>
  </ol>

  <h3>滑杆演示</h3>
  <p>r＝6 不变，n 从 30° 增到 180°。让学生看到圆心角越大，所对的弧越长、弦越长；到 180° 时弦变成直径。全程不显示非整数弦长，只做定性比较。</p>

  <h3>最容易错的地方</h3>
  <p>学生常把「相等的圆心角所对的弧相等」到处套用，却不看是否同圆或等圆。屏幕上先让学生找前提，再看结论。</p>

  <h3>易错点</h3>
  <ol>
    <li>忽略「同圆或等圆」这个前提。</li>
    <li>把圆心角与圆周角混淆。</li>
    <li>优弧、劣弧不分，把半圆当成优弧或劣弧。</li>
    <li>由弦等直接推出弧等，却不说明在同圆或等圆中。</li>
  </ol>

  <h3>与中考的衔接</h3>
  <p>吉林、长春近五年常在圆的选择、填空中考圆心角、弧、弦的对应关系，并把它与圆周角、垂径定理结合。判断题先看前提，再下结论。</p>

  <h3>课后 1 题</h3>
  <p>在同圆中，弦 AB＝弦 CD，求证：∠AOB＝∠COD。答：连 OA、OB、OC、OD，由 SSS 得 △AOB≌△COD，所以圆心角相等。</p>

  <h3>离线使用</h3>
  <p>本页单文件，无网络请求；手机竖屏可用，投影模式在右上角，按 T 开教师模式。</p>
"""

SCRIPT = FUNC_JS + EQ_JS + CIR_JS + r"""
(function () {
  "use strict";
  var $ = C6.$;
  var svg = $("angStage");
  if (!svg) return;
  var O = [340, 240], R = 150;
  CI.circle(svg, O, R, "cir");
  var A = CI.onCircle(O, R, 150), B = CI.onCircle(O, R, 70);
  var C = CI.onCircle(O, R, 20), D = CI.onCircle(O, R, -60);

  var gBase = C6.svg("g", {}, svg);
  CI.line(gBase, O, A, "radius");
  CI.line(gBase, O, B, "radius");
  CI.line(gBase, O, C, "radius");
  CI.line(gBase, O, D, "radius");

  var gAngle = C6.svg("g", { class: "cfade", opacity: "0" }, svg);
  C6.svg("path", { d: CI.sectorPath(O, R, 70, 150), class: "sector" }, gAngle);
  C6.svg("path", { d: CI.sectorPath(O, R, -60, 20), class: "sector" }, gAngle);
  CI.label(gAngle, CI.onCircle(O, 66, 110), "∠AOB", "clabel--sm", "middle");
  CI.label(gAngle, CI.onCircle(O, 66, -20), "∠COD", "clabel--sm", "middle");

  var gArc = C6.svg("g", { class: "cfade", opacity: "0" }, svg);
  C6.svg("path", { d: CI.arcPath(O, R, 70, 150), class: "arc-hot" }, gArc);
  C6.svg("path", { d: CI.arcPath(O, R, -60, 20), class: "arc-hot" }, gArc);
  CI.label(gArc, CI.onCircle(O, R + 18, 110), "弧 AB", "clabel--sm", "middle");
  CI.label(gArc, CI.onCircle(O, R + 18, -20), "弧 CD", "clabel--sm", "middle");

  var gChord = C6.svg("g", { class: "cfade", opacity: "0" }, svg);
  CI.line(gChord, A, B, "chord");
  CI.line(gChord, C, D, "chord");

  CI.dot(svg, O, "cdot", 6);
  CI.label(svg, [O[0] - 10, O[1] + 22], "O", "clabel", "end");
  CI.dot(svg, A, "cdot", 6);
  CI.dot(svg, B, "cdot", 6);
  CI.dot(svg, C, "cdot", 6);
  CI.dot(svg, D, "cdot", 6);
  CI.label(svg, [A[0] - 14, A[1] - 6], "A", "clabel", "end");
  CI.label(svg, [B[0] + 8, B[1] - 6], "B", "clabel", "start");
  CI.label(svg, [C[0] + 10, C[1] - 6], "C", "clabel", "start");
  CI.label(svg, [D[0] + 10, D[1] + 20], "D", "clabel", "start");

  var steps = document.querySelectorAll("#angSteps > span");
  var stage = 0, MAX = 4;
  function draw() {
    Q.reveal(steps, stage);
    gAngle.setAttribute("opacity", stage >= 1 ? "1" : "0");
    gArc.setAttribute("opacity", stage >= 2 ? "1" : "0");
    gChord.setAttribute("opacity", stage >= 3 ? "1" : "0");
    if (stage === 0) {
      $("angReadout").innerHTML = "<b>先看同一个圆 O 中的两个圆心角。</b><small>OA、OB、OC、OD 都是半径，所以四个点到 O 的距离相等。</small>";
    } else if (stage === 1) {
      $("angReadout").innerHTML = "<b>∠AOB＝∠COD。</b><small>两个圆心角相等，它们张开的大小相同。</small>";
    } else if (stage === 2) {
      $("angReadout").innerHTML = "<b>弧 AB＝弧 CD。</b><small>在同圆中，相等的圆心角所对的弧相等。</small>";
    } else if (stage === 3) {
      $("angReadout").innerHTML = "<b>弦 AB＝弦 CD。</b><small>在同圆中，相等的圆心角所对的弦也相等。</small>";
    } else {
      $("angReadout").innerHTML = "<b>前提：同圆或等圆。</b><small>离开这个前提，圆心角相等不能推出弧相等、弦相等。</small>";
    }
    $("angCount").textContent = "第 " + stage + " / 4 步";
    $("angNext").disabled = stage >= MAX;
  }
  $("angNext").addEventListener("click", function () { if (stage < MAX) stage += 1; draw(); });
  $("angReset").addEventListener("click", function () { stage = 0; draw(); });
  draw();
})();

(function () {
  "use strict";
  var $ = C6.$;
  var svg = $("sweepStage");
  if (!svg) return;
  var O = [340, 240], R = 150;
  CI.circle(svg, O, R, "cir");

  var sector = C6.svg("path", { d: "", class: "sector" }, svg);
  var arc = C6.svg("path", { d: "", class: "arc-hot" }, svg);
  var chord = CI.line(svg, [190, 240], [490, 240], "chord");
  var lineOA = CI.line(svg, O, [490, 240], "radius");
  var lineOB = CI.line(svg, O, O, "radius");
  var dotA = CI.dot(svg, [490, 240], "cdot", 6);
  var dotB = CI.dot(svg, O, "cdot", 6);
  var labA = CI.label(svg, [508, 258], "A", "clabel", "end");
  var labB = CI.label(svg, [352, 228], "B", "clabel", "start");
  var labArc = CI.label(svg, [340, 74], "弧 AB", "clabel--sm", "middle");
  CI.dot(svg, O, "cdot", 6);
  CI.label(svg, [O[0] - 10, O[1] + 22], "O", "clabel", "end");
  var handle = CI.hit(svg, O, 1);

  function setN(n) {
    n = CI.clamp(n, 30, 180);
    $("angRange").value = String(n);
    var a0 = 90 - n / 2, a1 = 90 + n / 2;
    var A = CI.onCircle(O, R, a1), B = CI.onCircle(O, R, a0);
    sector.setAttribute("d", CI.sectorPath(O, R, a0, a1));
    arc.setAttribute("d", CI.arcPath(O, R, a0, a1));
    CI.setLine(chord, A, B);
    CI.setLine(lineOA, O, A);
    CI.setLine(lineOB, O, B);
    CI.setDot(dotA, A);
    CI.setDot(dotB, B);
    CI.setLabel(labA, [A[0] - 10, A[1] - 8]);
    CI.setLabel(labB, [B[0] + 10, B[1] - 8]);
    CI.setLabel(labArc, [O[0], O[1] - R - 16]);
    var hp = CI.pt(B);
    handle.setAttribute("cx", hp[0]);
    handle.setAttribute("cy", hp[1]);

    $("angVal").textContent = "n＝" + n + "°";
    $("kAng").textContent = n + "°";
    if (n === 180) {
      $("sweepReadout").innerHTML = "<b>n＝180°，弦 AB 是直径。</b><small>圆心角所对的弧是半圆；同圆中，圆心角越大，所对的弧越长、弦越长。</small>";
    } else {
      $("sweepReadout").innerHTML = "<b>n＝" + n + "°：弧 AB 与弦 AB 都随 n 增大。</b><small>同圆或等圆中，圆心角相等才能推出弧相等、弦相等；不同圆不能直接比较。</small>";
    }
  }

  $("angRange").addEventListener("input", function () {
    setN(parseInt(this.value, 10));
  });

  var active = false;
  handle.addEventListener("pointerdown", function (ev) {
    active = true;
    if (ev.preventDefault) ev.preventDefault();
  });
  svg.addEventListener("pointermove", function (ev) {
    if (!active) return;
    var p = C6.pt(svg, ev);
    var a = CI.angle(O, [p.x, p.y]);
    if (a > 90) a = (a > 270 ? 0 : 90);
    setN(CI.clamp(Math.round((180 - 2 * a) / 15) * 15, 30, 180));
  });
  svg.addEventListener("pointerup", function () { active = false; });
  svg.addEventListener("pointercancel", function () { active = false; });
  setN(90);
})();

(function () {
  "use strict";
  var $ = C6.$;
  var box = $("pickBox");
  if (!box) return;
  var info = {
    "1": "<b>正确：同圆中弦相等，圆心角相等。</b><small>连 OA、OB、OC、OD，由 SSS 得两个三角形全等，所以圆心角相等。</small>",
    "2": "<b>错误：缺「同圆或等圆」。</b><small>任意两个圆半径不同，弦相等时，所对的弧不一定相等。</small>",
    "3": "<b>错误：表述缺前提。</b><small>只有「在同圆或等圆中」，相等的圆心角所对的弧才相等、才是等弧。</small>",
    "4": "<b>错误：同圆中圆心角越大，所对弦越长。</b><small>弦长随圆心角增大而增大，不是越短；到 180° 时弦变成直径。</small>"
  };
  function setCase(key) {
    Q.setPick(box, "data-case", key);
    $("pickReadout").innerHTML = info[key];
  }
  box.querySelectorAll("button").forEach(function (b) {
    b.addEventListener("click", function () { setCase(b.getAttribute("data-case")); });
  });
  setCase("1");
})();
"""

MIS = mis_block([
    ("忽略「同圆或等圆」", "圆心角、弧、弦的互推都必须在<b>同圆或等圆</b>中；半径不同时，相等的圆心角所对的弧长不同。"),
    ("圆心角和圆周角混淆", "圆心角的顶点在<b>圆心</b>，圆周角的顶点在<b>圆上</b>；本节比较的是圆心角，不要拿圆周角直接套结论。"),
    ("优弧、劣弧不分", "小于半圆的弧叫劣弧，大于半圆的弧叫优弧；半圆既不是优弧也不是劣弧。圆心角小于 180° 时，所对弧是劣弧。"),
    ("弦等误推弧等", "没有「同圆或等圆」前提，仅凭弦相等不能推出弧相等；即使同圆，也要说清是比较劣弧还是优弧。"),
])

SECTIONS = SECTIONS.replace("__MIS__", MIS).replace("__QUIZ__", quiz_block(_QUIZ))
