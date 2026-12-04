# -*- coding: utf-8 -*-
"""29.2 切线长定理、三角形内切圆、内心：PA＝PB、r＝2S/C、内外心对比。"""

from _base import quiz_block, mis_block
from _func import FUNC_CSS, FUNC_JS
from _eq25 import EQ_CSS, EQ_JS
from _circ import CIR_CSS, CIR_JS

TITLE = "切线长定理、三角形内切圆、内心"
SUBTITLE = "从圆外一点引两条切线，切线长相等，圆心与这点的连线平分两切线的夹角；内切圆半径 r＝2S/C。"
GOAL = "先在真圆上把切线长定理拆成四步证完，再用 6-8-10 直角三角形推出内切圆半径 r＝2，最后把内切圆与外接圆的圆心、确定方法和半径放在一起对比。对应课本 p99–102。"

EXTRA_CSS = FUNC_CSS + EQ_CSS + CIR_CSS

_QUIZ = [
    {
        "stem": "PA、PB 分别切圆 O 于 A、B，PA＝4，则 PB＝（　）",
        "opts": [("4", True), ("2", False), ("8", False), ("无法确定", False)],
        "fb": "切线长定理：从圆外一点引圆的两条切线，切线长相等，所以 PB＝PA＝4。",
    },
    {
        "stem": "三边为 6、8、10 的直角三角形，它的内切圆半径是（　）",
        "opts": [("2", True), ("3", False), ("4", False), ("5", False)],
        "fb": "面积 S＝6×8÷2＝24，周长 C＝6＋8＋10＝24，r＝2S÷C＝48÷24＝2。",
    },
    {
        "stem": "三边为 6、8、10 的直角三角形，它的外接圆半径是（　）",
        "opts": [("5", True), ("2", False), ("4", False), ("10", False)],
        "fb": "直角三角形外接圆的圆心是斜边中点，半径等于斜边的一半：R＝10÷2＝5。",
    },
    {
        "stem": "一个三角形的面积为 24，周长为 24，则它的内切圆半径是（　）",
        "opts": [("2", True), ("1", False), ("4", False), ("6", False)],
        "fb": "由 S＝C×r÷2 得 r＝2S÷C＝2×24÷24＝2；公式是先乘 2 再除以周长，不是 r＝S÷C。",
    },
    {
        "stem": "关于三角形的内心，下列说法正确的是（　）",
        "opts": [("内心是三条角平分线的交点，到三边距离相等", True),
                 ("内心是三条高的交点", False),
                 ("内心到三个顶点的距离相等", False),
                 ("直角三角形的内心在斜边中点", False)],
        "fb": "内心是三条角平分线的交点，到三边距离相等；到三个顶点距离相等的是外心。",
    },
]

SECTION_01 = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>切线长定理：两条切线一样长</h2></div>
    <p class="sec-sub">点「下一步」，先看两条切线，再连半径、证全等，最后得 PA＝PB。</p>
    <div class="card">
      <div class="cir-stage"><svg id="tanStage" viewBox="0 0 680 480" role="img" aria-label="圆 O 外一点 P 引两条切线 PA、PB"></svg></div>
      <div class="qsteps" id="tanSteps">
        <span><em>两条切线</em>P 在圆外，PA、PB 分别切圆 O 于 A、B，A、B 是切点，PA、PB 叫切线长。</span>
        <span><em>连半径</em>连接 OA、OB，由切线的性质得 <b>OA⊥PA，OB⊥PB</b>，△OAP 与 △OBP 都是直角三角形。</span>
        <span><em>证全等</em>OA＝OB（同圆半径），OP 是公共斜边，所以 <b>Rt△OAP≌Rt△OBP（HL）</b>。</span>
        <span><em>得结论</em>全等三角形对应边、对应角相等，所以 <b>PA＝PB</b>，∠APO＝∠BPO，即 <b>PO 平分∠APB</b>。</span>
      </div>
      <div class="readout" id="tanReadout"></div>
      <div class="step-tools">
        <button class="btn btn--primary" type="button" id="tanNext">下一步</button>
        <button class="btn" type="button" id="tanReset">重来</button>
        <span class="step-count" id="tanCount">第 0 / 4 步</span>
      </div>
      <p class="cnote"><b>记：</b>切线是直线，切线长是线段 PA 的长度；定理有两层结论，别只记 PA＝PB 而漏掉 PO 平分∠APB。</p>
    </div>
  </section>
