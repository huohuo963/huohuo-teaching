# -*- coding: utf-8 -*-
"""28.1.1 圆的有关概念：圆、弦、直径、弧、等圆、等弧。"""

from _base import quiz_block, mis_block
from _func import FUNC_CSS, FUNC_JS
from _eq25 import EQ_CSS, EQ_JS
from _circ import CIR_CSS, CIR_JS

TITLE = "圆的有关概念"
SUBTITLE = "圆上各点到圆心的距离都等于半径；经过圆心的弦叫直径，圆上两点之间的部分叫弧。"
GOAL = "先在真圆上认清圆心、半径、直径、弦和弧，再拖动圆上的点验证 OP 始终等于半径，最后辨析等圆与等弧。对应课本 p72–75。"

EXTRA_CSS = FUNC_CSS + EQ_CSS + CIR_CSS

_QUIZ = [
    {
        "stem": "圆上任意一点到圆心的距离（　）",
        "opts": [("都等于半径", True), ("都等于直径", False), ("不一定相等", False), ("等于半径的一半", False)],
        "fb": "圆的定义：平面内到定点（圆心）距离等于定长（半径）的所有点组成的图形。",
    },
    {
        "stem": "下列说法正确的是（　）",
        "opts": [("直径是经过圆心的弦，是圆中最长的弦", True),
                 ("直径不是弦", False),
                 ("弦是圆上两点之间的弧", False),
                 ("半圆是一条弦", False)],
        "fb": "直径是特殊的弦，经过圆心且长度等于半径的 2 倍，是圆中最长的弦。",
    },
    {
        "stem": "关于等弧，下列说法正确的是（　）",
        "opts": [("等弧必须在同圆或等圆中", True),
                 ("长度相等的两条弧一定是等弧", False),
                 ("半径不同的圆中也可能有等弧", False),
                 ("等弧的长度一定不相等", False)],
        "fb": "等弧是能够完全重合的弧，必须在同圆或等圆中；仅长度相等不一定能重合。",
    },
    {
        "stem": "圆的半径为 3，则直径为（　）",
        "opts": [("6", True), ("3", False), ("9", False), ("12", False)],
        "fb": "直径 d＝2r＝2×3＝6。",
    },
    {
        "stem": "圆的位置和大小分别由什么决定（　）",
        "opts": [("圆心决定位置，半径决定大小", True),
                 ("半径决定位置，圆心决定大小", False),
                 ("圆心和半径都只决定位置", False),
                 ("圆心和半径都只决定大小", False)],
        "fb": "圆心确定圆的位置，半径确定圆的大小；两者合起来确定一个圆。",
    },
]

SECTION_01 = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>在真圆上认清五个名称</h2></div>
    <p class="sec-sub">点「下一步」，依次看半径、直径、弦、弧。</p>
    <div class="card">
      <div class="cir-stage"><svg id="conceptStage" viewBox="0 0 680 480" role="img" aria-label="圆、半径、直径、弦、弧"></svg></div>
      <div class="qsteps" id="conceptSteps">
        <span><em>圆心与半径</em>圆心 O 固定，圆上各点到 O 的距离都等于半径 <b>r</b>。</span>
        <span><em>直径</em>经过圆心的弦 <b>BC</b> 叫直径，直径是圆中最长的弦。</span>
        <span><em>弦</em>连接圆上任意两点的线段 <b>DE</b> 叫弦；弦不一定经过圆心。</span>
        <span><em>弧</em>圆上两点之间的部分叫弧，如 <b>弧 AB</b>；大于半圆的叫优弧，小于半圆的叫劣弧。</span>
      </div>
      <div class="readout" id="conceptReadout"></div>
      <div class="step-tools">
        <button class="btn btn--primary" type="button" id="conceptNext">下一步</button>
        <button class="btn" type="button" id="conceptReset">重来</button>
        <span class="step-count" id="conceptCount">第 0 / 4 步</span>
      </div>
      <p class="cnote"><b>记：</b>直径是弦，但弦不一定是直径；半圆是弧，不是弦。</p>
    </div>
  </section>
