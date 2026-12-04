# -*- coding: utf-8 -*-
"""27.1.2 旋转的性质与作图：三条性质、旋转作图三步、正方形旋转证明链。"""

from _base import quiz_block, mis_block
from _func import FUNC_CSS, FUNC_JS
from _eq25 import EQ_CSS, EQ_JS
from _rot import ROT_CSS, ROT_JS

TITLE = "旋转的性质与作图"
SUBTITLE = "对应点到旋转中心距离相等，对应点与中心连线的夹角等于旋转角，旋转前后图形全等。"
GOAL = "先用一个 90° 旋转逐条验证三条性质，再按「找关键点、截等长、顺次连接」完成旋转作图，最后用正方形旋转证明等腰直角三角形。对应课本 p63–64。"

EXTRA_CSS = FUNC_CSS + EQ_CSS + ROT_CSS

_QUIZ = [
    {
        "stem": "旋转前后两个图形一定（　）",
        "opts": [("全等", True), ("相似但不全等", False), ("面积变大", False), ("形状改变", False)],
        "fb": "旋转只改变图形的位置，不改变形状和大小，所以旋转前后的图形全等。",
    },
    {
        "stem": "旋转作图的第一步是（　）",
        "opts": [("找图形的关键点", True), ("直接连接对应点", False), ("先画旋转角", False), ("先量图形面积", False)],
        "fb": "旋转作图先找关键点，再分别作出各关键点的对应点，最后顺次连接。",
    },
    {
        "stem": "把 △ABC 绕点 O 旋转 90° 得 △A′B′C′，已知 OA＝5，则 OA′＝（　）",
        "opts": [("5", True), ("10", False), ("25", False), ("无法确定", False)],
        "fb": "对应点到旋转中心的距离相等，所以 OA′＝OA＝5。",
    },
    {
        "stem": "正方形 ABCD 中，把 △ABE 绕 A 逆时针旋转 90° 得 △ADF，则△AEF 是（　）",
        "opts": [("等腰直角三角形", True), ("等边三角形", False), ("一般直角三角形", False), ("钝角三角形", False)],
        "fb": "旋转 90° 得 AE＝AF，∠EAF＝90°，所以△AEF 是等腰直角三角形。",
    },
    {
        "stem": "在上一题中，∠AEF 的度数是（　）",
        "opts": [("45°", True), ("30°", False), ("60°", False), ("90°", False)],
        "fb": "△AEF 是等腰直角三角形，直角在 A，所以两个锐角都是 45°，∠AEF＝45°。",
    },
]

SECTION_01 = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>三条性质：逐条验证</h2></div>
    <p class="sec-sub">点「下一步」，依次看距离、夹角、全等三条性质。</p>
    <div class="card">
      <div class="rot-stage"><svg id="propStage" viewBox="0 0 680 500" role="img" aria-label="旋转的三条性质"></svg></div>
      <div class="qsteps" id="propSteps">
        <span><em>性质一</em>对应点到旋转中心的距离相等：<b>OA＝OA′，OB＝OB′，OC＝OC′</b>。</span>
        <span><em>性质二</em>对应点与旋转中心连线的夹角等于旋转角：<b>∠AOA′＝∠BOB′＝∠COC′＝90°</b>。</span>
        <span><em>性质三</em>旋转前后的图形<b>全等</b>，对应线段相等、对应角相等。</span>
        <span><em>连起来</em>先定中心与角度，再由距离和夹角确定每个对应点，旋转后的图形就唯一确定了。</span>
      </div>
      <div class="readout" id="propReadout"></div>
      <div class="step-tools">
        <button class="btn btn--primary" type="button" id="propNext">下一步</button>
        <button class="btn" type="button" id="propReset">重来</button>
        <span class="step-count" id="propCount">第 0 / 4 步</span>
      </div>
      <p class="domain-note"><b>依据：</b>三条性质都来自「旋转是绕定点、按定角、保距的变换」。</p>
    </div>
  </section>
