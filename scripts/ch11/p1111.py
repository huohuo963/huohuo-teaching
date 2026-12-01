# -*- coding: utf-8 -*-
"""11.1.1 不等式及其解集（2 屏：解集是数轴上的一段 / 端点空心实心）"""

TITLE = "不等式及其解集"
SUBTITLE = "不等式的解不是一个数，是数轴上的一整段；端点画空心还是实心，决定它算不算。"

GOAL = "本节做两件事：在数轴上一个个点出满足 x > 2 的数，看点出来的点自己连成一段；再在 x > 2、x ≥ 2、x < 2、x ≤ 2 之间切换，看端点 2 什么时候算、什么时候不算。对应课本 p128 的不等式与解集、p129 的数轴表示。"

SECTIONS = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>解集是数轴上的一段</h2></div>
    <p class="sec-sub">在数轴上点几个数，试它满不满足 x &gt; 2；点满 4 个，再按「把解集画出来」。</p>
    <div class="card">
      <div class="numstage"><svg id="rayStage" viewBox="0 0 680 210" role="img" aria-label="不等式 x 大于 2 的解集在数轴上"></svg></div>
      <div class="legend-line">
        <span><i></i>满足 x &gt; 2 的点</span>
        <span><i class="dash"></i>不满足的点</span>
      </div>
      <div class="stepbtns">
        <button class="btn btn--primary" type="button" id="rayReveal">把解集画出来</button>
        <button class="btn" type="button" id="rayReset">重来</button>
      </div>
      <div class="readout" id="rayReadout"></div>
      <p class="note"><b>课本 p128：</b>使不等式成立的未知数的值叫作<b>不等式的解</b>；一个含有未知数的不等式的所有的解，组成这个不等式的<b>解集</b>。<b>p129：</b>解集可以在数轴上表示——x &gt; 75 就是 75 右边的一整段。</p>
    </div>
  </section>

  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>端点画空心还是实心</h2></div>
    <p class="sec-sub">切换四张卡片，盯住 2 这个点；再按「代入 x = 2 试试」。</p>
    <div class="card">
      <div class="chips" id="endChips">
        <button class="chip is-on" type="button" data-mode="gt">x &gt; 2</button>
        <button class="chip" type="button" data-mode="ge">x ≥ 2</button>
        <button class="chip" type="button" data-mode="lt">x &lt; 2</button>
        <button class="chip" type="button" data-mode="le">x ≤ 2</button>
      </div>
      <div class="numstage"><svg id="endStage" viewBox="0 0 680 190" role="img" aria-label="四个不等式的解集与端点"></svg></div>
      <div class="stepbtns">
        <button class="btn" type="button" id="endTest">代入 x = 2 试试</button>
      </div>
      <div class="readout" id="endReadout"></div>
      <p class="note"><b>课本 p129：</b>解集中<b>包含</b>端点时画<b>实心点</b>，<b>不包含</b>端点时画<b>空心圈</b>，箭头表示这一段继续延伸的方向。</p>
    </div>
  </section>

  <section id="s03">
    <div class="sec-head"><span class="sec-no">03</span><h2>四个常见错误</h2></div>
    <div class="mis-grid">
      <div class="mis"><div class="mis__wrong">错误 01</div><h3>解集答成一个数</h3><p>x &gt; 2 的解集不是「3」，也不是「2 以后的几个数」，而是<b>2 右边的一整段</b>，数不完。</p></div>
      <div class="mis"><div class="mis__wrong">错误 02</div><h3>端点一律画空心</h3><p>x ≥ 2 里 2 是解，端点要画<b>实心</b>；只有 x &gt; 2、x &lt; 2 这种不含端点的才画空心。</p></div>
      <div class="mis"><div class="mis__wrong">错误 03</div><h3>箭头画反</h3><p>x &lt; 2 是 2 <b>左边</b>的一段，箭头向左；x &gt; 2 才是向右。</p></div>
      <div class="mis"><div class="mis__wrong">错误 04</div><h3>把「解」与「解集」混为一谈</h3><p>x = 3 是 x &gt; 2 的<b>一个解</b>；x &gt; 2 才是<b>解集</b>。解集是解的全体。</p></div>
    </div>
  </section>

  <section id="s04">
    <div class="sec-head"><span class="sec-no">04</span><h2>小结与中考连接</h2></div>
    <div class="conclusion">
      三句话：<b>解集是一段，不是一个点</b>；<b>含端点画实心，不含端点画空心</b>；<b>箭头指向这一段延伸的方向</b>。
      <p class="transfer"><b>最容易丢分：</b>把解集写成几个数；端点空心实心画错；箭头画反。</p>
      <div class="exam">
        <b>长春真题回看：</b>2022 年第 3 题（3 分）直接考「不等式 x + 2 &gt; 3 的解集」；2023 年第 10 题（3 分）考「3x − 12 ≥ 0 的解集」；2021 年第 10 题（3 分）在解集上数整数解。解集写成一段、端点画对，是这三题的第一步。<br>
        <b>教材复习题原型：</b>判断哪些数是不等式的解；把解集画在数轴上；由数轴读出解集。
      </div>
    </div>
  </section>

  <section id="quizSec">
    <div class="sec-head"><span class="sec-no">05</span><h2>当堂检测：5 题</h2></div>
    <p class="sec-sub">选中即判对错，下面有解析。做完可重做；不计入任何记录。</p>
    <div class="quiz" id="quiz">
      <div class="q">
        <p class="q__stem">1. 下列式子中，是不等式的是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. x + 3 = 5</button>
          <button type="button" data-ok="0">B. 2x − 1</button>
          <button type="button" data-ok="1">C. x &gt; −1</button>
          <button type="button" data-ok="0">D. x² + 1</button>
        </div>
        <div class="q__fb"><b>解析：</b>用「&lt;」「&gt;」「≠」表示大小或不等关系的式子才叫不等式。A 是等式，B、D 只是代数式。</div>
      </div>
      <div class="q">
        <p class="q__stem">2. 下列各数中，是不等式 x + 1 &gt; 5 的解的是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 3</button>
          <button type="button" data-ok="0">B. 4</button>
          <button type="button" data-ok="1">C. 5</button>
          <button type="button" data-ok="0">D. 1</button>
        </div>
        <div class="q__fb"><b>解析：</b>逐个代入：3 + 1 = 4 不大于 5；4 + 1 = 5 也不大于 5；5 + 1 = 6 &gt; 5，成立；1 + 1 = 2 不成立。</div>
      </div>
      <div class="q">
        <p class="q__stem">3. 不等式 x &gt; 2 的解集在数轴上表示为（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 2 处实心点，箭头向右</button>
          <button type="button" data-ok="1">B. 2 处空心圈，箭头向右</button>
          <button type="button" data-ok="0">C. 2 处空心圈，箭头向左</button>
          <button type="button" data-ok="0">D. 只有 2 处一个实心点</button>
        </div>
        <div class="q__fb"><b>解析：</b>x &gt; 2 不含端点 2，画空心圈；大于 2 的部分在 2 右边，箭头向右。它是整整一段，不是单独一个点。</div>
      </div>
      <div class="q">
        <p class="q__stem">4. 不等式 x ≥ −1 的解集中，−1 这个数（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 不是解，因为带等号不算</button>
          <button type="button" data-ok="1">B. 是解，所以端点画实心点</button>
          <button type="button" data-ok="0">C. 无法判断</button>
          <button type="button" data-ok="0">D. 是解，但端点仍画空心圈</button>
        </div>
        <div class="q__fb"><b>解析：</b>−1 ≥ −1 成立，所以 −1 是解；解集包含端点时，数轴上画实心点。</div>
      </div>
      <div class="q">
        <p class="q__stem">5. 数轴上 3 处是空心圈、箭头向左，表示的解集是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. x &gt; 3</button>
          <button type="button" data-ok="0">B. x ≥ 3</button>
          <button type="button" data-ok="1">C. x &lt; 3</button>
          <button type="button" data-ok="0">D. x ≤ 3</button>
        </div>
        <div class="q__fb"><b>解析：</b>空心圈说明不含 3，箭头向左说明取 3 左边的数，所以是 x &lt; 3。</div>
      </div>
    </div>
    <div class="quiz__bar">
      <span id="quizStat">已答 0 / 5 · 答对 0</span>
      <button class="btn" type="button" id="quizReset">重做</button>
    </div>
  </section>
