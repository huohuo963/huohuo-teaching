# -*- coding: utf-8 -*-
"""16.3.1 平方差公式（两屏：挖小正方形 / 剪拼成长方形）"""

from geo import GEO_CSS, GEO_JS, ALG_CSS, ALG_JS
from _base import quiz_block, mis_block

TITLE = "平方差公式"
SUBTITLE = "大正方形 a² 挖去小正方形 b²，剩下的 L 形剪拼成 (a＋b)(a－b)：a²－b²＝(a＋b)(a－b)。"

GOAL = "拖动小正方形的角改变 b，滑杆改变 a；看面积 a²－b² 怎样等于 (a＋b)(a－b)。手柄吸附整数格点，对应课本 p108–113。"

EXTRA_CSS = GEO_CSS + ALG_CSS + r"""
  .diff-ctl { display: grid; grid-template-columns: 1fr 1fr; gap: 10px; margin-top: 10px; }
  .diff-ctl .cell { padding: 10px 12px; border: 1px solid var(--line); border-radius: 9px; background: #fff; }
  .diff-ctl label { display: block; font-size: 12.5px; color: var(--ink2); margin-bottom: 4px; }
  .diff-ctl input[type="range"] { width: 100%; accent-color: var(--brand); height: 30px; }
  .diff-ctl b { font-family: var(--serif); font-size: 18px; color: var(--brand-deep); }
  @media (max-width: 760px) { .diff-ctl { grid-template-columns: 1fr; } }
"""

_QUIZ = [
    {
        "stem": "计算 (x＋3)(x－3) 的结果是（　）",
        "opts": [("x²－9", True), ("x²＋9", False), ("x²－6x＋9", False), ("x²－3", False)],
        "fb": "平方差公式：(a＋b)(a－b)＝a²－b²，这里 a＝x，b＝3，结果是 x²－9。",
    },
    {
        "stem": "计算 (2a＋b)(2a－b) 的结果是（　）",
        "opts": [("4a²－b²", True), ("2a²－b²", False), ("4a²＋b²", False), ("4a²－2ab＋b²", False)],
        "fb": "把 2a 看成一个整体： (2a)²－b²＝4a²－b²。",
    },
    {
        "stem": "计算 (－x＋2)(－x－2) 的结果是（　）",
        "opts": [("x²－4", True), ("x²＋4", False), ("－x²－4", False), ("x²－2", False)],
        "fb": "两项中 －x 相同、2 与 －2 相反，用平方差：(－x)²－2²＝x²－4。",
    },
    {
        "stem": "用平方差公式计算 102×98，结果是（　）",
        "opts": [("9996", True), ("9999", False), ("10004", False), ("10000", False)],
        "fb": "102×98＝(100＋2)(100－2)＝100²－2²＝10000－4＝9996。",
    },
    {
        "stem": "下列式子中，能用平方差公式计算的是（　）",
        "opts": [
            ("(a＋b)(a－b)", True),
            ("(a＋b)(b＋a)", False),
            ("(a－b)(b－a)", False),
            ("(a＋b)(a＋b)", False),
        ],
        "fb": "平方差要求「一项相同、另一项相反」。B、D 两项都相同；C 两项都相反，结果是－(a－b)²。",
    },
]