"""

SECTION_02 = r"""
  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>旋转作图：三步定图形</h2></div>
    <p class="sec-sub">点「下一步」，按「找关键点 → 截等长 → 顺次连接」作出旋转后的三角形。</p>
    <div class="card">
      <div class="rot-stage"><svg id="drawStage" viewBox="0 0 680 480" role="img" aria-label="旋转作图三步"></svg></div>
      <div class="qsteps" id="drawSteps">
        <span><em>找点</em>先找原图形的关键点 <b>A、B、C</b>，并确定旋转中心 O 与旋转角 90°。</span>
        <span><em>截等长</em>连接 OA，把 OA 绕 O 逆时针转 90°，在射线上截取 <b>OA′＝OA</b>，得到 A′。</span>
        <span><em>同理</em>用同样的方法作出 <b>B′、C′</b>；每个对应点到 O 的距离都等于原来的距离。</span>
        <span><em>连接</em>顺次连接 <b>A′B′C′</b>，就得到旋转后的三角形。</span>
      </div>
      <div class="readout" id="drawReadout"></div>
      <div class="step-tools">
        <button class="btn btn--primary" type="button" id="drawNext">下一步</button>
        <button class="btn" type="button" id="drawReset">重来</button>
        <span class="step-count" id="drawCount">第 0 / 4 步</span>
      </div>
      <p class="domain-note"><b>关键：</b>对应点必须在「以 O 为圆心、OA 为半径」的圆上，并且夹角等于旋转角。</p>
    </div>
  </section>
"""

SECTION_03 = r"""
  <section id="s03">
    <div class="sec-head"><span class="sec-no">03</span><h2>正方形旋转：证明链怎样写</h2></div>
    <p class="sec-sub">正方形 ABCD 中，E 在 BC 上，将 △ABE 绕 A 逆时针旋转 90° 得 △ADF；点「下一步」看完整证明。</p>
    <div class="card">
      <div class="rot-stage"><svg id="sqStage" viewBox="0 0 680 480" role="img" aria-label="正方形中三角形旋转 90 度"></svg></div>
      <div class="qsteps" id="sqSteps">
        <span><em>旋转</em>把 △ABE 绕点 A 逆时针旋转 90°：<b>AB→AD，AE→AF，BE→DF</b>。</span>
        <span><em>得相等</em>旋转前后图形全等，所以 <b>AE＝AF，BE＝DF</b>；又 AB＝AD＝4，BE＝DF＝1。</span>
        <span><em>看夹角</em>旋转角是 90°，所以 <b>∠EAF＝90°</b>；又 AE＝AF，所以△AEF 是等腰直角三角形。</span>
        <span><em>写结论</em>等腰直角三角形的两个锐角都是 45°，所以 <b>∠AEF＝45°</b>，且 BE＝DF。</span>
      </div>
      <div class="readout" id="sqReadout"></div>
      <div class="step-tools">
        <button class="btn btn--primary" type="button" id="sqNext">下一步</button>
        <button class="btn" type="button" id="sqReset">重来</button>
        <span class="step-count" id="sqCount">第 0 / 4 步</span>
      </div>
      <p class="domain-note"><b>写法：</b>先写「由旋转得」，再写相等的线段与角，最后下结论；每一步都要有依据。</p>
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
      旋转的三条性质：<b>对应点到旋转中心距离相等</b>；<b>对应点与中心连线的夹角等于旋转角</b>；<b>旋转前后图形全等</b>。作图按「找关键点、截等长、顺次连接」三步走。
      <p class="transfer"><b>最容易丢分：</b>作图不截等长；方向画反；把旋转画成轴对称；综合题中忘记用旋转得到相等线段。</p>
      <div class="exam">
        <b>长春落点：</b>吉林、长春近五年常在网格作图与解答题中考查旋转作图、旋转性质；综合题常用「旋转 90°」构造全等或等腰直角三角形。2022 年吉林卷出现线段绕点旋转的探究题，证明链要写清「由旋转得」。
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
  <h2>教师模式 · 27.1.2 旋转的性质与作图</h2>
  <p>2024 人教版九上第二十七章 27.1（p63–64）。核对日期 2026-12-04。</p>

  <h3>本节目标</h3>
  <p>掌握旋转的三条性质；会按步骤作出简单图形旋转后的图形；能用旋转性质完成正方形中的证明。</p>

  <h3>3 分钟开场</h3>
  <p>先让学生在方格纸上把点 A 绕 O 逆时针转 90°，再问「A′ 到 O 的距离变了吗、∠AOA′ 是多少」。由学生的操作结果总结三条性质，再进入作图。</p>

  <h3>板书提纲</h3>
  <ol>
    <li>性质一：OA＝OA′，OB＝OB′，OC＝OC′。</li>
    <li>性质二：∠AOA′＝∠BOB′＝旋转角。</li>
    <li>性质三：旋转前后图形全等。</li>
    <li>作图：找关键点 → 截等长 → 顺次连接。</li>
    <li>正方形旋转 90°：AE＝AF，∠EAF＝90°，△AEF 等腰直角。</li>
  </ol>

  <h3>最容易错的地方</h3>
  <p>作图时只连对应点、不截等长，是本节最大问题。屏幕上把「连 OA、转 90°、截 OA′＝OA」拆成可见的步骤，并用正方形例子示范证明链的写法。</p>

  <h3>易错点</h3>
  <ol>
    <li>对应点没有截等长。</li>
    <li>旋转方向画反。</li>
    <li>把旋转后的图形画成轴对称图形。</li>
    <li>综合题中忘记写「由旋转得 AE＝AF」。</li>
  </ol>

  <h3>与中考的衔接</h3>
  <p>吉林、长春卷常在网格作图与解答题中考查旋转作图、旋转性质；综合题常用旋转 90° 构造全等或等腰直角三角形。要求学生写证明时先交代旋转，再写相等的线段与角。</p>

  <h3>课后 1 题</h3>
  <p>正方形 ABCD 边长 4，E 在 BC 上，BE＝1，将 △ABE 绕 A 逆时针旋转 90° 得 △ADF。求 DF 与∠AEF。答：DF＝1，∠AEF＝45°。</p>

  <h3>离线使用</h3>
  <p>本页单文件，无网络请求；手机竖屏可用，投影模式在右上角，按 T 开教师模式。</p>
