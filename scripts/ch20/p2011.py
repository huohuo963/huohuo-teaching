# -*- coding: utf-8 -*-
"""20.1.1 勾股定理的探究：网格上的三个正方形、直角三角形前提。"""

from geo import GEO_CSS, GEO_JS, ALG_CSS, ALG_JS
from _base import quiz_block, mis_block
from _rad import RAD_CSS, RAD_JS
from _pyth import PYTH_CSS, PYTH_JS

TITLE = "勾股定理的探究"
SUBTITLE = "直角三角形两条直角边的平方和，等于斜边的平方：a²＋b²＝c²。"

GOAL = "拖动选择尺，切换 3-4-5、6-8-10、5-12-13、8-15-17，数一数三条边外侧的正方形面积；再用 4-5-6 撞一次「没有直角就不能用」。对应课本 p30–32。"

EXTRA_CSS = GEO_CSS + ALG_CSS + RAD_CSS + PYTH_CSS + r"""
  .tri-note { margin-top: 8px; font-size: 12.5px; color: var(--ink3); }
  .tri-note b { color: var(--brand); }
"""

_QUIZ = [
    {
        "stem": "直角三角形两条直角边分别为 3、4，斜边长是（　）",
        "opts": [("5", True), ("6", False), ("7", False), ("12", False)],
        "fb": "3²＋4²＝9＋16＝25，斜边＝√25＝5。",
    },
    {
        "stem": "直角三角形两条直角边分别为 6、8，斜边长是（　）",
        "opts": [("10", True), ("12", False), ("14", False), ("48", False)],
        "fb": "6²＋8²＝36＋64＝100，斜边＝√100＝10。",
    },
    {
        "stem": "直角三角形两条直角边分别为 5、12，斜边长是（　）",
        "opts": [("13", True), ("17", False), ("12", False), ("60", False)],
        "fb": "5²＋12²＝25＋144＝169，斜边＝√169＝13。",
    },
    {
        "stem": "直角三角形两条直角边分别为 8、15，斜边长是（　）",
        "opts": [("17", True), ("23", False), ("16", False), ("120", False)],
        "fb": "8²＋15²＝64＋225＝289，斜边＝√289＝17。",
    },
    {
        "stem": "关于勾股定理，下列说法正确的是（　）",
        "opts": [
            ("任意三角形都满足 a²＋b²＝c²", False),
            ("只有直角三角形满足 a²＋b²＝c²", True),
            ("只有等腰三角形满足 a²＋b²＝c²", False),
            ("只要有两边相等就满足 a²＋b²＝c²", False),
        ],
        "fb": "勾股定理的前提是直角三角形；a、b 是两条直角边，c 是斜边。",
    },
]

