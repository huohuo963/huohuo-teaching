# -*- coding: utf-8 -*-
"""16.2.1 单项式乘单项式、单项式乘多项式（两屏：面积拖拽）"""

from geo import GEO_CSS, GEO_JS, ALG_CSS, ALG_JS
from _base import quiz_block, mis_block

TITLE = "单项式乘单项式、单项式乘多项式"
SUBTITLE = "系数与系数相乘，同底数幂与同底数幂相乘；单项式乘多项式，用分配律逐项乘。"

GOAL = "拖矩形的边，面积就是乘积：2x·kx＝2k x²，2x(3x＋k)＝6x²＋2kx。手柄吸附到整数格点，对应课本 p103–105。"

EXTRA_CSS = GEO_CSS + ALG_CSS + r"""
  .drag-hint { margin-top: 8px; font-size: 12.5px; color: var(--ink3); }
  .drag-hint b { color: var(--brand); }
"""

_QUIZ = [
    {
        "stem": "计算 2x·3x 的结果是（　）",
        "opts": [("5x²", False), ("6x²", True), ("6x", False), ("5x", False)],
        "fb": "系数相乘 2×3＝6，同底数幂相乘 x·x＝x²，所以结果是 6x²。",
    },
    {
        "stem": "计算 2a²·3a³ 的结果是（　）",
        "opts": [("6a⁵", True), ("6a⁶", False), ("5a⁵", False), ("6a", False)],
        "fb": "系数 2×3＝6；同底数幂 a²·a³＝a⁵，所以是 6a⁵。",
    },
    {
        "stem": "计算 2x(3x＋1) 的结果是（　）",
        "opts": [("6x²＋1", False), ("6x²＋2x", True), ("6x＋2x", False), ("6x²＋2", False)],
        "fb": "用分配律：2x·3x＝6x²，2x·1＝2x，所以是 6x²＋2x。",
    },
    {
        "stem": "计算 －3a(2a－1) 的结果是（　）",
        "opts": [("－6a²－3a", False), ("－6a²＋3a", True), ("－6a²＋1", False), ("6a²－3a", False)],
        "fb": "－3a·2a＝－6a²，－3a·(－1)＝＋3a，所以是－6a²＋3a。",
    },
    {
        "stem": "单项式乘单项式的法则是（　）",
        "opts": [
            ("系数相加，指数相加", False),
            ("系数相乘，同底数幂相乘，只在一个单项式里的字母连同指数作为积的因式", True),
            ("系数相乘，指数也相乘", False),
            ("只把系数相乘，字母不变", False),
        ],
        "fb": "三句话：系数相乘；同底数幂相乘（底数不变、指数相加）；只在一个单项式里出现的字母，连同它的指数作为积的一个因式。",
    },
]

