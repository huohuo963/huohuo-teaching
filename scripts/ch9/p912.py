# -*- coding: utf-8 -*-
"""9.1.2 用坐标描述简单几何图形（2 屏：按坐标描图 / 换原点）"""

TITLE = "用坐标描述简单几何图形"
SUBTITLE = "坐标能描出图形；换了原点，图形不动，坐标全变。"

GOAL = "本节做两件事：按题目给的三个坐标，在方格纸上把三角形描出来；拖原点在正方形上移动，看四个顶点的坐标一起变、而边长始终是 6。两屏对应课本 p74 的描点作图与 p77 的「另建坐标系」例题。"

SECTIONS = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>给三个坐标，描出一个三角形</h2></div>
    <p class="sec-sub">照着下面的坐标点格点；点错会告诉你那个格点是谁，可以改点。</p>
    <div class="card">
      <div class="task-line" id="drawTask">要描的三个点：<b>A(−3, −2)</b>、<b>B(2, −2)</b>、<b>C(0, 3)</b></div>
      <div class="stage stage--plane"><svg id="drawStage" viewBox="0 0 560 480" role="img" aria-label="按坐标描点画三角形"></svg></div>
      <div class="dotlist" id="drawDots">
        <span class="dot" data-k="A">A(−3, −2)</span>
        <span class="dot" data-k="B">B(2, −2)</span>
        <span class="dot" data-k="C">C(0, 3)</span>
      </div>
      <div class="readout" id="drawReadout">还差 3 个点</div>
      <div class="preset-row">
        <button class="btn" type="button" id="drawReset">重来</button>
      </div>
      <p class="note"><b>课本 p74–76：</b>先在坐标平面内描出点，再按顺序连线，就得到一个图形。<b>p77：</b>用坐标刻画一个图形上的关键点，从而刻画这个图形。</p>
    </div>
  </section>

  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>换一个原点，图形没动，坐标全变</h2></div>
    <p class="sec-sub">拖 O 在正方形内移动；看四个顶点的坐标怎么变，边长变不变。</p>
    <div class="card">
      <div class="stage stage--plane"><svg id="originStage" viewBox="0 0 560 480" role="img" aria-label="正方形与可拖动的原点"></svg></div>
      <div class="readgrid">
        <div class="cell"><small>A 的坐标</small><b id="oA">(0, 0)</b></div>
        <div class="cell"><small>B 的坐标</small><b id="oB">(6, 0)</b></div>
        <div class="cell"><small>C 的坐标</small><b id="oC">(6, 6)</b></div>
        <div class="cell"><small>D 的坐标</small><b id="oD">(0, 6)</b></div>
      </div>
      <div class="readout" id="originReadout">原点在 A：A(0,0)，边长 6</div>
      <div class="preset-row">
        <button class="btn" type="button" id="originReset">把原点放回 A</button>
      </div>
      <p class="note"><b>课本 p77 例：</b>正方形 ABCD 的边长是 6，以 A 为原点、AB 所在直线为 x 轴，则 A(0,0)、B(6,0)、C(6,6)、D(0,6)。<b>「请另建立一个平面直角坐标系，这时正方形的顶点 A、B、C、D 的坐标又分别是什么？」</b></p>
    </div>
  </section>

  <section id="s03">
    <div class="sec-head"><span class="sec-no">03</span><h2>四个常见错误</h2></div>
    <div class="mis-grid">
      <div class="mis"><div class="mis__wrong">错误 01</div><h3>换原点后还抄原来的坐标</h3><p>图形没动，坐标轴动了，坐标就要重算；只有相对位置和边长不变。</p></div>
      <div class="mis"><div class="mis__wrong">错误 02</div><h3>描点只描一个，图就画完了</h3><p>一个点定不了图形；三角形至少要三个不共线的顶点。</p></div>
      <div class="mis"><div class="mis__wrong">错误 03</div><h3>把 (−3,−2) 点成 (3,−2)</h3><p>负号决定方向：横坐标负向左，纵坐标负向下，两个方向都要看。</p></div>
      <div class="mis"><div class="mis__wrong">错误 04</div><h3>换原点后认为边长也变了</h3><p>边长是图形自己的属性，与坐标系无关；变的只是坐标数字。</p></div>
    </div>
  </section>

  <section id="s04">
    <div class="sec-head"><span class="sec-no">04</span><h2>小结与中考连接</h2></div>
    <div class="conclusion">
      两句话：<b>坐标 → 格点 → 连线，图形就出来了</b>；<b>换原点只改坐标，不改图形</b>。
      <p class="transfer"><b>最容易丢分：</b>负号漏掉；换原点后坐标不重算；把「边长」和「坐标差」混为一谈。</p>
      <div class="exam">
        <b>长春近年落点：</b>本章没有单独考「描点画图」，但每年第 24 题（二次函数）都要先由坐标定点的位置；第 8 题（反比例函数）也要先读点、再写坐标。这一节是把「坐标」和「图形」接上的地方。<br>
        <b>教材复习题原型：</b>给正方形/三角形顶点写坐标；换原点再写一遍；由两个点的坐标求线段长。
      </div>
    </div>
  </section>

  <section id="quizSec">
    <div class="sec-head"><span class="sec-no">05</span><h2>当堂检测：5 题</h2></div>
    <p class="sec-sub">选中即判对错，下面有解析。做完可重做；不计入任何记录。</p>
    <div class="quiz" id="quiz">
      <div class="q">
        <p class="q__stem">1. 正方形 ABCD 的边长是 4，以 A 为原点、AB 所在直线为 x 轴、AD 所在直线为 y 轴，则 C 的坐标是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. (4, 0)</button>
          <button type="button" data-ok="0">B. (0, 4)</button>
          <button type="button" data-ok="1">C. (4, 4)</button>
          <button type="button" data-ok="0">D. (2, 2)</button>
        </div>
        <div class="q__fb"><b>解析：</b>B 在 x 轴正方向 4 处，D 在 y 轴正方向 4 处，C 的横、纵坐标都是 4。</div>
      </div>
      <div class="q">
        <p class="q__stem">2. 同一个正方形，若以它的中心为原点，则 A 的坐标是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. (0, 0)</button>
          <button type="button" data-ok="0">B. (2, 2)</button>
          <button type="button" data-ok="1">C. (−2, −2)</button>
          <button type="button" data-ok="0">D. (−4, −4)</button>
        </div>
        <div class="q__fb"><b>解析：</b>中心到每条边都是 2，A 在中心的左下方，所以是 (−2, −2)。</div>
      </div>
      <div class="q">
        <p class="q__stem">3. 已知 A(−2, 1)、B(3, 1)，则线段 AB 的长是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 1</button>
          <button type="button" data-ok="0">B. 3</button>
          <button type="button" data-ok="1">C. 5</button>
          <button type="button" data-ok="0">D. 6</button>
        </div>
        <div class="q__fb"><b>解析：</b>两点纵坐标相同，线段水平，长等于横坐标之差：3 − (−2) = 5。</div>
      </div>
      <div class="q">
        <p class="q__stem">4. 只给出一个点的坐标，能确定一个三角形吗（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 能，点定了图形就定了</button>
          <button type="button" data-ok="1">B. 不能，至少需要三个不共线的点</button>
          <button type="button" data-ok="0">C. 能，只要再给一条边</button>
          <button type="button" data-ok="0">D. 不能，坐标与图形无关</button>
        </div>
        <div class="q__fb"><b>解析：</b>一个点只能定位置；三角形由三个不共线的顶点确定。</div>
      </div>
      <div class="q">
        <p class="q__stem">5. 换一个原点重新建立坐标系后，正方形的边长（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="1">A. 不变</button>
          <button type="button" data-ok="0">B. 变大</button>
          <button type="button" data-ok="0">C. 变小</button>
          <button type="button" data-ok="0">D. 由原点位置决定</button>
        </div>
        <div class="q__fb"><b>解析：</b>边长是图形本身的属性，与坐标系无关；变的只是各顶点的坐标。</div>
      </div>
    </div>
    <div class="quiz__bar">
      <span id="quizStat">已答 0 / 5 · 答对 0</span>
      <button class="btn" type="button" id="quizReset">重做</button>
    </div>
  </section>
