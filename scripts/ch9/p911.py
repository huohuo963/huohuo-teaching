# -*- coding: utf-8 -*-
"""9.1.1 平面直角坐标系的概念（2 屏：一对数一个点 / 象限与轴）"""

TITLE = "平面直角坐标系的概念"
SUBTITLE = "一对有顺序的数，定一个点；顺序换了，点就换了地方。"

GOAL = "本节做两件事：在方格座位上点一个格子，看一对数怎么对应一个点，再把两个数换顺序，看点跑到哪；拖一个点穿过四个象限，看象限、坐标、到两条轴的距离怎么一起变。两屏对应课本 p71 的有序数对与 p72 的象限、一一对应。"

SECTIONS = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>一对数，一个点</h2></div>
    <p class="sec-sub">点任意一个座位，读数条会写出它的有序数对；再按「交换顺序」。</p>
    <div class="card">
      <div class="stage stage--plane"><svg id="seatStage" viewBox="0 0 560 520" role="img" aria-label="方格座位与有序数对"></svg></div>
      <div class="preset-row">
        <button class="btn btn--primary" type="button" id="swapBtn">交换两个数的顺序</button>
      </div>
      <div class="readout" id="seatReadout"></div>
      <div class="side-note"><b>课本 p71：</b>有顺序的两个数 a 与 b 组成的数对，叫作有序数对。<br><b>课本 p72：</b>对于坐标平面内任意一点 M，都有唯一的一对有序实数 (x, y) 和它对应；反过来，对于任意一对有序实数 (x, y)，在坐标平面内都有唯一的一点 M 和它对应。</div>
    </div>
  </section>

  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>四个象限与两条轴</h2></div>
    <p class="sec-sub">拖圆点穿过四个象限，注意拖到轴上时「象限」那一格会变。</p>
    <div class="card">
      <div class="stage stage--plane"><svg id="quadStage" viewBox="0 0 520 520" role="img" aria-label="平面直角坐标系与四个象限"></svg></div>
      <div class="cards" id="quadChips">
        <button type="button" data-q="1">第一象限</button>
        <button type="button" data-q="2">第二象限</button>
        <button type="button" data-q="3">第三象限</button>
        <button type="button" data-q="4">第四象限</button>
      </div>
      <div class="readgrid">
        <div class="cell"><small>点的坐标</small><b id="qCoord">(3, 3)</b></div>
        <div class="cell"><small>所在象限</small><b id="qQuad">第一象限</b></div>
        <div class="cell"><small>到 x 轴的距离</small><b id="qDx">3</b></div>
        <div class="cell"><small>到 y 轴的距离</small><b id="qDy">3</b></div>
      </div>
      <p class="note"><b>课本 p72：</b>两条坐标轴把坐标平面分成四个象限，<b>坐标轴上的点不属于任何象限</b>。到 x 轴的距离看纵坐标，到 y 轴的距离看横坐标，别写反。</p>
    </div>
  </section>

  <section id="s03">
    <div class="sec-head"><span class="sec-no">03</span><h2>四个常见错误</h2></div>
    <div class="mis-grid">
      <div class="mis"><div class="mis__wrong">错误 01</div><h3>(2,3) 和 (3,2) 是同一个点</h3><p>不是。第一个数管左右，第二个数管上下；顺序换了，点就换了位置。</p></div>
      <div class="mis"><div class="mis__wrong">错误 02</div><h3>坐标轴上的点也算某个象限</h3><p>x 轴、y 轴上的点<b>不属于任何象限</b>；(0,3) 在 y 轴上，不在第一象限。</p></div>
      <div class="mis"><div class="mis__wrong">错误 03</div><h3>到 x 轴的距离写成横坐标</h3><p>到 x 轴的距离是<b>纵坐标的绝对值</b>，到 y 轴的距离才是横坐标的绝对值。</p></div>
      <div class="mis"><div class="mis__wrong">错误 04</div><h3>一个点可以有两对坐标</h3><p>坐标系定了，点的坐标就唯一；只有换原点，坐标才会变（下一节就做）。</p></div>
    </div>
  </section>

  <section id="s04">
    <div class="sec-head"><span class="sec-no">04</span><h2>小结与中考连接</h2></div>
    <div class="conclusion">
      两句话：<b>先横后纵，一对数定一个点</b>；<b>象限看符号，轴上的点不属于任何象限</b>。
      <p class="transfer"><b>最容易丢分：</b>把 (2,3) 写成 (3,2)；(0,3) 选成第一象限；到 x 轴的距离用横坐标。</p>
      <div class="exam">
        <b>长春近年落点：</b>2021–2025 五年没有单独考「象限判断」，但坐标平面是每年第 8 题（反比例函数）与第 24 题（二次函数）的固定背景。读坐标、写坐标这一步不熟，后面的函数题连图都读不下去。<br>
        <b>教材复习题原型：</b>写出图中各点的坐标；判断点在第几象限；已知点到两轴的距离求坐标；说明 (a,b) 与 (b,a) 是否同一点。
      </div>
    </div>
  </section>

  <section id="quizSec">
    <div class="sec-head"><span class="sec-no">05</span><h2>当堂检测：5 题</h2></div>
    <p class="sec-sub">选中即判对错，下面有解析。做完可重做；不计入任何记录。</p>
    <div class="quiz" id="quiz">
      <div class="q">
        <p class="q__stem">1. 点 A(3, −2) 在（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 第一象限</button>
          <button type="button" data-ok="0">B. 第二象限</button>
          <button type="button" data-ok="0">C. 第三象限</button>
          <button type="button" data-ok="1">D. 第四象限</button>
        </div>
        <div class="q__fb"><b>解析：</b>横坐标为正、纵坐标为负，是第四象限的符号特征 (+, −)。</div>
      </div>
      <div class="q">
        <p class="q__stem">2. 点 B(0, 5) 在（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 第一象限</button>
          <button type="button" data-ok="0">B. 第二象限</button>
          <button type="button" data-ok="1">C. y 轴上</button>
          <button type="button" data-ok="0">D. x 轴上</button>
        </div>
        <div class="q__fb"><b>解析：</b>横坐标是 0，点在 y 轴上。坐标轴上的点不属于任何象限。</div>
      </div>
      <div class="q">
        <p class="q__stem">3. 点 P 到 x 轴的距离是 3，到 y 轴的距离是 2，且 P 在第二象限，则 P 的坐标是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. (3, 2)</button>
          <button type="button" data-ok="0">B. (−3, 2)</button>
          <button type="button" data-ok="1">C. (−2, 3)</button>
          <button type="button" data-ok="0">D. (2, −3)</button>
        </div>
        <div class="q__fb"><b>解析：</b>到 x 轴的距离是纵坐标的绝对值 3，到 y 轴的距离是横坐标的绝对值 2；第二象限横负纵正，所以是 (−2, 3)。</div>
      </div>
      <div class="q">
        <p class="q__stem">4. 下列关于 (2, 3) 与 (3, 2) 的说法，正确的是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 是同一个点</button>
          <button type="button" data-ok="1">B. 是两个不同的点</button>
          <button type="button" data-ok="0">C. 都在第一象限，所以无法区分</button>
          <button type="button" data-ok="0">D. 只有 (2, 3) 是点</button>
        </div>
        <div class="q__fb"><b>解析：</b>有序数对的「有序」就是不能换位置。(2,3) 与 (3,2) 都在第一象限，但位置不同。</div>
      </div>
      <div class="q">
        <p class="q__stem">5. 若点 M(a, b) 在 x 轴上，则（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. a = 0</button>
          <button type="button" data-ok="0">B. a = b = 0</button>
          <button type="button" data-ok="1">C. b = 0</button>
          <button type="button" data-ok="0">D. a 与 b 都不为 0</button>
        </div>
        <div class="q__fb"><b>解析：</b>x 轴上的点纵坐标为 0，即 b = 0；a = 0 是 y 轴上的点（原点两者都对）。</div>
      </div>
    </div>
    <div class="quiz__bar">
      <span id="quizStat">已答 0 / 5 · 答对 0</span>
      <button class="btn" type="button" id="quizReset">重做</button>
    </div>
  </section>