SECTIONS = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>2x·kx：拖出面积</h2></div>
    <p class="sec-sub">高固定为 2x，拖动右边的圆点改变宽 kx。看面积怎样从 2k 个 x² 得到。</p>
    <div class="card">
      <div class="stage"><svg id="monoStage" viewBox="0 0 680 400" role="img" aria-label="单项式乘单项式的面积模型"></svg></div>
      <div class="readout" id="monoReadout"></div>
      <p class="drag-hint">拖动手柄会自动吸附到 <b>整数格点</b>（1 格 = 1 个 x），不会停在半个格子上。</p>
      <p class="note"><b>课本 p103：</b>单项式与单项式相乘，把它们的<b>系数、同底数幂分别相乘</b>作为积的因式；对于只在一个单项式里含有的字母，则连同它的指数作为积的一个因式。</p>
      <div id="monoChain"></div>
    </div>
  </section>

  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>2x(3x＋k)：分配律</h2></div>
    <p class="sec-sub">把矩形分成 3x 与 kx 两段，拖动右边界改变 k。两块的面积相加就是 2x(3x＋k)。</p>
    <div class="card">
      <div class="stage"><svg id="polyStage" viewBox="0 0 680 400" role="img" aria-label="单项式乘多项式的面积模型"></svg></div>
      <div class="readout" id="polyReadout"></div>
      <p class="note"><b>课本 p104：</b>单项式与多项式相乘，就是用单项式去乘多项式的<b>每一项</b>，再把所得的积相加：m(a＋b)＝ma＋mb。</p>
      <div id="polyChain"></div>
    </div>
  </section>

  <section id="s03">
    <div class="sec-head"><span class="sec-no">03</span><h2>四个常见错误</h2></div>
    __MIS__
  </section>

  <section id="s04">
    <div class="sec-head"><span class="sec-no">04</span><h2>小结与中考连接</h2></div>
    <div class="conclusion">
      单项式乘单项式：<b>系数相乘、同底数幂相乘、单独的字母照抄</b>。单项式乘多项式：<b>用单项式乘每一项，再把积相加</b>。
      <p class="transfer"><b>最容易丢分：</b>系数漏乘；同底数幂的指数做成相乘；只在一个单项式里的字母被漏掉；分配律只乘第一项。</p>
      <div class="exam">
        <b>长春真题回看：</b>2023 年第 3 题的正确项 a²·a＝a³ 就是单项式乘法；2025 年第 7 题要求写出一个同类项，说明「字母相同、相同字母的指数也相同」是合并与相乘的前提。计算题里先把系数与字母分开写，能少错一半。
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
  <h2>教师模式 · 16.2.1 单项式乘单项式、单项式乘多项式</h2>
  <p>2024 人教版八上第十六章 16.2 第 1、2 课时（p103–105）。核对日期 2026-12-02。</p>

  <h3>本节目标</h3>
  <p>掌握单项式乘单项式的三条：系数相乘、同底数幂相乘、单独字母照抄；掌握单项式乘多项式的分配律，注意符号与漏项。</p>

  <h3>3 分钟开场</h3>
  <p>一个长方形长 3x、宽 2x，面积是多少？学生说 6x² 后，追问为什么不是 6x。把 3 个 x 与 2 个 x 分别写成乘法，数一数共有 6 个 x²。再用 2x(3x＋1) 把长方形切成两块。</p>

  <h3>板书提纲</h3>
  <ol>
    <li>系数相乘：2×3＝6。</li>
    <li>同底数幂相乘：x·x＝x²。</li>
    <li>只在一个单项式里的字母，连同指数作为积的因式。</li>
    <li>m(a＋b)＝ma＋mb，逐项乘，符号跟着走。</li>
  </ol>

  <h3>易错点</h3>
  <ol>
    <li>2x·3x 写成 6x，漏掉一个 x。</li>
    <li>x²·x³ 写成 x⁶，指数做成相乘。</li>
    <li>2x(3x＋1) 写成 6x²＋1，漏乘 1。</li>
    <li>负号只给第一项：－3a(2a－1) 应为－6a²＋3a。</li>
  </ol>

  <h3>与中考的衔接</h3>
  <p>长春卷常把单项式乘法放进「下列运算正确的是」的选择题，错误项多为指数相乘、系数漏乘。让学生逐项写依据，比刷题有效。</p>

  <h3>课后 1 题</h3>
  <p>计算 3a²b·(－2ab²)。答：＝3×(－2)·a²·a·b·b²＝－6a³b³。系数、同底数幂分别处理。</p>

  <h3>离线使用</h3>
  <p>本页单文件，无网络请求；手机竖屏可用，投影模式在右上角，按 T 开教师模式。</p>
