# -*- coding: utf-8 -*-
"""20.2.2 逆定理的综合应用：网格判断、勾股数。"""

from geo import GEO_CSS, GEO_JS, ALG_CSS, ALG_JS
from _base import quiz_block, mis_block
from _rad import RAD_CSS, RAD_JS
from _pyth import PYTH_CSS, PYTH_JS

TITLE = "逆定理的综合应用"
SUBTITLE = "网格里先算横纵差的平方和，再用逆定理判断；勾股数同乘正整数，仍然是勾股数。"

GOAL = "拖动网格中的顶点 C，读数实时给出三边平方与形状；再用滑杆把 3-4-5 同乘 k，最后用 4-5-6 撞一次「整数不等于勾股数」。对应课本 p46–49。"

EXTRA_CSS = GEO_CSS + ALG_CSS + RAD_CSS + PYTH_CSS + r"""
  .grid-presets { display: flex; gap: 8px; flex-wrap: wrap; margin-top: 10px; }
  .grid-presets button { padding: 8px 13px; border: 1px solid var(--line); border-radius: 9px; background: #fff; font-size: 14px; cursor: pointer; min-height: 40px; }
  .grid-presets button:hover { border-color: var(--ochre); }
  .grid-presets button.is-on { border-color: var(--brand); background: #fbf5e8; color: var(--brand-deep); font-weight: 600; }
  .k-row { display: flex; align-items: center; gap: 12px; margin-top: 12px; }
  .k-row input[type="range"] { flex: 1; accent-color: #a3541f; }
  .k-row b { font-family: var(--serif); font-size: 22px; color: var(--brand-deep); min-width: 52px; text-align: center; }
  .k-actions { display: flex; gap: 8px; flex-wrap: wrap; margin-top: 10px; }
  .k-actions button { padding: 8px 13px; border: 1px solid var(--line); border-radius: 9px; background: #fff; font-size: 14px; cursor: pointer; min-height: 40px; }
"""

_QUIZ = [
    {
        "stem": "网格中 A(0,0)、B(3,1)、C(1,2)，则 AB²、BC²、CA² 分别是（　）",
        "opts": [("10、5、5", True), ("4、2、2", False), ("9、1、1", False), ("10、4、4", False)],
        "fb": "AB²＝3²＋1²＝10；BC²＝2²＋1²＝5；CA²＝1²＋2²＝5。所以是 10、5、5。",
    },
    {
        "stem": "网格中两点 (0,0) 与 (3,4) 的距离是（　）",
        "opts": [("5", True), ("7", False), ("25", False), ("√7", False)],
        "fb": "距离平方＝3²＋4²＝25，距离＝√25＝5。",
    },
    {
        "stem": "把勾股数 3、4、5 同乘 4，得到（　）",
        "opts": [("12、16、20", True), ("7、8、9", False), ("12、16、25", False), ("3、4、20", False)],
        "fb": "3×4＝12，4×4＝16，5×4＝20；12²＋16²＝144＋256＝400＝20²。",
    },
    {
        "stem": "三边为 6、8、10 的三角形是（　）",
        "opts": [("直角三角形", True), ("锐角三角形", False), ("钝角三角形", False), ("不能确定", False)],
        "fb": "6²＋8²＝36＋64＝100＝10²，所以是直角三角形。",
    },
    {
        "stem": "网格中三角形三边平方为 5、5、10，这个三角形是（　）",
        "opts": [("等腰直角三角形", True), ("一般直角三角形", False), ("等腰三角形但不是直角", False), ("不是直角三角形", False)],
        "fb": "5＋5＝10，且两条较短边平方相等，所以两条直角边相等，是等腰直角三角形。",
    },
]