"""

TEACHER = r"""
  <h2>教师模式 · 9.1.1 平面直角坐标系的概念</h2>
  <p>2024 人教版七下第九章 9.1.1（p71–73），教材 1 课时。核对日期 2026-12-01。</p>

  <h3>本节目标</h3>
  <p>能说清有序数对「有序」在哪里；会把点写成 (x,y)、把 (x,y) 落到格点上；知道四个象限的符号与「坐标轴上的点不属于任何象限」；分得清「到 x 轴的距离」与横坐标。</p>

  <h3>3 分钟开场（可直接念）</h3>
  <p>「电影院找座位，票上写 3 排 2 号。如果只写一个数，你找不到；如果写成 2 排 3 号，你坐到了另一个位置。所以描述位置必须用一对数，而且顺序不能换。」</p>

  <h3>5 个追问</h3>
  <ol>
    <li>「(2,3) 和 (3,2) 是同一个座位吗？」期望：不是，第一个数管列，第二个数管排。</li>
    <li>「x 轴上的点，哪个坐标一定是 0？」期望：纵坐标 b = 0。</li>
    <li>「(0,3) 在第一象限吗？」期望：不在，在 y 轴上，不属于任何象限。</li>
    <li>「点 (−2,3) 到 x 轴的距离是几？」期望：3，看纵坐标。</li>
    <li>「坐标轴上的点有几个坐标是 0？」期望：至少一个；原点是两个都为 0。</li>
  </ol>

  <h3>3 个预设场景</h3>
  <div class="preset-row">
    <button class="tool-btn" type="button" data-preset="standard" data-target="s01" data-note="标准例：点 (3,2)，再交换顺序，看它跳到 (2,3)。">标准例</button>
    <button class="tool-btn" type="button" data-preset="axis" data-target="s02" data-note="轴上例：把点拖到 x 轴，看象限变成「不属于」。">轴上例</button>
    <button class="tool-btn" type="button" data-preset="quad" data-target="s02" data-note="象限例：依次点四个象限按钮，看符号。">象限例</button>
  </div>
  <p id="presetNote">标准例：交换顺序；轴上例：拖到边界；象限例：四个符号。</p>

  <h3>常见学生反应</h3>
  <ol>
    <li>「(2,3) 和 (3,2) 长得差不多。」→ 让他在座位上各点一次，看圆点落在两个格子。</li>
    <li>「(0,3) 也在第一象限吧？」→ 拖到 y 轴，象限格显示「不属于」。</li>
    <li>「到 x 轴的距离不是看 x 吗？」→ 拖到 (0,4)，到 x 轴距离是 4，横坐标却是 0。</li>
  </ol>

  <h3>与板书、题单的衔接</h3>
  <p>板书左侧画一个坐标系，标四个象限的符号；右侧写「点 ↔ 有序数对」与「轴上的点不属于象限」。题单 6 题：写坐标、判象限、轴上的点、距离反求、顺序比较、原点。</p>

  <h3>课后 1 题</h3>
  <p>点 P(2a−1, a+3) 在 y 轴上，求 P 的坐标。由 2a−1 = 0 得 a = 1/2，纵坐标 3.5，P(0, 3.5)。</p>

  <h3>离线使用</h3>
  <p>本页单文件，无网络请求；手机竖屏可用，投影模式在右上角，按 T 开教师模式。</p>
