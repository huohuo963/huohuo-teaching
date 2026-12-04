# -*- coding: utf-8 -*-
"""29.1 直线和圆的位置关系、切线的判定与性质：d 与 r 比较，切线判定与性质。"""

from _base import quiz_block, mis_block
from _func import FUNC_CSS, FUNC_JS
from _eq25 import EQ_CSS, EQ_JS
from _circ import CIR_CSS, CIR_JS

TITLE = "直线和圆的位置关系"
SUBTITLE = "圆心到直线的距离 d 与半径 r 比较：d＜r 相交，d＝r 相切，d＞r 相离；切线垂直于过切点的半径。"
GOAL = "先用滑杆改变 d，观察直线与 ⊙O 的三种位置关系；再按「经过半径外端且垂直于半径」判定切线；最后比较「连半径证垂直」与「作垂直证半径」两种辅助线。对应课本 p94–98。"

EXTRA_CSS = FUNC_CSS + EQ_CSS + CIR_CSS

_QUIZ = [
    {
        "stem": "⊙O 的半径为 5，圆心 O 到直线 l 的距离 d＝4，则 l 与 ⊙O（　）",
        "opts": [("相交", True), ("相切", False), ("相离", False), ("无法确定", False)],
        "fb": "d＝4＜r＝5，直线与圆相交，有 2 个公共点。",
    },
    {
        "stem": "⊙O 的半径为 5，d＝5，则直线 l 与 ⊙O 的公共点个数是（　）",
        "opts": [("1 个", True), ("2 个", False), ("0 个", False), ("无法确定", False)],
        "fb": "d＝r＝5，直线与圆相切，只有 1 个公共点。",
    },
    {
        "stem": "⊙O 的半径为 5，d＝6，则 l 与 ⊙O（　）",
        "opts": [("相离", True), ("相交", False), ("相切", False), ("无法确定", False)],
        "fb": "d＝6＞r＝5，直线与圆相离，没有公共点。",
    },
    {
        "stem": "直线 l 经过半径 OA 的外端 A，且 OA⊥l，则 l 与 ⊙O（　）",
        "opts": [("相切", True), ("相交", False), ("相离", False), ("无法确定", False)],
        "fb": "经过半径外端且垂直于半径，满足切线判定，所以 l 是切线。",
    },
    {
        "stem": "PA 切 ⊙O 于 A，则下列结论正确的是（　）",
        "opts": [("OA⊥PA", True), ("OA∥PA", False), ("OA＝PA", False), ("PA 经过圆心", False)],
        "fb": "切线性质：圆的切线垂直于过切点的半径，所以 OA⊥PA。",
    },
]

SECTION_01 = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>滑杆改变 d：三种位置关系</h2></div>
    <p class="sec-sub">半径 r＝5 不变，拖动滑杆改变圆心 O 到直线 l 的距离 d，观察公共点个数。也可以拖动直线右端的控制点。</p>
    <div class="card">
      <div class="cir-stage"><svg id="posStage" viewBox="0 0 680 480" role="img" aria-label="圆心到直线的距离 d 与半径 r 比较"></svg></div>
      <div class="slider-row">
        <label for="posRange">距离 d</label>
        <input type="range" id="posRange" min="0" max="6" step="1" value="4">
        <span class="slider-val" id="posVal">d＝4</span>
      </div>
      <div class="ckeyrow">
        <div class="ckey"><small>距离 d</small><b id="kD">4</b></div>
        <div class="ckey"><small>半径 r</small><b id="kR5">5</b></div>
        <div class="ckey"><small>位置关系</small><b id="kPos">相交</b></div>
        <div class="ckey"><small>公共点</small><b id="kMeet">2 个</b></div>
      </div>
      <div class="cformula">d＜r ⇔ 相交　　d＝r ⇔ 相切　　d＞r ⇔ 相离<small>比较的是圆心到直线的距离 d 与半径 r，不是直径。</small></div>
      <div class="readout" id="posReadout"></div>
      <p class="cnote"><b>看：</b>直线从下往上移动时，d 越来越大；经过圆心时 d＝0，与圆相切时 d＝r，再往上就相离。</p>
    </div>
  </section>