"""

SCRIPT = FUNC_JS + EQ_JS + ROT_JS + r"""
(function () {
  "use strict";
  var $ = C6.$;
  var svg = $("propStage");
  if (!svg) return;
  var O = [220, 300], A = [420, 300], B = [420, 200], C = [300, 180];
  function gp(p) { return R.rotScreen(p, O, 90); }
  var gRays = C6.svg("g", { class: "rfade", opacity: "0" }, svg);
  R.seg(gRays, O, A, "rguide");
  R.seg(gRays, O, gp(A), "rguide");
  R.seg(gRays, O, B, "rguide");
  R.seg(gRays, O, gp(B), "rguide");
  R.seg(gRays, O, C, "rguide");
  R.seg(gRays, O, gp(C), "rguide");
  var gArc = C6.svg("g", { class: "rfade", opacity: "0" }, svg);
  C6.svg("path", { d: R.arcPath(O, 76, 0, 90), class: "rarc" }, gArc);
  R.label(gArc, [O[0] + 86, O[1] - 48], "90°", "rlabel--sm", "start");
  var gGhost = C6.svg("g", { class: "rfade", opacity: "1" }, svg);
  var ghostPoly = R.polyEl(gGhost, [gp(A), gp(B), gp(C)], "rpoly rpoly--ghost");
  R.label(gGhost, [gp(A)[0] + 10, gp(A)[1] - 8], "A′", "rlabel", "start");
  R.label(gGhost, [gp(B)[0] + 10, gp(B)[1] - 8], "B′", "rlabel", "start");
  R.label(gGhost, [gp(C)[0] - 8, gp(C)[1] - 10], "C′", "rlabel", "end");
  var poly = R.polyEl(svg, [A, B, C], "rpoly");
  R.label(svg, [A[0] + 12, A[1] + 18], "A", "rlabel", "start");
  R.label(svg, [B[0] + 12, B[1] - 8], "B", "rlabel", "start");
  R.label(svg, [C[0] - 8, C[1] - 10], "C", "rlabel", "end");
  R.dot(svg, O, "rcenter", 6);
  R.label(svg, [O[0] - 12, O[1] + 20], "O", "rlabel", "end");

  var steps = document.querySelectorAll("#propSteps > span");
  var stage = 0, MAX = 4;
  function draw() {
    Q.reveal(steps, stage);
    gRays.setAttribute("opacity", stage >= 1 ? "1" : "0");
    gArc.setAttribute("opacity", stage >= 2 ? "1" : "0");
    poly.setAttribute("class", stage >= 3 ? "rpoly rpoly--hot" : "rpoly");
    ghostPoly.setAttribute("class", stage >= 3 ? "rpoly rpoly--ghost rpoly--hot" : "rpoly rpoly--ghost");
    if (stage === 0) {
      $("propReadout").innerHTML = "<b>先看一组对应点 A、A′。</b><small>点「下一步」，依次核对距离、夹角、全等。</small>";
    } else if (stage === 1) {
      $("propReadout").innerHTML = "<b>性质一：OA＝OA′，OB＝OB′，OC＝OC′。</b><small>对应点都落在以 O 为圆心的圆上。</small>";
    } else if (stage === 2) {
      $("propReadout").innerHTML = "<b>性质二：∠AOA′＝∠BOB′＝∠COC′＝90°。</b><small>每一对对应点与 O 连线的夹角都等于旋转角。</small>";
    } else if (stage === 3) {
      $("propReadout").innerHTML = "<b>性质三：△ABC≌△A′B′C′。</b><small>旋转不改变形状和大小，对应线段、对应角都相等。</small>";
    } else {
      $("propReadout").innerHTML = "<b>三条性质合起来：保距、定角、全等。</b><small>先定中心与旋转角，再由距离和夹角确定每个对应点。</small>";
    }
    $("propCount").textContent = "第 " + stage + " / 4 步";
    $("propNext").disabled = stage >= MAX;
  }
  $("propNext").addEventListener("click", function () { if (stage < MAX) stage += 1; draw(); });
  $("propReset").addEventListener("click", function () { stage = 0; draw(); });
  draw();
})();

