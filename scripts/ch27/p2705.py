# -*- coding: utf-8 -*-
"""27.2.3 关于原点对称的点的坐标：90°/180° 推导、三种对称对比、含参应用。"""

from _base import quiz_block, mis_block
from _func import FUNC_CSS, FUNC_JS
from _eq25 import EQ_CSS, EQ_JS
from _rot import ROT_CSS, ROT_JS

TITLE = "关于原点对称的点的坐标"
SUBTITLE = "绕原点旋转 180°：P(x,y)→P′(−x,−y)；逆时针旋转 90°：P(x,y)→P′(−y,x)。"
GOAL = "先拖动点 P 分别推导绕原点逆时针 90° 与 180° 的坐标变化，再对比关于 x 轴、y 轴、原点的三种对称，最后解决含参问题。对应课本 p71。"

EXTRA_CSS = FUNC_CSS + EQ_CSS + ROT_CSS

_QUIZ = [
    {
        "stem": "点 P(3,−2) 关于原点对称的点的坐标是（　）",
        "opts": [("(−3,2)", True), ("(3,2)", False), ("(−3,−2)", False), ("(2,−3)", False)],
        "fb": "关于原点对称，横、纵坐标都变号：P(3,−2) → P′(−3,2)。",
    },
    {
        "stem": "点 P(−1,4) 关于 x 轴对称的点的坐标是（　）",
        "opts": [("(−1,−4)", True), ("(1,4)", False), ("(1,−4)", False), ("(−4,1)", False)],
        "fb": "关于 x 轴对称，横坐标不变，纵坐标变号：P(−1,4) → (−1,−4)。",
    },
    {
        "stem": "点 P(2,5) 关于 y 轴对称的点的坐标是（　）",
        "opts": [("(−2,5)", True), ("(2,−5)", False), ("(−2,−5)", False), ("(5,2)", False)],
        "fb": "关于 y 轴对称，纵坐标不变，横坐标变号：P(2,5) → (−2,5)。",
    },
    {
        "stem": "若点 A(a,3) 与点 B(4,b) 关于原点对称，则 a、b 的值是（　）",
        "opts": [("a＝−4，b＝−3", True), ("a＝4，b＝3", False), ("a＝−4，b＝3", False), ("a＝4，b＝−3", False)],
        "fb": "关于原点对称，横、纵坐标都互为相反数：a＝−4，b＝−3。",
    },
    {
        "stem": "点 P(2,1) 绕原点逆时针旋转 90° 后的坐标是（　）",
        "opts": [("(−1,2)", True), ("(1,−2)", False), ("(−2,1)", False), ("(2,−1)", False)],
        "fb": "逆时针旋转 90°：P(x,y)→P′(−y,x)。P(2,1) → P′(−1,2)。",
    },
]

SECTION_01 = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>拖动点 P，推导 90° 与 180° 的坐标</h2></div>
    <p class="sec-sub">直接拖动点 P；切换「旋转 180°」与「逆时针 90°」，观察 P′ 的坐标怎样由 P 的坐标得到。</p>
    <div class="card">
      <div class="rot-stage"><svg id="coordStage" viewBox="0 0 680 480" role="img" aria-label="点 P 绕原点旋转 180 度或逆时针 90 度"></svg></div>
      <div class="qpick" id="rotPick">
        <button type="button" data-mode="r180" class="is-on">旋转 180°</button>
        <button type="button" data-mode="r90">逆时针 90°</button>
      </div>
      <div class="rot-keyrow">
        <div class="rot-key" id="keyP"><small>点 P</small><b>(3,2)</b></div>
        <div class="rot-key" id="keyP2"><small>点 P′</small><b>(−3,−2)</b></div>
        <div class="rot-key" id="keyOP"><small>OP 与 OP′</small><b>相等</b></div>
        <div class="rot-key" id="keyMid"><small>位置关系</small><b>P、O、P′ 共线</b></div>
      </div>
      <div class="readout" id="coordReadout"></div>
      <p class="domain-note"><b>推导：</b>逆时针 90° 时，P(x,y)→P′(−y,x)；旋转 180° 时，P(x,y)→P′(−x,−y)。先看坐标，再记规律。</p>
    </div>
  </section>