"""

SECTION_02 = r"""
  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>内切圆半径与面积：r＝2S/C</h2></div>
    <p class="sec-sub">6-8-10 直角三角形，面积 24、周长 24，点「下一步」推出内切圆半径 r＝2。</p>
    <div class="card">
      <div class="cir-stage"><svg id="inStage" viewBox="0 0 680 480" role="img" aria-label="6-8-10 直角三角形的内切圆、内心与切点"></svg></div>
      <div class="ckeyrow">
        <div class="ckey"><small>面积 S</small><b>24</b></div>
        <div class="ckey"><small>周长 C</small><b>24</b></div>
        <div class="ckey" id="keyInR"><small>内切圆半径 r</small><b>2</b></div>
        <div class="ckey"><small>关系</small><b>r＝2S/C</b></div>
      </div>
      <div class="qsteps" id="inSteps">
        <span><em>分割</em>连接 IA、IB、IC，把三角形分成 △IAB、△IBC、△ICA 三块：S＝S△IAB＋S△IBC＋S△ICA。</span>
        <span><em>找高</em>内心 I 到三边的距离都等于 r，所以每块都以一条边为底，高都是 r，面积＝底×r÷2。</span>
        <span><em>合并</em>S＝(AB＋BC＋CA)×r÷2＝C×r÷2，即 <b>S＝Cr÷2</b>。</span>
        <span><em>求 r</em>r＝2S÷C＝2×24÷24＝<b>2</b>。</span>
      </div>
      <div class="readout" id="inReadout"></div>
      <div class="step-tools">
        <button class="btn btn--primary" type="button" id="inNext">下一步</button>
        <button class="btn" type="button" id="inReset">重来</button>
        <span class="step-count" id="inCount">第 0 / 4 步</span>
      </div>
      <p class="cnote"><b>注意：</b>面积记作 S，周长记作 C；公式是 r＝2S/C，不是 r＝S/C。图中三块小三角形的面积分别是 8、10、6，合起来正好 24。</p>
    </div>
  </section>
