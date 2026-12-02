# -*- coding: utf-8 -*-
"""16.2.2 多项式乘多项式（一屏四块面积 + 撞错）"""

from geo import GEO_CSS, GEO_JS, ALG_CSS, ALG_JS
from _base import quiz_block, mis_block

TITLE = "多项式乘多项式"
SUBTITLE = "(x＋p)(x＋q) 拆成四块面积：x²、qx、px、pq，合并中间两项得 x²＋(p＋q)x＋pq。"

GOAL = "拖右边界和上边界改变 p、q，四块面积同步变化；中间两项 qx 与 px 要合并。手柄吸附整数格点，对应课本 p106–107。"

EXTRA_CSS = GEO_CSS + ALG_CSS + r"""
  .drag-hint { margin-top: 8px; font-size: 12.5px; color: var(--ink3); }
  .drag-hint b { color: var(--brand); }
"""

_QUIZ = [
    {
        "stem": "计算 (x＋2)(x＋3) 的结果是（　）",
        "opts": [("x²＋6", False), ("x²＋5x＋6", True), ("x²＋5x", False), ("x²＋6x＋6", False)],
        "fb": "四项：x²、3x、2x、6；中间两项合并 3x＋2x＝5x，所以是 x²＋5x＋6。",
    },
    {
        "stem": "计算 (x－2)(x＋4) 的结果是（　）",
        "opts": [("x²＋2x－8", True), ("x²－2x－8", False), ("x²＋2x＋8", False), ("x²－6x－8", False)],
        "fb": "四项：x²、4x、－2x、－8；4x－2x＝2x，所以是 x²＋2x－8。",
    },
    {
        "stem": "下列展开正确的是（　）",
        "opts": [
            ("(a＋b)(c＋d)＝ac＋bd", False),
            ("(a＋b)(c＋d)＝ac＋ad＋bc＋bd", True),
            ("(a＋b)(c＋d)＝ac＋bc", False),
            ("(a＋b)(c＋d)＝ab＋cd", False),
        ],
        "fb": "每一项都要乘每一项：a·c、a·d、b·c、b·d，共四项。",
    },
    {
        "stem": "计算 (x＋1)(x－3) 的结果是（　）",
        "opts": [("x²－2x－3", True), ("x²＋2x－3", False), ("x²－3x－3", False), ("x²－2x＋3", False)],
        "fb": "四项：x²、－3x、x、－3；－3x＋x＝－2x，所以是 x²－2x－3。",
    },
    {
        "stem": "若 (x＋2)(x＋m)＝x²＋5x＋6，则 m 的值是（　）",
        "opts": [("2", False), ("3", True), ("4", False), ("6", False)],
        "fb": "常数项 2m＝6，所以 m＝3；此时一次项 2＋3＝5，正好吻合。",
    },
]

