# -*- coding: utf-8 -*-
"""9.2.2 用坐标表示平移（2 屏：点的平移 / 图形的平移）"""

TITLE = "用坐标表示平移"
SUBTITLE = "左右只动横坐标，上下只动纵坐标；整个图形一起动，形状不变。"

GOAL = "本节做两件事：按方向键让一个点走格，看每次只有一列坐标在变；拖整个三角形平移，看三个顶点同步加减、形状大小不变。对应课本 p81 的点的平移规律与 p82–85 的图形平移。"

SECTIONS = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>点怎么移，坐标怎么变</h2></div>
    <p class="sec-sub">按方向键让 P 走一格；看读数条里哪一列在变、哪一列没动。</p>
    <div class="card">
      <div class="stage stage--plane"><svg id="moveStage" viewBox="0 0 660 520" role="img" aria-label="点的平移与坐标变化"></svg></div>
      <div class="toolgrid" id="moveBtns">
        <button type="button" data-d="left">← 左移 1</button>
        <button type="button" data-d="right">右移 1 →</button>
        <button type="button" data-d="up">↑ 上移 1</button>
        <button type="button" data-d="down">↓ 下移 1</button>
      </div>
      <div class="readout" id="moveReadout"></div>
      <div class="preset-row">
        <button class="btn" type="button" id="moveReset">回到起点</button>
      </div>
      <p class="note"><b>课本 p81：</b>将点 (x, y) 向右（或左）平移 a 个单位长度，可以得到对应点 (x+a, y)（或 (x−a, y)）；将点 (x, y) 向上（或下）平移 b 个单位长度，可以得到对应点 (x, y+b)（或 (x, y−b)）。</p>
    </div>
  </section>

  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>整个图形一起移，再由坐标反推</h2></div>
    <p class="sec-sub">拖三角形平移；看三个顶点的坐标是不是加同一个数。</p>
    <div class="card">
      <div class="stage stage--plane"><svg id="triStage" viewBox="0 0 560 520" role="img" aria-label="图形的平移"></svg></div>
      <div class="readout" id="triReadout"></div>
      <div class="preset-row">
        <button class="btn" type="button" id="triReset">回到原位</button>
      </div>
      <p class="note"><b>课本 p82–84：</b>对一个图形进行平移，这个图形上所有点的坐标都要发生相应的变化；图形的形状、大小不变。<b>反过来</b>，看两组对应点的坐标差，就能说出平移的方向和距离。</p>
    </div>
  </section>

  <section id="s03">
    <div class="sec-head"><span class="sec-no">03</span><h2>四个常见错误</h2></div>
    <div class="mis-grid">
      <div class="mis"><div class="mis__wrong">错误 01</div><h3>左加右减</h3><p>向右是横坐标<b>加</b>，向左是<b>减</b>；记反了整道题都错。</p></div>
      <div class="mis"><div class="mis__wrong">错误 02</div><h3>上下平移去改横坐标</h3><p>上下只动纵坐标，横坐标不变；左右只动横坐标，纵坐标不变。</p></div>
      <div class="mis"><div class="mis__wrong">错误 03</div><h3>图形平移只改一个顶点</h3><p>图形平移是<b>所有点</b>一起移；只改一个顶点，图形就变形了。</p></div>
      <div class="mis"><div class="mis__wrong">错误 04</div><h3>由坐标反推时看错方向</h3><p>横坐标差为正向右、为负向左；纵坐标差为正向上、为负向下。</p></div>
    </div>
  </section>

  <section id="s04">
    <div class="sec-head"><span class="sec-no">04</span><h2>小结与中考连接</h2></div>
    <div class="conclusion">
      两句话：<b>左右改 x，上下改 y；方向与加减要对上</b>；<b>图形平移 = 所有顶点加同一个数，形状大小不变</b>。
      <p class="transfer"><b>最容易丢分：</b>左右加减记反；上下平移去改 x；只移一个顶点；由坐标反推时符号看错。</p>
      <div class="exam">
        <b>长春真题回看：</b>2021 第 13 题（填空 3 分）直接考「沿 x 轴正方向连续平移，求点的坐标」；2024、2025 第 8 题都用「直线沿 y 轴向上平移」作条件。平移是本章唯一连续落地的知识。<br>
        <b>教材复习题原型：</b>点平移后的坐标；图形平移后顶点坐标；由两组对应点坐标反推平移；平移后求线段长或面积。
      </div>
    </div>
  </section>

  <section id="quizSec">
    <div class="sec-head"><span class="sec-no">05</span><h2>当堂检测：5 题</h2></div>
    <p class="sec-sub">选中即判对错，下面有解析。做完可重做；不计入任何记录。</p>
    <div class="quiz" id="quiz">
      <div class="q">
        <p class="q__stem">1. 点 P(−2, 3) 向右平移 4 个单位长度，得到的点的坐标是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. (−6, 3)</button>
          <button type="button" data-ok="1">B. (2, 3)</button>
          <button type="button" data-ok="0">C. (−2, 7)</button>
          <button type="button" data-ok="0">D. (−2, −1)</button>
        </div>
        <div class="q__fb"><b>解析：</b>向右平移只改横坐标，−2 + 4 = 2，纵坐标不变，得 (2,3)。</div>
      </div>
      <div class="q">
        <p class="q__stem">2. 点 Q(1, −2) 向上平移 3 个单位长度，得到的点的坐标是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. (4, −2)</button>
          <button type="button" data-ok="0">B. (1, −5)</button>
          <button type="button" data-ok="1">C. (1, 1)</button>
          <button type="button" data-ok="0">D. (4, 1)</button>
        </div>
        <div class="q__fb"><b>解析：</b>向上平移只改纵坐标，−2 + 3 = 1，横坐标不变，得 (1,1)。</div>
      </div>
      <div class="q">
        <p class="q__stem">3. 点 A(2, 1) 平移到 A′(5, −2)，平移方式是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 向右 3 个单位，向上 3 个单位</button>
          <button type="button" data-ok="1">B. 向右 3 个单位，向下 3 个单位</button>
          <button type="button" data-ok="0">C. 向左 3 个单位，向下 3 个单位</button>
          <button type="button" data-ok="0">D. 向右 7 个单位，向下 1 个单位</button>
        </div>
        <div class="q__fb"><b>解析：</b>横坐标 5 − 2 = 3，向右 3；纵坐标 −2 − 1 = −3，向下 3。</div>
      </div>
      <div class="q">
        <p class="q__stem">4. 把一个三角形整体平移后，下列不变的是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 各顶点的横坐标</button>
          <button type="button" data-ok="0">B. 各顶点的纵坐标</button>
          <button type="button" data-ok="1">C. 三角形的形状和大小</button>
          <button type="button" data-ok="0">D. 顶点的坐标</button>
        </div>
        <div class="q__fb"><b>解析：</b>平移只改位置，不改形状、大小；三个顶点的坐标都变了。</div>
      </div>
      <div class="q">
        <p class="q__stem">5. 三角形 ABC 的三个顶点都向右平移 2 个单位、向上平移 1 个单位，相当于（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 只平移了一个顶点</button>
          <button type="button" data-ok="1">B. 整个三角形向右 2、向上 1 平移</button>
          <button type="button" data-ok="0">C. 整个三角形向右 1、向上 2 平移</button>
          <button type="button" data-ok="0">D. 三角形被放大了</button>
        </div>
        <div class="q__fb"><b>解析：</b>每个顶点都加 (2,1)，就是整个图形作一次平移；形状大小不变。</div>
      </div>
    </div>
    <div class="quiz__bar">
      <span id="quizStat">已答 0 / 5 · 答对 0</span>
      <button class="btn" type="button" id="quizReset">重做</button>
    </div>
  </section>
