# -*- coding: utf-8 -*-
"""28.2.3 圆周角定理：同弧圆周角与圆心角、直径所对直角、分类讨论。"""

from _base import quiz_block, mis_block
from _func import FUNC_CSS, FUNC_JS
from _eq25 import EQ_CSS, EQ_JS
from _circ import CIR_CSS, CIR_JS

TITLE = "圆周角定理"
SUBTITLE = "同弧所对的圆周角等于圆心角的一半；直径所对的圆周角是直角。"
GOAL = "先按圆心在角上、角内、角外三种情形看清证明，再拖动圆上的点验证同弧圆周角不变，最后用直径所对的直角收口。对应课本 p86–89。"

EXTRA_CSS = FUNC_CSS + EQ_CSS + CIR_CSS

_QUIZ = [
    {
        "stem": "圆 O 中，∠AOB＝120°，P 是另一段弧上一点，则∠APB＝（　）",
        "opts": [("60°", True), ("120°", False), ("240°", False), ("90°", False)],
        "fb": "同弧所对的圆周角等于圆心角的一半：120°÷2＝60°。",
    },
    {
        "stem": "圆 O 中，∠APB 与∠AQB 都对着弧 AB，若∠APB＝50°，则∠AQB＝（　）",
        "opts": [("50°", True), ("100°", False), ("25°", False), ("130°", False)],
        "fb": "同弧所对的圆周角相等，所以∠AQB＝∠APB＝50°。",
    },
    {
        "stem": "AB 是圆 O 的直径，P 在圆上，则∠APB＝（　）",
        "opts": [("90°", True), ("60°", False), ("45°", False), ("120°", False)],
        "fb": "直径所对的圆周角是直角，所以∠APB＝90°。",
    },
    {
        "stem": "证明圆周角定理时，为什么要分三种情况？",
        "opts": [("顶点 P 在弧上的位置不同，圆心可能在角的一边上、内部或外部", True),
                 ("因为圆的半径可能不同", False),
                 ("因为弦有长有短", False),
                 ("因为圆周角可能是锐角或钝角", False)],
        "fb": "圆心与∠APB 的位置关系有三种：在角的一边上、在角内、在角外；三种都要证明，结论才完整。",
    },
    {
        "stem": "AB 是圆 O 的直径，∠PAB＝35°，则∠PBA＝（　）",
        "opts": [("55°", True), ("35°", False), ("45°", False), ("65°", False)],
        "fb": "直径所对圆周角∠APB＝90°，所以∠PBA＝90°−35°＝55°。",
    },
]

SECTION_01 = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>三种情形，同一个结论</h2></div>
    <p class="sec-sub">点「下一步」，依次看圆心在角上、角内、角外；三种证完，结论才成立。</p>
    <div class="card">
      <div class="cir-stage"><svg id="caseStage" viewBox="0 0 680 480" role="img" aria-label="圆周角定理的三种情形"></svg></div>
      <div class="chiprow" id="caseModes">
        <button class="chip is-on" type="button" data-mode="1">圆心在角上</button>
        <button class="chip" type="button" data-mode="2">圆心在角内</button>
        <button class="chip" type="button" data-mode="3">圆心在角外</button>
      </div>
      <div class="qsteps" id="caseSteps">
        <span><em>情形一</em>圆心 O 在∠APB 的一边上。PA 过 O，OP＝OB，所以∠PBO＝∠APB；又∠AOB 是△POB 的外角，∠AOB＝∠APB＋∠PBO＝2∠APB，即∠APB＝∠AOB 的一半。</span>
        <span><em>情形二</em>圆心 O 在∠APB 的内部。过 P 作直径 PD，把∠APB 分成两个角，分别用情形一的结论，再相加，仍得∠APB＝∠AOB 的一半。</span>
        <span><em>情形三</em>圆心 O 在∠APB 的外部。同样过 P 作直径 PD，两个角相减，仍得∠APB＝∠AOB 的一半。</span>
      </div>
      <div class="readout" id="caseReadout"></div>
      <div class="step-tools">
        <button class="btn btn--primary" type="button" id="caseNext">下一步</button>
        <button class="btn" type="button" id="caseReset">重来</button>
        <span class="step-count" id="caseCount">第 1 / 3 步</span>
      </div>
      <p class="cnote"><b>结论：</b>同弧所对的圆周角等于它所对圆心角的一半；三种情形都成立，所以定理对任意位置都成立。</p>
    </div>
  </section>