SECTIONS = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>网格里的三角形：拖动 C，读数自己判断</h2></div>
    <p class="sec-sub">拖动顶点 C，它只会落在格点上。读数给出 AB²、BC²、CA²，再按逆定理判断形状。</p>
    <div class="card">
      <div class="stage"><svg id="gridStage" viewBox="0 0 680 480" role="img" aria-label="网格中的三角形"></svg></div>
      <div class="grid-presets" id="gridPresets">
        <button type="button" data-c="1,2" class="is-on">等腰直角</button>
        <button type="button" data-c="0,1">直角</button>
        <button type="button" data-c="2,3">不是直角</button>
      </div>
      <div class="readout" id="gridReadout"></div>
      <p class="grid-hint">网格距离平方＝<b>横差²＋竖差²</b>；先找最长边，再比较。</p>
      <div id="gridChain"></div>
    </div>
  </section>

  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>勾股数工厂：同乘 k 还是勾股数</h2></div>
    <p class="sec-sub">拖动滑杆，把 3、4、5 同乘 k；再点「4、5、6 反例」，看看整数为什么不一定是勾股数。</p>
    <div class="card">
      <div class="k-row">
        <span>k＝</span>
        <input type="range" id="kRange" min="1" max="5" step="1" value="1" aria-label="倍数 k">
        <b id="kValue">1</b>
      </div>
      <div class="triple-display">
        <div class="cell" id="side3"><small>第一条</small><b>3</b></div>
        <div class="cell" id="side4"><small>第二条</small><b>4</b></div>
        <div class="cell" id="side5"><small>第三条</small><b>5</b></div>
      </div>
      <div class="k-actions">
        <button type="button" id="badTriple">4、5、6 反例</button>
        <button type="button" id="goodTriple">回到 3k、4k、5k</button>
      </div>
      <div class="readout" id="tripleReadout"></div>
      <div id="tripleChain"></div>
    </div>
  </section>

  <section id="s03">
    <div class="sec-head"><span class="sec-no">03</span><h2>四个常见错误</h2></div>
    __MIS__
  </section>

  <section id="s04">
    <div class="sec-head"><span class="sec-no">04</span><h2>小结与中考连接</h2></div>
    <div class="conclusion">
      网格 + 逆定理的固定动作：<b>算三边平方 → 找最长边 → 比较 → 判断形状</b>。勾股数同乘一个正整数，仍然是勾股数；但整数三个一组，不一定就是勾股数。
      <p class="transfer"><b>最容易丢分：</b>把横纵差直接相加；把平方和当边长；把「等腰」和「等腰直角」混为一谈；同乘后忘记验证。</p>
      <div class="exam">
        <b>长春真题回看：</b>2021 年第 20 题、2022 年第 18 题、2025 年第 19 题都在正方形网格里考勾股定理或逆定理。2025 年还要求在网格中作面积最大的直角三角形、等腰直角三角形，第一步仍是算平方和。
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
  <h2>教师模式 · 20.2.2 逆定理的综合应用</h2>
  <p>2024 人教版八下第二十章 20.2 第 2 课时（p46–49）。核对日期 2026-12-03。</p>

  <h3>本节目标</h3>
  <p>会在网格中算两点距离的平方，并用逆定理判断三角形形状；理解勾股数同乘正整数仍是勾股数；能用 4-5-6 反例纠正「整数就是勾股数」。</p>

  <h3>3 分钟开场</h3>
  <p>在 5×5 网格里给 A、B、C 三个格点，让学生先算 AB²、BC²、CA²，再判断形状。学生最容易把横纵差直接相加，或者把平方和当边长；先让他们自己算，再拖 C 验证。</p>

  <h3>板书提纲</h3>
  <ol>
    <li>网格距离平方＝横差²＋竖差²。</li>
    <li>三边平方算出来后，找最长边，比较两短边平方和。</li>
    <li>相等 → 直角三角形；再相等 → 等腰直角。</li>
    <li>勾股数：正整数；同乘 k 仍是勾股数；4-5-6 不是。</li>
  </ol>

  <h3>最容易错的地方</h3>
  <p>网格题的第一步不是画图，而是算平方。学生把「横差＋竖差」当距离，或者算出 10 就写 AB＝10（其实 AB＝√10）。屏幕上把 AB² 与 AB 同时给出，逼学生区分「平方」与「边长」。</p>

  <h3>易错点</h3>
  <ol>
    <li>网格距离只加横纵差。</li>
    <li>把平方和当边长。</li>
    <li>等腰与等腰直角混淆。</li>
    <li>勾股数同乘后忘记验证。</li>
  </ol>

  <h3>与中考的衔接</h3>
  <p>长春 2021 年第 20 题、2022 年第 18 题、2025 年第 19 题都是网格题。2022 年先判断形状再作图，2025 年作面积最大的直角三角形、等腰直角三角形；共同的第一步都是算平方和。</p>

  <h3>课后 1 题</h3>
  <p>网格中 A(0,0)、B(4,2)、C(1,4)，求三边平方并判断形状。答：AB²＝20，BC²＝13，CA²＝17；13＋17≠20，不是直角三角形。</p>

  <h3>离线使用</h3>
  <p>本页单文件，无网络请求；手机竖屏可用，投影模式在右上角，按 T 开教师模式。</p>