"""

SECTION_02 = r"""
  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>三种对称对比：x 轴、y 轴、原点</h2></div>
    <p class="sec-sub">点按钮切换对称方式，观察点 P(3,2) 的对称点落在哪里。</p>
    <div class="card">
      <div class="rot-stage"><svg id="axisStage" viewBox="0 0 680 480" role="img" aria-label="点 P 关于 x 轴、y 轴、原点对称"></svg></div>
      <div class="qpick" id="axisPick">
        <button type="button" data-mode="x" class="is-on">关于 x 轴对称</button>
        <button type="button" data-mode="y">关于 y 轴对称</button>
        <button type="button" data-mode="o">关于原点对称</button>
      </div>
      <table class="rot-compare">
        <tr><th>对称方式</th><th>坐标变化</th><th>记忆</th></tr>
        <tr id="rowX"><td>关于 x 轴</td><td>(x,−y)</td><td>横不变，纵变号</td></tr>
        <tr id="rowY"><td>关于 y 轴</td><td>(−x,y)</td><td>纵不变，横变号</td></tr>
        <tr id="rowO"><td>关于原点</td><td>(−x,−y)</td><td>横、纵都变号</td></tr>
      </table>
      <div class="readout" id="axisReadout"></div>
      <p class="domain-note"><b>区分：</b>关于原点对称是「都变号」；关于 x 轴只变 y，关于 y 轴只变 x。</p>
    </div>
  </section>
"""

SECTION_03 = r"""
  <section id="s03">
    <div class="sec-head"><span class="sec-no">03</span><h2>含参应用：求 a、b</h2></div>
    <p class="sec-sub">已知 A(a,3) 与 B(4,b) 关于原点对称，点「下一步」逐步求值。</p>
    <div class="card">
      <div class="eq-main">A(a,3) 与 B(4,b) 关于原点对称<small>横、纵坐标都互为相反数</small></div>
      <div class="qsteps" id="paramSteps">
        <span><em>横坐标</em>关于原点对称，横坐标互为相反数：<b>a＝−4</b>。</span>
        <span><em>纵坐标</em>纵坐标也互为相反数：<b>b＝−3</b>。</span>
        <span><em>写点</em>所以 <b>A(−4,3)，B(4,−3)</b>。</span>
        <span><em>检验</em>A、B 的横、纵坐标都互为相反数，且 O 是 AB 的中点，确实关于原点对称。</span>
      </div>
      <div class="readout" id="paramReadout"></div>
      <div class="step-tools">
        <button class="btn btn--primary" type="button" id="paramNext">下一步</button>
        <button class="btn" type="button" id="paramReset">重来</button>
        <span class="step-count" id="paramCount">第 0 / 4 步</span>
      </div>
      <p class="domain-note"><b>提醒：</b>含参题先写「横、纵坐标分别互为相反数」，再列式，不要只改一个符号。</p>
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
      绕原点旋转 <b>180°</b>：P(x,y)→P′(−x,−y)；绕原点<b>逆时针旋转 90°</b>：P(x,y)→P′(−y,x)。关于 x 轴对称是 <b>(x,−y)</b>；关于 y 轴对称是 <b>(−x,y)</b>。关于原点对称就是绕原点旋转 180°。
      <p class="transfer"><b>最容易丢分：</b>只变一个坐标；把 90° 与 180° 的坐标规律混用；把关于原点、x 轴、y 轴三种对称混淆；含参时符号写错。</p>
      <div class="exam">
        <b>长春落点：</b>吉林、长春近五年常在选择题、填空题中考查关于原点对称的坐标，也会与中心对称、网格作图结合。记法是「原点对称都变号，x 轴对称只变 y，y 轴对称只变 x」；90° 旋转则用「横纵互换、符号看方向」。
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
  <h2>教师模式 · 27.2.3 关于原点对称的点的坐标</h2>
  <p>2024 人教版九上第二十七章 27.2.3（p71）。核对日期 2026-12-04。</p>

  <h3>本节目标</h3>
  <p>理解绕原点旋转 180° 与逆时针旋转 90° 的坐标变化，能区分关于 x 轴、y 轴、原点对称的坐标规律，会解决含参问题。</p>

  <h3>3 分钟开场</h3>
  <p>先在坐标系中标出 P(3,2)，再把它绕原点逆时针旋转 90°，让学生读出 P′(−2,3)；再旋转 180° 得 P′(−3,−2)。由两个具体点归纳 90° 与 180° 的坐标规律，不直接背结论。</p>

  <h3>板书提纲</h3>
  <ol>
    <li>逆时针 90°：P(x,y)→P′(−y,x)。</li>
    <li>旋转 180°：P(x,y)→P′(−x,−y)。</li>
    <li>关于 x 轴：(x,−y)，横不变，纵变号。</li>
    <li>关于 y 轴：(−x,y)，纵不变，横变号。</li>
    <li>含参：横、纵坐标分别互为相反数，列式求解。</li>
  </ol>

  <h3>最容易错的地方</h3>
  <p>学生常把 90° 与 180° 的坐标规律混用，或只改一个坐标。屏幕上用同一个点 P(3,2) 切换 90° 与 180°，再用三种对称按钮对比，先看变化再记规律。</p>

  <h3>易错点</h3>
  <ol>
    <li>90° 旋转时横纵没有互换。</li>
    <li>关于原点对称只变一个坐标。</li>
    <li>与关于 x 轴、y 轴对称混淆。</li>
    <li>含参时符号写错。</li>
  </ol>

  <h3>与中考的衔接</h3>
  <p>吉林、长春卷常在选择题、填空题中考查关于原点对称的坐标，也会与中心对称、网格作图结合。记法是「原点对称都变号，x 轴对称只变 y，y 轴对称只变 x」；90° 旋转则用「横纵互换、符号看方向」。</p>

  <h3>课后 1 题</h3>
  <p>点 A(−2,3) 绕原点逆时针旋转 90° 得 B，求 B 的坐标；再求 B 关于 x 轴对称的点 C 的坐标。答：B(−3,−2)；C(−3,2)。</p>

  <h3>离线使用</h3>
  <p>本页单文件，无网络请求；手机竖屏可用，投影模式在右上角，按 T 开教师模式。</p>