"""

TEACHER = r"""
  <h2>教师模式 · 9.2.2 用坐标表示平移</h2>
  <p>2024 人教版七下第九章 9.2.2（p81–85），教材 2 课时（第 1 课时点的平移，第 2 课时图形平移与反推）。核对日期 2026-12-01。</p>

  <h3>本节目标</h3>
  <p>记住「右加左减、上加下减」，并知道加的是哪个坐标；会把图形平移转化为所有顶点坐标的同一变化；会由两组对应点坐标反推平移方向与距离。</p>

  <h3>3 分钟开场（可直接念）</h3>
  <p>「点 P 在 (−2,1)，向右走 3 格，它现在在哪？只有横坐标变了，纵坐标一直没动。如果我把整个三角形往右挪，是不是每个顶点都加 3？今天就用格子看这件事。」</p>

  <h3>5 个追问</h3>
  <ol>
    <li>「向右平移，哪个坐标变？」期望：横坐标加，纵坐标不变。</li>
    <li>「向上平移 3，是 y 加 3 还是 x 加 3？」期望：y 加 3。</li>
    <li>「A(2,1) 到 A′(5,−2)，怎么移？」期望：向右 3、向下 3。</li>
    <li>「图形平移，能不能只移一个顶点？」期望：不能，所有点一起移。</li>
    <li>「平移后三角形的面积变吗？」期望：不变。</li>
  </ol>

  <h3>3 个预设场景</h3>
  <div class="preset-row">
    <button class="tool-btn" type="button" data-preset="standard" data-target="s01" data-note="标准例：右移 3 格，看 x 加 3、y 不动。">标准例</button>
    <button class="tool-btn" type="button" data-preset="error" data-target="s01" data-note="易错例：上移时盯住 x 那一列，它一直没变。">易错例</button>
    <button class="tool-btn" type="button" data-preset="shape" data-target="s02" data-note="图形例：拖三角形，三个顶点坐标一起变。">图形例</button>
  </div>
  <p id="presetNote">标准例：横坐标；易错例：纵坐标；图形例：三个顶点。</p>

  <h3>常见学生反应</h3>
  <ol>
    <li>「左加右减。」→ 让他右移一格，x 从 −2 变 −1，是加不是减。</li>
    <li>「上移也要改 x 吧？」→ 读数条的 x 一列不动。</li>
    <li>「图形平移就是挪一个点。」→ 拖三角形，三个顶点同时变。</li>
  </ol>

  <h3>与板书、题单的衔接</h3>
  <p>板书四行：右 (x+a,y)、左 (x−a,y)、上 (x,y+b)、下 (x,y−b)，每行只标一个变化的坐标。题单 6 题：点平移、图形平移、反推、判断、求边长、求面积。</p>

  <h3>课后 1 题</h3>
  <p>把三角形 ABC 向右平移 3 个单位、向下平移 2 个单位得到 A′B′C′。若 A(−1,4)，求 A′ 的坐标。答：(2,2)。</p>

  <h3>长春落点</h3>
  <p>2021 第 13 题（填空 3 分）直接考连续平移求坐标；2024、2025 第 8 题都用「直线沿 y 轴向上平移」作条件。本节是本章最该练熟的一节。</p>

  <h3>离线使用</h3>
  <p>本页单文件，无网络请求；手机竖屏可用，投影模式在右上角，按 T 开教师模式。</p>
