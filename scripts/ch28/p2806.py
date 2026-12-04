# -*- coding: utf-8 -*-
"""28.3 弧长和扇形面积：l＝nπr/180，S＝nπr²/360＝lr/2。"""

from _base import quiz_block, mis_block
from _func import FUNC_CSS, FUNC_JS
from _eq25 import EQ_CSS, EQ_JS
from _circ import CIR_CSS, CIR_JS

TITLE = "弧长和扇形面积"
SUBTITLE = "半径 r、圆心角 n° 的弧长 l＝nπr/180；扇形面积 S＝nπr²/360，也可以写成 S＝lr/2。"
GOAL = "先用滑杆改变圆心角 n，在真圆上量出弧长 l 与扇形面积 S；再把两个面积公式并在一起验证；最后用 r＝6、n＝120° 的例题走完四步。对应课本 p90–93。"

EXTRA_CSS = FUNC_CSS + EQ_CSS + CIR_CSS

_QUIZ = [
    {
        "stem": "半径 r＝6，圆心角 n＝60°，弧长 l＝（　）",
        "opts": [("2π", True), ("π", False), ("4π", False), ("6π", False)],
        "fb": "l＝nπr/180＝60π×6/180＝2π。",
    },
    {
        "stem": "半径 r＝6，圆心角 n＝90°，扇形面积 S＝（　）",
        "opts": [("9π", True), ("3π", False), ("6π", False), ("18π", False)],
        "fb": "S＝nπr²/360＝90π×36/360＝9π。",
    },
    {
        "stem": "半径 r＝6，圆心角 n＝120°，弧长 l＝（　）",
        "opts": [("4π", True), ("2π", False), ("6π", False), ("12π", False)],
        "fb": "l＝nπr/180＝120π×6/180＝4π。",
    },
    {
        "stem": "半径 r＝6，弧长 l＝4π，扇形面积 S＝（　）",
        "opts": [("12π", True), ("8π", False), ("24π", False), ("6π", False)],
        "fb": "S＝lr/2＝4π×6/2＝12π。",
    },
    {
        "stem": "半径 r＝6，弧长 l＝2π，扇形面积 S＝（　）",
        "opts": [("6π", True), ("12π", False), ("3π", False), ("9π", False)],
        "fb": "S＝lr/2＝2π×6/2＝6π，与 S＝nπr²/360 的结果一致。",
    },
]

SECTION_01 = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>滑杆改变圆心角：看弧长怎么变</h2></div>
    <p class="sec-sub">r＝6 不变，把圆心角 n 从 0° 拖到 360°；也可以直接拖动圆上的 B 点，角度按 30° 吸附。</p>
    <div class="card">
      <div class="cir-stage"><svg id="arcStage" viewBox="0 0 680 480" role="img" aria-label="半径 6 的圆中，圆心角 n 所对的弧 AB"></svg></div>
      <div class="slider-row">
        <label for="arcRange">圆心角 n</label>
        <input type="range" id="arcRange" min="0" max="360" step="30" value="60">
        <span class="slider-val" id="arcVal">60°</span>
      </div>
      <div class="ckeyrow">
        <div class="ckey"><small>半径 r</small><b id="kR">6</b></div>
        <div class="ckey"><small>圆心角 n</small><b id="kN">60°</b></div>
        <div class="ckey"><small>弧长 l</small><b id="kL">2π</b></div>
        <div class="ckey"><small>整圆圆心角</small><b>360°</b></div>
      </div>
      <div class="cformula">l＝nπr/180<small>r 是半径，n 是圆心角的度数；r＝6 时 l＝nπ/30，n 每增加 30°，弧长增加 π。</small></div>
      <div class="readout" id="arcReadout"></div>
      <p class="cnote"><b>看：</b>n 越大，弧 AB 越长；n＝360° 时弧就是整圆，l＝2πr＝12π。</p>
    </div>
  </section>