"""

SECTION_02 = r"""
  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>拖动圆周上的点：OP 为什么不变</h2></div>
    <p class="sec-sub">直接拖动点 P 沿圆周运动，观察 OP 始终等于半径 r。</p>
    <div class="card">
      <div class="cir-stage"><svg id="radiusStage" viewBox="0 0 680 480" role="img" aria-label="拖动圆上的点 P，OP 等于半径"></svg></div>
      <div class="ckeyrow">
        <div class="ckey"><small>半径</small><b>r＝6</b></div>
        <div class="ckey"><small>OP</small><b>6</b></div>
        <div class="ckey"><small>点 P</small><b>在圆上</b></div>
        <div class="ckey"><small>结论</small><b>OP＝r</b></div>
      </div>
      <div class="readout" id="radiusReadout"></div>
      <p class="cnote"><b>依据：</b>圆是到定点距离等于定长的点的集合，所以圆上每一点到圆心的距离都等于半径。</p>
    </div>
  </section>
"""

SECTION_03 = r"""
  <section id="s03">
    <div class="sec-head"><span class="sec-no">03</span><h2>概念辨析：弦、弧、等弧</h2></div>
    <p class="sec-sub">选出正确说法，下面会给依据。</p>
    <div class="card">
      <div class="qline">下列说法正确的是（　）</div>
      <div class="qpick" id="conceptPick">
        <button type="button" data-case="1">等弧必须在同圆或等圆中</button>
        <button type="button" data-case="2">长度相等的两条弧一定是等弧</button>
        <button type="button" data-case="3">弦是圆上两点之间的弧</button>
        <button type="button" data-case="4">直径不是弦</button>
      </div>
      <div class="readout" id="conceptPickReadout"></div>
      <p class="cnote"><b>辨析：</b>等弧要能完全重合；长度相等但半径不同，弧的弯曲程度不同，不能叫等弧。</p>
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
      圆心确定圆的位置，半径确定圆的大小；圆上各点到圆心的距离都等于半径。经过圆心的弦叫直径，直径是圆中最长的弦；圆上两点之间的部分叫弧，等弧必须在同圆或等圆中。
      <p class="transfer"><b>最容易丢分：</b>把弦和弧混淆；认为直径不是弦；把长度相等的弧当成等弧；忽略「同圆或等圆」。</p>
      <div class="exam">
        <b>长春落点：</b>吉林、长春近五年常在圆的选择、填空中先考基本概念，再进入圆周角与切线；2024 年长春卷以半圆直径、弦、垂径为背景。名称不清，后面的定理就用不起来。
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
  <h2>教师模式 · 28.1.1 圆的有关概念</h2>
  <p>2024 人教版九上第二十八章 28.1（p72–75）。核对日期 2026-12-04。</p>

  <h3>本节目标</h3>
  <p>认识圆心、半径、直径、弦、弧、半圆、优弧、劣弧；理解圆上各点到圆心距离相等；分清等圆与等弧。</p>

  <h3>3 分钟开场</h3>
  <p>先画一个圆，问「为什么圆上每个点到圆心一样远」。让学生用绳子或圆规体会定点、定长，再给出圆的定义。</p>

  <h3>板书提纲</h3>
  <ol>
    <li>圆心 O、半径 r；圆上各点到 O 的距离都等于 r。</li>
    <li>弦：连接圆上两点的线段；直径：经过圆心的弦。</li>
    <li>弧：圆上两点之间的部分；半圆、优弧、劣弧。</li>
    <li>等圆：半径相等的圆；等弧：在同圆或等圆中能完全重合的弧。</li>
  </ol>

  <h3>最容易错的地方</h3>
  <p>学生常把弦和弧混为一谈，也常认为「长度相等的弧就是等弧」。屏幕上先让学生指认弦 DE 与弧 AB，再用辨析题强调「同圆或等圆」。</p>

  <h3>易错点</h3>
  <ol>
    <li>把弦当成弧。</li>
    <li>认为直径不是弦。</li>
    <li>认为长度相等的弧就是等弧。</li>
    <li>忽略圆心与半径各自的作用。</li>
  </ol>

  <h3>与中考的衔接</h3>
  <p>吉林、长春近五年常在圆的选择、填空中先考基本概念，再进入圆周角与切线；2024 年长春卷以半圆直径、弦、垂径为背景。名称不清，后面的定理就用不起来。</p>

  <h3>课后 1 题</h3>
  <p>圆 O 的半径为 4，弦 AB 经过圆心，则 AB 是多少？答：AB 是直径，AB＝8。</p>

  <h3>离线使用</h3>
  <p>本页单文件，无网络请求；手机竖屏可用，投影模式在右上角，按 T 开教师模式。</p>