"""

SECTION_03 = r"""
  <section id="s03">
    <div class="sec-head"><span class="sec-no">03</span><h2>内切圆与外接圆：同一三角形的两个圆</h2></div>
    <p class="sec-sub">还是 6-8-10 三角形，切换观察内切圆 r＝2 与外接圆 R＝5，再看两个圆心的位置。</p>
    <div class="card">
      <div class="cir-stage"><svg id="cmpStage" viewBox="0 0 680 520" role="img" aria-label="6-8-10 三角形的内切圆与外接圆对比"></svg></div>
      <div class="qpick" id="cmpPick">
        <button type="button" data-mode="both" class="is-on">两个都看</button>
        <button type="button" data-mode="in">只看内切圆</button>
        <button type="button" data-mode="out">只看外接圆</button>
      </div>
      <table class="ccompare">
        <tr><th>对比项</th><th>内切圆</th><th>外接圆</th></tr>
        <tr><td>圆心</td><td><b>内心 I</b></td><td><b>外心 M</b></td></tr>
        <tr><td>怎样确定</td><td>三条角平分线的交点</td><td>三边垂直平分线的交点</td></tr>
        <tr><td>位置</td><td>三角形内部</td><td>斜边中点（直角三角形）</td></tr>
        <tr><td>半径</td><td>r＝2</td><td>R＝5</td></tr>
        <tr><td>与图形的关系</td><td>与三边都相切</td><td>过三个顶点</td></tr>
      </table>
      <div class="readout" id="cmpReadout"></div>
      <p class="cnote"><b>区分：</b>内心到三边距离相等，外心到三顶点距离相等；直角三角形外心就在斜边中点，不在三角形内部。</p>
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
      从圆外一点引圆的两条切线，<b>切线长相等</b>，圆心与这一点的连线<b>平分两切线的夹角</b>。内心是三条角平分线的交点，到三边距离相等；内切圆半径由面积法得到：<b>S＝Cr÷2，r＝2S÷C</b>。直角三角形外心在斜边中点，外接圆半径 R 等于斜边的一半。
      <p class="transfer"><b>最容易丢分：</b>把 r 记成 S/C；把内心与外心混淆；把切线长当成切线；只记 PA＝PB 而漏掉 PO 平分角。</p>
      <div class="exam">
        <b>长春落点：</b>吉林、长春近五年常在选择题、填空题中考查切线长与三角形内切圆半径，也常与勾股定理、面积法结合。看到「内切圆半径」先想 r＝2S/C；看到「外接圆半径」先找斜边中点。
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
  <h2>教师模式 · 29.2 切线长定理、三角形内切圆、内心</h2>
  <p>2024 人教版九上第二十九章 29.2（p99–102）。核对日期 2026-12-04。</p>

  <h3>本节目标</h3>
  <p>理解切线长定理的两层结论，会用 HL 证明 PA＝PB；掌握内切圆半径与面积、周长的关系 r＝2S/C；分清内心与外心。</p>

  <h3>3 分钟开场</h3>
  <p>在圆外取一点 P，过 P 作两条切线 PA、PB。先让学生猜 PA 与 PB 谁长，再连 OA、OB，用「切线垂直于过切点的半径」得到两个直角三角形，引导用 HL 证明全等。</p>

  <h3>板书提纲</h3>
  <ol>
    <li>切线长：经过圆外一点作圆的切线，这点与切点之间的线段长。</li>
    <li>切线长定理：PA＝PB，PO 平分∠APB。</li>
    <li>面积法：S＝S△IAB＋S△IBC＋S△ICA＝Cr÷2，所以 r＝2S÷C。</li>
    <li>内心：三条角平分线交点，在三角形内部，到三边距离相等。</li>
    <li>外心：三边垂直平分线交点；直角三角形外心是斜边中点。</li>
  </ol>

  <h3>最容易错的地方</h3>
  <p>学生常把 r＝2S/C 记成 r＝S/C，也常把内心与外心混为一谈。屏幕上先分割三角形、逐块写面积，再在同一三角形上同时画出内切圆与外接圆，让两个圆心「看得见」。</p>

  <h3>易错点</h3>
  <ol>
    <li>把 r 记成 S/C，漏乘 2。</li>
    <li>内心与外心混淆：一个到三边等距，一个到三顶点等距。</li>
    <li>把切线长当成切线：切线是直线，切线长是线段长度。</li>
    <li>漏掉 PO 平分∠APB 这一层结论。</li>
  </ol>

  <h3>与中考的衔接</h3>
  <p>吉林、长春近五年常在选择题、填空题中考查切线长与内切圆半径，也会与勾股定理、面积法结合。6-8-10 直角三角形是常见背景：内切圆半径 2，外接圆半径 5，两个结果要能快速说出。</p>

  <h3>课后 1 题</h3>
  <p>直角三角形两直角边为 6、8，求内切圆半径与外接圆半径。答：斜边为 10，面积 24，周长 24，r＝2S÷C＝2；外接圆半径 R＝10÷2＝5。</p>

  <h3>离线使用</h3>
  <p>本页单文件，无网络请求；手机竖屏可用，投影模式在右上角，按 T 开教师模式。</p>