"""

TEACHER = r"""
  <h2>教师模式 · 9.1.2 用坐标描述简单几何图形</h2>
  <p>2024 人教版七下第九章 9.1.2（p74–78），教材 1–2 课时。核对日期 2026-12-01。</p>

  <h3>本节目标</h3>
  <p>会按给定的坐标在方格纸上描点、连线，描述一个简单图形；会在同一个图形上另建坐标系，重新写出顶点坐标；知道「图形不变、坐标可变」。</p>

  <h3>3 分钟开场（可直接念）</h3>
  <p>「上一节我们用一对数定一个点。今天把三个点连起来，就得到一个三角形。如果我把坐标原点从 A 挪到正方形中心，正方形还是那个正方形，但四个顶点的坐标全变了——这说明坐标是相对原点说的。」</p>

  <h3>5 个追问</h3>
  <ol>
    <li>「A(−3,−2) 在哪？先往哪边走？」期望：先向左 3，再向下 2。</li>
    <li>「三个点描完，为什么自动连成三角形？」期望：按顺序连线，三点不共线。</li>
    <li>「原点挪到中心，A 的坐标怎么算？」期望：用顶点坐标减原点坐标，(−3,−3)（边长 6 时）。</li>
    <li>「什么变了，什么没变？」期望：坐标变了，边长、形状、相对位置没变。</li>
    <li>「如果只描两个点，能确定三角形吗？」期望：不能。</li>
  </ol>

  <h3>3 个预设场景</h3>
  <div class="preset-row">
    <button class="tool-btn" type="button" data-preset="standard" data-target="s01" data-note="标准例：按 A、B、C 三个坐标依次描点。">标准例</button>
    <button class="tool-btn" type="button" data-preset="error" data-target="s01" data-note="易错例：故意把 (−3,−2) 点成 (3,−2)，看提示。">易错例</button>
    <button class="tool-btn" type="button" data-preset="origin" data-target="s02" data-note="换原点例：把 O 拖到正方形中心，四个坐标全变。">换原点例</button>
  </div>
  <p id="presetNote">标准例：描三点；易错例：负号；换原点例：坐标重算。</p>

  <h3>常见学生反应</h3>
  <ol>
    <li>「描点就是找个大概位置。」→ 让他点错一次，读数条会报出那个格点的准确坐标。</li>
    <li>「换原点后图形也动了。」→ 拖 O 时正方形不动，只有坐标表在变。</li>
    <li>「边长也要重算吧？」→ 读数条一直写「边长 6」。</li>
  </ol>

  <h3>与板书、题单的衔接</h3>
  <p>板书左侧画方格与三角形，右侧列顶点坐标；换原点时只擦坐标、不擦图。题单 6 题：描点画图、写顶点坐标、换原点重写、由坐标求边长、判断三点能否成三角形、说明坐标与图形的关系。</p>

  <h3>课后 1 题</h3>
  <p>三角形顶点 A(−2,1)、B(3,1)、C(0,4)，求它的面积。底 AB = 5，高 = 3，面积 = 7.5。</p>

  <h3>离线使用</h3>
  <p>本页单文件，无网络请求；手机竖屏可用，投影模式在右上角，按 T 开教师模式。</p>