"""

SCRIPT = FUNC_JS + EQ_JS + CIR_JS + r"""
(function () {
  "use strict";
  var $ = C6.$;
  var svg = $("conceptStage");
  if (!svg) return;
  var O = [340, 240], r = 150;
  CI.circle(svg, O, r, "cir");
  var A = CI.onCircle(O, r, 30), B = CI.onCircle(O, r, 90);
  var C = CI.onCircle(O, r, 270), D = CI.onCircle(O, r, 200), E = CI.onCircle(O, r, 340);
  var gRadius = C6.svg("g", { class: "cfade", opacity: "0" }, svg);
  CI.line(gRadius, O, A, "radius");
  CI.dot(gRadius, A, "cdot", 6);
  CI.label(gRadius, [A[0] + 12, A[1] - 8], "A", "clabel", "start");
  var gDia = C6.svg("g", { class: "cfade", opacity: "0" }, svg);
  CI.line(gDia, B, C, "diameter");
  CI.dot(gDia, B, "cdot", 6);
  CI.dot(gDia, C, "cdot", 6);
  CI.label(gDia, [B[0] + 10, B[1] - 12], "B", "clabel", "start");
  CI.label(gDia, [C[0] + 10, C[1] + 22], "C", "clabel", "start");
  var gChord = C6.svg("g", { class: "cfade", opacity: "0" }, svg);
  CI.line(gChord, D, E, "chord");
  CI.dot(gChord, D, "cdot", 6);
  CI.dot(gChord, E, "cdot", 6);
  CI.label(gChord, [D[0] - 12, D[1] + 10], "D", "clabel", "end");
  CI.label(gChord, [E[0] + 12, E[1] + 10], "E", "clabel", "start");
  var gArc = C6.svg("g", { class: "cfade", opacity: "0" }, svg);
  C6.svg("path", { d: CI.arcPath(O, r, 30, 90), class: "arc-hot" }, gArc);
  CI.label(gArc, CI.onCircle(O, r + 18, 60), "弧 AB", "clabel--sm", "middle");
  CI.dot(svg, O, "cdot", 6);
  CI.label(svg, [O[0] - 12, O[1] + 20], "O", "clabel", "end");

  var steps = document.querySelectorAll("#conceptSteps > span");
  var stage = 0, MAX = 4;
  function draw() {
    Q.reveal(steps, stage);
    gRadius.setAttribute("opacity", stage >= 1 ? "1" : "0");
    gDia.setAttribute("opacity", stage >= 2 ? "1" : "0");
    gChord.setAttribute("opacity", stage >= 3 ? "1" : "0");
    gArc.setAttribute("opacity", stage >= 4 ? "1" : "0");
    if (stage === 0) {
      $("conceptReadout").innerHTML = "<b>先看圆心 O 与半径 r。</b><small>点「下一步」，逐条认识直径、弦、弧。</small>";
    } else if (stage === 1) {
      $("conceptReadout").innerHTML = "<b>半径 OA：O 到圆上一点 A 的线段。</b><small>圆上所有点到 O 的距离都等于半径 r。</small>";
    } else if (stage === 2) {
      $("conceptReadout").innerHTML = "<b>直径 BC：经过圆心的弦。</b><small>直径是圆中最长的弦，长度等于 2r。</small>";
    } else if (stage === 3) {
      $("conceptReadout").innerHTML = "<b>弦 DE：连接圆上两点的线段。</b><small>弦不一定经过圆心；经过圆心时才是直径。</small>";
    } else {
      $("conceptReadout").innerHTML = "<b>弧 AB：圆上 A、B 两点之间的部分。</b><small>小于半圆的是劣弧，大于半圆的是优弧；半圆是弧，不是弦。</small>";
    }
    $("conceptCount").textContent = "第 " + stage + " / 4 步";
    $("conceptNext").disabled = stage >= MAX;
  }
  $("conceptNext").addEventListener("click", function () { if (stage < MAX) stage += 1; draw(); });
  $("conceptReset").addEventListener("click", function () { stage = 0; draw(); });
  draw();
})();