"""

TEACHER = r"""
  <h2>教师模式 · 11.1.1 不等式及其解集</h2>
  <p>2024 人教版七下第十一章 11.1.1（p128–129），教材 1 课时。核对日期 2026-12-01。</p>

  <h3>本节目标</h3>
  <p>说清不等式、不等式的解、解集三个概念；知道解集是数轴上的一段；会区分端点空心与实心，箭头方向与不等号一致。</p>

  <h3>3 分钟开场（可直接念）</h3>
  <p>「方程 x + 1 = 5 的解只有一个 4。不等式 x + 1 &gt; 5 呢？x = 5 行，6 行，10 也行，4.5 也行，数不完。把这所有的数放到数轴上，就是 4 右边的一整段。今天我们先自己点几个数，看它们是不是自己连成一段。」</p>

  <h3>5 个追问</h3>
  <ol>
    <li>「x = 4.5 是 x + 1 &gt; 5 的解吗？」期望：是，5.5 &gt; 5。</li>
    <li>「x = 4 呢？」期望：不是，4 + 1 = 5，不大于 5。</li>
    <li>「解集里有多少个数？」期望：无数个，是 4 右边的一整段。</li>
    <li>「x ≥ 2 时，2 算不算？」期望：算，端点画实心。</li>
    <li>「x &lt; 2 的箭头往哪边？」期望：向左。</li>
  </ol>

  <h3>3 个预设场景</h3>
  <div class="preset-row">
    <button class="tool-btn" type="button" data-preset="ray" data-target="s01" data-note="试点：先点 3、5，再点 0、1，看两类点颜色不同。">点出解集</button>
    <button class="tool-btn" type="button" data-preset="end" data-target="s02" data-note="端点：切到 x ≥ 2，再代入 x = 2。">端点归属</button>
    <button class="tool-btn" type="button" data-preset="arrow" data-target="s02" data-note="方向：x < 2 与 x > 2 对比箭头。">箭头方向</button>
  </div>
  <p id="presetNote">点出解集：成立的点连成段；端点归属：含端点画实心；箭头方向：小于向左。</p>

  <h3>常见学生反应</h3>
  <ol>
    <li>「解集就是 3、4、5 吧？」→ 让他在屏 1 多点几个，4.5 也能点，点不完。</li>
    <li>「为什么 2 不算还要画个圈？」→ 圈表示「这个点空着」，不是解，但它是边界。</li>
    <li>「箭头为什么要画？」→ 表示这一段没有尽头，右边还有无数个数。</li>
  </ol>

  <h3>与板书、题单的衔接</h3>
  <p>板书三行：解 → 一个数；解集 → 一段；数轴 → 空心/实心 + 箭头。题单 6 题：判不等式、判解、画解集、读解集、端点归属、写解集。</p>

  <h3>课后 1 题</h3>
  <p>不等式 x − 1 &lt; 3 的解集是什么？在数轴上怎么画？答：x &lt; 4；4 处空心圈，箭头向左。</p>

  <h3>长春落点</h3>
  <p>2022 年第 3 题、2023 年第 10 题都直接考解集；2021 年第 10 题在解集上数整数解。本节是这三题的第一层。</p>

  <h3>离线使用</h3>
  <p>本页单文件，无网络请求；手机竖屏可用，投影模式在右上角，按 T 开教师模式。</p>