"""

SECTION_02 = r"""
  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>同一个扇形：面积的两个公式</h2></div>
    <p class="sec-sub">还是 r＝6，把 n 拖到 60°、90°、120°，看 S＝nπr²/360 与 S＝lr/2 是否一致。</p>
    <div class="card">
      <div class="cir-stage"><svg id="sectorStage" viewBox="0 0 680 480" role="img" aria-label="半径 6 的扇形，圆心角 n 对应的面积"></svg></div>
      <div class="slider-row">
        <label for="sectorRange">圆心角 n</label>
        <input type="range" id="sectorRange" min="0" max="360" step="30" value="60">
        <span class="slider-val" id="sectorVal">60°</span>
      </div>
      <div class="ckeyrow">
        <div class="ckey"><small>半径 r</small><b id="kR2">6</b></div>
        <div class="ckey"><small>圆心角 n</small><b id="kN2">60°</b></div>
        <div class="ckey"><small>弧长 l</small><b id="kL2">2π</b></div>
        <div class="ckey"><small>面积 S</small><b id="kS2">6π</b></div>
      </div>
      <div class="cformula">S＝nπr²/360＝lr/2<small>第一个公式用圆心角，第二个公式用弧长；n＝60° 时 S＝6π，n＝90° 时 S＝9π，n＝120° 时 S＝12π。</small></div>
      <div class="readout" id="sectorReadout"></div>
      <p class="cnote"><b>依据：</b>扇形是整个圆的 n/360，所以 S＝nπr²/360；又因为 l＝nπr/180，代入得 S＝lr/2。</p>
    </div>
  </section>
"""

SECTION_03 = r"""
  <section id="s03">
    <div class="sec-head"><span class="sec-no">03</span><h2>例题：r＝6，n＝120°，求弧长和面积</h2></div>
    <p class="sec-sub">点「下一步」，把已知、弧长、面积、另一种面积算法一步一步写出来。</p>
    <div class="card">
      <div class="cir-stage"><svg id="exampleStage" viewBox="0 0 680 480" role="img" aria-label="半径 6、圆心角 120 度的扇形"></svg></div>
      <div class="qsteps" id="exSteps">
        <span><em>已知</em>半径 r＝6，圆心角 n＝120°，求弧长 l 和扇形面积 S。</span>
        <span><em>弧长</em>l＝nπr/180＝120π×6/180＝<b>4π</b>。</span>
        <span><em>面积</em>S＝nπr²/360＝120π×36/360＝<b>12π</b>。</span>
        <span><em>另算</em>S＝lr/2＝4π×6/2＝<b>12π</b>，与上一个结果一致。</span>
      </div>
      <div class="readout" id="exReadout"></div>
      <div class="step-tools">
        <button class="btn btn--primary" type="button" id="exNext">下一步</button>
        <button class="btn" type="button" id="exReset">重来</button>
        <span class="step-count" id="exCount">第 0 / 4 步</span>
      </div>
      <p class="cnote"><b>答：</b>弧长 l＝4π，扇形面积 S＝12π。</p>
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
      半径 r、圆心角 n° 的弧长 <b>l＝nπr/180</b>；扇形面积 <b>S＝nπr²/360＝lr/2</b>。n＝60° 时 l＝2π、S＝6π；n＝90° 时 l＝3π、S＝9π；n＝120° 时 l＝4π、S＝12π。
      <p class="transfer"><b>最容易丢分：</b>弧长公式漏除以 180；面积公式漏乘 n/360；把直径当成半径；弧长与面积单位混用。</p>
      <div class="exam">
        <b>长春落点：</b>吉林、长春近五年常在填空、选择中直接考弧长与扇形面积的正用和逆用，也常与圆锥侧面展开衔接；先分清半径与直径、圆心角与 360°，再代入公式。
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
  <h2>教师模式 · 28.3 弧长和扇形面积</h2>
  <p>2024 人教版九上第二十八章 28.3（p90–93）。核对日期 2026-12-04。</p>

  <h3>本节目标</h3>
  <p>理解弧长与扇形面积公式的来源；会用 l＝nπr/180 求弧长，用 S＝nπr²/360 或 S＝lr/2 求扇形面积；能分清半径与直径、长度单位与面积单位。</p>

  <h3>3 分钟开场</h3>
  <p>先问「圆心角占整个圆周角的几分之几，弧长就占整个圆周长的几分之几」，把 n/360 与 n/180 的来源说清楚，再给出两个公式。</p>

  <h3>板书提纲</h3>
  <ol>
    <li>圆周长 2πr，圆心角 n° 的弧占 n/360，所以 l＝nπr/180。</li>
    <li>圆面积 πr²，扇形占 n/360，所以 S＝nπr²/360。</li>
    <li>由 l＝nπr/180 得 nπr²/360＝lr/2，所以 S＝lr/2。</li>
    <li>r＝6：n＝60° 时 l＝2π、S＝6π；n＝90° 时 l＝3π、S＝9π；n＝120° 时 l＝4π、S＝12π。</li>
  </ol>

  <h3>最容易错的地方</h3>
  <p>学生最容易把弧长公式的 180 丢掉，或把扇形面积当成整圆面积。屏幕上把 n 从 60° 拖到 120°，让弧与扇形同步变长、变大，再用 ckeyrow 的 l 与 S 逐项核对。</p>

  <h3>易错点</h3>
  <ol>
    <li>弧长公式漏除以 180。</li>
    <li>扇形面积公式漏乘 n/360。</li>
    <li>把直径当成半径代入。</li>
    <li>弧长与面积单位混写。</li>
  </ol>

  <h3>与中考的衔接</h3>
  <p>吉林、长春近五年常在填空、选择中直接考弧长与扇形面积的正用和逆用，也常与圆锥侧面展开衔接；先分清半径与直径、圆心角与 360°，再代入公式。</p>

  <h3>课后 1 题</h3>
  <p>半径 r＝6、圆心角 n＝90° 的扇形，弧长和面积各是多少？答：l＝3π，S＝9π。</p>

  <h3>离线使用</h3>
  <p>本页单文件，无网络请求；手机竖屏可用，投影模式在右上角，按 T 开教师模式。</p>