SECTIONS = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>网格上的三个正方形</h2></div>
    <p class="sec-sub">拖动下面的选择尺，切换四组直角三角形。三个正方形分别画在两条直角边和斜边上。</p>
    <div class="card">
      <div class="stage"><svg id="triStage" viewBox="0 0 680 480" role="img" aria-label="直角三角形三边上的正方形"></svg></div>
      <div class="sq-legend">
        <span><i style="background:rgba(163,84,31,.18)"></i>直角边 a 上的正方形</span>
        <span><i style="background:rgba(47,111,143,.16)"></i>直角边 b 上的正方形</span>
        <span><i style="background:rgba(79,107,58,.17)"></i>斜边 c 上的正方形</span>
      </div>
      <div class="ruler-stage"><svg id="triRuler" viewBox="0 0 500 160" role="img" aria-label="拖动选择勾股数"></svg></div>
      <div class="readout" id="triReadout"></div>
      <p class="grid-hint">手柄只吸附到四个整数刻度：<b>3-4-5、6-8-10、5-12-13、8-15-17</b>，靠近就贴合。</p>
      <p class="note"><b>课本 p30：</b>在网格中数一数三个正方形的面积，看看两条直角边上的面积和与斜边上的面积有什么关系。</p>
      <div id="triChain"></div>
    </div>
  </section>

  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>先有直角，才有勾股定理</h2></div>
    <p class="sec-sub">左图是 5-12-13 直角三角形，右图是 4-5-6。先点出斜边，再判断右图能不能用勾股定理。</p>
    <div class="card">
      <div class="stage"><svg id="premStage" viewBox="0 0 680 360" role="img" aria-label="直角三角形与非直角三角形对比"></svg></div>
      <div class="pick-side" data-pick>
        <span class="qline">左图 5-12-13 中，斜边是（　）</span>
        <button type="button" data-ok="0">5</button>
        <button type="button" data-ok="1">13</button>
        <button type="button" data-ok="0">12</button>
        <div class="pick__fb" data-fb="斜边是直角所对的边，也是最长边。∠C＝90°，所以 AB＝13 是斜边。"></div>
      </div>
      <div class="pick" data-pick>
        <span class="qline">右图 4-5-6 能用勾股定理吗？</span>
        <button type="button" data-ok="0">能</button>
        <button type="button" data-ok="1">不能</button>
        <div class="pick__fb" data-fb="4²＋5²＝16＋25＝41，6²＝36，41≠36，所以 4-5-6 不是直角三角形，不能套勾股定理。"></div>
      </div>
      <div class="readout" id="premReadout"><b>5-12-13：5²＋12²＝169＝13²</b><small>右图 4-5-6：4²＋5²＝41，6²＝36，不相等</small></div>
      <div id="premChain"></div>
    </div>
  </section>

  <section id="s03">
    <div class="sec-head"><span class="sec-no">03</span><h2>四个常见错误</h2></div>
    __MIS__
  </section>

  <section id="s04">
    <div class="sec-head"><span class="sec-no">04</span><h2>小结与中考连接</h2></div>
    <div class="conclusion">
      勾股定理：<b>直角三角形两条直角边的平方和等于斜边的平方</b>，即 a²＋b²＝c²。用之前先确认三件事：有直角、a 和 b 是直角边、c 是斜边。
      <p class="transfer"><b>最容易丢分：</b>看到 3、4 就写 5；把 12 当斜边；在 4-5-6 这样的非直角三角形上硬套；把 a²＋b² 算成 (a＋b)²。</p>
      <div class="exam">
        <b>长春真题回看：</b>2021 年第 20 题、2022 年第 18 题、2025 年第 19 题都在正方形网格里考勾股定理；第一步都是把横纵差的平方和算出来，再判断斜边。网格里的“平方和”就是勾股定理的入口。
      </div>
    </div>
  </section>

  <section id="quizSec">
    <div class="sec-head"><span class="sec-no">05</span><h2>当堂检测：5 题</h2></div>
    <p class="sec-sub">选中即判对错，下面有解析。做完可重做；不计入任何记录。</p>
    __QUIZ__
    <div class="quiz__bar">
      <span id="quizStat">已答 0 / 5 · 答对 0</span>
      <button class="btn" type="button" id="quizReset">重做</button>
    </div>
  </section>
"""

TEACHER = r"""
  <h2>教师模式 · 20.1.1 勾股定理的探究</h2>
  <p>2024 人教版八下第二十章 20.1 第 1 课时（p30–32）。核对日期 2026-12-03。</p>

  <h3>本节目标</h3>
  <p>通过网格中三个正方形的面积关系，发现并理解勾股定理；明确「直角三角形」前提，会指出斜边；知道 a、b 是直角边，c 是斜边。</p>

  <h3>3 分钟开场</h3>
  <p>先在网格里画两条直角边 3、4 的直角三角形，以三边为边各画一个正方形。问：两个小正方形的面积和是多少？大正方形呢？让学生自己数出 9＋16＝25，再换 6-8-10、5-12-13。</p>

  <h3>板书提纲</h3>
  <ol>
    <li>正方形面积＝边长²，所以三个面积是 a²、b²、c²。</li>
    <li>3-4-5：9＋16＝25；6-8-10：36＋64＝100；5-12-13：25＋144＝169。</li>
    <li>猜想：直角三角形中 a²＋b²＝c²。</li>
    <li>前提：必须有直角；c 是直角所对的斜边，最长。</li>
  </ol>

  <h3>最容易错的地方</h3>
  <p>学生看到 3、4 就写 5，不问三角形是不是直角三角形；或者把 12 当斜边。屏幕上用 4-5-6 撞一次：4²＋5²＝41，6²＝36，41≠36，不能套公式。再点 5-12-13 的斜边，强调「直角所对的边」。</p>

  <h3>易错点</h3>
  <ol>
    <li>忽略直角三角形前提。</li>
    <li>斜边与直角边混淆。</li>
    <li>把 a²＋b² 算成 (a＋b)²。</li>
    <li>在非直角三角形上硬套公式。</li>
  </ol>

  <h3>与中考的衔接</h3>
  <p>长春 2021 年第 20 题、2022 年第 18 题、2025 年第 19 题都是网格题：先算横纵差的平方和，再用勾股定理或逆定理。网格是本章最稳定的中考入口。</p>

  <h3>课后 1 题</h3>
  <p>直角三角形两条直角边为 7、24，斜边是多少？答：7²＋24²＝49＋576＝625，斜边＝25。</p>

  <h3>离线使用</h3>
  <p>本页单文件，无网络请求；手机竖屏可用，投影模式在右上角，按 T 开教师模式。</p>