(function () {
  "use strict";
  var $ = C6.$;
  var svg = $("radiusStage");
  if (!svg) return;
  var O = [340, 240], r = 150, deg = 90;
  CI.circle(svg, O, r, "cir");
  var line = CI.line(svg, O, CI.onCircle(O, r, deg), "radius");
  var dotP = CI.dot(svg, CI.onCircle(O, r, deg), "cdot", 7);
  var labP = CI.label(svg, CI.onCircle(O, r + 20, deg), "P", "clabel", "middle");
  CI.dot(svg, O, "cdot", 6);
  CI.label(svg, [O[0] - 12, O[1] + 20], "O", "clabel", "end");
  var handle = CI.hit(svg, CI.onCircle(O, r, deg), 1);

  function setDeg(d) {
    deg = d;
    var P = CI.onCircle(O, r, d);
    CI.setLine(line, O, P);
    CI.setDot(dotP, P);
    CI.setLabel(labP, CI.onCircle(O, r + 20, d));
    var hp = CI.pt(P);
    handle.setAttribute("cx", hp[0]);
    handle.setAttribute("cy", hp[1]);
    $("radiusReadout").innerHTML = "<b>P 在圆上，OP＝6。</b><small>半径 r＝6，所以 OP＝r；拖动 P 时，P 到 O 的距离始终不变。</small>";
  }

  var active = false;
  handle.addEventListener("pointerdown", function (ev) {
    active = true;
    if (ev.preventDefault) ev.preventDefault();
  });
  svg.addEventListener("pointermove", function (ev) {
    if (!active) return;
    var p = C6.pt(svg, ev);
    var raw = CI.angle(O, [p.x, p.y]);
    setDeg(CI.snapDeg(raw, 15));
  });
  svg.addEventListener("pointerup", function () { active = false; });
  svg.addEventListener("pointercancel", function () { active = false; });
  setDeg(90);
})();

(function () {
  "use strict";
  var $ = C6.$;
  var box = $("conceptPick");
  if (!box) return;
  var info = {
    "1": "<b>正确：等弧必须在同圆或等圆中。</b><small>等弧要能够完全重合，半径不同时弯曲程度不同。</small>",
    "2": "<b>错误：长度相等不一定等弧。</b><small>半径不同的两段弧，即使长度相等，也不能完全重合。</small>",
    "3": "<b>错误：弦是线段，不是弧。</b><small>连接圆上两点的线段叫弦；圆上两点之间的部分叫弧。</small>",
    "4": "<b>错误：直径是特殊的弦。</b><small>直径经过圆心，是圆中最长的弦。</small>"
  };
  function setCase(key) {
    Q.setPick(box, "data-case", key);
    $("conceptPickReadout").innerHTML = info[key];
  }
  box.querySelectorAll("button").forEach(function (b) {
    b.addEventListener("click", function () { setCase(b.getAttribute("data-case")); });
  });
  setCase("1");
})();
"""

MIS = mis_block([
    ("把弦和弧混淆", "弦是连接圆上两点的<b>线段</b>；弧是圆上两点之间的<b>部分</b>。一个是直的，一个是弯的。"),
    ("认为直径不是弦", "直径是经过圆心的弦，是特殊的弦，也是圆中最长的弦；不要把它排除在弦之外。"),
    ("认为长度相等的弧就是等弧", "等弧必须在<b>同圆或等圆</b>中，且能完全重合；半径不同时，长度相等也不能叫等弧。"),
    ("忽略圆心与半径的作用", "圆心决定圆的位置，半径决定圆的大小；只说「半径」不能确定圆的位置。"),
])

SECTIONS = SECTIONS.replace("__MIS__", MIS).replace("__QUIZ__", quiz_block(_QUIZ))