"""

SCRIPT = FUNC_JS + EQ_JS + CIR_JS + r"""
(function () {
  "use strict";
  var $ = C6.$;
  var svg = $("arcStage");
  if (!svg) return;
  var O = [340, 240], R = 150, r = 6;
  CI.circle(svg, O, R, "cir");
  var sector = C6.svg("path", { d: "", class: "sector" }, svg);
  var sectorFull = CI.circle(svg, O, R, "sector");
  sectorFull.setAttribute("opacity", "0");
  var arc = C6.svg("path", { d: "", class: "arc-hot" }, svg);
  var arcFull = CI.circle(svg, O, R, "arc-hot");
  arcFull.setAttribute("opacity", "0");
  var lineB = CI.line(svg, O, CI.onCircle(O, R, 60), "radius");
  var dotB = CI.dot(svg, CI.onCircle(O, R, 60), "cdot", 6);
  CI.label(svg, [O[0] + R + 18, O[1] - 8], "A", "clabel", "start");
  var labB = CI.label(svg, CI.onCircle(O, R + 22, 60), "B", "clabel", "middle");
  var labN = CI.label(svg, CI.onCircle(O, R * 0.42, 30), "n＝60°", "clabel--sm", "middle");
  CI.dot(svg, O, "cdot", 6);
  CI.label(svg, [O[0] - 12, O[1] + 20], "O", "clabel", "end");
  var handle = CI.hit(svg, CI.onCircle(O, R, 60), 1);

  function piStr(k) {
    if (k === 0) return "0";
    if (k === 1) return "π";
    return k + "π";
  }

  function draw(n) {
    n = CI.clamp(Math.round(n / 30) * 30, 0, 360);
    var B = CI.onCircle(O, R, n);
    var showB = n > 0 && n < 360;
    var showN = n > 0;
    if (n >= 360) {
      sector.setAttribute("opacity", "0");
      sectorFull.setAttribute("opacity", "1");
      arc.setAttribute("d", "");
      arcFull.setAttribute("opacity", "1");
    } else if (n <= 0) {
      sector.setAttribute("opacity", "0");
      sectorFull.setAttribute("opacity", "0");
      arc.setAttribute("d", "");
      arc.setAttribute("opacity", "1");
      arcFull.setAttribute("opacity", "0");
    } else {
      sector.setAttribute("opacity", "1");
      sector.setAttribute("d", CI.sectorPath(O, R, 0, n));
      sectorFull.setAttribute("opacity", "0");
      arc.setAttribute("opacity", "1");
      arc.setAttribute("d", CI.arcPath(O, R, 0, n));
      arcFull.setAttribute("opacity", "0");
    }
    CI.setLine(lineB, O, B);
    CI.setDot(dotB, B);
    CI.setLabel(labB, CI.onCircle(O, R + 22, n));
    lineB.setAttribute("opacity", showB ? "1" : "0");
    dotB.setAttribute("opacity", showB ? "1" : "0");
    labB.setAttribute("opacity", showB ? "1" : "0");
    CI.setLabel(labN, CI.onCircle(O, R * 0.42, n / 2), showN ? "n＝" + n + "°" : "");
    labN.setAttribute("opacity", showN ? "1" : "0");
    var hp = CI.pt(B);
    handle.setAttribute("cx", hp[0]);
    handle.setAttribute("cy", hp[1]);

    var kl = Math.round(n * r / 180);
    var lTxt = piStr(kl);
    $("arcRange").value = String(n);
    $("arcVal").textContent = n + "°";
    $("kN").textContent = n + "°";
    $("kL").textContent = lTxt;

    if (n === 0) {
      $("arcReadout").innerHTML = "<b>n＝0°：扇形退化成一条半径。</b><small>没有弧，l＝0；把滑杆往右拖，弧就出现了。</small>";
    } else if (n === 360) {
      $("arcReadout").innerHTML = "<b>n＝360°：弧就是整个圆，l＝12π。</b><small>l＝2πr＝2π×6＝12π，与 l＝360π×6/180＝12π 一致。</small>";
    } else {
      $("arcReadout").innerHTML = "<b>n＝" + n + "° 时，弧长 l＝" + lTxt + "。</b><small>l＝nπr/180＝" + n + "π×6/180＝" + lTxt + "；n 越大，弧 AB 越长。</small>";
    }
  }

  var active = false;
  handle.addEventListener("pointerdown", function (ev) {
    active = true;
    if (ev.preventDefault) ev.preventDefault();
  });
  svg.addEventListener("pointermove", function (ev) {
    if (!active) return;
    var p = C6.pt(svg, ev);
    var q = [p.x, p.y];
    if (CI.dist(q, O) < 12) return;
    draw(CI.snapDeg(CI.angle(O, q), 30));
  });
  window.addEventListener("pointerup", function () { active = false; });
  window.addEventListener("pointercancel", function () { active = false; });
  $("arcRange").addEventListener("input", function () { draw(parseInt(this.value, 10)); });
  draw(60);
})();

