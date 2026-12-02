# -*- coding: utf-8 -*-
"""16.3.2 完全平方公式（一屏四块面积 + 撞错）"""

from geo import GEO_CSS, GEO_JS, ALG_CSS, ALG_JS
from _base import quiz_block, mis_block

TITLE = "完全平方公式"
SUBTITLE = "(a＋b)² 是四块面积：a²、ab、ab、b²；合并两个 ab 得 a²＋2ab＋b²。"

GOAL = "拖两条分界线改变 a、b，四块面积同步变化；重点看见中间的 2ab 从哪里来。手柄吸附整数格点，对应课本 p114–118。"

EXTRA_CSS = GEO_CSS + ALG_CSS + r"""
  .sq-ctl { display: grid; grid-template-columns: 1fr 1fr; gap: 10px; margin-top: 10px; }
  .sq-ctl .cell { padding: 10px 12px; border: 1px solid var(--line); border-radius: 9px; background: #fff; }
  .sq-ctl label { display: block; font-size: 12.5px; color: var(--ink2); margin-bottom: 4px; }
  .sq-ctl input[type="range"] { width: 100%; accent-color: var(--brand); height: 30px; }
  .sq-ctl b { font-family: var(--serif); font-size: 18px; color: var(--brand-deep); }
  @media (max-width: 760px) { .sq-ctl { grid-template-columns: 1fr; } }
"""

_QUIZ = [
    {
        "stem": "计算 (x＋3)² 的结果是（　）",
        "opts": [("x²＋9", False), ("x²＋6x＋9", True), ("x²＋3x＋9", False), ("x²＋6x＋3", False)],
        "fb": "完全平方：x²＋2·x·3＋3²＝x²＋6x＋9。中间的 2ab 不能漏。",
    },
    {
        "stem": "计算 (2a－1)² 的结果是（　）",
        "opts": [("4a²－4a＋1", True), ("4a²－1", False), ("2a²－4a＋1", False), ("4a²＋4a＋1", False)],
        "fb": "(2a)²－2·2a·1＋1²＝4a²－4a＋1。系数 2 也要平方。",
    },
    {
        "stem": "下列计算正确的是（　）",
        "opts": [
            ("(a＋b)²＝a²＋b²", False),
            ("(a＋b)²＝a²＋2ab＋b²", True),
            ("(a－b)²＝a²－b²", False),
            ("(a－b)²＝a²－2ab－b²", False),
        ],
        "fb": "两数和（差）的平方，等于平方和加（减）积的 2 倍。末项 b² 永远是加号。",
    },
    {
        "stem": "计算 (x－5)² 的结果是（　）",
        "opts": [("x²－10x＋25", True), ("x²－25", False), ("x²－10x－25", False), ("x²＋10x＋25", False)],
        "fb": "x²－2·x·5＋5²＝x²－10x＋25。中间项是减，末项是加。",
    },
    {
        "stem": "若 (x＋3)²＝x²＋kx＋9，则 k 的值是（　）",
        "opts": [("3", False), ("6", True), ("9", False), ("12", False)],
        "fb": "(x＋3)²＝x²＋6x＋9，所以 k＝6。中间项系数是 2×3。",
    },
]