"""

SCRIPT = FUNC_JS + EQ_JS + ROT_JS + r"""
(function () {
  "use strict";
  var $ = C6.$;
  var svg = $("coordStage");
  if (!svg) return;
  var o = { x0: 340, y0: 240, ux: 50, uy: 45, xmin: -5, xmax: 5, ymin: -4, ymax: 4, labelStepX: 1, labelStepY: 1 };
  var pl = F.plane(svg, o);
  var O = [0, 0], P = [3, 2], mode = "r180";
  function s(p) { return [pl.px(p[0]), pl.py(p[1])]; }
  function rot(p) { return R.rotMath(p, O, mode === "r90" ? 90 : 180); }
  var g180 = C6.svg("g", { class: "rfade" }, pl.g);
  var line180 = R.seg(g180, s(P), s(rot(P)), "rguide");
  var g90 = C6.svg("g", { class: "rfade", opacity: "0" }, pl.g);
  var rayP = R.seg(g90, s(O), s(P), "rguide");
  var rayP2 = R.seg(g90, s(O), s(rot(P)), "rguide");
  var arc90 = C6.svg("path", { d: R.arcPath(s(O), 38, R.angle(s(O), s(P)), R.angle(s(O), s(rot(P)))), class: "rarc" }, g90);
  var lab90 = R.label(g90, [s(O)[0] + 46, s(O)[1] - 40], "90°", "rlabel--sm", "start");
  var dotP = R.dot(pl.g, s(P), "rcenter", 6);
  var dotP2 = R.dot(pl.g, s(rot(P)), "rcenter", 6);
  var labP = R.label(pl.g, [s(P)[0] + 12, s(P)[1] - 10], "P(3,2)", "rlabel", "start");
  var labP2 = R.label(pl.g, [s(rot(P))[0] - 12, s(rot(P))[1] + 22], "P′(−3,−2)", "rlabel", "end");
  R.dot(pl.g, s(O), "rcenter", 5);
  R.label(pl.g, [s(O)[0] - 12, s(O)[1] + 20], "O", "rlabel", "end");
  var handle = R.hit(svg, s(P), 1);
  var box = $("rotPick");

  function setP(N) {
    P = N;
    var q = rot(P);
    R.setSeg(line180, s(P), s(q));
    R.setSeg(rayP, s(O), s(P));
    R.setSeg(rayP2, s(O), s(q));
    arc90.setAttribute("d", R.arcPath(s(O), 38, R.angle(s(O), s(P)), R.angle(s(O), s(q))));
    R.setLabel(lab90, [s(O)[0] + 46, s(O)[1] - 40]);
    R.setDot(dotP, s(P));
    R.setDot(dotP2, s(q));
    R.setLabel(labP, [s(P)[0] + 12, s(P)[1] - 10], "P(" + R.num(P[0]) + "," + R.num(P[1]) + ")");
    R.setLabel(labP2, [s(q)[0] - 12, s(q)[1] + 22], "P′(" + R.num(q[0]) + "," + R.num(q[1]) + ")");
    var hp = R.pt(s(P));
    handle.setAttribute("cx", hp[0]);
    handle.setAttribute("cy", hp[1]);
    $("keyP").querySelector("b").textContent = "(" + R.num(P[0]) + "," + R.num(P[1]) + ")";
    $("keyP2").querySelector("b").textContent = "(" + R.num(q[0]) + "," + R.num(q[1]) + ")";
    $("keyOP").querySelector("b").textContent = "相等";
    $("keyMid").querySelector("b").textContent = mode === "r90" ? "OP′⊥OP" : "P、O、P′ 共线";
    g180.setAttribute("opacity", mode === "r180" ? "1" : "0");
    g90.setAttribute("opacity", mode === "r90" ? "1" : "0");
    if (P[0] === 0 && P[1] === 0) {
      $("coordReadout").innerHTML = "<b>P 与 P′ 重合于原点。</b><small>把 P 拖离原点，就能看到两个点关于 O 的位置关系。</small>";
    } else if (mode === "r90") {
      $("coordReadout").innerHTML = "<b>P(" + R.num(P[0]) + "," + R.num(P[1]) + ") → P′(" + R.num(q[0]) + "," + R.num(q[1]) + ")。</b><small>逆时针 90°：横坐标变成原来纵坐标的相反数，纵坐标变成原来横坐标；OP＝OP′，OP′⊥OP。</small>";
    } else {
      $("coordReadout").innerHTML = "<b>P(" + R.num(P[0]) + "," + R.num(P[1]) + ") → P′(" + R.num(q[0]) + "," + R.num(q[1]) + ")。</b><small>旋转 180°：横、纵坐标都变成相反数；OP＝OP′，P、O、P′ 在同一直线上。</small>";
    }
  }

  function setMode(key) {
    mode = key;
    Q.setPick(box, "data-mode", key);
    setP(P);
  }

  var active = false;
  handle.addEventListener("pointerdown", function (ev) {
    active = true;
    if (ev.preventDefault) ev.preventDefault();
  });
  svg.addEventListener("pointermove", function (ev) {
    if (!active) return;
    var p = C6.pt(svg, ev);
    var x = R.clamp(Math.round((p.x - o.x0) / o.ux), -4, 4);
    var y = R.clamp(Math.round((o.y0 - p.y) / o.uy), -3, 3);
    setP([x, y]);
  });
  svg.addEventListener("pointerup", function () { active = false; });
  svg.addEventListener("pointercancel", function () { active = false; });
  box.querySelectorAll("button").forEach(function (b) {
    b.addEventListener("click", function () { setMode(b.getAttribute("data-mode")); });
  });
  setMode("r180");
})();

