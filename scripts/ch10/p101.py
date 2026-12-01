# -*- coding: utf-8 -*-
"""10.1 二元一次方程组的概念（3 屏：胜负分割 / 无数解成线 / 两线交点）"""

TITLE = "二元一次方程组的概念"
SUBTITLE = "一个方程有无数个解，画出来是一条线；两个方程合起来，公共解只剩一个交点。"

GOAL = "本节做三件事：拖胜负分割条，看两个未知数由一个方程连着；在方格纸上点出满足 x + y = 10 的点，看它们排成一条直线；沿这条线拖一个点，看它什么时候同时满足 2x + y = 16。三屏对应课本 p95 的篮球问题与定义、p96 的无数个解、p97 的公共解。"

SECTIONS = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>两个未知数，一个方程</h2></div>
    <p class="sec-sub">拖分界点：左边是胜场 x，右边是负场 y。看 x 变的时候，y 跟着怎么变。</p>
    <div class="card">
      <div class="stage"><svg id="splitStage" viewBox="0 0 660 300" role="img" aria-label="10 场比赛的胜负分割条"></svg></div>
      <div class="readgrid">
        <div class="cell"><small>胜场 x</small><b id="spX">6</b></div>
        <div class="cell"><small>负场 y</small><b id="spY">4</b></div>
        <div class="cell"><small>x + y</small><b id="spSum">10</b></div>
        <div class="cell"><small>2x + y</small><b id="spScore">16</b></div>
      </div>
      <div class="readout" id="splitReadout"></div>
      <p class="note"><b>课本 p95：</b>篮球联赛中，每队胜一场得 2 分，负一场得 1 分。某队在 <b>10 场</b>比赛中得到 <b>16 分</b>。设胜 x 场、负 y 场，得 x + y = 10，2x + y = 16。含有两个未知数，并且含有未知数的项的次数都是 1，这样的方程叫作<b>二元一次方程</b>。</p>
    </div>
  </section>

  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>无数个解，排成一条直线</h2></div>
    <p class="sec-sub">在格点上点一点，把满足 x + y = 10 的点找出来。点对了会留下一个圆点。</p>
    <div class="card">
      <div class="stage stage--plane"><svg id="lineStage" viewBox="0 0 680 520" role="img" aria-label="二元一次方程的解在坐标系中的点"></svg></div>
      <div class="readout" id="lineReadout"></div>
      <div class="preset-row"><button class="btn" type="button" id="lineReset">重新找</button></div>
      <p class="note"><b>课本 p96：</b>二元一次方程有<b>无数个解</b>——x 每取一个值，y 就有一个值与之对应。<b>数学活动：</b>以方程的解为坐标的点的全体叫作这个方程的<b>图象</b>；任何一个二元一次方程的图象都是<b>一条直线</b>。</p>
    </div>
  </section>

  <section id="s03">
    <div class="sec-head"><span class="sec-no">03</span><h2>两个方程合起来，只剩一个交点</h2></div>
    <p class="sec-sub">拖圆点，只让它在 x + y = 10 这条线上走；盯住下面两行读数。</p>
    <div class="card">
      <div class="stage stage--plane"><svg id="crossStage" viewBox="0 0 680 520" role="img" aria-label="两条直线与方程组的公共解"></svg></div>
      <div class="readout" id="crossReadout"></div>
      <div class="preset-row"><button class="btn" type="button" id="crossReset">回到起点</button></div>
      <p class="note"><b>课本 p97：</b>二元一次方程组的两个方程的<b>公共解</b>，叫作二元一次方程组的解。<b>数学活动：</b>两条直线的交点，就是方程组的解。</p>
      <div class="casegrid">
        <div class="case">
          <svg viewBox="0 0 120 86" role="img" aria-label="两条直线相交"><line x1="12" y1="72" x2="108" y2="14" stroke="#a3541f" stroke-width="2"/><line x1="12" y1="14" x2="108" y2="72" stroke="#c9a06a" stroke-width="2" stroke-dasharray="5 4"/><circle cx="60" cy="43" r="4" fill="#a3541f"/></svg>
          <b>相交</b><small>一个公共点<br>→ 一组解</small>
        </div>
        <div class="case">
          <svg viewBox="0 0 120 86" role="img" aria-label="两条直线平行"><line x1="14" y1="62" x2="108" y2="14" stroke="#a3541f" stroke-width="2"/><line x1="12" y1="76" x2="106" y2="28" stroke="#c9a06a" stroke-width="2" stroke-dasharray="5 4"/></svg>
          <b>平行</b><small>没有公共点<br>→ 无解</small>
        </div>
        <div class="case">
          <svg viewBox="0 0 120 86" role="img" aria-label="两条直线重合"><line x1="12" y1="74" x2="108" y2="12" stroke="#a3541f" stroke-width="4"/><line x1="12" y1="74" x2="108" y2="12" stroke="#c9a06a" stroke-width="2" stroke-dasharray="5 4"/></svg>
          <b>重合</b><small>每个点都是公共点<br>→ 无数组解</small>
        </div>
      </div>
    </div>
  </section>

  <section id="s04">
    <div class="sec-head"><span class="sec-no">04</span><h2>四个常见错误</h2></div>
    <div class="mis-grid">
      <div class="mis"><div class="mis__wrong">错误 01</div><h3>二元一次方程只有一个解</h3><p>不加实际限制时，x 每取一个值就有一个 y，解有<b>无数个</b>；题目里的「场数」才把它限成有限个。</p></div>
      <div class="mis"><div class="mis__wrong">错误 02</div><h3>方程组的解只代一个方程</h3><p>公共解要<b>同时</b>满足两个方程；只代 x + y = 10 不够，还要代 2x + y = 16。</p></div>
      <div class="mis"><div class="mis__wrong">错误 03</div><h3>把「解」只当成一个数</h3><p>二元一次方程的解是<b>一对数</b> (x, y)，在图上是一个点；写成 x = 6 一个数是不完整的。</p></div>
      <div class="mis"><div class="mis__wrong">错误 04</div><h3>两条线一定只有一个交点</h3><p>相交只有一组解；平行无解；重合有无数组解。要看两条线的位置关系。</p></div>
    </div>
  </section>

  <section id="s05">
    <div class="sec-head"><span class="sec-no">05</span><h2>小结与中考连接</h2></div>
    <div class="conclusion">
      三句话：<b>一个二元一次方程有无数个解，解在一条直线上</b>；<b>两个方程的公共解，就是两条直线的交点</b>；<b>交点只有一个，所以方程组通常只有一组解</b>。
      <p class="transfer"><b>最容易丢分：</b>把「无数个解」说成「只有一个解」；检验时只代一个方程；把 (6,4) 写成 x = 6。</p>
      <div class="exam">
        <b>长春真题回看：</b>2024 年第 17 题（6 分）用《九章算术》「共买金」考二元一次方程组：两个等量关系、两个未知数、解完回到情境作答。2021–2023、2025 的第 17 题都是分式方程，但解方程组作为求函数解析式、求图象交点的工具，年年都在用。<br>
        <b>教材复习题原型：</b>判断二元一次方程；写出一个解；检验一组数是不是方程组的解；由公共解反求字母。
      </div>
    </div>
  </section>

  <section id="quizSec">
    <div class="sec-head"><span class="sec-no">06</span><h2>当堂检测：5 题</h2></div>
    <p class="sec-sub">选中即判对错，下面有解析。做完可重做；不计入任何记录。</p>
    <div class="quiz" id="quiz">
      <div class="q">
        <p class="q__stem">1. 下列方程中，是二元一次方程的是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. x² + y = 1</button>
          <button type="button" data-ok="1">B. 3x + 2y = 5</button>
          <button type="button" data-ok="0">C. x + 1 = 4</button>
          <button type="button" data-ok="0">D. xy = 6</button>
        </div>
        <div class="q__fb"><b>解析：</b>二元一次方程要含两个未知数，且含未知数的项的次数都是 1。A 有二次项，C 只有一个未知数，D 的 xy 是二次项。</div>
      </div>
      <div class="q">
        <p class="q__stem">2. 二元一次方程 x + y = 10 的解有（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 1 个</button>
          <button type="button" data-ok="0">B. 10 个</button>
          <button type="button" data-ok="1">C. 无数个</button>
          <button type="button" data-ok="0">D. 11 个</button>
        </div>
        <div class="q__fb"><b>解析：</b>不加限制时，x 每取一个值，y = 10 − x 就有一个值，所以有无数个解；这无数个解在图上排成一条直线。</div>
      </div>
      <div class="q">
        <p class="q__stem">3. 方程组 x + y = 10，2x + y = 16 的解是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. x = 4，y = 6</button>
          <button type="button" data-ok="1">B. x = 6，y = 4</button>
          <button type="button" data-ok="0">C. x = 8，y = 2</button>
          <button type="button" data-ok="0">D. x = 5，y = 5</button>
        </div>
        <div class="q__fb"><b>解析：</b>把四组数分别代入两个方程。只有 (6,4)：6 + 4 = 10，2×6 + 4 = 16，同时成立。</div>
      </div>
      <div class="q">
        <p class="q__stem">4. 若 x = 2，y = 3 是二元一次方程 2x + ky = 10 的一个解，则 k 的值是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 1</button>
          <button type="button" data-ok="1">B. 2</button>
          <button type="button" data-ok="0">C. 3</button>
          <button type="button" data-ok="0">D. 4</button>
        </div>
        <div class="q__fb"><b>解析：</b>把 x = 2、y = 3 代入：2×2 + 3k = 10，4 + 3k = 10，3k = 6，k = 2。</div>
      </div>
      <div class="q">
        <p class="q__stem">5. 若两条直线平行，则它们对应的二元一次方程组（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 有一组解</button>
          <button type="button" data-ok="1">B. 无解</button>
          <button type="button" data-ok="0">C. 有无数组解</button>
          <button type="button" data-ok="0">D. 无法判断</button>
        </div>
        <div class="q__fb"><b>解析：</b>方程组的解就是两条直线的公共点。平行线没有公共点，所以方程组无解；两条线重合时才有无数组解。</div>
      </div>
    </div>
    <div class="quiz__bar">
      <span id="quizStat">已答 0 / 5 · 答对 0</span>
      <button class="btn" type="button" id="quizReset">重做</button>
    </div>
  </section>