SECTIONS = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>四块面积：(a＋b)²</h2></div>
    <p class="sec-sub">底边两个手柄分别改 a、b。四块面积是 a²、ab、ab、b²，中间两个 ab 合起来就是 2ab。</p>
    <div class="card">
      <div class="stage"><svg id="sqStage" viewBox="0 0 680 400" role="img" aria-label="完全平方公式的四块面积"></svg></div>
      <div class="sq-ctl">
        <div class="cell">
          <label>a：<b id="sqAVal">3</b></label>
          <input type="range" id="sqARange" min="1" max="5" step="1" value="3">
        </div>
        <div class="cell">
          <label>b：<b id="sqBVal">2</b></label>
          <input type="range" id="sqBRange" min="1" max="5" step="1" value="2">
        </div>
      </div>
      <div class="readout" id="sqReadout"></div>
      <p class="note"><b>课本 p114：</b>两数和的平方，等于它们的平方和加它们的积的 2 倍：(a＋b)²＝a²＋2ab＋b²；两数差的平方：(a－b)²＝a²－2ab＋b²。</p>
      <div id="sqChain"></div>
    </div>
  </section>

  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>撞错：(a＋b)² 等于 a²＋b² 吗？</h2></div>
    <p class="sec-sub">看四块面积：如果只写 a²＋b²，中间的 2ab 就丢了。</p>
    <div class="card">
      <div class="pick" data-pick>
        <span class="qline">(a＋b)²＝a²＋b² 对吗？</span>
        <button type="button" data-ok="0">对</button>
        <button type="button" data-ok="1">不对</button>
        <div class="pick__fb" data-fb="还漏了两块 ab，合起来是 2ab。正确结果是 a²＋2ab＋b²。"></div>
      </div>
      <div class="pick" data-pick>
        <span class="qline">(a－b)² 的中间项是（　）</span>
        <button type="button" data-ok="0">＋2ab</button>
        <button type="button" data-ok="1">－2ab</button>
        <div class="pick__fb" data-fb="两数差的平方，中间项是减 2ab，末项 b² 仍然是加。"></div>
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
      完全平方公式：<b>(a＋b)²＝a²＋2ab＋b²</b>，<b>(a－b)²＝a²－2ab＋b²</b>。口诀：首平方、尾平方，积的 2 倍放中央。
      <p class="transfer"><b>最容易丢分：</b>漏掉 2ab；中间项符号写反；系数不平方；把 (a－b)² 的末项写成减 b²。</p>
      <div class="exam">
        <b>长春真题回看：</b>2024、2025 年第 9 题直接考平方差分解；完全平方多出现在配方、二次方程与化简求值里，第一步仍是把 2ab 写对。把四块面积记住，比背字母更稳。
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
  <h2>教师模式 · 16.3.2 完全平方公式</h2>
  <p>2024 人教版八上第十六章 16.3.2（p114–118）。核对日期 2026-12-02。</p>

  <h3>本节目标</h3>
  <p>理解 (a±b)²＝a²±2ab＋b² 的几何来源；能正用、逆用；能处理系数与符号。</p>

  <h3>3 分钟开场</h3>
  <p>先算 (a＋b)²，让学生猜 a²＋b²。画一个边长为 a＋b 的正方形，切成四块：a²、ab、ab、b²。问：两块 ab 去哪了？引出 2ab。</p>

  <h3>板书提纲</h3>
  <ol>
    <li>(a＋b)²＝(a＋b)(a＋b)＝a²＋ab＋ab＋b²。</li>
    <li>合并：a²＋2ab＋b²。</li>
    <li>差的平方：中间项变减，末项仍加。</li>
    <li>口诀：首平方、尾平方，积的 2 倍放中央。</li>
  </ol>

  <h3>易错点</h3>
  <ol>
    <li>漏 2ab，写成 a²＋b²。</li>
    <li>(a－b)² 写成 a²－b²。</li>
    <li>中间项只写 ab，漏系数 2。</li>
    <li>系数不平方：(2a＋1)² 写成 2a²＋…。</li>
  </ol>

  <h3>与中考的衔接</h3>
  <p>长春卷直接考因式分解的两道题是平方差；完全平方更多出现在配方与二次方程。四块面积图能帮助学生记住 2ab，减少死记硬背的符号错误。</p>

  <h3>课后 1 题</h3>
  <p>计算 (3x－2y)²。答：＝9x²－12xy＋4y²。首项、尾项分别平方，中间项 2×3x×2y＝12xy 取负。</p>

  <h3>离线使用</h3>
  <p>本页单文件，无网络请求；手机竖屏可用，投影模式在右上角，按 T 开教师模式。</p>