"""

SCRIPT = GEO_JS + ALG_JS + RAD_JS + PYTH_JS + r"""
(function () {
  "use strict";
  var $ = C6.$;
  var triSvg = $("triStage");
  if (!triSvg) return;
  var W = 680, H = 480;

  /* 方格纸与图形放在同一个可缩放的组里：小图自动放大，大图自动缩小 */
  var s1Fig = C6.svg("g", {}, triSvg);
  var gx, gy;
  for (gx = 0; gx <= W; gx += 20) {
    C6.svg("line", { x1: gx, y1: 0, x2: gx, y2: H, stroke: "#efe6d3", "stroke-width": 1 }, s1Fig);
  }
  for (gy = 0; gy <= H; gy += 20) {
    C6.svg("line", { x1: 0, y1: gy, x2: W, y2: gy, stroke: "#efe6d3", "stroke-width": 1 }, s1Fig);
  }

  var s1SqA = P.poly(s1Fig, [[0,0],[0,0],[0,0],[0,0]], { fill: "rgba(163,84,31,.16)", stroke: "#a3541f", "stroke-width": 1.5 });
  var s1SqB = P.poly(s1Fig, [[0,0],[0,0],[0,0],[0,0]], { fill: "rgba(47,111,143,.14)", stroke: "#2f6f8f", "stroke-width": 1.5 });
  var s1SqC = P.poly(s1Fig, [[0,0],[0,0],[0,0],[0,0]], { fill: "rgba(79,107,58,.15)", stroke: "#4f6b3a", "stroke-width": 1.5 });
  var s1Tri = P.poly(s1Fig, [[0,0],[0,0],[0,0]], { fill: "#fffdf8", stroke: "#83401a", "stroke-width": 2.2 });
  var s1LabA = G.txt(s1Fig, [0, 0], "", { "font-size": 20, "font-weight": 600, fill: "#a3541f", "text-anchor": "middle" });
  var s1LabB = G.txt(s1Fig, [0, 0], "", { "font-size": 20, "font-weight": 600, fill: "#2f6f8f", "text-anchor": "middle" });
  var s1LabC = G.txt(s1Fig, [0, 0], "", { "font-size": 20, "font-weight": 600, fill: "#4f6b3a", "text-anchor": "middle" });
  var s1AreaA = G.txt(s1Fig, [0, 0], "", { "font-size": 17, "font-weight": 600, fill: "#83401a", "text-anchor": "middle" });
  var s1AreaB = G.txt(s1Fig, [0, 0], "", { "font-size": 17, "font-weight": 600, fill: "#2f6f8f", "text-anchor": "middle" });
  var s1AreaC = G.txt(s1Fig, [0, 0], "", { "font-size": 17, "font-weight": 600, fill: "#4f6b3a", "text-anchor": "middle" });
  var s1Right = C6.svg("path", { d: "", fill: "none", stroke: "#83401a", "stroke-width": 1.8 }, s1Fig);
  var s1Name = G.txt(triSvg, [W / 2, 36], "", { "font-size": 24, "font-weight": 600, fill: "#83401a" });

  var ruler = $("triRuler");
  C6.svg("text", { x: 250, y: 34, "text-anchor": "middle", "font-size": 18, fill: "#835f33" }, ruler).textContent = "拖动选择直角三角形";
  C6.svg("line", { x1: 100, y1: 100, x2: 400, y2: 100, stroke: "#d8c9ac", "stroke-width": 3 }, ruler);
  var ri, rn;
  for (ri = 0; ri < 4; ri++) {
    rn = 100 + ri * 100;
    C6.svg("line", { x1: rn, y1: 90, x2: rn, y2: 110, stroke: "#a3541f", "stroke-width": 2 }, ruler);
    C6.svg("text", { x: rn, y: 136, "text-anchor": "middle", "font-size": 20, fill: "#5f5443" }, ruler).textContent = P.triples[ri].label;
  }
  var s1Hit = G.circle(ruler, [100, 100], 22, { fill: "transparent", "data-snap": "100" });
  var s1Ring = G.circle(ruler, [100, 100], 12, { fill: "#fffdf8", stroke: "#a3541f", "stroke-width": 2.5 });

  var cur = 0;
  function drawTriple(idx) {
    cur = idx;
    var t = P.triples[idx], a = t.a, b = t.b, c = t.c;
    var U = 14;
    var bw = a + 2 * b, bh = 2 * a + b;
    var s = Math.min(600 / (bw * U), 400 / (bh * U), 3.2);
    var ox = W / 2 - a * U / 2;
    var oy = H / 2 + b * U / 2;
    s1Fig.setAttribute("transform", "translate(" + (W / 2) + "," + (H / 2) + ") scale(" + s.toFixed(3) + ") translate(" + (-W / 2) + "," + (-H / 2) + ")");
    var A = [ox, oy], B = [ox + a * U, oy], C = [ox, oy - b * U];
    P.setPoly(s1SqA, P.squareOnSide(A, B, C));
    P.setPoly(s1SqB, P.squareOnSide(A, C, B));
    P.setPoly(s1SqC, P.squareOnSide(B, C, A));
    P.setPoly(s1Tri, [A, B, C]);

    var midAB = G.mid(A, B), midAC = G.mid(A, C), midBC = G.mid(B, C);
    var vBC = G.unit(G.sub(C, B)), nBC = [-vBC[1], vBC[0]];
    if (G.dot(nBC, G.sub(A, B)) > 0) nBC = [-nBC[0], -nBC[1]];

    /* 字号随缩放反比调整：无论三角形大小，屏幕上的字一样大；
       边长标签放进三角形内部，面积标签留在正方形中心，彻底分开。 */
    var fl = (24 / s).toFixed(2), fa = (22 / s).toFixed(2);
    s1LabA.setAttribute("font-size", fl);
    s1LabB.setAttribute("font-size", fl);
    s1LabC.setAttribute("font-size", fl);
    s1AreaA.setAttribute("font-size", fa);
    s1AreaB.setAttribute("font-size", fa);
    s1AreaC.setAttribute("font-size", fa);

    s1LabA.textContent = String(a); s1LabA.setAttribute("x", midAB[0] + a * U * 0.06); s1LabA.setAttribute("y", midAB[1] - 13);
    s1LabB.textContent = String(b); s1LabB.setAttribute("x", midAC[0] + 17); s1LabB.setAttribute("y", midAC[1] + 8);
    s1LabC.textContent = String(c);
    var cOff = 8 + parseFloat(fl) * 0.6;
    s1LabC.setAttribute("x", midBC[0] + nBC[0] * cOff);
    s1LabC.setAttribute("y", midBC[1] + nBC[1] * cOff + 6);

    s1AreaA.textContent = String(a * a);
    s1AreaA.setAttribute("x", (A[0] + B[0]) / 2);
    s1AreaA.setAttribute("y", (A[1] + B[1]) / 2 + a * U / 2 + 6);
    s1AreaB.textContent = String(b * b);
    s1AreaB.setAttribute("x", (A[0] + C[0]) / 2 - b * U / 2);
    s1AreaB.setAttribute("y", (A[1] + C[1]) / 2 + 6);
    s1AreaC.textContent = String(c * c);
    s1AreaC.setAttribute("x", midBC[0] + nBC[0] * c * U / 2);
    s1AreaC.setAttribute("y", midBC[1] + nBC[1] * c * U / 2 + 6);

    s1Name.textContent = t.label;
    s1Right.setAttribute("d", G.rightMark(A, [1, 0], [0, -1], Math.min(16, U * 1.2)));

    $("triReadout").innerHTML = "<b>" + t.label + "：a²＋b²＝" + (a * a) + "＋" + (b * b) + "＝" + (c * c) + "＝c²</b>" +
      "<small>两条直角边 " + a + "、" + b + "，斜边 " + c + "；三个正方形面积分别是 " + (a * a) + "、" + (b * b) + "、" + (c * c) + "。</small>";
    s1Hit.setAttribute("cx", 100 + idx * 100);
    s1Ring.setAttribute("cx", 100 + idx * 100);
  }

  G.chain({
    root: $("triChain"),
    steps: [
      { expr: "三个正方形的面积：a²、b²、c²", basis: "依据：正方形面积＝边长²" },
      { expr: "数格子：9＋16＝25（以 3-4-5 为例）", basis: "依据：两条直角边上的面积和＝斜边上的面积" },
      { expr: "猜想：a²＋b²＝c²", basis: "依据：换 6-8-10、5-12-13、8-15-17 仍然成立" }
    ]
  });

  G.drag(ruler, s1Hit, function (p) {
    var x = C6.clamp(p.x, 100, 400);
    x = G.snap(x, 100, 0);
    drawTriple(Math.round((x - 100) / 100));
  });
  drawTriple(0);

  /* ---------- 屏 2：直角三角形前提 ---------- */
  var prem = $("premStage");
  if (prem) {
    var U2 = 24;
    var C1 = [60, 310], B1 = [60 + 12 * U2, 310], A1 = [60, 310 - 5 * U2];
    P.poly(prem, [A1, B1, C1], { fill: "#fbf5e8", stroke: "#83401a", "stroke-width": 2.2 });
    C6.svg("path", { d: G.rightMark(C1, [1, 0], [0, -1], 18), fill: "none", stroke: "#83401a", "stroke-width": 1.8 }, prem);
    G.txt(prem, [204, 344], "12", { "font-size": 22, "font-weight": 600 });
    G.txt(prem, [34, 252], "5", { "font-size": 22, "font-weight": 600 });
    G.txt(prem, [224, 232], "13", { "font-size": 22, "font-weight": 600, fill: "#4f6b3a" });
    G.txt(prem, [204, 62], "5-12-13（有直角）", { "font-size": 20, fill: "#83401a", "text-anchor": "middle" });

    var P1 = [420, 310], P2 = [420 + 6 * U2, 310];
    var px = (4 * 4 + 6 * 6 - 5 * 5) / (2 * 6);
    var py = Math.sqrt(4 * 4 - px * px);
    var P3 = [420 + px * U2, 310 - py * U2];
    P.poly(prem, [P1, P2, P3], { fill: "#fffdf8", stroke: "#a3541f", "stroke-width": 2.2 });
    G.txt(prem, [492, 344], "6", { "font-size": 22, "font-weight": 600 });
    G.txt(prem, [398, 284], "4", { "font-size": 22, "font-weight": 600 });
    G.txt(prem, [532, 266], "5", { "font-size": 22, "font-weight": 600 });
    G.txt(prem, [492, 62], "4-5-6（没有直角）", { "font-size": 20, fill: "#a3541f", "text-anchor": "middle" });

    G.chain({
      root: $("premChain"),
      steps: [
        { expr: "勾股定理只适用于直角三角形", basis: "依据：定理的前提是「在直角三角形中」" },
        { expr: "斜边是直角所对的边，也是最长边", basis: "依据：直角所对的边叫斜边" },
        { expr: "5²＋12²＝13²；4²＋5²≠6²", basis: "依据：只有 5-12-13 满足平方和关系" }
      ]
    });
  }
})();
"""

MIS = mis_block([
    ("看到 3、4 就写 5", "先确认是<b>直角三角形</b>，并且 3、4 都是直角边；否则第三边不一定是 5。"),
    ("把斜边当直角边", "斜边是直角所对的边，最长；c² 应单独在等号一边，不能写成 a²＋c²＝b²。"),
    ("在非直角三角形上硬套", "4²＋5²＝41，6²＝36，<b>41≠36</b>，所以 4-5-6 不是直角三角形，不能用勾股定理。"),
    ("把 a²＋b² 算成 (a＋b)²", "a²＋b² 是平方和；<b>(a＋b)²＝a²＋2ab＋b²</b>，多了一个 2ab。"),
])

SECTIONS = SECTIONS.replace("__MIS__", MIS).replace("__QUIZ__", quiz_block(_QUIZ))