(function () {
  "use strict";
  var $ = C6.$;
  var svg = $("axisStage");
  if (!svg) return;
  var o = { x0: 340, y0: 240, ux: 50, uy: 45, xmin: -5, xmax: 5, ymin: -4, ymax: 4, labelStepX: 1, labelStepY: 1 };
  var pl = F.plane(svg, o);
  var P = [3, 2];
  function s(p) { return [pl.px(p[0]), pl.py(p[1])]; }
  var PX = [3, -2], PY = [-3, 2], PO = [-3, -2];
  var gX = C6.svg("g", { class: "rfade" }, pl.g);
  var gY = C6.svg("g", { class: "rfade", opacity: "0" }, pl.g);
  var gO = C6.svg("g", { class: "rfade", opacity: "0" }, pl.g);
  R.seg(gX, s(P), s(PX), "rguide");
  R.dot(gX, s(PX), "rcenter", 6);
  R.label(gX, [s(PX)[0] + 12, s(PX)[1] + 20], "P₁(3,−2)", "rlabel", "start");
  R.seg(gY, s(P), s(PY), "rguide");
  R.dot(gY, s(PY), "rcenter", 6);
  R.label(gY, [s(PY)[0] - 12, s(PY)[1] - 10], "P₂(−3,2)", "rlabel", "end");
  R.seg(gO, s(P), s(PO), "rguide");
  R.dot(gO, s(PO), "rcenter", 6);
  R.label(gO, [s(PO)[0] - 12, s(PO)[1] + 22], "P₃(−3,−2)", "rlabel", "end");
  R.dot(pl.g, s(P), "rcenter", 6);
  R.label(pl.g, [s(P)[0] + 12, s(P)[1] - 10], "P(3,2)", "rlabel", "start");
  R.dot(pl.g, s([0, 0]), "rcenter", 5);
  R.label(pl.g, [s([0, 0])[0] - 12, s([0, 0])[1] + 20], "O", "rlabel", "end");
  var box = $("axisPick");
  var rows = { x: $("rowX"), y: $("rowY"), o: $("rowO") };
  var info = {
    x: "<b>关于 x 轴对称：P(3,2) → P₁(3,−2)。</b><small>横坐标不变，纵坐标变号。</small>",
    y: "<b>关于 y 轴对称：P(3,2) → P₂(−3,2)。</b><small>纵坐标不变，横坐标变号。</small>",
    o: "<b>关于原点对称：P(3,2) → P₃(−3,−2)。</b><small>横坐标、纵坐标都变号；相当于绕原点旋转 180°。</small>"
  };
  function setMode(key) {
    Q.setPick(box, "data-mode", key);
    gX.setAttribute("opacity", key === "x" ? "1" : "0");
    gY.setAttribute("opacity", key === "y" ? "1" : "0");
    gO.setAttribute("opacity", key === "o" ? "1" : "0");
    rows.x.classList.toggle("is-hit", key === "x");
    rows.y.classList.toggle("is-hit", key === "y");
    rows.o.classList.toggle("is-hit", key === "o");
    $("axisReadout").innerHTML = info[key];
  }
  box.querySelectorAll("button").forEach(function (b) {
    b.addEventListener("click", function () { setMode(b.getAttribute("data-mode")); });
  });
  setMode("x");
})();