SECTIONS = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>四块面积：(x＋p)(x＋q)</h2></div>
    <p class="sec-sub">右下角的圆点改 q（宽），左上角的圆点改 p（高）。四块面积分别是 x²、qx、px、pq。</p>
    <div class="card">
      <div class="stage"><svg id="rectStage" viewBox="0 0 680 400" role="img" aria-label="多项式乘多项式的四块面积"></svg></div>
      <div class="readout" id="rectReadout"></div>
      <p class="drag-hint">两个手柄都吸附到 <b>整数格点</b>（1 格 = 1 个 x），p、q 只会取整数。</p>
      <p class="note"><b>课本 p106：</b>多项式与多项式相乘，先用一个多项式的每一项乘另一个多项式的每一项，再把所得的积相加。</p>
      <div id="rectChain"></div>
    </div>
  </section>

  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>撞错：(x＋2)(x＋3) 等于 x²＋6 吗？</h2></div>
    <p class="sec-sub">先看四块面积，再判断。漏掉中间两项是本节最常见的错误。</p>
    <div class="card">
      <div class="pick" data-pick>
        <span class="qline">(x＋2)(x＋3)＝x²＋6 对吗？</span>
        <button type="button" data-ok="0">对</button>
        <button type="button" data-ok="1">不对</button>
        <div class="pick__fb" data-fb="还漏了 3x 与 2x 两块，合并为 5x。正确结果是 x²＋5x＋6。"></div>
      </div>
      <div class="pick" data-pick>
        <span class="qline">(x－2)(x＋4) 的常数项是（　）</span>
        <button type="button" data-ok="0">8</button>
        <button type="button" data-ok="1">－8</button>
        <div class="pick__fb" data-fb="常数项来自 (－2)×4＝－8，符号要带着走。"></div>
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
      口诀：<b>每一项乘每一项，四项写完再合并</b>。结果是 x²＋(p＋q)x＋pq，中间两项别漏。
      <p class="transfer"><b>最容易丢分：</b>只乘首尾得 x²＋pq；符号处理错；合并同类项时系数算错；把 (x＋2)(x＋3) 写成 x²＋6。</p>
      <div class="exam">
        <b>长春真题回看：</b>2023 年第 3 题考幂的运算，2025 年第 7 题考同类项，都要求先分清「项」再合并。多项式乘法的四块面积，就是把「项」看见的最好方式：漏一块，展开就少一项。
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
  <h2>教师模式 · 16.2.2 多项式乘多项式</h2>
  <p>2024 人教版八上第十六章 16.2 第 3 课时（p106–107）。核对日期 2026-12-02。</p>

  <h3>本节目标</h3>
  <p>理解 (a＋b)(p＋q)＝ap＋aq＋bp＋bq 的四项来源；能把 (x＋p)(x＋q) 合并成 x²＋(p＋q)x＋pq；不漏项、不错符号。</p>

  <h3>3 分钟开场</h3>
  <p>先算 (x＋2)(x＋3)。让学生猜 x²＋6，再把四块面积画出来：x²、3x、2x、6。问：3x 和 2x 去哪了？引出「四项写完再合并」。</p>

  <h3>板书提纲</h3>
  <ol>
    <li>每一项乘每一项，共四项。</li>
    <li>(x＋p)(x＋q)＝x²＋qx＋px＋pq。</li>
    <li>合并中间两项：qx＋px＝(p＋q)x。</li>
    <li>符号跟着项走，常数项尤其要看负号。</li>
  </ol>

  <h3>易错点</h3>
  <ol>
    <li>只乘首尾，写成 x²＋pq。</li>
    <li>中间两项不合并或合并错。</li>
    <li>负号丢失，如 (x－2)(x＋4) 的常数项写成 8。</li>
    <li>把 (x＋2)(x＋3) 写成 x²＋6。</li>
  </ol>

  <h3>与中考的衔接</h3>
  <p>长春卷常在化简求值、二次方程背景中用到多项式乘法。2025 年第 7 题考同类项，说明「项」的意识是后续合并的前提。</p>

  <h3>课后 1 题</h3>
  <p>计算 (2x－1)(x＋3)。答：＝2x²＋6x－x－3＝2x²＋5x－3。</p>

  <h3>离线使用</h3>
  <p>本页单文件，无网络请求；手机竖屏可用，投影模式在右上角，按 T 开教师模式。</p>