SECTIONS = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>大正方形挖去小正方形</h2></div>
    <p class="sec-sub">滑杆调大正方形边长 a，拖小正方形的左上角改 b。阴影部分的面积就是 a²－b²。</p>
    <div class="card">
      <div class="stage"><svg id="diffStage" viewBox="0 0 680 400" role="img" aria-label="大正方形挖去小正方形"></svg></div>
      <div class="diff-ctl">
        <div class="cell">
          <label>大正方形边长 a：<b id="aVal">6</b></label>
          <input type="range" id="aRange" min="4" max="8" step="1" value="6">
        </div>
        <div class="cell">
          <label>小正方形边长 b：<b id="bVal">2</b></label>
          <input type="range" id="bRange" min="1" max="6" step="1" value="2">
        </div>
      </div>
      <div class="readout" id="diffReadout"></div>
      <p class="note"><b>课本 p108：</b>两个数的和与这两个数的差的积，等于这两个数的平方差：(a＋b)(a－b)＝a²－b²。</p>
    </div>
  </section>

  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>剪拼成长方形</h2></div>
    <p class="sec-sub">把 L 形剪成两块，拼成宽 a＋b、长 a－b 的长方形。面积没有变，所以两个式子相等。</p>
    <div class="card">
      <div class="stage"><svg id="rearrStage" viewBox="0 0 680 400" role="img" aria-label="L 形剪拼成长方形"></svg></div>
      <div class="readout" id="rearrReadout"></div>
      <div id="diffChain"></div>
      <div class="pick" data-pick>
        <span class="qline">a²－b² 等于 (a－b)² 吗？</span>
        <button type="button" data-ok="0">等于</button>
        <button type="button" data-ok="1">不等于</button>
        <div class="pick__fb" data-fb="a²－b² 只有平方项；(a－b)²＝a²－2ab＋b² 还多一个 －2ab。两者不能混。"></div>
      </div>
    </div>
  </section>

  <section id="s03">
    <div class="sec-head"><span class="sec-no">03</span><h2>四个常见错误</h2></div>
    __MIS__
  </section>

  <section id="s04">
    <div class="sec-head"><span class="sec-no">04</span><h2>小结与中考连接</h2></div>
    <div class="conclusion">
      平方差公式：<b>(a＋b)(a－b)＝a²－b²</b>。结构特征是「一项相同、另一项相反」，结果是相同项的平方减相反项的平方。
      <p class="transfer"><b>最容易丢分：</b>把 a²－b² 写成 (a－b)²；中间项没有抵消却硬套；找错「相同项」；数字计算时不化成 (100＋2)(100－2)。</p>
      <div class="exam">
        <b>长春真题回看：</b>2024 年第 9 题、2025 年第 9 题都考「分解因式 a²－1」，答案 (a＋1)(a－1)，就是平方差公式的逆用。正向是展开，反向就是因式分解，第十七章还会再用。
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
  <h2>教师模式 · 16.3.1 平方差公式</h2>
  <p>2024 人教版八上第十六章 16.3.1（p108–113）。核对日期 2026-12-02。</p>

  <h3>本节目标</h3>
  <p>理解平方差公式的几何来源；能识别「一项相同、另一项相反」的结构；能正用、逆用（为第十七章因式分解铺垫）。</p>

  <h3>3 分钟开场</h3>
  <p>取一张边长 a 的正方形纸，在角上剪去边长 b 的小正方形，剩下 L 形。问：面积是多少？学生答 a²－b²。再把 L 形剪一刀，拼成长方形，量出长 a＋b、宽 a－b。面积相等，公式就出来了。</p>

  <h3>板书提纲</h3>
  <ol>
    <li>图形：a²－b² 是 L 形面积。</li>
    <li>剪拼：L 形拼成 (a＋b)(a－b) 的长方形。</li>
    <li>公式：(a＋b)(a－b)＝a²－b²。</li>
    <li>结构：一项相同、另一项相反，中间项抵消。</li>
  </ol>

  <h3>易错点</h3>
  <ol>
    <li>把 a²－b² 与 (a－b)² 混为一谈。</li>
    <li>写成 a²＋b²，符号错。</li>
    <li>找错相同项，如 (a－b)(－a－b)。</li>
    <li>数字计算不化平方差，硬算 102×98。</li>
  </ol>

  <h3>与中考的衔接</h3>
  <p>2024、2025 年长春第 9 题连续考 a²－1 的因式分解，本质是平方差公式逆用。课堂上把「展开」与「分解」两个方向都写一遍。</p>

  <h3>课后 1 题</h3>
  <p>计算 (2x＋3y)(2x－3y)。答：＝(2x)²－(3y)²＝4x²－9y²。</p>

  <h3>离线使用</h3>
  <p>本页单文件，无网络请求；手机竖屏可用，投影模式在右上角，按 T 开教师模式。</p>