(function () {
  "use strict";
  var $ = C6.$;
  var steps = document.querySelectorAll("#paramSteps > span");
  var stage = 0, MAX = 4;
  function draw() {
    Q.reveal(steps, stage);
    if (stage === 0) {
      $("paramReadout").innerHTML = "<b>A(a,3) 与 B(4,b) 关于原点对称。</b><small>点「下一步」，先处理横坐标。</small>";
    } else if (stage === 1) {
      $("paramReadout").innerHTML = "<b>横坐标互为相反数：a＝−4。</b><small>关于原点对称，横坐标都要变号。</small>";
    } else if (stage === 2) {
      $("paramReadout").innerHTML = "<b>纵坐标互为相反数：b＝−3。</b><small>纵坐标也要变号，不能只改横坐标。</small>";
    } else if (stage === 3) {
      $("paramReadout").innerHTML = "<b>所以 A(−4,3)，B(4,−3)。</b><small>两点横、纵坐标都互为相反数。</small>";
    } else {
      $("paramReadout").innerHTML = "<b>检验：O 是 AB 的中点，A、O、B 共线。</b><small>所以 A、B 确实关于原点对称。</small>";
    }
    $("paramCount").textContent = "第 " + stage + " / 4 步";
    $("paramNext").disabled = stage >= MAX;
  }
  $("paramNext").addEventListener("click", function () { if (stage < MAX) stage += 1; draw(); });
  $("paramReset").addEventListener("click", function () { stage = 0; draw(); });
  draw();
})();
"""

MIS = mis_block([
    ("90° 旋转横纵没有互换", "逆时针 90°：P(x,y)→P′(−y,x)，横、纵坐标要互换，并把其中一个变号；不是只改符号。"),
    ("关于原点对称只变一个坐标", "关于原点对称，<b>横坐标、纵坐标都变号</b>：P(x,y)→P′(−x,−y)；只改一个符号就变成关于坐标轴对称了。"),
    ("与 x 轴、y 轴对称混淆", "关于 x 轴是 (x,−y)，只变 y；关于 y 轴是 (−x,y)，只变 x；关于原点是 (−x,−y)，两个都变。"),
    ("含参时符号写错", "先写「横、纵坐标分别互为相反数」，再列式；如 A(a,3) 与 B(4,b) 关于原点对称，得 a＝−4，b＝−3。"),
])

SECTIONS = SECTIONS.replace("__MIS__", MIS).replace("__QUIZ__", quiz_block(_QUIZ))