"""

SCRIPT = r"""
(function () {
  "use strict";
  var $ = C6.$, fmt = C6.fmt;

  /* ---------- 01 按坐标描点 ---------- */
  var draw = $("drawStage");
  if (draw) {
    var U = 50, CX = 280, CY = 240, LIM = 4;
    var g = C6.svg("g", {}, draw);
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
    var pts = {
      A: { x: -3, y: -2 },
      B: { x: 2, y: -2 },
      C: { x: 0, y: 3 }
    };
    var placed = {}, poly = null;

    function setDot(k, ok) {
      var el = $("drawDots").querySelector('[data-k="' + k + '"]');
      el.classList.toggle("is-on", ok);
    }
    function drawUpd() {
      var n = Object.keys(placed).length;
      $("drawReadout").textContent = n === 3 ? "三个点齐了，三角形已连好" : "还差 " + (3 - n) + " 个点";
      if (n === 3) {
        var order = ["A", "B", "C"];
        var d = order.map(function (k) { return (CX + pts[k].x * U) + "," + (CY - pts[k].y * U); }).join(" ");
        if (!poly) {
          poly = C6.svg("polygon", { points: d, fill: "rgba(163,84,31,.12)", stroke: "#a3541f", "stroke-width": 2.4 }, g);
        } else {
          poly.setAttribute("points", d);
        }
      }
    }
    function onClick(ev) {
      var r = draw.getBoundingClientRect();
      var sx = (ev.clientX - r.left) * 560 / r.width;
      var sy = (ev.clientY - r.top) * 480 / r.height;
      var x = Math.round((sx - CX) / U);
      var y = Math.round((CY - sy) / U);
      if (x < -LIM || x > LIM || y < -LIM || y > LIM) return;
      var hit = null;
      Object.keys(pts).forEach(function (k) {
        if (pts[k].x === x && pts[k].y === y) hit = k;
      });
      if (hit) {
        if (!placed[hit]) {
          placed[hit] = true;
          C6.svg("circle", { cx: CX + x * U, cy: CY - y * U, r: 7, fill: "#a3541f", stroke: "#fffdf8", "stroke-width": 2 }, g);
          C6.svg("text", { x: CX + x * U + 12, y: CY - y * U - 10, "font-size": 14, fill: "#83401a", "font-weight": 600 }, g).textContent = hit;
          setDot(hit, true);
        }
      } else {
        $("drawReadout").textContent = "这个格点是 (" + fmt(x) + ", " + fmt(y) + ")，题目要的不是它，再找找";
        return;
      }
      drawUpd();
    }
    draw.addEventListener("pointerdown", onClick);
    $("drawReset").addEventListener("click", function () {
      Array.prototype.forEach.call(g.querySelectorAll("circle, text, polygon"), function (n) {
        if (n.getAttribute("font-size") === "14" || n.tagName === "polygon" || n.tagName === "circle") g.removeChild(n);
      });
      placed = {};
      poly = null;
      ["A", "B", "C"].forEach(function (k) { setDot(k, false); });
      drawUpd();
    });
    drawUpd();
  }

  /* ---------- 02 换原点 ---------- */
  var origin = $("originStage");
  if (origin) {
    var U2 = 44, SX = 110, SY = 420;
    var og = C6.svg("g", {}, origin);
    var sq = { A: [0, 0], B: [6, 0], C: [6, 6], D: [0, 6] };
    C6.svg("polygon", {
      points: [[0, 0], [6, 0], [6, 6], [0, 6]].map(function (p) { return (SX + p[0] * U2) + "," + (SY - p[1] * U2); }).join(" "),
      fill: "rgba(163,84,31,.10)", stroke: "#a3541f", "stroke-width": 2.4
    }, og);
    Object.keys(sq).forEach(function (k) {
      var p = sq[k];
      C6.svg("text", { x: SX + p[0] * U2 + (p[0] === 6 ? 12 : -16), y: SY - p[1] * U2 + (p[1] === 6 ? -10 : 18), "font-size": 15, fill: "#83401a", "font-weight": 600 }, og).textContent = k;
    });
    var axes = C6.svg("g", {}, og);
    var oPt = C6.svg("g", {}, og);
    C6.svg("circle", { r: 9, fill: "#4f6b3a", stroke: "#fffdf8", "stroke-width": 2, cursor: "grab" }, oPt);
    var oLab = C6.svg("text", { x: 0, y: -18, "font-size": 15, fill: "#4f6b3a", "text-anchor": "middle", "font-weight": 600 }, oPt);
    oLab.textContent = "O";
    var org = [0, 0], odrag = false;

    function originUpd() {
      axes.innerHTML = "";
      var x0 = SX + org[0] * U2, y0 = SY - org[1] * U2;
      C6.svg("line", { x1: 60, y1: y0, x2: 500, y2: y0, stroke: "#a3541f", "stroke-width": 1.8 }, axes);
      C6.svg("line", { x1: x0, y1: 440, x2: x0, y2: 60, stroke: "#a3541f", "stroke-width": 1.8 }, axes);
      C6.svg("text", { x: 506, y: y0 + 4, "font-size": 12, fill: "#83401a" }, axes).textContent = "x";
      C6.svg("text", { x: x0 + 8, y: 56, "font-size": 12, fill: "#83401a" }, axes).textContent = "y";
      oPt.setAttribute("transform", "translate(" + x0 + "," + y0 + ")");
      ["A", "B", "C", "D"].forEach(function (k) {
        var p = sq[k];
        var x = p[0] - org[0], y = p[1] - org[1];
        $("o" + k).textContent = "(" + fmt(x) + ", " + fmt(y) + ")";
      });
      var a = [0 - org[0], 0 - org[1]];
      $("originReadout").innerHTML = "原点在 (" + fmt(org[0]) + ", " + fmt(org[1]) + ")：A(" + fmt(a[0]) + ", " + fmt(a[1]) + ")，边长 6" +
        "<small>换原点只改坐标，正方形的边长和位置不变</small>";
    }
    function oMove(ev) {
      var r = origin.getBoundingClientRect();
      var sx = (ev.clientX - r.left) * 560 / r.width;
      var sy = (ev.clientY - r.top) * 480 / r.height;
      var x = Math.round((sx - SX) / U2);
      var y = Math.round((SY - sy) / U2);
      org = [C6.clamp(x, -2, 8), C6.clamp(y, -2, 8)];
      originUpd();
    }
    oPt.addEventListener("pointerdown", function (ev) {
      odrag = true;
      ev.preventDefault();
      if (oPt.setPointerCapture) oPt.setPointerCapture(ev.pointerId);
    });
    origin.addEventListener("pointermove", function (ev) { if (odrag) oMove(ev); });
    origin.addEventListener("pointerup", function () { odrag = false; });
    origin.addEventListener("pointercancel", function () { odrag = false; });
    origin.addEventListener("pointerdown", function (ev) {
      if (odrag) return;
      odrag = true;
      oMove(ev);
    });
    $("originReset").addEventListener("click", function () {
      org = [0, 0];
      originUpd();
    });
    originUpd();
  }
})();
"""