"""

SCRIPT = GEO_JS + ALG_JS + r"""
(function () {
  "use strict";
  var $ = C6.$;
  var s1Svg = $("sqStage");
  if (!s1Svg) return;

  var U = 28, X0 = 112, Y0 = 308;
  var s1A = 3, s1B = 2;
  var s1R1 = C6.svg("rect", { fill: "rgba(163,84,31,.16)", stroke: "#a3541f", "stroke-width": 1.4 }, s1Svg);
  var s1R2 = C6.svg("rect", { fill: "rgba(47,111,143,.13)", stroke: "#2f6f8f", "stroke-width": 1.4 }, s1Svg);
  var s1R3 = C6.svg("rect", { fill: "rgba(185,134,60,.14)", stroke: "#b9863c", "stroke-width": 1.4 }, s1Svg);
  var s1R4 = C6.svg("rect", { fill: "rgba(79,107,58,.14)", stroke: "#4f6b3a", "stroke-width": 1.4 }, s1Svg);
  var s1L1 = G.txt(s1Svg, [0, 0], "a²", { "font-size": 18, "font-weight": 600, fill: "#83401a" });
  var s1L2 = G.txt(s1Svg, [0, 0], "ab", { "font-size": 17, "font-weight": 600, fill: "#2f6f8f" });
  var s1L3 = G.txt(s1Svg, [0, 0], "ab", { "font-size": 17, "font-weight": 600, fill: "#b9863c" });
  var s1L4 = G.txt(s1Svg, [0, 0], "b²", { "font-size": 17, "font-weight": 600, fill: "#4f6b3a" });
  var s1WB = G.txt(s1Svg, [0, 0], "", { "font-size": 13, fill: "#96886f" });
  var s1HB = G.txt(s1Svg, [0, 0], "", { "font-size": 13, fill: "#96886f" });
  var s1HitA = G.circle(s1Svg, [X0 + 3 * U, Y0], 16, { fill: "transparent", "data-snap": "28" });
  var s1HitB = G.circle(s1Svg, [X0, Y0 - 3 * U], 16, { fill: "transparent", "data-snap": "28" });
  var s1RingA = G.circle(s1Svg, [X0 + 3 * U, Y0], 9, { fill: "#fffdf8", stroke: "#a3541f", "stroke-width": 2 });
  var s1RingB = G.circle(s1Svg, [X0, Y0 - 3 * U], 9, { fill: "#fffdf8", stroke: "#a3541f", "stroke-width": 2 });

  function s1Draw() {
    var aw = s1A * U, bw = s1B * U, tot = aw + bw;
    var xr = X0 + aw, yt = Y0 - tot;
    s1R1.setAttribute("x", X0); s1R1.setAttribute("y", Y0 - aw); s1R1.setAttribute("width", aw); s1R1.setAttribute("height", aw);
    s1R2.setAttribute("x", xr); s1R2.setAttribute("y", Y0 - aw); s1R2.setAttribute("width", bw); s1R2.setAttribute("height", aw);
    s1R3.setAttribute("x", X0); s1R3.setAttribute("y", yt); s1R3.setAttribute("width", aw); s1R3.setAttribute("height", bw);
    s1R4.setAttribute("x", xr); s1R4.setAttribute("y", yt); s1R4.setAttribute("width", bw); s1R4.setAttribute("height", bw);
    s1L1.setAttribute("x", X0 + aw / 2); s1L1.setAttribute("y", Y0 - aw / 2 + 6);
    s1L2.setAttribute("x", xr + bw / 2); s1L2.setAttribute("y", Y0 - aw / 2 + 6);
    s1L3.setAttribute("x", X0 + aw / 2); s1L3.setAttribute("y", yt + bw / 2 + 6);
    s1L4.setAttribute("x", xr + bw / 2); s1L4.setAttribute("y", yt + bw / 2 + 6);
    s1WB.textContent = "a＋b"; s1WB.setAttribute("x", X0 + tot / 2); s1WB.setAttribute("y", Y0 + 26);
    s1HB.textContent = "a＋b"; s1HB.setAttribute("x", X0 - 14); s1HB.setAttribute("y", Y0 - tot / 2);
    s1HitA.setAttribute("cx", xr); s1HitA.setAttribute("cy", Y0);
    s1HitB.setAttribute("cx", X0); s1HitB.setAttribute("cy", Y0 - aw);
    s1RingA.setAttribute("cx", xr); s1RingA.setAttribute("cy", Y0);
    s1RingB.setAttribute("cx", X0); s1RingB.setAttribute("cy", Y0 - aw);
    $("sqAVal").textContent = s1A;
    $("sqBVal").textContent = s1B;
    $("sqReadout").innerHTML = "<b>(a＋b)²＝a²＋2ab＋b²</b>：a²＝" + (s1A * s1A) + "，两个 ab 合起来 2×" + (s1A * s1B) +
      "＝" + (2 * s1A * s1B) + "，b²＝" + (s1B * s1B) + "，总面积 " + (tot / U) + "²＝" + (tot / U) * (tot / U) + "。四块相加正好相等。";
  }
  var s1Chain = G.chain({
    root: $("sqChain"),
    steps: [
      { expr: "(a＋b)² ＝ (a＋b)(a＋b)", basis: "依据：乘方的意义" },
      { expr: "＝ a² ＋ ab ＋ ab ＋ b²", basis: "依据：每一项乘每一项，四块面积" },
      { expr: "＝ a²＋2ab＋b²", basis: "依据：合并两个 ab，得到积的 2 倍" }
    ]
  });
  G.drag(s1Svg, s1HitA, function (p) {
    var x = C6.clamp(p.x, X0 + U, X0 + 5 * U);
    x = G.snap(x, U, 0);
    s1A = Math.round((x - X0) / U);
    s1Draw();
    s1Chain.go(2);
  });
  G.drag(s1Svg, s1HitB, function (p) {
    var y = C6.clamp(p.y, Y0 - 5 * U, Y0 - U);
    y = G.snap(y, U, 0);
    s1B = Math.round((Y0 - y) / U);
    s1Draw();
    s1Chain.go(2);
  });
  $("sqARange").addEventListener("input", function () { s1A = parseInt(this.value, 10); s1Draw(); });
  $("sqBRange").addEventListener("input", function () { s1B = parseInt(this.value, 10); s1Draw(); });
  s1Draw();
})();
"""

MIS = mis_block([
    ("漏掉 2ab", "(a＋b)²＝<b>a²＋2ab＋b²</b>，不是 a²＋b²；中间两块 ab 不能丢。"),
    ("中间项只写 ab", "两块 ab 合起来是 <b>2ab</b>，系数 2 要写出来。"),
    ("差的平方末项写负", "(a－b)²＝a²－2ab<b>＋</b>b²，末项 b² 永远是加。"),
    ("系数不平方", "(2a＋1)²＝<b>4a²</b>＋4a＋1，(2a)² 是 4a² 不是 2a²。"),
])

SECTIONS = SECTIONS.replace("__MIS__", MIS).replace("__QUIZ__", quiz_block(_QUIZ))