"""

SECTION_02 = r"""
  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>切线判定：两个条件缺一不可</h2></div>
    <p class="sec-sub">点「下一步」，看直线 l 怎样由「经过半径外端」和「垂直于半径」被判定为切线。</p>
    <div class="card">
      <div class="cir-stage"><svg id="tanStage" viewBox="0 0 680 480" role="img" aria-label="经过半径外端且垂直于半径的直线是切线"></svg></div>
      <div class="qsteps" id="tanSteps">
        <span><em>条件一</em>直线 l 经过半径 OA 的外端 A。</span>
        <span><em>条件二</em>OA⊥l，图中用直角标记表示。</span>
        <span><em>结论</em>两个条件都满足，所以 l 是 ⊙O 的切线。</span>
        <span><em>关键</em>判定必须同时满足「经过半径外端」和「垂直于半径」，缺一不可。</span>
      </div>
      <div class="readout" id="tanReadout"></div>
      <div class="step-tools">
        <button class="btn btn--primary" type="button" id="tanNext">下一步</button>
        <button class="btn" type="button" id="tanReset">重来</button>
        <span class="step-count" id="tanCount">第 0 / 4 步</span>
      </div>
      <p class="cnote"><b>判定定理：</b>经过半径外端并且垂直于这条半径的直线是圆的切线。</p>
    </div>
  </section>
"""

SECTION_03 = r"""
  <section id="s03">
    <div class="sec-head"><span class="sec-no">03</span><h2>切线性质与两种辅助线</h2></div>
    <p class="sec-sub">切线 l 切 ⊙O 于 A，则 OA⊥l；证切线时，看点在不在圆上，选「连半径」或「作垂直」。</p>
    <div class="card">
      <div class="cir-stage"><svg id="propStage" viewBox="0 0 680 480" role="img" aria-label="切线垂直于过切点的半径"></svg></div>
      <div class="qsteps" id="propSteps">
        <span><em>性质</em>切线 l 切 ⊙O 于 A，则 OA⊥l；已知切线时，连半径直接得垂直。</span>
        <span><em>方法一 连半径，证垂直</em>直线经过圆上一点 A：连 OA，证 OA⊥l，由判定得 l 是切线。</span>
        <span><em>方法二 作垂直，证半径</em>不知道有没有公共点：过 O 作 OD⊥l 于 D，证 OD＝r，则 l 与 ⊙O 相切。</span>
        <span><em>对比</em>点在圆上连半径，点不在圆上作垂直；一个证垂直，一个证半径。</span>
      </div>
      <div class="readout" id="propReadout"></div>
      <div class="step-tools">
        <button class="btn btn--primary" type="button" id="propNext">下一步</button>
        <button class="btn" type="button" id="propReset">重来</button>
        <span class="step-count" id="propCount">第 0 / 4 步</span>
      </div>
      <table class="ccompare">
        <tr><th>思路</th><th>连半径，证垂直</th><th>作垂直，证半径</th></tr>
        <tr><td>适用</td><td>已知直线经过圆上一点 A</td><td>不知道直线与圆有没有公共点</td></tr>
        <tr><td>辅助线</td><td>连接 OA</td><td>过 O 作 OD⊥l 于 D</td></tr>
        <tr><td>要证</td><td><b>OA⊥l</b></td><td><b>OD＝r</b></td></tr>
        <tr><td>依据</td><td>切线判定：经过半径外端且垂直于半径</td><td>圆心到直线的距离等于半径，则相切</td></tr>
      </table>
      <p class="cnote"><b>记：</b>判定是「证切线」，性质是「已知切线」；判定与性质不能反用。</p>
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
      圆心到直线的距离 d 与半径 r 比较：<b>d＜r 相交</b>，<b>d＝r 相切</b>，<b>d＞r 相离</b>。切线判定：经过半径外端并且垂直于这条半径的直线是圆的切线；切线性质：圆的切线垂直于过切点的半径。
      <p class="transfer"><b>最容易丢分：</b>判定漏「经过半径外端」；判定与性质反用；连了半径不证垂直；把 d＝r 当成相交。</p>
      <div class="exam">
        <b>长春落点：</b>吉林、长春近五年常在选择、填空中判断直线与圆的位置关系，并在解答题中用切线判定与性质；判断位置先比 d 与 r，证切线先找「半径外端＋垂直」。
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
  <h2>教师模式 · 29.1 直线和圆的位置关系</h2>
  <p>2024 人教版九上第二十九章 29.1（p94–98）。核对日期 2026-12-04。</p>

  <h3>本节目标</h3>
  <p>会用圆心到直线的距离 d 与半径 r 比较判断相交、相切、相离；掌握切线判定定理与切线性质定理；能根据点在不在圆上选择「连半径证垂直」或「作垂直证半径」。</p>

  <h3>3 分钟开场</h3>
  <p>先拿一个圆片和一把直尺，把直尺从圆外慢慢移向圆心，让学生数公共点：0 个、1 个、2 个。再把「1 个」的时刻与 d＝r 对应起来。</p>

  <h3>板书提纲</h3>
  <ol>
    <li>位置关系：d＜r 相交，d＝r 相切，d＞r 相离。</li>
    <li>切线判定：经过半径外端并且垂直于这条半径的直线是切线。</li>
    <li>切线性质：切线垂直于过切点的半径。</li>
    <li>证切线：点在圆上连半径证垂直；点不在圆上作垂直证半径。</li>
  </ol>

  <h3>最容易错的地方</h3>
  <p>学生常把「d＝r」说成相交，也常只用「OA⊥l」就判定切线而漏掉「经过半径外端」。屏幕第一屏用 d＝4、5、6 三个整数位置把三种关系分开；第二屏把两个判定条件分步点亮。</p>

  <h3>易错点</h3>
  <ol>
    <li>切线判定漏「经过半径外端」。</li>
    <li>判定与性质反用。</li>
    <li>连了半径不证垂直。</li>
    <li>把 d＝r 当成相交。</li>
  </ol>

  <h3>与中考的衔接</h3>
  <p>吉林、长春近五年常在选择、填空中判断直线与圆的位置关系，并在解答题中用切线判定与性质；判断位置先比 d 与 r，证切线先找「半径外端＋垂直」。</p>

  <h3>课后 1 题</h3>
  <p>⊙O 的半径为 5，圆心 O 到直线 l 的距离 d＝5，直线 l 与 ⊙O 是什么关系？答：d＝r，相切，只有 1 个公共点。</p>

  <h3>离线使用</h3>
  <p>本页单文件，无网络请求；手机竖屏可用，投影模式在右上角，按 T 开教师模式。</p>