"""

SCRIPT = GEO_JS + ALG_JS + RAD_JS + PYTH_JS + r"""
(function () {
  "use strict";
  var $ = C6.$;
  var gsv = $("gridStage");
  if (!gsv) return;

  var U = 90, ox = 90, oy = 450;
  var gi, gt;
  for (gi = 0; gi <= 5; gi++) {
    C6.svg("line", { x1: ox + gi * U, y1: oy - 5 * U, x2: ox + gi * U, y2: oy, stroke: "#e3d6bd", "stroke-width": 1 }, gsv);
    C6.svg("line", { x1: ox, y1: oy - gi * U, x2: ox + 5 * U, y2: oy - gi * U, stroke: "#e3d6bd", "stroke-width": 1 }, gsv);
  }
  G.txt(gsv, [ox + 2.5 * U, oy + 22], "5×5 网格（每格 1）", { "font-size": 20, fill: "#96886f" });

  var A = [ox, oy], B = [ox + 3 * U, oy - U];
  var C = [ox + U, oy - 2 * U];
  var gridTri = P.poly(gsv, [A, B, C], { fill: "rgba(163,84,31,.10)", stroke: "#83401a", "stroke-width": 2.2 });
  var gridRight = C6.svg("path", { d: "", fill: "none", stroke: "#83401a", "stroke-width": 1.8 }, gsv);
  var gLabA = G.txt(gsv, [A[0] - 30, A[1] + 8], "A", { "font-size": 26, "font-weight": 600 });
  var gLabB = G.txt(gsv, [B[0] + 12, B[1] + 24], "B", { "font-size": 26, "font-weight": 600 });
  var gLabC = G.txt(gsv, [C[0] - 14, C[1] - 24], "C", { "font-size": 26, "font-weight": 600, fill: "#a3541f" });
  var gHit = G.circle(gsv, [C[0], C[1]], 20, { fill: "transparent", "data-snap": "30" });
  var gRing = G.circle(gsv, [C[0], C[1]], 9, { fill: "#fffdf8", stroke: "#a3541f", "stroke-width": 2.5 });

  function sideText(n) {
    var r = Math.round(Math.sqrt(n));
    return r * r === n ? String(r) : P.rad(n);
  }

  function setC(cx, cy) {
    C = [cx, cy];
    P.setPoly(gridTri, [A, B, C]);
    gLabC.setAttribute("x", C[0] - 6);
    gLabC.setAttribute("y", C[1] - 14);
    gHit.setAttribute("cx", C[0]);
    gHit.setAttribute("cy", C[1]);
    gRing.setAttribute("cx", C[0]);
    gRing.setAttribute("cy", C[1]);

    var a2 = P.dist2(A, B, U), b2 = P.dist2(B, C, U), c2 = P.dist2(C, A, U);
    var cl = P.classify(a2, b2, c2);
    var labels = ["AB", "BC", "CA"];
    var maxLab = labels[cl.maxIndex];
    var verts = ["C", "A", "B"];
    var rightVert = verts[cl.maxIndex];
    var box = $("gridReadout");
    box.className = "readout " + (cl.right ? "ok" : "");
    box.innerHTML = "<b>AB²＝" + a2 + "，BC²＝" + b2 + "，CA²＝" + c2 + "</b>" +
      "<small>AB＝" + sideText(a2) + "，BC＝" + sideText(b2) + "，CA＝" + sideText(c2) +
      "；" + cl.sorted[0] + "＋" + cl.sorted[1] + (cl.right ? "＝" : "≠") + cl.sorted[2] + "，" + cl.type +
      (cl.right ? "，直角在 " + rightVert : "") + "。</small>";

    var d = "";
    if (cl.right) {
      var V = rightVert === "A" ? A : (rightVert === "B" ? B : C);
      var P1 = rightVert === "A" ? B : A;
      var P2 = rightVert === "C" ? B : C;
      if (rightVert === "A") { P1 = B; P2 = C; }
      if (rightVert === "B") { P1 = A; P2 = C; }
      if (rightVert === "C") { P1 = A; P2 = B; }
      d = G.rightMark(V, G.unit(G.sub(P1, V)), G.unit(G.sub(P2, V)), 14);
    }
    gridRight.setAttribute("d", d);
  }

  G.drag(gsv, gHit, function (p) {
    var x = C6.clamp(p.x, ox, ox + 5 * U);
    var y = C6.clamp(p.y, oy - 5 * U, oy);
    x = G.snap(x, U, 0); y = G.snap(y, U, 0);
    if ((x === A[0] && y === A[1]) || (x === B[0] && y === B[1])) return;
    setC(x, y);
    var ds = $("gridPresets").querySelectorAll("button");
    for (var j = 0; j < ds.length; j++) ds[j].classList.remove("is-on");
  });

  $("gridPresets").addEventListener("click", function (ev) {
    var b = ev.target.closest ? ev.target.closest("button") : ev.target;
    if (!b || b.tagName !== "BUTTON") return;
    var cc = b.getAttribute("data-c").split(",");
    setC(ox + parseInt(cc[0], 10) * U, oy - parseInt(cc[1], 10) * U);
    var bs = $("gridPresets").querySelectorAll("button");
    for (var i = 0; i < bs.length; i++) bs[i].classList.toggle("is-on", bs[i] === b);
  });

  G.chain({
    root: $("gridChain"),
    steps: [
      { expr: "网格距离平方：横差²＋竖差²", basis: "依据：以两点为对角顶点作直角三角形，用勾股定理" },
      { expr: "算出 AB²、BC²、CA²", basis: "依据：把每一条边放进网格直角三角形" },
      { expr: "找最长边，比较两短边平方和", basis: "依据：逆定理中的 c 必须是最长边" },
      { expr: "相等 → 直角三角形；再等 → 等腰直角", basis: "依据：勾股定理的逆定理" }
    ]
  });
  setC(C[0], C[1]);

  /* ---------- 屏 2：勾股数工厂 ---------- */
  var kRange = $("kRange");
  if (!kRange) return;
  function setSides(a, b, c, bad) {
    var cells = [$("side3"), $("side4"), $("side5")];
    var vals = [a, b, c];
    for (var i = 0; i < 3; i++) {
      cells[i].className = "cell" + (bad ? " is-bad" : "");
      cells[i].querySelector("b").textContent = String(vals[i]);
    }
  }
  function goodK(k) {
    setSides(3 * k, 4 * k, 5 * k, false);
    $("kValue").textContent = String(k);
    $("tripleReadout").className = "readout ok";
    $("tripleReadout").innerHTML = "<b>k＝" + k + "：" + (3 * k) + "、" + (4 * k) + "、" + (5 * k) + " 是勾股数</b>" +
      "<small>(" + (3 * k) + ")²＋(" + (4 * k) + ")²＝" + (9 * k * k) + "＋" + (16 * k * k) + "＝" + (25 * k * k) + "＝(" + (5 * k) + ")²。</small>";
  }
  kRange.addEventListener("input", function () { goodK(parseInt(kRange.value, 10)); });
  $("badTriple").addEventListener("click", function () {
    setSides(4, 5, 6, true);
    $("tripleReadout").className = "readout err";
    $("tripleReadout").innerHTML = "<b>4、5、6 不是勾股数</b><small>4²＋5²＝16＋25＝41，6²＝36，41≠36，所以不是直角三角形。</small>";
  });
  $("goodTriple").addEventListener("click", function () { goodK(parseInt(kRange.value, 10)); });
  goodK(1);

  G.chain({
    root: $("tripleChain"),
    steps: [
      { expr: "勾股数：能成为直角三角形三边长的三个正整数", basis: "依据：教材定义" },
      { expr: "3、4、5 同乘 k：3k、4k、5k", basis: "依据：等式两边同乘 k²，平方和关系仍成立" },
      { expr: "用逆定理验证： (3k)²＋(4k)²＝(5k)²", basis: "依据：三边满足平方和关系，所以是直角三角形" }
    ]
  });
})();
"""

MIS = mis_block([
    ("网格距离只加横纵差", "距离平方是 <b>横差²＋竖差²</b>；直接把横差、竖差相加，得到的是错误的数。"),
    ("把平方和当边长", "AB²＝10，AB＝√10，不是 10；读数里同时给出平方与边长，注意区分。"),
    ("等腰与等腰直角混淆", "两腰相等但没有直角，只是等腰三角形；还要满足 <b>两短边平方和＝最长边平方</b>，才是等腰直角。"),
    ("同乘后忘记验证", "3、4、5 同乘 4 得 12、16、20，仍要写 <b>144＋256＝400</b>；不能只看都是整数就下结论。"),
])

SECTIONS = SECTIONS.replace("__MIS__", MIS).replace("__QUIZ__", quiz_block(_QUIZ))