(function () {
  "use strict";
  var $ = C6.$;
  var svg = $("sectorStage");
  if (!svg) return;
  var O = [340, 240], R = 150, r = 6;
  CI.circle(svg, O, R, "cir");
  var sector = C6.svg("path", { d: "", class: "sector" }, svg);
  var sectorFull = CI.circle(svg, O, R, "sector");
  sectorFull.setAttribute("opacity", "0");
  var arc = C6.svg("path", { d: "", class: "arc-hot" }, svg);
  var arcFull = CI.circle(svg, O, R, "arc-hot");
  arcFull.setAttribute("opacity", "0");
  var lineB = CI.line(svg, O, CI.onCircle(O, R, 60), "radius");
  var dotB = CI.dot(svg, CI.onCircle(O, R, 60), "cdot", 6);
  CI.label(svg, [O[0] + R + 18, O[1] - 8], "A", "clabel", "start");
  var labB = CI.label(svg, CI.onCircle(O, R + 22, 60), "B", "clabel", "middle");
  var labN = CI.label(svg, CI.onCircle(O, R * 0.42, 30), "n＝60°", "clabel--sm", "middle");
  var labS = CI.label(svg, CI.onCircle(O, R * 0.62, 30), "S＝6π", "clabel--sm", "middle");
  CI.dot(svg, O, "cdot", 6);
  CI.label(svg, [O[0] - 12, O[1] + 20], "O", "clabel", "end");

  function piStr(k) {
    if (k === 0) return "0";
    if (k === 1) return "π";
    return k + "π";
  }

  function draw(n) {
    n = CI.clamp(Math.round(n / 30) * 30, 0, 360);
    var B = CI.onCircle(O, R, n);
    var showB = n > 0 && n < 360;
    if (n >= 360) {
      sector.setAttribute("opacity", "0");
      sectorFull.setAttribute("opacity", "1");
      arc.setAttribute("d", "");
      arcFull.setAttribute("opacity", "1");
    } else if (n <= 0) {
      sector.setAttribute("opacity", "0");
      sectorFull.setAttribute("opacity", "0");
      arc.setAttribute("d", "");
      arc.setAttribute("opacity", "1");
      arcFull.setAttribute("opacity", "0");
    } else {
      sector.setAttribute("opacity", "1");
      sector.setAttribute("d", CI.sectorPath(O, R, 0, n));
      sectorFull.setAttribute("opacity", "0");
      arc.setAttribute("opacity", "1");
      arc.setAttribute("d", CI.arcPath(O, R, 0, n));
      arcFull.setAttribute("opacity", "0");
    }
    CI.setLine(lineB, O, B);
    CI.setDot(dotB, B);
    CI.setLabel(labB, CI.onCircle(O, R + 22, n));
    lineB.setAttribute("opacity", showB ? "1" : "0");
    dotB.setAttribute("opacity", showB ? "1" : "0");
    labB.setAttribute("opacity", showB ? "1" : "0");
    var showN = n > 0;
    CI.setLabel(labN, CI.onCircle(O, R * 0.42, n / 2), showN ? "n＝" + n + "°" : "");
    labN.setAttribute("opacity", showN ? "1" : "0");
    CI.setLabel(labS, CI.onCircle(O, R * 0.62, n / 2), showN ? "S＝" + piStr(Math.round(n * r * r / 360)) : "");
    labS.setAttribute("opacity", showN ? "1" : "0");

    var kl = Math.round(n * r / 180);
    var ks = Math.round(n * r * r / 360);
    $("sectorRange").value = String(n);
    $("sectorVal").textContent = n + "°";
    $("kN2").textContent = n + "°";
    $("kL2").textContent = piStr(kl);
    $("kS2").textContent = piStr(ks);

    if (n === 0) {
      $("sectorReadout").innerHTML = "<b>n＝0°：扇形退化成一条半径。</b><small>没有面积，S＝0；把滑杆往右拖，扇形就出现了。</small>";
    } else if (n === 360) {
      $("sectorReadout").innerHTML = "<b>n＝360°：扇形就是整个圆，S＝36π。</b><small>S＝360π×36/360＝36π；又 l＝12π，S＝lr/2＝12π×6/2＝36π。</small>";
    } else {
      $("sectorReadout").innerHTML = "<b>n＝" + n + "° 时，扇形面积 S＝" + piStr(ks) + "。</b><small>S＝nπr²/360＝" + n + "π×36/360＝" + piStr(ks) + "；又 l＝" + piStr(kl) + "，S＝lr/2＝" + piStr(kl) + "×6/2＝" + piStr(ks) + "。</small>";
    }
  }

  $("sectorRange").addEventListener("input", function () { draw(parseInt(this.value, 10)); });
  draw(60);
})();