"""

SCRIPT = FUNC_JS + EQ_JS + CIR_JS + r"""
(function () {
  "use strict";
  var $ = C6.$;
  var svg = $("posStage");
  if (!svg) return;
  var O = [340, 240], R = 150, r = 5, U = 30;
  CI.circle(svg, O, R, "cir");
  var line = CI.line(svg, [70, 120], [610, 120], "secant");
  var dist = CI.line(svg, O, [O[0], 120], "cdash");
  var right = C6.svg("path", { d: "", class: "cright" }, svg);
  var meetA = CI.dot(svg, [250, 120], "cdot", 6);
  var meetB = CI.dot(svg, [430, 120], "cdot", 6);
  var labL = CI.label(svg, [604, 110], "l", "clabel", "end");
  var labD = CI.label(svg, [O[0] + 14, 184], "d＝4", "clabel--sm", "start");
  CI.dot(svg, O, "cdot", 6);
  CI.label(svg, [O[0] - 12, O[1] + 22], "O", "clabel", "end");
  var handle = CI.hit(svg, [560, 120], 1);

  function raPath(F, s) {
    var p0 = [F[0] + s, F[1]], p1 = [F[0] + s, F[1] - s], p2 = [F[0], F[1] - s];
    return "M" + CI.round(p0[0]) + " " + CI.round(p0[1])
      + " L" + CI.round(p1[0]) + " " + CI.round(p1[1])
      + " L" + CI.round(p2[0]) + " " + CI.round(p2[1]);
  }

  function draw(d) {
    d = CI.clamp(Math.round(d), 0, 6);
    var y = O[1] - d * U;
    var F = [O[0], y];
    CI.setLine(line, [70, y], [610, y]);
    line.setAttribute("class", d === r ? "tangent" : "secant");
    CI.setLine(dist, O, F);
    if (d === 0) {
      dist.setAttribute("opacity", "0");
      right.setAttribute("opacity", "0");
      labD.setAttribute("opacity", "0");
    } else {
      dist.setAttribute("opacity", "1");
      right.setAttribute("opacity", "1");
      right.setAttribute("d", raPath(F, 14));
      labD.setAttribute("opacity", "1");
      CI.setLabel(labD, [O[0] + 14, (O[1] + y) / 2 + 4], "d＝" + d);
    }
    var half = d < r ? Math.sqrt(R * R - (d * U) * (d * U)) : 0;
    if (d < r) {
      CI.setDot(meetA, [O[0] - half, y]);
      CI.setDot(meetB, [O[0] + half, y]);
      meetA.setAttribute("opacity", "1");
      meetB.setAttribute("opacity", "1");
    } else if (d === r) {
      CI.setDot(meetA, F);
      meetA.setAttribute("opacity", "1");
      meetB.setAttribute("opacity", "0");
    } else {
      meetA.setAttribute("opacity", "0");
      meetB.setAttribute("opacity", "0");
    }
    CI.setLabel(labL, [604, y - 10]);
    var hp = CI.pt([560, y]);
    handle.setAttribute("cx", hp[0]);
    handle.setAttribute("cy", hp[1]);

    var rel = d < r ? "相交" : (d === r ? "相切" : "相离");
    var cnt = d < r ? "2 个" : (d === r ? "1 个" : "0 个");
    var sym = d < r ? "＜" : (d === r ? "＝" : "＞");
    $("posRange").value = String(d);
    $("posVal").textContent = "d＝" + d;
    $("kD").textContent = String(d);
    $("kPos").textContent = rel;
    $("kMeet").textContent = cnt;
    var extra;
    if (d < r) {
      extra = "d 小于半径，直线穿过圆，有 2 个公共点。";
    } else if (d === r) {
      extra = "d 等于半径，直线与圆只有 1 个公共点，这个点就是切点。";
    } else {
      extra = "d 大于半径，直线在圆外，没有公共点。";
    }
    $("posReadout").innerHTML = "<b>d＝" + d + "，r＝5，d" + sym + "r，直线 l 与 ⊙O " + rel + "。</b><small>公共点有 " + cnt + "；" + extra + "</small>";
  }

  var active = false;
  handle.addEventListener("pointerdown", function (ev) {
    active = true;
    if (ev.preventDefault) ev.preventDefault();
  });
  svg.addEventListener("pointermove", function (ev) {
    if (!active) return;
    var p = C6.pt(svg, ev);
    draw((O[1] - p.y) / U);
  });
  window.addEventListener("pointerup", function () { active = false; });
  window.addEventListener("pointercancel", function () { active = false; });
  $("posRange").addEventListener("input", function () { draw(parseInt(this.value, 10)); });
  draw(4);
})();