"""

SCRIPT = GEO_JS + ALG_JS + r"""
(function () {
  "use strict";
  var $ = C6.$;

  /* ================= 01 2x·kx ================= */
  var s1Svg = $("monoStage");
  if (s1Svg) {
    var U = 40, X0 = 160, Y0 = 320, HH = 80;
    var s1K = 3, s1W = s1K * U;
    var s1Rect = C6.svg("rect", { x: X0, y: Y0 - HH, width: s1W, height: HH, fill: "rgba(163,84,31,.12)", stroke: "#a3541f", "stroke-width": 2.2 }, s1Svg);
    var s1Grid = [], s1j;
    for (s1j = 0; s1j <= 5; s1j++) {
      s1Grid.push(G.line(s1Svg, [X0 + s1j * U, Y0 - HH], [X0 + s1j * U, Y0], { stroke: "#d8c9ac", "stroke-width": 1.2 }));
    }
    for (s1j = 0; s1j <= 2; s1j++) {
      s1Grid.push(G.line(s1Svg, [X0, Y0 - s1j * U], [X0 + 5 * U, Y0 - s1j * U], { stroke: "#d8c9ac", "stroke-width": 1.2 }));
    }
    var s1LabH = G.txt(s1Svg, [X0 - 16, Y0 - HH / 2], "2x", { "font-size": 18, "font-weight": 600, "text-anchor": "end" });
    var s1LabW = G.txt(s1Svg, [X0 + s1W / 2, Y0 + 28], "", { "font-size": 18, "font-weight": 600 });
    var s1Area = G.txt(s1Svg, [X0 + s1W / 2, Y0 - HH / 2 + 6], "", { "font-size": 20, "font-weight": 600, fill: "#83401a" });
    var s1Hit = G.circle(s1Svg, [X0 + s1W, Y0 - HH / 2], 16, { fill: "transparent", "data-snap": "40" });
    var s1Ring = G.circle(s1Svg, [X0 + s1W, Y0 - HH / 2], 9, { fill: "#fffdf8", stroke: "#a3541f", "stroke-width": 2 });

    function s1Draw() {
      s1W = s1K * U;
      s1Rect.setAttribute("width", s1W);
      s1LabW.textContent = (s1K === 1 ? "x" : s1K + "x");
      s1LabW.setAttribute("x", X0 + s1W / 2);
      s1Area.setAttribute("x", X0 + s1W / 2);
      s1Area.textContent = (2 * s1K) + "x²";
      s1Hit.setAttribute("cx", X0 + s1W);
      s1Ring.setAttribute("cx", X0 + s1W);
      for (var j = 0; j < 6; j++) s1Grid[j].setAttribute("opacity", j <= s1K ? "1" : "0");
      for (var j2 = 6; j2 < 9; j2++) s1Grid[j2].setAttribute("x2", X0 + s1W);
      $("monoReadout").innerHTML = "<b>2x·" + (s1K === 1 ? "x" : s1K + "x") + "＝" + (2 * s1K) + "x²</b>：系数 2×" + s1K +
        "＝" + (2 * s1K) + "，字母 x·x＝x²，面积是 " + (2 * s1K) + " 个 x²。";
    }
    var s1Chain = G.chain({
      root: $("monoChain"),
      steps: [
        { expr: "2x·kx ＝ (2·k)(x·x)", basis: "依据：乘法交换律、结合律，系数归系数、字母归字母" },
        { expr: "＝ 2k·x²", basis: "依据：同底数幂相乘，底数不变，指数相加" },
        { expr: "＝ 2k x²", basis: "依据：把 2k 写成系数，面积就是 2k 个 x²" }
      ]
    });
    G.drag(s1Svg, s1Hit, function (p) {
      var x = C6.clamp(p.x, X0 + U, X0 + 5 * U);
      x = G.snap(x, U, 0);
      s1K = Math.round((x - X0) / U);
      s1Draw();
      s1Chain.go(2);
    });
    s1Draw();
  }

  /* ================= 02 2x(3x+k) ================= */
  var s2Svg = $("polyStage");
  if (s2Svg) {
    var U2 = 40, X2 = 120, Y2 = 320, H2 = 80;
    var s2K = 2, s2W = (3 + s2K) * U2;
    var s2Rect = C6.svg("rect", { x: X2, y: Y2 - H2, width: s2W, height: H2, fill: "rgba(163,84,31,.08)", stroke: "#a3541f", "stroke-width": 2.2 }, s2Svg);
    var s2Part1 = C6.svg("rect", { x: X2, y: Y2 - H2, width: 3 * U2, height: H2, fill: "rgba(163,84,31,.14)", stroke: "none" }, s2Svg);
    var s2Part2 = C6.svg("rect", { x: X2 + 3 * U2, y: Y2 - H2, width: s2K * U2, height: H2, fill: "rgba(47,111,143,.12)", stroke: "none" }, s2Svg);
    var s2Div = G.line(s2Svg, [X2 + 3 * U2, Y2 - H2], [X2 + 3 * U2, Y2], { stroke: "#2f6f8f", "stroke-width": 2, "stroke-dasharray": "6 4" });
    var s2LabH = G.txt(s2Svg, [X2 - 16, Y2 - H2 / 2], "2x", { "font-size": 18, "font-weight": 600, "text-anchor": "end" });
    var s2Lab1 = G.txt(s2Svg, [X2 + 1.5 * U2, Y2 + 28], "3x", { "font-size": 18, "font-weight": 600 });
    var s2Lab2 = G.txt(s2Svg, [X2 + 3 * U2 + s2K * U2 / 2, Y2 + 28], "", { "font-size": 18, "font-weight": 600, fill: "#2f6f8f" });
    var s2A1 = G.txt(s2Svg, [X2 + 1.5 * U2, Y2 - H2 / 2 + 6], "6x²", { "font-size": 18, "font-weight": 600, fill: "#83401a" });
    var s2A2 = G.txt(s2Svg, [X2 + 3 * U2 + s2K * U2 / 2, Y2 - H2 / 2 + 6], "", { "font-size": 18, "font-weight": 600, fill: "#2f6f8f" });
    var s2Hit = G.circle(s2Svg, [X2 + s2W, Y2 - H2 / 2], 16, { fill: "transparent", "data-snap": "40" });
    var s2Ring = G.circle(s2Svg, [X2 + s2W, Y2 - H2 / 2], 9, { fill: "#fffdf8", stroke: "#a3541f", "stroke-width": 2 });

    function s2Draw() {
      s2W = (3 + s2K) * U2;
      s2Rect.setAttribute("width", s2W);
      s2Part1.setAttribute("width", 3 * U2);
      s2Part2.setAttribute("x", X2 + 3 * U2);
      s2Part2.setAttribute("width", s2K * U2);
      s2Div.setAttribute("x1", X2 + 3 * U2);
      s2Div.setAttribute("x2", X2 + 3 * U2);
      s2Lab2.textContent = String(s2K);
      s2Lab2.setAttribute("x", X2 + 3 * U2 + s2K * U2 / 2);
      s2A2.textContent = (2 * s2K) + "x";
      s2A2.setAttribute("x", X2 + 3 * U2 + s2K * U2 / 2);
      s2Hit.setAttribute("cx", X2 + s2W);
      s2Ring.setAttribute("cx", X2 + s2W);
      $("polyReadout").innerHTML = "<b>2x(3x＋" + s2K + ")＝6x²＋" + (2 * s2K) + "x</b>：左边 2x·3x＝6x²，右边 2x·" +
        s2K + "＝" + (2 * s2K) + "x，两块面积相加。";
    }
    var s2Chain = G.chain({
      root: $("polyChain"),
      steps: [
        { expr: "2x(3x＋k) ＝ 2x·3x ＋ 2x·k", basis: "依据：分配律，用 2x 乘括号里的每一项" },
        { expr: "＝ 6x² ＋ 2kx", basis: "依据：单项式乘单项式，系数相乘、同底数幂相乘" },
        { expr: "＝ 6x²＋2kx（k 是正整数的具体值时直接代入）", basis: "依据：把两块面积相加" }
      ]
    });
    G.drag(s2Svg, s2Hit, function (p) {
      var x = C6.clamp(p.x, X2 + 4 * U2, X2 + 8 * U2);
      x = G.snap(x, U2, 0);
      s2K = Math.round((x - X2) / U2) - 3;
      s2Draw();
      s2Chain.go(2);
    });
    s2Draw();
  }
})();
"""

MIS = mis_block([
    ("系数漏乘", "2x·3x＝<b>6x²</b>，不是 5x² 或 6x；系数要相乘，字母也要相乘。"),
    ("指数相乘", "x²·x³＝<b>x⁵</b>，不是 x⁶；同底数幂相乘是指数相加。"),
    ("漏掉单独字母", "2a·3b＝<b>6ab</b>，不是 6a；只在一个单项式里的字母要照抄。"),
    ("分配律只乘一项", "2x(3x＋1)＝<b>6x²＋2x</b>，不是 6x²＋1；括号里每一项都要乘。"),
])

SECTIONS = SECTIONS.replace("__MIS__", MIS).replace("__QUIZ__", quiz_block(_QUIZ))