"""

SCRIPT = GEO_JS + ALG_JS + r"""
(function () {
  "use strict";
  var $ = C6.$;
  var s1Svg = $("diffStage"), s2Svg = $("rearrStage");
  if (!s1Svg) return;

  var U = 36, X0 = 108, Y0 = 324;
  var s1A = 6, s1B = 2;

  var s1Big = C6.svg("rect", { x: X0, y: Y0, width: 0, height: 0, fill: "rgba(163,84,31,.13)", stroke: "#a3541f", "stroke-width": 2.2 }, s1Svg);
  var s1Cut = C6.svg("rect", { x: 0, y: 0, width: 0, height: 0, fill: "#fffdf8", stroke: "#2f6f8f", "stroke-width": 2, "stroke-dasharray": "6 4" }, s1Svg);
  var s1LabA = G.txt(s1Svg, [0, 0], "a", { "font-size": 17, "font-weight": 600 });
  var s1LabB = G.txt(s1Svg, [0, 0], "b", { "font-size": 17, "font-weight": 600, fill: "#2f6f8f" });
  var s1LabArea = G.txt(s1Svg, [0, 0], "", { "font-size": 20, "font-weight": 600, fill: "#83401a" });
  var s1Hit = G.circle(s1Svg, [0, 0], 16, { fill: "transparent", "data-snap": "36" });
  var s1Ring = G.circle(s1Svg, [0, 0], 9, { fill: "#fffdf8", stroke: "#2f6f8f", "stroke-width": 2 });

  /* 第二屏：L 形与拼成的长方形 */
  var U2 = 20, X2 = 60, Y2 = 330;
  var s2L = C6.svg("path", { fill: "rgba(163,84,31,.13)", stroke: "#a3541f", "stroke-width": 2 }, s2Svg);
  var s2Rect = C6.svg("rect", { x: 360, y: Y2, width: 0, height: 0, fill: "rgba(47,111,143,.12)", stroke: "#2f6f8f", "stroke-width": 2 }, s2Svg);
  var s2Arrow = G.txt(s2Svg, [316, 250], "剪拼 →", { "font-size": 15, fill: "#b9863c", "font-weight": 600 });
  var s2L1 = G.txt(s2Svg, [0, 0], "", { "font-size": 17, "font-weight": 600, fill: "#83401a" });
  var s2L2 = G.txt(s2Svg, [0, 0], "", { "font-size": 16, "font-weight": 600, fill: "#2f6f8f" });

  function s1Draw() {
    var side = s1A * U, x = X0, y = Y0 - side;
    s1Big.setAttribute("x", x); s1Big.setAttribute("y", y); s1Big.setAttribute("width", side); s1Big.setAttribute("height", side);
    var cutX = X0 + (s1A - s1B) * U, cutY = Y0 - s1A * U, cutS = s1B * U;
    s1Cut.setAttribute("x", cutX); s1Cut.setAttribute("y", cutY); s1Cut.setAttribute("width", cutS); s1Cut.setAttribute("height", cutS);
    s1LabA.textContent = "a"; s1LabA.setAttribute("x", X0 + side / 2); s1LabA.setAttribute("y", Y0 + 28);
    s1LabB.textContent = "b"; s1LabB.setAttribute("x", cutX + cutS / 2); s1LabB.setAttribute("y", cutY - 10);
    s1LabArea.textContent = "a²－b²";
    s1LabArea.setAttribute("x", X0 + (s1A - s1B) * U / 2); s1LabArea.setAttribute("y", Y0 - s1B * U / 2);
    s1Hit.setAttribute("cx", cutX); s1Hit.setAttribute("cy", cutY);
    s1Ring.setAttribute("cx", cutX); s1Ring.setAttribute("cy", cutY);
    $("aVal").textContent = s1A;
    $("bVal").textContent = s1B;
    $("diffReadout").innerHTML = "<b>a²－b²＝" + (s1A * s1A) + "－" + (s1B * s1B) + "＝" + (s1A * s1A - s1B * s1B) +
      "</b>，也就是 (a＋b)(a－b)＝" + (s1A + s1B) + "×" + (s1A - s1B) + "＝" + ((s1A + s1B) * (s1A - s1B)) + "。两块阴影面积相等。";
  }

  function s2Draw() {
    var a = s1A, b = s1B;
    var side = a * U2, cut = b * U2;
    var x = X2, y = Y2 - side;
    var p = "M" + x + " " + Y2 + " L" + x + " " + y +
      " L" + (x + side - cut) + " " + y + " L" + (x + side - cut) + " " + (y + cut) +
      " L" + (x + side) + " " + (y + cut) + " L" + (x + side) + " " + Y2 + " Z";
    s2L.setAttribute("d", p);
    var rw = (a + b) * U2, rh = (a - b) * U2;
    s2Rect.setAttribute("x", 360); s2Rect.setAttribute("y", Y2 - rh); s2Rect.setAttribute("width", rw); s2Rect.setAttribute("height", rh);
    s2L1.textContent = "a²－b²"; s2L1.setAttribute("x", x + side / 2 - cut / 2); s2L1.setAttribute("y", Y2 - cut / 2);
    s2L2.textContent = "(a＋b)(a－b)"; s2L2.setAttribute("x", 360 + rw / 2); s2L2.setAttribute("y", Y2 - rh / 2 + 6);
    $("rearrReadout").innerHTML = "<b>L 形面积 " + (a * a - b * b) + " ＝ 长方形面积 (" + a + "＋" + b + ")(" + a + "－" + b + ")＝" +
      (a + b) + "×" + (a - b) + "＝" + ((a + b) * (a - b)) + "</b>。剪拼前后面积不变，所以 a²－b²＝(a＋b)(a－b)。";
  }

  function sAll() { s1Draw(); s2Draw(); }
  var s1Chain = G.chain({
    root: $("diffChain"),
    steps: [
      { expr: "大正方形面积 a²，挖去小正方形 b²", basis: "依据：图形面积相减，剩下 L 形" },
      { expr: "把 L 形剪成两块，拼成宽 a＋b、长 a－b 的长方形", basis: "依据：剪拼前后面积不变" },
      { expr: "a²－b² ＝ (a＋b)(a－b)", basis: "依据：同一个面积的两种算法，得到平方差公式" }
    ]
  });

  G.drag(s1Svg, s1Hit, function (p) {
    var x = C6.clamp(p.x, X0 + U, X0 + (s1A - 1) * U);
    x = G.snap(x, U, 0);
    s1B = s1A - Math.round((x - X0) / U);
    if (s1B < 1) s1B = 1;
    if (s1B > s1A - 1) s1B = s1A - 1;
    sAll();
    s1Chain.go(2);
  });
  $("aRange").addEventListener("input", function () {
    s1A = parseInt(this.value, 10);
    if (s1B > s1A - 1) s1B = s1A - 1;
    $("bRange").value = s1B;
    sAll();
  });
  $("bRange").addEventListener("input", function () {
    s1B = Math.min(parseInt(this.value, 10), s1A - 1);
    this.value = s1B;
    sAll();
  });
  sAll();
})();
"""

MIS = mis_block([
    ("与完全平方混", "a²－b² 只有两项；<b>(a－b)²＝a²－2ab＋b²</b> 有三项，两者不相等。"),
    ("符号写反", "(a＋b)(a－b)＝<b>a²－b²</b>，不是 a²＋b²；相反项的平方要减。"),
    ("找错相同项", "先圈出两项中<b>相同的那一项</b>，它的平方在前面；另一项的平方在后面。"),
    ("数字硬算", "102×98 化成 (100＋2)(100－2)，用平方差最快；不要直接列竖式。"),
])

SECTIONS = SECTIONS.replace("__MIS__", MIS).replace("__QUIZ__", quiz_block(_QUIZ))