(function () {
  "use strict";
  var $ = C6.$;
  var svg = $("tanStage");
  if (!svg) return;
  var O = [340, 280], R = 150, A = [340, 130];
  CI.circle(svg, O, R, "cir");
  var tanLine = CI.line(svg, [80, A[1]], [600, A[1]], "tangent");
  tanLine.setAttribute("opacity", "0");
  var radius = CI.line(svg, O, A, "radius");
  var right = CI.rightAngle(svg, A, 180, 270, 18, "cright");
  right.setAttribute("opacity", "0");
  CI.dot(svg, A, "cdot", 6);
  CI.label(svg, [A[0] + 14, A[1] - 8], "A", "clabel", "start");
  var labL = CI.label(svg, [606, A[1] - 12], "l", "clabel", "end");
  var labTan = CI.label(svg, [A[0] + 86, A[1] + 28], "l 是切线", "clabel--hot", "middle");
  labTan.setAttribute("opacity", "0");
  var labCon = CI.label(svg, [O[0], 458], "经过半径外端 ＋ 垂直于半径", "clabel--sm", "middle");
  labCon.setAttribute("opacity", "0");
  CI.dot(svg, O, "cdot", 6);
  CI.label(svg, [O[0] - 12, O[1] + 22], "O", "clabel", "end");

  var steps = document.querySelectorAll("#tanSteps > span");
  var stage = 0, MAX = 4;
  function draw() {
    Q.reveal(steps, stage);
    tanLine.setAttribute("opacity", stage >= 1 ? "1" : "0");
    labL.setAttribute("opacity", stage >= 1 ? "1" : "0");
    right.setAttribute("opacity", stage >= 2 ? "1" : "0");
    labTan.setAttribute("opacity", stage >= 3 ? "1" : "0");
    labCon.setAttribute("opacity", stage >= 4 ? "1" : "0");
    if (stage === 0) {
      $("tanReadout").innerHTML = "<b>先看圆 O、圆上一点 A 和半径 OA。</b><small>点「下一步」，让直线 l 经过 A，再加垂直条件。</small>";
    } else if (stage === 1) {
      $("tanReadout").innerHTML = "<b>条件一：直线 l 经过半径 OA 的外端 A。</b><small>「外端」就是半径与圆的交点 A，不是圆心 O，也不是圆内一点。</small>";
    } else if (stage === 2) {
      $("tanReadout").innerHTML = "<b>条件二：OA⊥l。</b><small>直角标记说明半径 OA 与直线 l 垂直。</small>";
    } else if (stage === 3) {
      $("tanReadout").innerHTML = "<b>两个条件都满足，所以 l 是 ⊙O 的切线。</b><small>判定定理：经过半径外端并且垂直于这条半径的直线是圆的切线。</small>";
    } else {
      $("tanReadout").innerHTML = "<b>判定必须同时满足两个条件。</b><small>只经过 A 不垂直，或只垂直不经过 A，都不能判定为切线。</small>";
    }
    $("tanCount").textContent = "第 " + stage + " / 4 步";
    $("tanNext").disabled = stage >= MAX;
  }
  $("tanNext").addEventListener("click", function () { if (stage < MAX) stage += 1; draw(); });
  $("tanReset").addEventListener("click", function () { stage = 0; draw(); });
  draw();
})();