"""

SECTION_02 = r"""
  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>拖动 P：同弧圆周角恒为 60°</h2></div>
    <p class="sec-sub">A、B 固定，∠AOB＝120°；拖动圆周上的手柄改变 P，读数一直是 60°。</p>
    <div class="card">
      <div class="cir-stage"><svg id="apbStage" viewBox="0 0 680 480" role="img" aria-label="拖动点 P 验证同弧圆周角"></svg></div>
      <div class="ckeyrow">
        <div class="ckey"><small>圆心角</small><b>∠AOB＝120°</b></div>
        <div class="ckey"><small>圆周角</small><b>∠APB＝60°</b></div>
        <div class="ckey"><small>所对的弧</small><b>同弧 AB</b></div>
      </div>
      <div class="readout" id="apbReadout"></div>
      <p class="cnote"><b>依据：</b>∠APB 与∠AOB 都对着弧 AB，所以∠APB＝∠AOB 的一半＝60°；P 在弧上怎么动都不变。</p>
    </div>
  </section>
"""

SECTION_03 = r"""
  <section id="s03">
    <div class="sec-head"><span class="sec-no">03</span><h2>直径所对的圆周角是直角</h2></div>
    <p class="sec-sub">AB 是直径，拖动圆上的 P，直角标记始终跟着 P，∠APB 恒为 90°。</p>
    <div class="card">
      <div class="cir-stage"><svg id="diaStage" viewBox="0 0 680 480" role="img" aria-label="直径所对的圆周角是直角"></svg></div>
      <div class="ckeyrow">
        <div class="ckey"><small>AB</small><b>直径</b></div>
        <div class="ckey"><small>∠APB</small><b>90°</b></div>
        <div class="ckey"><small>依据</small><b>圆周角定理</b></div>
      </div>
      <div class="readout" id="diaReadout"></div>
      <p class="cnote"><b>记：</b>直径所对的圆周角是直角；反过来，圆周角是直角时，它所对的弦是直径。</p>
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
      同弧所对的圆周角等于圆心角的一半；同弧所对的圆周角相等。直径所对的圆周角是直角，反过来也成立。证明时要按圆心在角的一边上、角内、角外三种情形分别讨论，不能只画一种图就下结论。
      <p class="transfer"><b>最容易丢分：</b>把圆周角张错了弧；忘了「同弧」这个条件；分类讨论漏掉圆心在角外；把「直径所对的圆周角」记成任意弦。</p>
      <div class="exam">
        <b>长春落点：</b>吉林、长春近五年常在圆的选择、填空中用「同弧」与「直径」两句话求角，再进入切线与弧长；2024 年长春卷以半圆直径、垂径为背景。圆周角与圆心角的 2 倍关系是这一节的根。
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
  <h2>教师模式 · 28.2.3 圆周角定理</h2>
  <p>2024 人教版九上第二十八章 28.2.3（p86–89）。核对日期 2026-12-04。</p>

  <h3>本节目标</h3>
  <p>理解圆周角定理；会用同弧圆周角与圆心角的 2 倍关系求角；记住直径所对的圆周角是直角；知道定理证明要分三种情形。</p>

  <h3>3 分钟开场</h3>
  <p>先画圆 O 与弦 AB，问「P 在弧上换位置，∠APB 变不变」。让学生先猜，再拖动屏幕上的 P，看到读数始终是 60°，再回头讲为什么。</p>

  <h3>板书提纲</h3>
  <ol>
    <li>圆周角：顶点在圆上，两边都与圆相交的角。</li>
    <li>同弧所对的圆周角等于圆心角的一半。</li>
    <li>证明分三种：圆心在角的一边上、角内、角外，后两种都作直径转化。</li>
    <li>直径所对的圆周角是直角；反过来，直角所对的弦是直径。</li>
  </ol>

  <h3>三种情形的处理</h3>
  <p>第一种用等腰三角形与外角一步到位；第二、三种都过 P 作直径 PD，把大角拆成两个小角，分别用第一种的结论，再相加或相减。三种都讲，学生才不会只记一种图。</p>

  <h3>最容易错的地方</h3>
  <p>学生常把圆周角张错弧，也常忽略「同弧」条件。屏幕上先固定 A、B 只动 P，让「同弧」看得见；再用直径那一屏强调 90°。</p>

  <h3>易错点</h3>
  <ol>
    <li>把圆周角张错了弧。</li>
    <li>忽略「同弧」这个前提。</li>
    <li>分类讨论漏掉圆心在角外。</li>
    <li>把直径所对的圆周角误记成任意弦。</li>
  </ol>

  <h3>与中考的衔接</h3>
  <p>吉林、长春近五年常在圆的选择、填空中用「同弧」与「直径」两句话求角，再进入切线与弧长；2024 年长春卷以半圆直径、垂径为背景。圆周角与圆心角的 2 倍关系是这一节的根。</p>

  <h3>课后 1 题</h3>
  <p>圆 O 中，∠AOB＝100°，P 在另一段弧上，求∠APB。答：∠APB＝100°÷2＝50°。</p>

  <h3>离线使用</h3>
  <p>本页单文件，无网络请求；手机竖屏可用，投影模式在右上角，按 T 开教师模式。</p>