"""

SCRIPT = FUNC_JS + EQ_JS + CIR_JS + r"""
(function () {
  "use strict";
  var $ = C6.$;
  var svg = $("tanStage");
  if (!svg) return;
  var O = [250, 240], r = 120;
  CI.circle(svg, O, r, "cir");
  var P = [450, 240], A = [322, 144], B = [322, 336];

  CI.dot(svg, P, "cdot", 7);
  CI.label(svg, [462, 258], "P", "clabel", "start");

  var g1 = C6.svg("g", { class: "cfade", opacity: "0" }, svg);
  CI.line(g1, P, A, "tangent");
  CI.line(g1, P, B, "tangent");
  CI.dot(g1, A, "cdot", 6);
  CI.dot(g1, B, "cdot", 6);
  CI.label(g1, [332, 134], "A", "clabel", "start");
  CI.label(g1, [332, 354], "B", "clabel", "start");
  CI.label(g1, [392, 178], "PA＝4", "clabel", "start");
  CI.label(g1, [392, 302], "PB＝4", "clabel", "start");

  var g2 = C6.svg("g", { class: "cfade", opacity: "0" }, svg);
  CI.line(g2, O, A, "radius");
  CI.line(g2, O, B, "radius");
  CI.rightAngle(g2, A, CI.angle(A, O), CI.angle(A, P), 13);
  CI.rightAngle(g2, B, CI.angle(B, O), CI.angle(B, P), 13);
  CI.label(g2, [282, 178], "OA＝3", "clabel", "end");
  CI.label(g2, [282, 310], "OB＝3", "clabel", "end");

  var g3 = C6.svg("g", { class: "cfade", opacity: "0" }, svg);
  CI.line(g3, O, P, "diameter");
  CI.label(g3, [350, 262], "OP＝5", "clabel", "middle");

  var g4 = C6.svg("g", { class: "cfade", opacity: "0" }, svg);
  /* 角弧以 P 为圆心，起止角直接取 PA、PO、PB 三条射线的方向角，避免写死 90°。 */
  var angPA = CI.angle(P, A), angPO = CI.angle(P, O), angPB = CI.angle(P, B);
  C6.svg("path", { d: CI.arcPath(P, 46, angPA, angPO), class: "arc-soft" }, g4);
  C6.svg("path", { d: CI.arcPath(P, 46, angPO, angPB), class: "arc-soft" }, g4);
  CI.label(g4, [462, 302], "∠APO＝∠BPO", "clabel--sm", "start");

  CI.dot(svg, O, "cdot", 6);
  CI.label(svg, [238, 260], "O", "clabel", "end");

  var steps = document.querySelectorAll("#tanSteps > span");
  var stage = 0, MAX = 4;
  function draw() {
    Q.reveal(steps, stage);
    g1.setAttribute("opacity", stage >= 1 ? "1" : "0");
    g2.setAttribute("opacity", stage >= 2 ? "1" : "0");
    g3.setAttribute("opacity", stage >= 3 ? "1" : "0");
    g4.setAttribute("opacity", stage >= 4 ? "1" : "0");
    if (stage === 0) {
      $("tanReadout").innerHTML = "<b>P 是圆外一点，PA、PB 是两条切线。</b><small>点「下一步」，依次连半径、证全等、得结论。</small>";
    } else if (stage === 1) {
      $("tanReadout").innerHTML = "<b>PA、PB 分别切圆 O 于 A、B。</b><small>A、B 是切点；切线长就是线段 PA、PB 的长度。</small>";
    } else if (stage === 2) {
      $("tanReadout").innerHTML = "<b>连半径 OA、OB：OA⊥PA，OB⊥PB。</b><small>依据：切线垂直于过切点的半径。</small>";
    } else if (stage === 3) {
      $("tanReadout").innerHTML = "<b>OA＝OB，OP 是公共斜边。</b><small>所以 Rt△OAP≌Rt△OBP（HL）。</small>";
    } else {
      $("tanReadout").innerHTML = "<b>PA＝PB，∠APO＝∠BPO。</b><small>切线长定理：从圆外一点引圆的两条切线，切线长相等，圆心与这一点的连线平分两切线的夹角。</small>";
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
  var svg = $("inStage");
  if (!svg) return;
  var A = [110, 410], B = [590, 410], C = [110, 50];
  var I = [230, 290], r = 120;
  var D = [230, 410], E = [110, 290], F = [302, 194];

  CI.line(svg, A, B, "chord");
  CI.line(svg, B, C, "chord");
  CI.line(svg, C, A, "chord");
  CI.rightAngle(svg, A, 0, 90, 14);
  CI.circle(svg, I, r, "cir");
  CI.label(svg, [350, 438], "8", "clabel", "middle");
  CI.label(svg, [84, 236], "6", "clabel", "end");
  CI.label(svg, [364, 214], "10", "clabel", "start");

  var g1 = C6.svg("g", { class: "cfade", opacity: "0" }, svg);
  CI.line(g1, I, A, "cdash");
  CI.line(g1, I, B, "cdash");
  CI.line(g1, I, C, "cdash");

  var g2 = C6.svg("g", { class: "cfade", opacity: "0" }, svg);
  CI.line(g2, I, D, "radius");
  CI.line(g2, I, E, "radius");
  CI.line(g2, I, F, "radius");
  CI.rightAngle(g2, D, CI.angle(D, I), CI.angle(D, A), 10);
  CI.rightAngle(g2, E, CI.angle(E, I), CI.angle(E, C), 10);
  CI.rightAngle(g2, F, CI.angle(F, I), CI.angle(F, B), 10);
  CI.dot(g2, D, "cdot", 5);
  CI.dot(g2, E, "cdot", 5);
  CI.dot(g2, F, "cdot", 5);

  var g3 = C6.svg("g", { class: "cfade", opacity: "0" }, svg);
  CI.label(g3, [310, 372], "S＝8", "clabel--sm", "middle");
  CI.label(g3, [332, 250], "S＝10", "clabel--sm", "middle");
  CI.label(g3, [160, 258], "S＝6", "clabel--sm", "middle");

  CI.dot(svg, I, "cdot", 6);
  CI.label(svg, [228, 314], "I", "clabel", "end");

  var steps = document.querySelectorAll("#inSteps > span");
  var stage = 0, MAX = 4;
  function draw() {
    Q.reveal(steps, stage);
    g1.setAttribute("opacity", stage >= 1 ? "1" : "0");
    g2.setAttribute("opacity", stage >= 2 ? "1" : "0");
    g3.setAttribute("opacity", stage >= 3 ? "1" : "0");
    $("keyInR").classList.toggle("is-hit", stage >= 4);
    if (stage === 0) {
      $("inReadout").innerHTML = "<b>三边 6、8、10，面积 24，周长 24。</b><small>点「下一步」，把三角形分成三块来求内切圆半径。</small>";
    } else if (stage === 1) {
      $("inReadout").innerHTML = "<b>连 IA、IB、IC，三角形被分成三块。</b><small>S＝S△IAB＋S△IBC＋S△ICA。</small>";
    } else if (stage === 2) {
      $("inReadout").innerHTML = "<b>内心到三边的距离都等于 r。</b><small>所以每块都以一条边为底、高都是 r：面积＝底×r÷2。</small>";
    } else if (stage === 3) {
      $("inReadout").innerHTML = "<b>S＝(6＋8＋10)×2÷2＝24。</b><small>三边之和就是周长 C＝24，所以 S＝C×r÷2。</small>";
    } else {
      $("inReadout").innerHTML = "<b>r＝2S÷C＝2×24÷24＝2。</b><small>内切圆半径是 2；先乘 2，再除以周长，顺序不要弄反。</small>";
    }
    $("inCount").textContent = "第 " + stage + " / 4 步";
    $("inNext").disabled = stage >= MAX;
  }
  $("inNext").addEventListener("click", function () { if (stage < MAX) stage += 1; draw(); });
  $("inReset").addEventListener("click", function () { stage = 0; draw(); });
  draw();
})();

(function () {
  "use strict";
  var $ = C6.$;
  var svg = $("cmpStage");
  if (!svg) return;
  var A = [160, 420], B = [480, 420], C = [160, 180];
  var I = [240, 340], rIn = 80;
  var M = [320, 300], Rc = 200;
  var D = [240, 420], E = [160, 340], F = [288, 276];

  CI.line(svg, A, B, "chord");
  CI.line(svg, B, C, "chord");
  CI.line(svg, C, A, "chord");
  CI.rightAngle(svg, A, 0, 90, 12);
  CI.label(svg, [148, 440], "A", "clabel", "end");
  CI.label(svg, [492, 438], "B", "clabel", "start");
  CI.label(svg, [148, 166], "C", "clabel", "end");
  CI.label(svg, [320, 442], "8", "clabel", "middle");
  CI.label(svg, [136, 300], "6", "clabel", "end");
  CI.label(svg, [342, 286], "10", "clabel", "start");

  var gOut = C6.svg("g", { class: "cfade", opacity: "1" }, svg);
  CI.circle(gOut, M, Rc, "cir--ghost");
  CI.dot(gOut, M, "cdot", 6);
  CI.label(gOut, [338, 330], "M", "clabel", "start");
  CI.label(gOut, [413, 342], "R＝5", "clabel", "start");

  var gIn = C6.svg("g", { class: "cfade", opacity: "1" }, svg);
  CI.circle(gIn, I, rIn, "cir");
  CI.line(gIn, I, D, "radius");
  CI.line(gIn, I, E, "radius");
  CI.line(gIn, I, F, "radius");
  CI.rightAngle(gIn, D, CI.angle(D, I), CI.angle(D, A), 9);
  CI.rightAngle(gIn, E, CI.angle(E, I), CI.angle(E, C), 9);
  CI.rightAngle(gIn, F, CI.angle(F, I), CI.angle(F, B), 9);
  CI.dot(gIn, D, "cdot", 4);
  CI.dot(gIn, E, "cdot", 4);
  CI.dot(gIn, F, "cdot", 4);
  CI.dot(gIn, I, "cdot", 6);
  CI.label(gIn, [226, 356], "I", "clabel", "end");
  CI.label(gIn, [256, 372], "r＝2", "clabel", "start");

  var box = $("cmpPick");
  var info = {
    both: "<b>同一三角形：内切圆 r＝2，外接圆 R＝5。</b><small>内心 I 在三角形内部，外心 M 是斜边 BC 的中点。</small>",
    in: "<b>内切圆：圆心 I，半径 r＝2。</b><small>I 是三条角平分线的交点，到三边距离相等，所以圆与三边都相切。</small>",
    out: "<b>外接圆：圆心 M，半径 R＝5。</b><small>M 是三边垂直平分线的交点；直角三角形斜边中点就是外心，MA＝MB＝MC＝5。</small>"
  };
  function setMode(key) {
    Q.setPick(box, "data-mode", key);
    gIn.setAttribute("opacity", key === "out" ? "0.18" : "1");
    gOut.setAttribute("opacity", key === "in" ? "0.18" : "1");
    $("cmpReadout").innerHTML = info[key];
  }
  box.querySelectorAll("button").forEach(function (b) {
    b.addEventListener("click", function () { setMode(b.getAttribute("data-mode")); });
  });
  setMode("both");
})();
"""

MIS = mis_block([
    ("把 r 记成 S/C", "由 S＝Cr÷2 变形得 <b>r＝2S/C</b>，分子要先乘 2。6-8-10 三角形中 S＝24、C＝24，r＝2，不是 1。"),
    ("内心与外心混淆", "内心是三条<b>角平分线</b>的交点，到三边距离相等，在三角形内部；外心是三条<b>垂直平分线</b>的交点，到三顶点距离相等，直角三角形外心在斜边中点。"),
    ("把切线长当成切线", "切线是过圆外一点与圆相切的<b>直线</b>；切线长是这点与切点之间<b>线段</b>的长度，如 PA。两者不是一回事。"),
    ("漏掉 PO 平分角", "切线长定理有两层结论：<b>PA＝PB</b>，且 <b>PO 平分∠APB</b>。证明时由 Rt△OAP≌Rt△OBP 同时得到对应边相等和对应角相等。"),
])

SECTIONS = SECTIONS.replace("__MIS__", MIS).replace("__QUIZ__", quiz_block(_QUIZ))