(function () {
  "use strict";
  var $ = C6.$;
  var svg = $("drawStage");
  if (!svg) return;
  var o = { x0: 340, y0: 240, ux: 50, uy: 45, xmin: -5, xmax: 5, ymin: -4, ymax: 4, labelStepX: 1, labelStepY: 1 };
  var pl = F.plane(svg, o);
  var O = [0, 0], A = [3, 0], B = [3, 2], C = [1, 3];
  function s(p) { return [pl.px(p[0]), pl.py(p[1])]; }
  function rot(p) { return R.rotMath(p, O, 90); }
  var ghost = R.polyEl(pl.g, [s(rot(A)), s(rot(B)), s(rot(C))], "rpoly rpoly--ghost");
  ghost.setAttribute("opacity", "0");
  var gA = C6.svg("g", { class: "rfade", opacity: "0" }, pl.g);
  R.seg(gA, s(O), s(A), "rguide");
  R.seg(gA, s(O), s(rot(A)), "rguide");
  R.dot(gA, s(rot(A)), "rcenter", 5);
  R.label(gA, [s(rot(A))[0] + 12, s(rot(A))[1] - 8], "A′", "rlabel", "start");
  var gB = C6.svg("g", { class: "rfade", opacity: "0" }, pl.g);
  R.seg(gB, s(O), s(B), "rguide");
  R.seg(gB, s(O), s(rot(B)), "rguide");
  R.dot(gB, s(rot(B)), "rcenter", 5);
  R.label(gB, [s(rot(B))[0] - 8, s(rot(B))[1] - 10], "B′", "rlabel", "end");
  var gC = C6.svg("g", { class: "rfade", opacity: "0" }, pl.g);
  R.seg(gC, s(O), s(C), "rguide");
  R.seg(gC, s(O), s(rot(C)), "rguide");
  R.dot(gC, s(rot(C)), "rcenter", 5);
  R.label(gC, [s(rot(C))[0] - 8, s(rot(C))[1] + 20], "C′", "rlabel", "end");
  R.polyEl(pl.g, [s(A), s(B), s(C)], "rpoly");
  R.label(pl.g, [s(A)[0] + 12, s(A)[1] + 18], "A", "rlabel", "start");
  R.label(pl.g, [s(B)[0] + 12, s(B)[1] - 8], "B", "rlabel", "start");
  R.label(pl.g, [s(C)[0] - 8, s(C)[1] - 10], "C", "rlabel", "end");
  R.dot(pl.g, s(O), "rcenter", 6);
  R.label(pl.g, [s(O)[0] - 12, s(O)[1] + 20], "O", "rlabel", "end");

  var steps = document.querySelectorAll("#drawSteps > span");
  var stage = 0, MAX = 4;
  function draw() {
    Q.reveal(steps, stage);
    gA.setAttribute("opacity", stage >= 2 ? "1" : "0");
    gB.setAttribute("opacity", stage >= 3 ? "1" : "0");
    gC.setAttribute("opacity", stage >= 3 ? "1" : "0");
    ghost.setAttribute("opacity", stage >= 4 ? "1" : "0");
    if (stage === 0) {
      $("drawReadout").innerHTML = "<b>先找关键点 A、B、C，并确定 O 与 90°。</b><small>点「下一步」，逐点作对应点。</small>";
    } else if (stage === 1) {
      $("drawReadout").innerHTML = "<b>连接 OA，准备把 OA 绕 O 逆时针转 90°。</b><small>旋转角是 90°，OA′ 与 OA 的夹角就是 90°。</small>";
    } else if (stage === 2) {
      $("drawReadout").innerHTML = "<b>在射线上截取 OA′＝OA，得到 A′。</b><small>OA′ 必须和 OA 一样长，不能只画方向。</small>";
    } else if (stage === 3) {
      $("drawReadout").innerHTML = "<b>同理作出 B′、C′。</b><small>每个对应点到 O 的距离都等于原来的距离。</small>";
    } else {
      $("drawReadout").innerHTML = "<b>顺次连接 A′B′C′，得到旋转后的三角形。</b><small>△A′B′C′ 与 △ABC 全等。</small>";
    }
    $("drawCount").textContent = "第 " + stage + " / 4 步";
    $("drawNext").disabled = stage >= MAX;
  }
  $("drawNext").addEventListener("click", function () { if (stage < MAX) stage += 1; draw(); });
  $("drawReset").addEventListener("click", function () { stage = 0; draw(); });
  draw();
})();