"""

SCRIPT = GEO_JS + ALG_JS + r"""
(function () {
  "use strict";
  var $ = C6.$;
  var s1Svg = $("rectStage");
  if (!s1Svg) return;

  var U = 40, X0 = 160, Y0 = 320;
  var s1P = 2, s1Q = 3;
  var s1R1 = C6.svg("rect", { fill: "rgba(163,84,31,.16)", stroke: "#a3541f", "stroke-width": 1.4 }, s1Svg);
  var s1R2 = C6.svg("rect", { fill: "rgba(47,111,143,.13)", stroke: "#2f6f8f", "stroke-width": 1.4 }, s1Svg);
  var s1R3 = C6.svg("rect", { fill: "rgba(185,134,60,.14)", stroke: "#b9863c", "stroke-width": 1.4 }, s1Svg);
  var s1R4 = C6.svg("rect", { fill: "rgba(79,107,58,.14)", stroke: "#4f6b3a", "stroke-width": 1.4 }, s1Svg);
  var s1L1 = G.txt(s1Svg, [0, 0], "x²", { "font-size": 18, "font-weight": 600, fill: "#83401a" });
  var s1L2 = G.txt(s1Svg, [0, 0], "", { "font-size": 17, "font-weight": 600, fill: "#2f6f8f" });
  var s1L3 = G.txt(s1Svg, [0, 0], "", { "font-size": 17, "font-weight": 600, fill: "#b9863c" });
  var s1L4 = G.txt(s1Svg, [0, 0], "", { "font-size": 17, "font-weight": 600, fill: "#4f6b3a" });
  var s1WH = G.txt(s1Svg, [0, 0], "", { "font-size": 13, fill: "#96886f" });
  var s1HH = G.txt(s1Svg, [0, 0], "", { "font-size": 13, fill: "#96886f" });
  var s1HitQ = G.circle(s1Svg, [X0 + 4 * U, Y0], 16, { fill: "transparent", "data-snap": "40" });
  var s1HitP = G.circle(s1Svg, [X0, Y0 - 5 * U], 16, { fill: "transparent", "data-snap": "40" });
  var s1RingQ = G.circle(s1Svg, [X0 + 4 * U, Y0], 9, { fill: "#fffdf8", stroke: "#a3541f", "stroke-width": 2 });
  var s1RingP = G.circle(s1Svg, [X0, Y0 - 5 * U], 9, { fill: "#fffdf8", stroke: "#a3541f", "stroke-width": 2 });

  function s1Draw() {
    var w = (1 + s1Q) * U, h = (1 + s1P) * U;
    var xr = X0 + w, yt = Y0 - h;
    s1R1.setAttribute("x", X0); s1R1.setAttribute("y", Y0 - U); s1R1.setAttribute("width", U); s1R1.setAttribute("height", U);
    s1R2.setAttribute("x", X0 + U); s1R2.setAttribute("y", Y0 - U); s1R2.setAttribute("width", s1Q * U); s1R2.setAttribute("height", U);
    s1R3.setAttribute("x", X0); s1R3.setAttribute("y", yt); s1R3.setAttribute("width", U); s1R3.setAttribute("height", s1P * U);
    s1R4.setAttribute("x", X0 + U); s1R4.setAttribute("y", yt); s1R4.setAttribute("width", s1Q * U); s1R4.setAttribute("height", s1P * U);
    s1L1.setAttribute("x", X0 + U / 2); s1L1.setAttribute("y", Y0 - U / 2 + 6);
    s1L2.textContent = s1Q + "x"; s1L2.setAttribute("x", X0 + U + s1Q * U / 2); s1L2.setAttribute("y", Y0 - U / 2 + 6);
    s1L3.textContent = s1P + "x"; s1L3.setAttribute("x", X0 + U / 2); s1L3.setAttribute("y", yt + s1P * U / 2 + 6);
    s1L4.textContent = String(s1P * s1Q); s1L4.setAttribute("x", X0 + U + s1Q * U / 2); s1L4.setAttribute("y", yt + s1P * U / 2 + 6);
    s1WH.textContent = "x＋" + s1Q; s1WH.setAttribute("x", X0 + w / 2); s1WH.setAttribute("y", Y0 + 26);
    s1HH.textContent = "x＋" + s1P; s1HH.setAttribute("x", X0 - 14); s1HH.setAttribute("y", yt + h / 2);
    s1HitQ.setAttribute("cx", xr); s1HitQ.setAttribute("cy", Y0);
    s1HitP.setAttribute("cx", X0); s1HitP.setAttribute("cy", yt);
    s1RingQ.setAttribute("cx", xr); s1RingQ.setAttribute("cy", Y0);
    s1RingP.setAttribute("cx", X0); s1RingP.setAttribute("cy", yt);
    $("rectReadout").innerHTML = "<b>(x＋" + s1P + ")(x＋" + s1Q + ")＝x²＋" + (s1P + s1Q) + "x＋" + (s1P * s1Q) + "</b>：" +
      "四块是 x²、" + s1Q + "x、" + s1P + "x、" + (s1P * s1Q) + "；中间 " + s1Q + "x＋" + s1P + "x＝" + (s1P + s1Q) + "x。";
  }
  var s1Chain = G.chain({
    root: $("rectChain"),
    steps: [
      { expr: "(x＋p)(x＋q) ＝ x² ＋ qx ＋ px ＋ pq", basis: "依据：每一项乘每一项，共四块面积" },
      { expr: "＝ x² ＋ (p＋q)x ＋ pq", basis: "依据：合并同类项 qx＋px＝(p＋q)x" },
      { expr: "＝ x²＋(p＋q)x＋pq", basis: "依据：数形对照，四块面积相加" }
    ]
  });
  G.drag(s1Svg, s1HitQ, function (p) {
    var x = C6.clamp(p.x, X0 + 2 * U, X0 + 5 * U);
    x = G.snap(x, U, 0);
    s1Q = Math.round((x - X0) / U) - 1;
    s1Draw();
    s1Chain.go(2);
  });
  G.drag(s1Svg, s1HitP, function (p) {
    var y = C6.clamp(p.y, Y0 - 5 * U, Y0 - 2 * U);
    y = G.snap(y, U, 0);
    s1P = Math.round((Y0 - y) / U) - 1;
    s1Draw();
    s1Chain.go(2);
  });
  s1Draw();
})();
"""

MIS = mis_block([
    ("漏掉中间两项", "(x＋2)(x＋3)＝<b>x²＋5x＋6</b>，不是 x²＋6；3x 与 2x 要合并。"),
    ("只乘首尾", "(a＋b)(c＋d)＝<b>ac＋ad＋bc＋bd</b>，不是 ac＋bd；每一项都要乘每一项。"),
    ("负号丢失", "(x－2)(x＋4) 的常数项是 (－2)×4＝<b>－8</b>，符号要带着走。"),
    ("合并错", "3x＋2x＝<b>5x</b>，不是 6x；系数相加，字母不变。"),
])

SECTIONS = SECTIONS.replace("__MIS__", MIS).replace("__QUIZ__", quiz_block(_QUIZ))