"""

SCRIPT = r"""
(function () {
  "use strict";
  var $ = C6.$, fmt = C6.fmt;

  /* ---------- 01 点的平移 ---------- */
  var mv = $("moveStage");
  if (mv) {
    var U = 44, CX = 330, CY = 260, LIM = 5;
    var g = C6.svg("g", {}, mv);
    for (var k = -LIM; k <= LIM; k++) {
      C6.svg("line", { x1: CX + k * U, y1: CY - LIM * U, x2: CX + k * U, y2: CY + LIM * U, stroke: "#ece3d0", "stroke-width": 1 }, g);
      C6.svg("line", { x1: CX - LIM * U, y1: CY + k * U, x2: CX + LIM * U, y2: CY + k * U, stroke: "#ece3d0", "stroke-width": 1 }, g);
    }
    C6.svg("line", { x1: CX - LIM * U - 20, y1: CY, x2: CX + LIM * U + 20, y2: CY, stroke: "#a3541f", "stroke-width": 2 }, g);
    C6.svg("line", { x1: CX, y1: CY + LIM * U + 20, x2: CX, y2: CY - LIM * U - 20, stroke: "#a3541f", "stroke-width": 2 }, g);
    C6.svg("path", { d: "M" + (CX + LIM * U + 20) + " " + CY + " l-10 -5 l0 10 z", fill: "#a3541f" }, g);
    C6.svg("path", { d: "M" + CX + " " + (CY - LIM * U - 20) + " l-5 10 l10 0 z", fill: "#a3541f" }, g);
    C6.svg("text", { x: CX + LIM * U + 14, y: CY + 20, "font-size": 13, fill: "#83401a" }, g).textContent = "x";
    C6.svg("text", { x: CX + 10, y: CY - LIM * U - 24, "font-size": 13, fill: "#83401a" }, g).textContent = "y";
    for (var t = -LIM; t <= LIM; t++) {
      if (t === 0) continue;
      C6.svg("text", { x: CX + t * U, y: CY + 18, "font-size": 11.5, fill: "#96886f", "text-anchor": "middle" }, g).textContent = String(t).replace("-", "−");
      C6.svg("text", { x: CX - 9, y: CY - t * U + 4, "font-size": 11.5, fill: "#96886f", "text-anchor": "end" }, g).textContent = String(t).replace("-", "−");
    }
    var start = [-2, 1], pt = [-2, 1], trail = [start.slice()];
    var trailLine = C6.svg("polyline", { fill: "none", stroke: "#c9a06a", "stroke-width": 2, "stroke-dasharray": "5 4" }, g);
    var dot = C6.svg("g", {}, g);
    C6.svg("circle", { r: 10, fill: "#a3541f", stroke: "#fffdf8", "stroke-width": 2 }, dot);
    var dotLab = C6.svg("text", { "font-size": 13.5, fill: "#83401a", "text-anchor": "middle" }, dot);
    var startMark = C6.svg("circle", { r: 4, fill: "#96886f" }, g);

    function mvUpd() {
      var x = pt[0], y = pt[1];
      dot.setAttribute("transform", "translate(" + (CX + x * U) + "," + (CY - y * U) + ")");
      dotLab.setAttribute("y", -16);
      dotLab.textContent = "P(" + fmt(x) + "," + fmt(y) + ")";
      startMark.setAttribute("cx", CX + start[0] * U);
      startMark.setAttribute("cy", CY - start[1] * U);
      trailLine.setAttribute("points", trail.map(function (p) { return (CX + p[0] * U) + "," + (CY - p[1] * U); }).join(" "));
      var dx = x - start[0], dy = y - start[1];
      var parts = [];
      if (dx) parts.push("横坐标 " + (dx > 0 ? "+" : "−") + Math.abs(dx));
      if (dy) parts.push("纵坐标 " + (dy > 0 ? "+" : "−") + Math.abs(dy));
      $("moveReadout").innerHTML = "起点 (" + fmt(start[0]) + ", " + fmt(start[1]) + ") → 现在 (" + fmt(x) + ", " + fmt(y) + ")" +
        "<small>" + (parts.length ? parts.join("，") + "；另一列没有动" : "还在起点，按方向键走一格") + "</small>";
    }
    $("moveBtns").addEventListener("click", function (ev) {
      var b = ev.target.closest("button[data-d]");
      if (!b) return;
      var d = b.getAttribute("data-d");
      var nx = pt[0], ny = pt[1];
      if (d === "left") nx -= 1;
      if (d === "right") nx += 1;
      if (d === "up") ny += 1;
      if (d === "down") ny -= 1;
      if (nx < -LIM || nx > LIM || ny < -LIM || ny > LIM) return;
      pt = [nx, ny];
      trail.push(pt.slice());
      mvUpd();
    });
    $("moveReset").addEventListener("click", function () {
      pt = start.slice();
      trail = [start.slice()];
      mvUpd();
    });
    mvUpd();
  }

  /* ---------- 02 图形平移 ---------- */
  var tri = $("triStage");
  if (tri) {
    var U2 = 40, TX = 280, TY = 260, L2 = 6;
    var tg = C6.svg("g", {}, tri);
    for (var k2 = -L2; k2 <= L2; k2++) {
      C6.svg("line", { x1: TX + k2 * U2, y1: TY - L2 * U2, x2: TX + k2 * U2, y2: TY + L2 * U2, stroke: "#ece3d0", "stroke-width": 1 }, tg);
      C6.svg("line", { x1: TX - L2 * U2, y1: TY + k2 * U2, x2: TX + L2 * U2, y2: TY + k2 * U2, stroke: "#ece3d0", "stroke-width": 1 }, tg);
    }
    C6.svg("line", { x1: TX - L2 * U2 - 16, y1: TY, x2: TX + L2 * U2 + 16, y2: TY, stroke: "#a3541f", "stroke-width": 2 }, tg);
    C6.svg("line", { x1: TX, y1: TY + L2 * U2 + 16, x2: TX, y2: TY - L2 * U2 - 16, stroke: "#a3541f", "stroke-width": 2 }, tg);
    C6.svg("text", { x: TX + L2 * U2 + 12, y: TY + 20, "font-size": 13, fill: "#83401a" }, tg).textContent = "x";
    C6.svg("text", { x: TX + 10, y: TY - L2 * U2 - 20, "font-size": 13, fill: "#83401a" }, tg).textContent = "y";
    var base = { A: [-3, -1], B: [0, -2], C: [-1, 2] };
    var keys = ["A", "B", "C"];
    var ghost = C6.svg("polygon", {
      points: keys.map(function (k) { return (TX + base[k][0] * U2) + "," + (TY - base[k][1] * U2); }).join(" "),
      fill: "none", stroke: "#c9b892", "stroke-width": 1.8, "stroke-dasharray": "6 5"
    }, tg);
    var shape = C6.svg("polygon", { fill: "rgba(163,84,31,.14)", stroke: "#a3541f", "stroke-width": 2.6, cursor: "grab" }, tg);
    var labels = {};
    keys.forEach(function (k) {
      labels[k] = C6.svg("text", { "font-size": 14, fill: "#83401a", "font-weight": 600 }, tg);
    });
    var dx = 0, dy = 0, dragging = false, last = null;

    function triUpd() {
      var coords = keys.map(function (k) {
        return [base[k][0] + dx, base[k][1] + dy];
      });
      shape.setAttribute("points", keys.map(function (k, i) {
        return (TX + coords[i][0] * U2) + "," + (TY - coords[i][1] * U2);
      }).join(" "));
      keys.forEach(function (k, i) {
        labels[k].setAttribute("x", TX + coords[i][0] * U2 + 10);
        labels[k].setAttribute("y", TY - coords[i][1] * U2 - 9);
        labels[k].textContent = k + "′(" + fmt(coords[i][0]) + "," + fmt(coords[i][1]) + ")";
      });
      $("triReadout").innerHTML = (dx === 0 && dy === 0 ? "还在原位：A(−3,−1)、B(0,−2)、C(−1,2)" :
        "三个顶点都加 (" + fmt(dx) + ", " + fmt(dy) + ")；即" + (dx ? (dx > 0 ? "向右 " : "向左 ") + Math.abs(dx) + " 个单位" : "") +
        (dx && dy ? "、" : "") + (dy ? (dy > 0 ? "向上 " : "向下 ") + Math.abs(dy) + " 个单位" : "")) +
        "<small>虚线是原位置；形状、大小、朝向都没有变</small>";
    }
    function toUnits(ev) {
      var r = tri.getBoundingClientRect();
      var sx = (ev.clientX - r.left) * 560 / r.width;
      var sy = (ev.clientY - r.top) * 520 / r.height;
      return [Math.round((sx - TX) / U2), Math.round((TY - sy) / U2)];
    }
    shape.addEventListener("pointerdown", function (ev) {
      dragging = true;
      last = toUnits(ev);
      ev.preventDefault();
      if (shape.setPointerCapture) shape.setPointerCapture(ev.pointerId);
    });
    tri.addEventListener("pointermove", function (ev) {
      if (!dragging) return;
      var p = toUnits(ev);
      var ndx = C6.clamp(dx + (p[0] - last[0]), -4, 5);
      var ndy = C6.clamp(dy + (p[1] - last[1]), -4, 5);
      dx = ndx; dy = ndy;
      last = p;
      triUpd();
    });
    tri.addEventListener("pointerup", function () { dragging = false; });
    tri.addEventListener("pointercancel", function () { dragging = false; });
    $("triReset").addEventListener("click", function () {
      dx = 0; dy = 0;
      triUpd();
    });
    triUpd();
  }
})();
"""