"""

_JS1 = r"""
(function () {
  "use strict";
  var $ = C6.$;
  var svg = $("caseStage");
  if (!svg) return;
  var O = [340, 240], r = 130;
  CI.circle(svg, O, r, "cir");
  C6.svg("path", { d: CI.arcPath(O, r, 210, 330), class: "arc-soft" }, svg);
  CI.label(svg, [340, 352], "弧 AB", "clabel--sm", "middle");
  var A = CI.onCircle(O, r, 210), B = CI.onCircle(O, r, 330);
  CI.dot(svg, A, "cdot", 6);
  CI.dot(svg, B, "cdot", 6);
  CI.label(svg, [A[0] - 12, A[1] + 22], "A", "clabel", "end");
  CI.label(svg, [B[0] + 12, B[1] + 22], "B", "clabel", "start");
  CI.dot(svg, O, "cdot", 6);
  CI.label(svg, [O[0] - 12, O[1] + 20], "O", "clabel", "end");

  var CASES = [
    { deg: 30, labP: [487, 178], labO: [320, 282], cap: "圆心 O 在∠APB 的一边上" },
    { deg: 90, labP: [340, 92], labO: [340, 294], cap: "圆心 O 在∠APB 的内部" },
    { deg: 175, labP: [204, 200], labO: [340, 294], cap: "圆心 O 在∠APB 的外部" }
  ];
  var groups = [];
  CASES.forEach(function (c) {
    var P = CI.onCircle(O, r, c.deg);
    var grp = C6.svg("g", { class: "cfade", opacity: "0" }, svg);
    CI.line(grp, O, A, "radius");
    CI.line(grp, O, B, "radius");
    CI.line(grp, P, A, "chord--hot");
    CI.line(grp, P, B, "chord--hot");
    CI.dot(grp, P, "cdot", 7);
    CI.label(grp, c.labP, "P", "clabel", "middle");
    CI.label(grp, c.labO, "120°", "clabel--sm", "middle");
    CI.label(grp, [660, 456], c.cap, "clabel--sm", "end");
    groups.push(grp);
  });

  var steps = document.querySelectorAll("#caseSteps > span");
  var chips = document.querySelectorAll("#caseModes button");
  var stage = 1, MAX = 3;
  function draw() {
    Q.reveal(steps, stage);
    for (var i = 0; i < groups.length; i++) {
      groups[i].setAttribute("opacity", i < stage ? "1" : "0");
    }
    for (var j = 0; j < chips.length; j++) {
      chips[j].classList.toggle("is-on", j === stage - 1);
    }
    if (stage === 1) {
      $("caseReadout").innerHTML = "<b>情形一：圆心在角的一边上。</b><small>PA 过 O，OP＝OB，∠AOB 是△POB 的外角，∠APB＝∠AOB 的一半＝60°。</small>";
    } else if (stage === 2) {
      $("caseReadout").innerHTML = "<b>情形二：圆心在角内。</b><small>过 P 作直径 PD，把∠APB 拆成两个角，分别用情形一，再相加，仍是 60°。</small>";
    } else {
      $("caseReadout").innerHTML = "<b>情形三：圆心在角外。</b><small>同样作直径 PD，两个角相减，仍是 60°；三种情形都证完，定理才成立。</small>";
    }
    $("caseCount").textContent = "第 " + stage + " / 3 步";
    $("caseNext").disabled = stage >= MAX;
  }
  $("caseNext").addEventListener("click", function () { if (stage < MAX) stage += 1; draw(); });
  $("caseReset").addEventListener("click", function () { stage = 1; draw(); });
  chips.forEach(function (b) {
    b.addEventListener("click", function () {
      stage = parseInt(b.getAttribute("data-mode"), 10);
      draw();
    });
  });
  draw();
})();
"""

_JS2 = r"""
(function () {
  "use strict";
  var $ = C6.$;
  var svg = $("apbStage");
  if (!svg) return;
  var O = [340, 240], r = 130;
  CI.circle(svg, O, r, "cir");
  C6.svg("path", { d: CI.arcPath(O, r, 210, 330), class: "arc-soft" }, svg);
  var A = CI.onCircle(O, r, 210), B = CI.onCircle(O, r, 330);
  CI.line(svg, A, B, "chord");
  CI.line(svg, O, A, "radius");
  CI.line(svg, O, B, "radius");
  CI.dot(svg, A, "cdot", 6);
  CI.dot(svg, B, "cdot", 6);
  CI.dot(svg, O, "cdot", 6);
  CI.label(svg, [A[0] - 12, A[1] + 22], "A", "clabel", "end");
  CI.label(svg, [B[0] + 12, B[1] + 22], "B", "clabel", "start");
  CI.label(svg, [O[0] - 12, O[1] + 20], "O", "clabel", "end");
  CI.label(svg, [340, 294], "120°", "clabel--sm", "middle");

  var P0 = CI.onCircle(O, r, 60);
  var linePA = CI.line(svg, P0, A, "chord--hot");
  var linePB = CI.line(svg, P0, B, "chord--hot");
  var dotP = CI.dot(svg, P0, "cdot", 7);
  var labP = CI.label(svg, CI.onCircle(O, r + 24, 60), "P", "clabel", "middle");
  var handle = CI.hit(svg, P0, 1);

  function setDeg(d) {
    var P = CI.onCircle(O, r, d);
    CI.setLine(linePA, P, A);
    CI.setLine(linePB, P, B);
    CI.setDot(dotP, P);
    CI.setLabel(labP, CI.onCircle(O, r + 24, d));
    var hp = CI.pt(P);
    handle.setAttribute("cx", hp[0]);
    handle.setAttribute("cy", hp[1]);
    $("apbReadout").innerHTML = "<b>P 在 " + d + "° 位置：∠APB＝60°。</b><small>∠AOB＝120° 不变，同弧 AB 所对的圆周角总是圆心角的一半。</small>";
  }

  var active = false;
  handle.addEventListener("pointerdown", function (ev) {
    active = true;
    if (ev.preventDefault) ev.preventDefault();
  });
  svg.addEventListener("pointermove", function (ev) {
    if (!active) return;
    var p = C6.pt(svg, ev);
    var d = CI.snapDeg(CI.angle(O, [p.x, p.y]), 15);
    if (d < 20) d = 20;
    if (d > 160) d = 160;
    setDeg(d);
  });
  svg.addEventListener("pointerup", function () { active = false; });
  svg.addEventListener("pointercancel", function () { active = false; });
  setDeg(60);
})();
"""

_JS3 = r"""
(function () {
  "use strict";
  var $ = C6.$;
  var svg = $("diaStage");
  if (!svg) return;
  var O = [340, 240], r = 130;
  CI.circle(svg, O, r, "cir");
  var A = CI.onCircle(O, r, 180), B = CI.onCircle(O, r, 0);
  CI.line(svg, A, B, "diameter");
  CI.dot(svg, A, "cdot", 6);
  CI.dot(svg, B, "cdot", 6);
  CI.dot(svg, O, "cdot", 6);
  CI.label(svg, [A[0] - 12, A[1] + 22], "A", "clabel", "end");
  CI.label(svg, [B[0] + 12, B[1] + 22], "B", "clabel", "start");
  CI.label(svg, [O[0] - 12, O[1] + 20], "O", "clabel", "end");

  var P0 = CI.onCircle(O, r, 60);
  var linePA = CI.line(svg, P0, A, "chord--hot");
  var linePB = CI.line(svg, P0, B, "chord--hot");
  var dotP = CI.dot(svg, P0, "cdot", 7);
  var labP = CI.label(svg, CI.onCircle(O, r + 24, 60), "P", "clabel", "middle");

  var marks = {};
  for (var d = 15; d <= 165; d += 15) {
    var Q = CI.onCircle(O, r, d);
    var ra = CI.rightAngle(svg, Q, CI.angle(Q, A), CI.angle(Q, B), 18);
    ra.setAttribute("opacity", "0");
    marks[d] = ra;
  }
  var handle = CI.hit(svg, P0, 1);

  function setDeg(deg) {
    var P = CI.onCircle(O, r, deg);
    CI.setLine(linePA, P, A);
    CI.setLine(linePB, P, B);
    CI.setDot(dotP, P);
    CI.setLabel(labP, CI.onCircle(O, r + 24, deg));
    for (var k = 15; k <= 165; k += 15) {
      marks[k].setAttribute("opacity", k === deg ? "1" : "0");
    }
    var hp = CI.pt(P);
    handle.setAttribute("cx", hp[0]);
    handle.setAttribute("cy", hp[1]);
    $("diaReadout").innerHTML = "<b>P 在 " + deg + "° 位置：∠APB＝90°。</b><small>AB 是直径，直径所对的圆周角是直角；直角标记始终贴合在 P 处。</small>";
  }

  var active = false;
  handle.addEventListener("pointerdown", function (ev) {
    active = true;
    if (ev.preventDefault) ev.preventDefault();
  });
  svg.addEventListener("pointermove", function (ev) {
    if (!active) return;
    var p = C6.pt(svg, ev);
    var deg = CI.snapDeg(CI.angle(O, [p.x, p.y]), 15);
    if (deg < 15) deg = 15;
    if (deg > 165) deg = 165;
    setDeg(deg);
  });
  svg.addEventListener("pointerup", function () { active = false; });
  svg.addEventListener("pointercancel", function () { active = false; });
  setDeg(60);
})();
"""

MIS = mis_block([
    ("把圆周角张错了弧", "∠APB 只对着不含 P 的那段弧 AB；换一条弦，对应关系就变了。只有同弧，才能用「圆周角等于圆心角的一半」。"),
    ("忽略「同弧」这个条件", "两个圆周角相等，前提是它们对着同一条弧；弧不同，角不一定相等，不能见两个圆周角就写相等。"),
    ("分类讨论漏掉「圆心在角外」", "圆心可能在∠APB 的一边上、内部或外部，三种都要证；只画圆心在角内一种图，证明就不完整。"),
    ("把「直径所对的圆周角」记成任意弦", "只有 AB 是直径时，∠APB 才是 90°；反过来，∠APB＝90° 也能推出 AB 是直径。"),
])

SECTIONS = SECTIONS.replace("__MIS__", MIS).replace("__QUIZ__", quiz_block(_QUIZ))

SCRIPT = FUNC_JS + EQ_JS + CIR_JS + _JS1 + _JS2 + _JS3