(function () {
  "use strict";
  var $ = C6.$;
  var svg = $("propStage");
  if (!svg) return;
  var O = [340, 260], R = 145, A = [340, 115];
  CI.circle(svg, O, R, "cir");
  CI.line(svg, [70, A[1]], [610, A[1]], "tangent");
  CI.line(svg, O, A, "radius");
  CI.rightAngle(svg, A, 180, 270, 18, "cright");
  CI.dot(svg, A, "cdot", 6);
  CI.label(svg, [A[0] + 14, A[1] - 8], "A", "clabel", "start");
  CI.label(svg, [O[0] - 12, O[1] + 22], "O", "clabel", "end");
  CI.label(svg, [606, A[1] - 12], "l", "clabel", "end");
  CI.label(svg, [A[0] + 34, A[1] + 58], "OA⊥l", "clabel--sm", "start");

  var steps = document.querySelectorAll("#propSteps > span");
  var stage = 0, MAX = 4;
  function draw() {
    Q.reveal(steps, stage);
    if (stage === 0) {
      $("propReadout").innerHTML = "<b>切线 l 切 ⊙O 于 A，连半径 OA。</b><small>点「下一步」，看切线性质，再比较两种证切线的辅助线。</small>";
    } else if (stage === 1) {
      $("propReadout").innerHTML = "<b>性质：切线 l 切 ⊙O 于 A，则 OA⊥l。</b><small>已知切线时，连半径立刻得到垂直，这是「性质」的用法。</small>";
    } else if (stage === 2) {
      $("propReadout").innerHTML = "<b>方法一「连半径，证垂直」。</b><small>直线经过圆上点 A 时，连 OA，再证 OA⊥l，由切线判定得 l 是切线。</small>";
    } else if (stage === 3) {
      $("propReadout").innerHTML = "<b>方法二「作垂直，证半径」。</b><small>不确定有没有公共点时，过 O 作 OD⊥l 于 D，证 OD＝r，则 l 与 ⊙O 相切。</small>";
    } else {
      $("propReadout").innerHTML = "<b>对比：点在圆上连半径，点不在圆上作垂直。</b><small>一个证「垂直」，一个证「半径」；判定与性质不要反用。</small>";
    }
    $("propCount").textContent = "第 " + stage + " / 4 步";
    $("propNext").disabled = stage >= MAX;
  }
  $("propNext").addEventListener("click", function () { if (stage < MAX) stage += 1; draw(); });
  $("propReset").addEventListener("click", function () { stage = 0; draw(); });
  draw();
})();
"""

MIS = mis_block([
    ("切线判定漏「经过半径外端」", "只有 OA⊥l 还不够；直线还必须<b>经过半径的外端 A</b>，也就是经过圆上的点，才能判定为切线。"),
    ("判定与性质反用", "<b>判定</b>是由「垂直」推出「切线」，用来证切线；<b>性质</b>是由「切线」推出「垂直」，已知切线时用。"),
    ("连半径不证垂直", "连了半径 OA 只是作出了辅助线，还要证明 <b>OA⊥l</b>，才能用判定定理下结论。"),
    ("把 d＝r 当成相交", "d＝r 时直线与圆只有<b>一个</b>公共点，是<b>相切</b>；相交对应的是 d＜r。"),
])

SECTIONS = SECTIONS.replace("__MIS__", MIS).replace("__QUIZ__", quiz_block(_QUIZ))