"""

SCRIPT = r"""
(function () {
  "use strict";
  var $ = C6.$, fmt = C6.fmt;

  function axis(svg, x0, unit, min, max, y) {
    var g = C6.svg("g", {}, svg);
    C6.svg("line", { x1: x0 - 22, y1: y, x2: x0 + (max - min) * unit + 26, y2: y, stroke: "#a3541f", "stroke-width": 2 }, g);
    var arrow = C6.svg("polygon", { points: (x0 + (max - min) * unit + 28) + "," + y + " " + (x0 + (max - min) * unit + 16) + "," + (y - 5) + " " + (x0 + (max - min) * unit + 16) + "," + (y + 5), fill: "#a3541f" }, g);
    for (var v = min; v <= max; v++) {
      var x = x0 + (v - min) * unit;
      C6.svg("line", { x1: x, y1: y - 5, x2: x, y2: y + 5, stroke: "#c9b892", "stroke-width": 1.5 }, g);
      C6.svg("text", { x: x, y: y + 24, "font-size": 12, fill: "#96886f", "text-anchor": "middle" }, g).textContent = fmt(v);
    }
    return { g: g, x0: x0, unit: unit, min: min, max: max, y: y, arrow: arrow };
  }
  function X(A, v) { return A.x0 + (v - A.min) * A.unit; }

  /* ---------- 01 解集是数轴上的一段 ---------- */
  var st = $("rayStage");
  if (st) {
    var A = axis(st, 40, 60, -2, 8, 120);
    var bandG = C6.svg("g", { opacity: 0 }, st);
    C6.svg("rect", { x: X(A, 2), y: 106, width: X(A, 8) - X(A, 2) + 18, height: 28, rx: 6, fill: "rgba(163,84,31,.16)" }, bandG);
    C6.svg("line", { x1: X(A, 2), y1: 120, x2: X(A, 8) + 14, y2: 120, stroke: "#a3541f", "stroke-width": 4, "stroke-linecap": "round" }, bandG);
    C6.svg("circle", { cx: X(A, 2), cy: 120, r: 7, fill: "#fffdf8", stroke: "#a3541f", "stroke-width": 2.5 }, bandG);
    C6.svg("polygon", { points: (X(A, 8) + 26) + ",120 " + (X(A, 8) + 12) + ",114 " + (X(A, 8) + 12) + ",126", fill: "#a3541f" }, bandG);
    C6.svg("text", { x: X(A, 2) + 6, y: 96, "font-size": 15, fill: "#83401a", "font-weight": 600 }, bandG).textContent = "x > 2";
    var dotsG = C6.svg("g", {}, st);
    var hit = C6.svg("rect", { x: 18, y: 84, width: 640, height: 80, fill: "transparent", cursor: "crosshair" }, st);
    var trials = [];

    function redrawDots() {
      dotsG.innerHTML = "";
      trials.forEach(function (v) {
        var x = X(A, v), ok = v > 2;
        C6.svg("circle", { cx: x, cy: 120, r: 6, fill: ok ? "#a3541f" : "#fffdf8", stroke: ok ? "#fffdf8" : "#96886f", "stroke-width": ok ? 2 : 2 }, dotsG);
        if (!ok) {
          C6.svg("line", { x1: x - 8, y1: 112, x2: x + 8, y2: 128, stroke: "#96886f", "stroke-width": 1.5 }, dotsG);
          C6.svg("line", { x1: x + 8, y1: 112, x2: x - 8, y2: 128, stroke: "#96886f", "stroke-width": 1.5 }, dotsG);
        }
      });
    }
    function update() {
      redrawDots();
      if (!trials.length) {
        $("rayReadout").innerHTML = "先点一个数试试<small>点在数轴上，系统会代入 x &gt; 2，看它成不成立。</small>";
        return;
      }
      var ok = trials.filter(function (v) { return v > 2; }).length;
      var bad = trials.length - ok;
      $("rayReadout").innerHTML = "已试 " + trials.length + " 个数：成立 " + ok + " 个，不成立 " + bad + " 个" +
        "<small>" + (ok >= 4 ? "成立的点都在 2 的右边，已经连成一段了。按上面的按钮把它们连起来。" : "成立的点都落在 2 的右边；再试几个，看是不是都在这边。") + "</small>";
    }
    hit.addEventListener("pointerdown", function (ev) {
      var p = C6.pt(st, ev);
      var v = Math.round((p.x - A.x0) / A.unit) + A.min;
      v = C6.clamp(v, A.min, A.max);
      if (trials.indexOf(v) >= 0) return;
      trials.push(v);
      bandG.setAttribute("opacity", 0);
      update();
      ev.preventDefault();
    });
    $("rayReveal").addEventListener("click", function () {
      bandG.setAttribute("opacity", 1);
      $("rayReadout").innerHTML = "解集：x &gt; 2，是 2 右边的一整段" +
        "<small>2 处是空心圈（2 不算），箭头向右表示没有尽头。它不是 3、4、5 几个点，而是这一整段。</small>";
    });
    $("rayReset").addEventListener("click", function () {
      trials = [];
      bandG.setAttribute("opacity", 0);
      update();
    });
    update();
  }

  /* ---------- 02 端点空心/实心 ---------- */
  var es = $("endStage");
  if (es) {
    var B = axis(es, 60, 92, -1, 5, 110);
    var bBand = C6.svg("rect", { x: 0, y: 98, width: 0, height: 24, rx: 6, fill: "rgba(163,84,31,.16)" }, es);
    var bLine = C6.svg("line", { x1: 0, y1: 110, x2: 0, y2: 110, stroke: "#a3541f", "stroke-width": 4, "stroke-linecap": "round" }, es);
    var bDot = C6.svg("circle", { cx: 0, cy: 110, r: 7, fill: "#fffdf8", stroke: "#a3541f", "stroke-width": 2.5 }, es);
    var bArrow = C6.svg("polygon", { points: "", fill: "#a3541f" }, es);
    var bLabel = C6.svg("text", { x: 20, y: 40, "font-size": 18, fill: "#83401a", "font-weight": 600 }, es);
    var mode = "gt";

    function drawEnd() {
      var bx = X(B, 2), right = (mode === "gt" || mode === "ge"), filled = (mode === "ge" || mode === "le");
      bBand.setAttribute("x", right ? bx : 30);
      bBand.setAttribute("width", right ? (X(B, 5) + 20 - bx) : (bx - 30));
      bLine.setAttribute("x1", right ? bx : bx);
      bLine.setAttribute("x2", right ? X(B, 5) + 14 : 40);
      bDot.setAttribute("cx", bx);
      bDot.setAttribute("fill", filled ? "#a3541f" : "#fffdf8");
      if (right) {
        bArrow.setAttribute("points", (X(B, 5) + 24) + ",110 " + (X(B, 5) + 10) + ",104 " + (X(B, 5) + 10) + ",116");
      } else {
        bArrow.setAttribute("points", "22,110 36,104 36,116");
      }
      bLabel.textContent = { gt: "x > 2", ge: "x ≥ 2", lt: "x < 2", le: "x ≤ 2" }[mode];
      if (mode === "gt") {
        $("endReadout").innerHTML = "x &gt; 2：2 不算，端点画空心圈，箭头向右" +
          "<small>2 本身不满足「大于 2」，所以这个点空着；它右边的所有数都满足。</small>";
      } else if (mode === "ge") {
        $("endReadout").innerHTML = "x ≥ 2：2 算，端点画实心点，箭头向右" +
          "<small>「≥」读作「大于或等于」，2 = 2 成立，所以端点 2 要涂实。</small>";
      } else if (mode === "lt") {
        $("endReadout").innerHTML = "x &lt; 2：2 不算，端点画空心圈，箭头向左" +
          "<small>小于 2 的数都在 2 左边，所以箭头朝左。</small>";
      } else {
        $("endReadout").innerHTML = "x ≤ 2：2 算，端点画实心点，箭头向左" +
          "<small>「≤」包含等于，端点 2 是解，要涂实。</small>";
      }
    }
    var chips = $("endChips").querySelectorAll(".chip");
    chips.forEach(function (c) {
      c.addEventListener("click", function () {
        chips.forEach(function (x) { x.classList.toggle("is-on", x === c); });
        mode = c.getAttribute("data-mode");
        drawEnd();
      });
    });
    $("endTest").addEventListener("click", function () {
      var inSet = (mode === "gt" || mode === "ge");
      $("endReadout").innerHTML = "代入 x = 2：2 " + (inSet ? "≥" : ">") + " 2 " + (inSet ? "成立" : "不成立") +
        "<small>" + (inSet ? "2 在解集里，所以端点画实心点。" : "2 不在解集里，所以端点画空心圈。") + "</small>";
      bDot.setAttribute("stroke-width", 4.5);
      setTimeout(function () { bDot.setAttribute("stroke-width", 2.5); }, 700);
    });
    drawEnd();
  }
})();
"""