(function () {
  "use strict";
  var $ = C6.$;
  var svg = $("exampleStage");
  if (!svg) return;
  var O = [340, 240], R = 150, n = 120;
  var A = CI.onCircle(O, R, 0), B = CI.onCircle(O, R, n);
  CI.circle(svg, O, R, "cir");
  C6.svg("path", { d: CI.sectorPath(O, R, 0, n), class: "sector" }, svg);
  C6.svg("path", { d: CI.arcPath(O, R, 0, n), class: "arc-hot" }, svg);
  CI.line(svg, O, A, "radius");
  CI.line(svg, O, B, "radius");
  CI.dot(svg, A, "cdot", 6);
  CI.dot(svg, B, "cdot", 6);
  CI.label(svg, [A[0] + 18, A[1] - 8], "A", "clabel", "start");
  CI.label(svg, [B[0] - 12, B[1] - 8], "B", "clabel", "end");
  CI.dot(svg, O, "cdot", 6);
  CI.label(svg, [O[0] - 12, O[1] + 20], "O", "clabel", "end");
  CI.label(svg, [O[0] + R * 0.5, O[1] - 8], "r＝6", "clabel--sm", "middle");
  CI.label(svg, CI.onCircle(O, R * 0.42, 60), "n＝120°", "clabel--sm", "middle");
  CI.label(svg, CI.onCircle(O, R * 0.66, 60), "S＝12π", "clabel--sm", "middle");

  var steps = document.querySelectorAll("#exSteps > span");
  var stage = 0, MAX = 4;
  function drawSteps() {
    Q.reveal(steps, stage);
    if (stage === 0) {
      $("exReadout").innerHTML = "<b>先把已知条件写清楚：r＝6，n＝120°。</b><small>点「下一步」，先求弧长，再求面积。</small>";
    } else if (stage === 1) {
      $("exReadout").innerHTML = "<b>弧长：l＝nπr/180＝120π×6/180＝4π。</b><small>注意 180 不能丢；单位是长度单位。</small>";
    } else if (stage === 2) {
      $("exReadout").innerHTML = "<b>面积：S＝nπr²/360＝120π×36/360＝12π。</b><small>n/360 表示扇形占整个圆的比例；单位是面积单位。</small>";
    } else if (stage === 3) {
      $("exReadout").innerHTML = "<b>另一种算法：S＝lr/2＝4π×6/2＝12π。</b><small>已知弧长和半径时，用 S＝lr/2 更快。</small>";
    } else {
      $("exReadout").innerHTML = "<b>两条路都得到 12π，答案一致。</b><small>答：弧长 l＝4π，扇形面积 S＝12π。</small>";
    }
    $("exCount").textContent = "第 " + stage + " / 4 步";
    $("exNext").disabled = stage >= MAX;
  }
  $("exNext").addEventListener("click", function () { if (stage < MAX) stage += 1; drawSteps(); });
  $("exReset").addEventListener("click", function () { stage = 0; drawSteps(); });
  drawSteps();
})();
"""

MIS = mis_block([
    ("弧长公式漏除以 180", "l＝nπr/180 中的 <b>180</b> 不能丢；n 是圆心角的度数。漏掉 180，结果会大 180 倍。"),
    ("扇形面积漏乘 n/360", "S＝nπr²/360 表示整个圆面积的 <b>n/360</b>；漏掉 n/360，就等于把扇形当成了整圆。"),
    ("把直径当半径", "题目给的是直径时，要先除以 2 得到半径 r；公式中的 r 始终是半径。"),
    ("弧长与面积单位混淆", "弧长 l 是<b>长度</b>，单位是 cm、m 等；面积 S 是<b>面积</b>，单位是 cm²、m² 等，不能混写。"),
])

SECTIONS = SECTIONS.replace("__MIS__", MIS).replace("__QUIZ__", quiz_block(_QUIZ))