(function () {
  "use strict";
  var $ = C6.$;
  var svg = $("sqStage");
  if (!svg) return;
  var A = [300, 390], B = [580, 390], C = [580, 110], D = [300, 110];
  var E = [580, 320], F = [230, 110];
  var sq = R.polyEl(svg, [A, B, C, D], "rpoly");
  var triABE = R.polyEl(svg, [A, B, E], "rpoly rpoly--soft");
  var gRot = C6.svg("g", { class: "rfade", opacity: "0" }, svg);
  var triADF = R.polyEl(gRot, [A, D, F], "rpoly rpoly--ghost");
  R.seg(gRot, A, E, "rguide");
  R.seg(gRot, A, F, "rguide");
  R.seg(gRot, E, F, "rguide");
  var gIso = C6.svg("g", { class: "rfade", opacity: "0" }, svg);
  var triAEF = R.polyEl(gIso, [A, E, F], "rpoly rpoly--hot");
  C6.svg("path", { d: R.arcPath(A, 46, R.angle(A, E), R.angle(A, F)), class: "rarc" }, gIso);
  R.label(gIso, [A[0] + 34, A[1] - 42], "90°", "rlabel--sm", "start");
  var gConc = C6.svg("g", { class: "rfade", opacity: "0" }, svg);
  C6.svg("path", { d: R.arcPath(E, 42, R.angle(E, A), R.angle(E, F)), class: "rarc" }, gConc);
  R.label(gConc, [E[0] - 54, E[1] + 34], "45°", "rlabel--sm", "end");
  R.label(svg, [A[0] - 12, A[1] + 20], "A", "rlabel", "end");
  R.label(svg, [B[0] + 10, B[1] + 20], "B", "rlabel", "start");
  R.label(svg, [C[0] + 10, C[1] - 8], "C", "rlabel", "start");
  R.label(svg, [D[0] - 12, D[1] - 8], "D", "rlabel", "end");
  R.label(svg, [E[0] + 12, E[1] + 6], "E", "rlabel", "start");
  R.label(svg, [F[0] - 10, F[1] - 8], "F", "rlabel", "end");
  R.dot(svg, E, "rcenter", 5);
  R.dot(svg, F, "rcenter", 5);
  R.label(svg, [(A[0] + B[0]) / 2, A[1] + 18], "4", "rlabel--sm", "middle");
  R.label(svg, [(B[0] + E[0]) / 2 + 12, (B[1] + E[1]) / 2], "1", "rlabel--sm", "start");
  R.label(svg, [(D[0] + F[0]) / 2, D[1] + 24], "1", "rlabel--sm", "middle");

  var steps = document.querySelectorAll("#sqSteps > span");
  var stage = 0, MAX = 4;
  function draw() {
    Q.reveal(steps, stage);
    gRot.setAttribute("opacity", stage >= 1 ? "1" : "0");
    gIso.setAttribute("opacity", stage >= 3 ? "1" : "0");
    gConc.setAttribute("opacity", stage >= 4 ? "1" : "0");
    triABE.setAttribute("class", stage >= 3 ? "rpoly rpoly--soft rpoly--hot" : "rpoly rpoly--soft");
    if (stage === 0) {
      $("sqReadout").innerHTML = "<b>正方形 ABCD 中，E 在 BC 上，BE＝1，AB＝4。</b><small>把 △ABE 绕 A 逆时针旋转 90°，点「下一步」。</small>";
    } else if (stage === 1) {
      $("sqReadout").innerHTML = "<b>旋转后 B→D，E→F，所以 △ABE≌△ADF。</b><small>AB＝AD＝4，AE＝AF，BE＝DF＝1。</small>";
    } else if (stage === 2) {
      $("sqReadout").innerHTML = "<b>AE＝AF，且旋转角∠EAF＝90°。</b><small>两边相等、夹角是直角，可以判定等腰直角三角形。</small>";
    } else if (stage === 3) {
      $("sqReadout").innerHTML = "<b>所以△AEF 是等腰直角三角形。</b><small>直角在 A，两个锐角相等。</small>";
    } else {
      $("sqReadout").innerHTML = "<b>∠AEF＝∠AFE＝45°，且 BE＝DF＝1。</b><small>这就是旋转在正方形综合题中的典型用法。</small>";
    }
    $("sqCount").textContent = "第 " + stage + " / 4 步";
    $("sqNext").disabled = stage >= MAX;
  }
  $("sqNext").addEventListener("click", function () { if (stage < MAX) stage += 1; draw(); });
  $("sqReset").addEventListener("click", function () { stage = 0; draw(); });
  draw();
})();
"""

MIS = mis_block([
    ("作图不截等长", "对应点必须在「以 O 为圆心、OA 为半径」的圆上；只画方向、不截长度，作出的图形会变形。"),
    ("旋转方向画反", "先把旋转方向写清楚，再转射线；逆时针与顺时针的对应点关于 O 对称，位置完全不同。"),
    ("把旋转画成轴对称", "轴对称是沿直线翻折，旋转是绕点转动；旋转后的图形不一定与原来成轴对称。"),
    ("综合题忘记用旋转", "看到「旋转 90°」要立刻写「由旋转得对应线段相等、旋转角相等」，这是后续证明全等或等腰的关键依据。"),
])

SECTIONS = SECTIONS.replace("__MIS__", MIS).replace("__QUIZ__", quiz_block(_QUIZ))