"""

TEACHER = r"""
  <h2>教师模式 · 10.1 二元一次方程组的概念</h2>
  <p>2024 人教版七下第十章 10.1（p95–97），教材 1 课时。核对日期 2026-12-01。</p>

  <h3>本节目标</h3>
  <p>说清二元一次方程、二元一次方程组、方程组的解三个概念；知道一个二元一次方程有无数个解，解在图上是一条直线；知道两个方程的公共解就是两条直线的交点。</p>

  <h3>3 分钟开场（可直接念）</h3>
  <p>「10 场比赛，胜一场 2 分、负一场 1 分，一共 16 分。胜几场？如果我只告诉你 x + y = 10，你能确定吗？不能，x = 1 时 y = 9，x = 2 时 y = 8……有无数种。再加一句 2x + y = 16，就只剩一种了。今天我们把这两句话画在格子上看。」</p>

  <h3>5 个追问</h3>
  <ol>
    <li>「x + y = 10 有几个解？」期望：无数个；x 每取一个值，y 就有一个值。</li>
    <li>「这无数个解在图上是什么样子？」期望：排成一条直线。</li>
    <li>「为什么两个方程合起来只剩一组解？」期望：两条直线只有一个交点。</li>
    <li>「(7,3) 是方程组的解吗？」期望：不是，它只满足第一个方程。</li>
    <li>「两条直线平行呢？」期望：没有公共点，方程组无解。</li>
  </ol>

  <h3>3 个预设场景</h3>
  <div class="preset-row">
    <button class="tool-btn" type="button" data-preset="split" data-target="s01" data-note="标准例：拖到 x=6，2x+y 正好 16。">胜负条</button>
    <button class="tool-btn" type="button" data-preset="line" data-target="s02" data-note="找解：连点 (0,10)、(3,7)、(6,4)，看它们成线。">找解</button>
    <button class="tool-btn" type="button" data-preset="cross" data-target="s03" data-note="交点：沿第一条线拖到 (6,4)，两行同时成立。">交点</button>
  </div>
  <p id="presetNote">胜负条：x 与 y 联动；找解：点出直线；交点：公共解。</p>

  <h3>常见学生反应</h3>
  <ol>
    <li>「二元一次方程有两个解吧？」→ 让他在屏 2 多点几个点，读数条会一直加。</li>
    <li>「(7,3) 也满足 x+y=10，为什么不是解？」→ 代第二个方程，2×7+3=17≠16。</li>
    <li>「两条线一定相交？」→ 看屏 3 下方三张小图：相交、平行、重合。</li>
  </ol>

  <h3>与板书、题单的衔接</h3>
  <p>板书三行：二元一次方程（两个未知数、次数 1）→ 无数个解 → 一条直线；两个方程的公共解 → 两条直线的交点。题单 6 题：判方程、写解、检验、解的个数、交点、平行无解。</p>

  <h3>课后 1 题</h3>
  <p>二元一次方程 2x + y = 7 的正整数解有几组？答：x = 1,2,3 时 y = 5,3,1，共 3 组（正整数要求 x、y 都大于 0）。</p>

  <h3>长春落点</h3>
  <p>2024 年第 17 题（6 分）直接考二元一次方程组；其余四年的第 17 题是分式方程。解方程组作为求函数解析式、求交点的工具，年年出现。</p>

  <h3>离线使用</h3>
  <p>本页单文件，无网络请求；手机竖屏可用，投影模式在右上角，按 T 开教师模式。</p>