"""

SCRIPT = r"""
(function () {
  "use strict";
  var $ = C6.$, fmt = C6.fmt;

  /* ---------- 01 方格座位 ---------- */
  var seat = $("seatStage");
  if (seat) {
    var N = 6, U = 60, OX = 100, OY = 440;
    var g = C6.svg("g", {}, seat);
    for (var i = 0; i <= N; i++) {
      C6.svg("line", { x1: OX + i * U, y1: OY - N * U, x2: OX + i * U, y2: OY, stroke: "#e0d5be", "stroke-width": 1 }, g);
      C6.svg("line", { x1: OX, y1: OY - i * U, x2: OX + N * U, y2: OY - i * U, stroke: "#e0d5be", "stroke-width": 1 }, g);
    }
    C6.svg("line", { x1: 80, y1: OY, x2: OX + N * U + 26, y2: OY, stroke: "#a3541f", "stroke-width": 2 }, g);
    C6.svg("line", { x1: OX, y1: OY + 26, x2: OX, y2: OY - N * U - 16, stroke: "#a3541f", "stroke-width": 2 }, g);
    C6.svg("path", { d: "M" + (OX + N * U + 26) + " " + OY + " l-10 -5 l0 10 z", fill: "#a3541f" }, g);
    C6.svg("path", { d: "M" + OX + " " + (OY - N * U - 16) + " l-5 10 l10 0 z", fill: "#a3541f" }, g);
    var xLab = C6.svg("text", { x: OX + N * U + 10, y: OY - 10, "font-size": 14, fill: "#83401a" }, g);
    xLab.textContent = "x（列）";
    var yLab = C6.svg("text", { x: OX + 10, y: OY - N * U - 8, "font-size": 14, fill: "#83401a" }, g);
    yLab.textContent = "y（排）";
    for (var t = 1; t <= N; t++) {
      var tx = C6.svg("text", { x: OX + (t - 0.5) * U, y: OY + 20, "font-size": 12, fill: "#96886f", "text-anchor": "middle" }, g);
      tx.textContent = String(t);
      var ty = C6.svg("text", { x: OX - 10, y: OY - (t - 0.5) * U + 4, "font-size": 12, fill: "#96886f", "text-anchor": "end" }, g);
      ty.textContent = String(t);
    }
    var mk = C6.svg("g", {}, g);
    C6.svg("circle", { r: 15, fill: "#a3541f", opacity: .92 }, mk);
    var mkT = C6.svg("text", { "font-size": 15, fill: "#fff8ec", "text-anchor": "middle", "font-weight": 600 }, mk);
    var pair = [3, 2];

    function seatUpd() {
      var a = pair[0], b = pair[1];
      mk.setAttribute("transform", "translate(" + (OX + (a - 0.5) * U) + "," + (OY - (b - 0.5) * U) + ")");
      mkT.setAttribute("y", 5);
      mkT.textContent = a + "," + b;
      $("seatReadout").innerHTML = "第 " + a + " 列、第 " + b + " 排 → (" + a + ", " + b + ")" +
        "<small>两个数换了顺序，就是另一个座位：(2,3) 与 (3,2) 不同</small>";
    }
    function seatAt(ev) {
      var r = seat.getBoundingClientRect();
      var sx = (ev.clientX - r.left) * 560 / r.width;
      var sy = (ev.clientY - r.top) * 520 / r.height;
      var a = Math.floor((sx - OX) / U) + 1;
      var b = Math.floor((OY - sy) / U) + 1;
      if (a < 1 || a > N || b < 1 || b > N) return;
      pair = [a, b];
      seatUpd();
    }
    seat.addEventListener("pointerdown", seatAt);
    $("swapBtn").addEventListener("click", function () {
      pair = [pair[1], pair[0]];
      seatUpd();
    });
    seatUpd();
  }

  /* ---------- 02 象限 ---------- */
  var quad = $("quadStage");
  if (quad) {
    var U2 = 42, CX = 260, CY = 260, LIM = 5;
    var qg = C6.svg("g", {}, quad);
    for (var k = -LIM; k <= LIM; k++) {
      if (k === 0) continue;
      C6.svg("line", { x1: CX + k * U2, y1: CY - LIM * U2, x2: CX + k * U2, y2: CY + LIM * U2, stroke: "#ece3d0", "stroke-width": 1 }, qg);
      C6.svg("line", { x1: CX - LIM * U2, y1: CY + k * U2, x2: CX + LIM * U2, y2: CY + k * U2, stroke: "#ece3d0", "stroke-width": 1 }, qg);
    }
    C6.svg("line", { x1: CX - LIM * U2 - 18, y1: CY, x2: CX + LIM * U2 + 18, y2: CY, stroke: "#a3541f", "stroke-width": 2 }, qg);
    C6.svg("line", { x1: CX, y1: CY + LIM * U2 + 18, x2: CX, y2: CY - LIM * U2 - 18, stroke: "#a3541f", "stroke-width": 2 }, qg);
    C6.svg("path", { d: "M" + (CX + LIM * U2 + 18) + " " + CY + " l-10 -5 l0 10 z", fill: "#a3541f" }, qg);
    C6.svg("path", { d: "M" + CX + " " + (CY - LIM * U2 - 18) + " l-5 10 l10 0 z", fill: "#a3541f" }, qg);
    C6.svg("text", { x: CX + LIM * U2 + 12, y: CY + 20, "font-size": 13, fill: "#83401a" }, qg).textContent = "x";
    C6.svg("text", { x: CX + 10, y: CY - LIM * U2 - 22, "font-size": 13, fill: "#83401a" }, qg).textContent = "y";
    C6.svg("text", { x: CX + 6, y: CY + 18, "font-size": 12, fill: "#96886f" }, qg).textContent = "O";
    var qnames = { "1": "Ⅰ", "2": "Ⅱ", "3": "Ⅲ", "4": "Ⅳ" };
    var qpos = { "1": [1, 1], "2": [-1, 1], "3": [-1, -1], "4": [1, -1] };
    Object.keys(qpos).forEach(function (key) {
      var p = qpos[key];
      C6.svg("text", { x: CX + p[0] * 3.4 * U2, y: CY - p[1] * 3.5 * U2, "font-size": 22, fill: "#c9b892", "text-anchor": "middle", "font-family": "serif" }, qg).textContent = qnames[key];
    });
    var qpt = C6.svg("g", {}, qg);
    C6.svg("circle", { r: 11, fill: "#a3541f", stroke: "#fffdf8", "stroke-width": 2, cursor: "grab" }, qpt);
    var qlab = C6.svg("text", { "font-size": 14, fill: "#83401a", "text-anchor": "middle" }, qpt);
    var point = [3, 3], dragging = false;

    function qUpd() {
      var x = point[0], y = point[1];
      qpt.setAttribute("transform", "translate(" + (CX + x * U2) + "," + (CY - y * U2) + ")");
      qlab.setAttribute("y", -18);
      qlab.textContent = "(" + fmt(x) + "," + fmt(y) + ")";
      $("qCoord").textContent = "(" + fmt(x) + ", " + fmt(y) + ")";
      var qi = $("qQuad"), c1 = $("qDx"), c2 = $("qDy");
      qi.parentNode.classList.remove("is-off");
      if (x === 0 && y === 0) {
        qi.textContent = "原点";
        qi.parentNode.classList.add("is-off");
      } else if (x === 0 || y === 0) {
        qi.textContent = "坐标轴上，不属于任何象限";
        qi.parentNode.classList.add("is-off");
      } else if (x > 0 && y > 0) {
        qi.textContent = "第一象限";
      } else if (x < 0 && y > 0) {
        qi.textContent = "第二象限";
      } else if (x < 0 && y < 0) {
        qi.textContent = "第三象限";
      } else {
        qi.textContent = "第四象限";
      }
      c1.textContent = fmt(Math.abs(y));
      c2.textContent = fmt(Math.abs(x));
    }
    function qMove(ev) {
      var r = quad.getBoundingClientRect();
      var sx = (ev.clientX - r.left) * 520 / r.width;
      var sy = (ev.clientY - r.top) * 520 / r.height;
      var x = Math.round((sx - CX) / U2);
      var y = Math.round((CY - sy) / U2);
      point = [C6.clamp(x, -LIM, LIM), C6.clamp(y, -LIM, LIM)];
      qUpd();
    }
    qpt.addEventListener("pointerdown", function (ev) {
      dragging = true;
      ev.preventDefault();
      if (qpt.setPointerCapture) qpt.setPointerCapture(ev.pointerId);
    });
    quad.addEventListener("pointermove", function (ev) { if (dragging) qMove(ev); });
    quad.addEventListener("pointerup", function () { dragging = false; });
    quad.addEventListener("pointercancel", function () { dragging = false; });
    quad.addEventListener("pointerdown", function (ev) {
      if (dragging) return;
      dragging = true;
      qMove(ev);
    });
    $("quadChips").addEventListener("click", function (ev) {
      var b = ev.target.closest("button[data-q]");
      if (!b) return;
      var p = qpos[b.getAttribute("data-q")];
      point = [p[0] * 3, p[1] * 3];
      Array.prototype.forEach.call($("quadChips").querySelectorAll("button"), function (x) {
        x.classList.toggle("is-on", x === b);
      });
      qUpd();
    });
    qUpd();
  }
})();
"""