"""

SCRIPT = r"""
(function () {
  "use strict";
  var $ = C6.$, fmt = C6.fmt;

  /* ---------- 01 胜负分割条 ---------- */
  var sp = $("splitStage");
  if (sp) {
    var SEG = 10, X0 = 60, SW = 54, BY = 118, BH = 62;
    var win = 6;
    var segs = [];
    for (var i = 0; i < SEG; i++) {
      segs.push(C6.svg("rect", { x: X0 + i * SW, y: BY, width: SW, height: BH, stroke: "#e0d5be", "stroke-width": 1 }, sp));
    }
    var tickG = C6.svg("g", {}, sp);
    for (var t = 0; t <= SEG; t++) {
      C6.svg("line", { x1: X0 + t * SW, y1: BY + BH, x2: X0 + t * SW, y2: BY + BH + 8, stroke: "#c9b892", "stroke-width": 1 }, tickG);
      if (t < SEG) {
        C6.svg("text", { x: X0 + t * SW + SW / 2, y: BY + BH + 26, "font-size": 11.5, fill: "#96886f", "text-anchor": "middle" }, tickG).textContent = String(t + 1);
      }
    }
    C6.svg("text", { x: X0 - 12, y: BY + BH / 2 + 5, "font-size": 13, fill: "#83401a", "text-anchor": "end" }, sp).textContent = "10 场";
    var leftLab = C6.svg("text", { x: 0, y: BY + BH / 2 + 7, "font-size": 17, fill: "#83401a", "text-anchor": "middle", "font-weight": 600 }, sp);
    var rightLab = C6.svg("text", { x: 0, y: BY + BH / 2 + 7, "font-size": 17, fill: "#5f5443", "text-anchor": "middle" }, sp);
    var divider = C6.svg("line", { x1: 0, y1: BY - 12, x2: 0, y2: BY + BH + 12, stroke: "#83401a", "stroke-width": 3, "stroke-linecap": "round" }, sp);
    var handle = C6.svg("circle", { cx: 0, cy: BY - 18, r: 11, fill: "#a3541f", stroke: "#fffdf8", "stroke-width": 2, cursor: "ew-resize" }, sp);
    var handleTxt = C6.svg("text", { x: 0, y: BY - 14, "font-size": 11, fill: "#fff8ec", "text-anchor": "middle" }, sp);
    var dragging = false;

    function splitUpd() {
      var dx = X0 + win * SW;
      divider.setAttribute("x1", dx);
      divider.setAttribute("x2", dx);
      handle.setAttribute("cx", dx);
      handleTxt.setAttribute("x", dx);
      handleTxt.textContent = "↔";
      for (var k = 0; k < SEG; k++) {
        segs[k].setAttribute("fill", k < win ? "rgba(163,84,31,.20)" : "#f1e9d8");
      }
      leftLab.setAttribute("x", X0 + win * SW / 2);
      leftLab.textContent = win ? "胜 " + win + " 场" : "";
      rightLab.setAttribute("x", X0 + win * SW + (SEG - win) * SW / 2);
      rightLab.textContent = win < SEG ? "负 " + (SEG - win) + " 场" : "";
      var y = SEG - win, score = 2 * win + y;
      $("spX").textContent = "x = " + win;
      $("spY").textContent = "y = " + y;
      $("spSum").textContent = win + " + " + y + " = " + SEG;
      $("spScore").textContent = "2×" + win + " + " + y + " = " + score;
      $("splitReadout").innerHTML = "胜 " + win + " 场、负 " + y + " 场" +
        "<small>x 一动，y 就跟着动；x + y 一直是 10。" +
        (score === 16 ? " 这时 2x + y = 16，正好是题目给的总分，所以胜 6 场、负 4 场。" : " 题目还说总分为 16，继续拖，看 2x + y 什么时候等于 16。") +
        "</small>";
    }
    function splitTo(ev) {
      var p = C6.pt(sp, ev);
      win = C6.clamp(Math.round((p.x - X0) / SW), 0, SEG);
      splitUpd();
    }
    sp.addEventListener("pointerdown", function (ev) { dragging = true; splitTo(ev); ev.preventDefault(); if (sp.setPointerCapture) sp.setPointerCapture(ev.pointerId); });
    sp.addEventListener("pointermove", function (ev) { if (dragging) splitTo(ev); });
    sp.addEventListener("pointerup", function () { dragging = false; });
    sp.addEventListener("pointercancel", function () { dragging = false; });
    splitUpd();
  }

  /* ---------- 公共：坐标系 ---------- */
  function grid(svg) {
    var U = 33, OX = 150, OY = 400, MIN = -2, MAX = 12;
    var g = C6.svg("g", {}, svg);
    for (var k = MIN; k <= MAX; k++) {
      C6.svg("line", { x1: OX + k * U, y1: OY + MIN * U, x2: OX + k * U, y2: OY - MAX * U, stroke: "#ece3d0", "stroke-width": 1 }, g);
      C6.svg("line", { x1: OX + MIN * U, y1: OY - k * U, x2: OX + MAX * U, y2: OY - k * U, stroke: "#ece3d0", "stroke-width": 1 }, g);
    }
    C6.svg("line", { x1: OX + MIN * U, y1: OY, x2: OX + MAX * U + 10, y2: OY, stroke: "#a3541f", "stroke-width": 2 }, g);
    C6.svg("line", { x1: OX, y1: OY - MIN * U, x2: OX, y2: OY - MAX * U - 10, stroke: "#a3541f", "stroke-width": 2 }, g);
    C6.svg("text", { x: OX + MAX * U + 2, y: OY + 20, "font-size": 13, fill: "#83401a" }, g).textContent = "x";
    C6.svg("text", { x: OX + 10, y: OY - MAX * U - 2, "font-size": 13, fill: "#83401a" }, g).textContent = "y";
    for (var t = MIN; t <= MAX; t += 2) {
      if (t === 0) continue;
      C6.svg("text", { x: OX + t * U, y: OY + 18, "font-size": 11.5, fill: "#96886f", "text-anchor": "middle" }, g).textContent = String(t).replace("-", "−");
      C6.svg("text", { x: OX - 9, y: OY - t * U + 4, "font-size": 11.5, fill: "#96886f", "text-anchor": "end" }, g).textContent = String(t).replace("-", "−");
    }
    return { g: g, U: U, OX: OX, OY: OY, MIN: MIN, MAX: MAX };
  }
  function px(G, x) { return G.OX + x * G.U; }
  function py(G, y) { return G.OY - y * G.U; }

  /* ---------- 02 点格点找解 ---------- */
  var ln = $("lineStage");
  if (ln) {
    var G1 = grid(ln);
    var solG = C6.svg("g", {}, ln);
    var tempG = C6.svg("g", {}, ln);
    var solLine = C6.svg("line", { x1: px(G1, G1.MIN), y1: py(G1, 10 - G1.MIN), x2: px(G1, G1.MAX), y2: py(G1, 10 - G1.MAX), stroke: "#c9a06a", "stroke-width": 2, "stroke-dasharray": "6 5", opacity: 0 }, ln);
    var solLab = C6.svg("text", { x: px(G1, 9.4), y: py(G1, 1.6), "font-size": 14, fill: "#83401a", opacity: 0 }, ln);
    solLab.textContent = "x + y = 10";
    var hit = C6.svg("rect", { x: px(G1, G1.MIN) - 14, y: py(G1, G1.MAX) - 14, width: (G1.MAX - G1.MIN) * G1.U + 28, height: (G1.MAX - G1.MIN) * G1.U + 28, fill: "transparent", cursor: "crosshair" }, ln);
    var found = [];

    function key(x, y) { return x + "," + y; }
    function drawSol(x, y) {
      C6.svg("circle", { cx: px(G1, x), cy: py(G1, y), r: 6.5, fill: "#a3541f", stroke: "#fffdf8", "stroke-width": 2 }, solG);
      C6.svg("text", { x: px(G1, x) + 9, y: py(G1, y) - 9, "font-size": 11.5, fill: "#83401a" }, solG).textContent = "(" + fmt(x) + "," + fmt(y) + ")";
    }
    function lineUpd() {
      var on = found.length >= 2 ? 1 : 0;
      solLine.setAttribute("opacity", on);
      solLab.setAttribute("opacity", on);
      var list = found.map(function (p) { return "(" + fmt(p[0]) + "," + fmt(p[1]) + ")"; }).join("、");
      $("lineReadout").innerHTML = found.length ?
        "已找到 " + found.length + " 个解：" + list +
          "<small>" + (found.length >= 2 ? "这些点已经排成一条直线；继续点，新解仍会落在这条线上——所以解有无数个。" : "再找一个解，看两个点能不能定出一条线。") + "</small>" :
        "还没有找到解<small>在格点上点一点，用 x + y 算一算，等于 10 就对了。</small>";
    }
    hit.addEventListener("pointerdown", function (ev) {
      var p = C6.pt(ln, ev);
      var gx = Math.round((p.x - G1.OX) / G1.U);
      var gy = Math.round((G1.OY - p.y) / G1.U);
      if (gx < G1.MIN || gx > G1.MAX || gy < G1.MIN || gy > G1.MAX) return;
      tempG.innerHTML = "";
      if (gx + gy === 10) {
        if (found.some(function (q) { return q[0] === gx && q[1] === gy; })) return;
        found.push([gx, gy]);
        drawSol(gx, gy);
        lineUpd();
      } else {
        var ring = C6.svg("circle", { cx: px(G1, gx), cy: py(G1, gy), r: 8, fill: "none", stroke: "#c9b892", "stroke-width": 2 }, tempG);
        C6.svg("text", { x: px(G1, gx) + 10, y: py(G1, gy) - 9, "font-size": 12, fill: "#96886f" }, tempG).textContent = fmt(gx) + " + " + fmt(gy) + " = " + fmt(gx + gy);
        setTimeout(function () { if (ring.parentNode) tempG.innerHTML = ""; }, 900);
        $("lineReadout").innerHTML = "这个格点是 (" + fmt(gx) + ", " + fmt(gy) + ")，" + fmt(gx) + " + " + fmt(gy) + " = " + fmt(gx + gy) + "，还不是 10" +
          "<small>换一个格点再试；要找的是两个数加起来等于 10 的点。</small>";
      }
      ev.preventDefault();
    });
    $("lineReset").addEventListener("click", function () {
      found = [];
      solG.innerHTML = "";
      tempG.innerHTML = "";
      lineUpd();
    });
    lineUpd();
  }

  /* ---------- 03 交点 ---------- */
  var cr = $("crossStage");
  if (cr) {
    var G2 = grid(cr);
    var l1 = C6.svg("line", { x1: px(G2, G2.MIN), y1: py(G2, 10 - G2.MIN), x2: px(G2, G2.MAX), y2: py(G2, 10 - G2.MAX), stroke: "#c9a06a", "stroke-width": 2.4, "stroke-dasharray": "6 5" }, cr);
    var l2 = C6.svg("line", { x1: px(G2, 3), y1: py(G2, 10), x2: px(G2, 9), y2: py(G2, -2), stroke: "#a3541f", "stroke-width": 2.4 }, cr);
    var l1Lab = C6.svg("text", { x: px(G2, 9.6), y: py(G2, 1.2), "font-size": 13.5, fill: "#83401a" }, cr);
    l1Lab.textContent = "x + y = 10";
    var l2Lab = C6.svg("text", { x: px(G2, 8.6), y: py(G2, -1.2), "font-size": 13.5, fill: "#83401a" }, cr);
    l2Lab.textContent = "2x + y = 16";
    var hit2 = C6.svg("circle", { cx: px(G2, 6), cy: py(G2, 4), r: 8, fill: "none", stroke: "#a3541f", "stroke-width": 2.5, opacity: 0 }, cr);
    var hitLab = C6.svg("text", { x: px(G2, 6) + 13, y: py(G2, 4) - 10, "font-size": 13, fill: "#83401a", opacity: 0 }, cr);
    hitLab.textContent = "公共解 (6,4)";
    var dot = C6.svg("circle", { cx: 0, cy: 0, r: 10, fill: "#a3541f", stroke: "#fffdf8", "stroke-width": 2, cursor: "ew-resize" }, cr);
    var dotLab = C6.svg("text", { "font-size": 12.5, fill: "#83401a", "text-anchor": "middle" }, cr);
    var spot = [2, 8], drag2 = false;

    function crossUpd() {
      var x = spot[0], y = spot[1];
      dot.setAttribute("cx", px(G2, x));
      dot.setAttribute("cy", py(G2, y));
      dotLab.setAttribute("x", px(G2, x));
      dotLab.setAttribute("y", py(G2, y) - 17);
      dotLab.textContent = "(" + fmt(x) + "," + fmt(y) + ")";
      var v2 = 2 * x + y;
      var at = (x === 6 && y === 4);
      hit2.setAttribute("opacity", at ? 1 : 0);
      hitLab.setAttribute("opacity", at ? 1 : 0);
      $("crossReadout").innerHTML =
        "<span>第一个方程：x + y = " + fmt(x) + " + " + fmt(y) + " = 10</span>" +
        "<span>第二个方程：2x + y = 2×" + fmt(x) + " + " + fmt(y) + " = " + fmt(v2) + "</span>" +
        "<small>" + (at ? "两行同时成立：这个点既在第一条线上，也在第二条线上，它就是公共解。" :
          "第一个方程一直成立；第二个方程现在是 " + fmt(v2) + "，题目要的是 16，继续沿第一条线拖。") + "</small>";
    }
    function crossTo(ev) {
      var p = C6.pt(cr, ev);
      var x = C6.clamp(Math.round((p.x - G2.OX) / G2.U), 0, 10);
      spot = [x, 10 - x];
      crossUpd();
    }
    cr.addEventListener("pointerdown", function (ev) { drag2 = true; crossTo(ev); ev.preventDefault(); if (cr.setPointerCapture) cr.setPointerCapture(ev.pointerId); });
    cr.addEventListener("pointermove", function (ev) { if (drag2) crossTo(ev); });
    cr.addEventListener("pointerup", function () { drag2 = false; });
    cr.addEventListener("pointercancel", function () { drag2 = false; });
    $("crossReset").addEventListener("click", function () { spot = [2, 8]; crossUpd(); });
    crossUpd();
  }
})();
"""
