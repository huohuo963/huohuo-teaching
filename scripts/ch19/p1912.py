# -*- coding: utf-8 -*-
"""19.1.2 二次根式的性质（面积模型与 √(a²)=|a|）"""

from geo import GEO_CSS, GEO_JS, ALG_CSS, ALG_JS
from _base import quiz_block, mis_block
from _frac import FRAC_CSS, FRAC_JS
from _rad import RAD_CSS, RAD_JS

TITLE = "二次根式的性质"
SUBTITLE = "√(a²) 等于 a 的绝对值，不等于 a；(√a)² 则要求 a≥0。一个管平方，一个管前提。"

GOAL = "拖滑杆让 a 从负数走到正数，看正方形边长始终是 |a|；再对比 (√a)² 与 √(a²) 的定义域和结果。对应课本 p4–6。"

EXTRA_CSS = GEO_CSS + ALG_CSS + FRAC_CSS + RAD_CSS + r"""
  .tinynote { margin-top: 8px; font-size: 12.5px; color: var(--ink3); }
  .tinynote b { color: var(--brand); }
"""

_QUIZ = [
    {
        "stem": "√((－3)²) 的值是（　）",
        "opts": [("－3", False), ("3", True), ("9", False), ("－9", False)],
        "fb": "√((－3)²)＝√9＝3；算术平方根的结果非负，不能写成 －3。",
    },
    {
        "stem": "当 a 为任意实数时，√(a²) 等于（　）",
        "opts": [("a", False), ("－a", False), ("|a|", True), ("a²", False)],
        "fb": "一个数的平方的算术平方根等于这个数的绝对值：√(a²)＝|a|。",
    },
    {
        "stem": "若 (√a)²＝5，则 a 等于（　）",
        "opts": [("5", True), ("－5", False), ("25", False), ("±5", False)],
        "fb": "(√a)²＝a，且 a≥0，所以 a＝5。",
    },
    {
        "stem": "当 a＜0 时，√(a²) 化简为（　）",
        "opts": [("a", False), ("－a", True), ("0", False), ("无意义", False)],
        "fb": "a＜0 时 |a|＝－a，所以 √(a²)＝|a|＝－a。",
    },
    {
        "stem": "下列说法正确的是（　）",
        "opts": [
            ("(√a)² 对任意实数 a 都有意义", False),
            ("√(a²) 对任意实数 a 都有意义", True),
            ("√(a²)＝a 对任意实数 a 都成立", False),
            ("(√a)²＝|a| 对任意实数 a 都成立", False),
        ],
        "fb": "√(a²) 对任意实数都有意义，结果等于 |a|；(√a)² 要求 a≥0，结果等于 a。",
    },
]

SECTIONS = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>面积模型：边长是 |a|，不是 a</h2></div>
    <p class="sec-sub">拖滑杆改变 a。正方形的面积是 a²，边长就是 √(a²)。a 取负数时，边长仍然是正的。</p>
    <div class="card">
      <div class="stage"><svg id="areaStage" viewBox="0 0 680 380" role="img" aria-label="正方形面积 a 平方与边长 a 的绝对值"></svg></div>
      <div class="slider-row">
        <label for="areaA">a 的值</label>
        <input id="areaA" type="range" min="-5" max="5" step="1" value="-3">
        <span class="slider-val" id="areaAVal">a＝−3</span>
      </div>
      <div class="readout" id="areaReadout"></div>
      <p class="tinynote">滑杆只取 <b>整数</b>；a＝0 时正方形缩成一个点。</p>
      <p class="note"><b>课本 p4：</b>√(a²)＝|a|＝a（a≥0），或 －a（a＜0）。</p>
      <div id="areaChain"></div>
    </div>
  </section>

  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>对比：(√a)² 与 √(a²)</h2></div>
    <p class="sec-sub">同样的 a，左边不一定有意义，右边总有意义。拖滑杆，把负数代进去看看。</p>
    <div class="card">
      <div class="compare">
        <div class="panel">
          <h3>(√a)²</h3>
          <div class="big" id="cmpLeft">—</div>
          <p class="sub">先开方，再平方</p>
        </div>
        <div class="panel">
          <h3>√(a²)</h3>
          <div class="big" id="cmpRight">—</div>
          <p class="sub">先平方，再开方</p>
        </div>
      </div>
      <div class="slider-row">
        <label for="cmpA">a 的值</label>
        <input id="cmpA" type="range" min="-5" max="5" step="1" value="-3">
        <span class="slider-val" id="cmpAVal">a＝−3</span>
      </div>
      <div class="readout" id="cmpReadout"></div>
      <div id="cmpChain"></div>
    </div>
  </section>

  <section id="s03">
    <div class="sec-head"><span class="sec-no">03</span><h2>四个常见错误</h2></div>
    __MIS__
  </section>

  <section id="s04">
    <div class="sec-head"><span class="sec-no">04</span><h2>小结与中考连接</h2></div>
    <div class="conclusion">
      一句话：<b>√(a²)＝|a|</b>，先看 a 的正负；<b>(√a)²＝a</b>，但前提是 a≥0。两个式子长得像，含义不同。
      <p class="transfer"><b>最容易丢分：</b>√((－3)²) 写成 －3；√(a²) 直接写 a；忽略 (√a)² 的 a≥0；把 |a| 与 a 混为一谈。</p>
      <div class="exam">
        <b>长春真题回看：</b>长春卷常在化简求值里让二次根式与绝对值一起出现。2024 年长春第 10 题先化简再合并，符号判断错就会在最后一步丢分。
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
  <h2>教师模式 · 19.1.2 二次根式的性质</h2>
  <p>2024 人教版八下第十九章 19.1 第 2 课时（p4–6）。核对日期 2026-12-03。</p>

  <h3>本节目标</h3>
  <p>理解 (√a)²＝a（a≥0）与 √(a²)＝|a|；会用绝对值化简含字母的二次根式；知道两个式子的前提不同。</p>

  <h3>3 分钟开场</h3>
  <p>先算 √(3²)、√((－3)²)，问：结果一样吗？为什么不能写 －3？再画一个面积为 9 的正方形，边长只能是 3，不可能是 －3。</p>

  <h3>板书提纲</h3>
  <ol>
    <li>(√a)²＝a，a≥0。</li>
    <li>√(a²)＝|a|＝a（a≥0），－a（a＜0）。</li>
    <li>先平方再开方，结果非负；先开方再平方，要求 a≥0。</li>
    <li>含字母化简，先判断字母范围，再去绝对值。</li>
  </ol>

  <h3>易错点</h3>
  <ol>
    <li>√((－3)²)＝－3。</li>
    <li>√(a²) 直接写 a，不判断 a 的正负。</li>
    <li>忽略 (√a)² 中 a≥0 的前提。</li>
    <li>把 |a| 与 a 混为一谈，导致符号错。</li>
  </ol>

  <h3>与中考的衔接</h3>
  <p>长春卷的化简求值常把二次根式与绝对值放在一起；2024 年长春第 10 题的二次根式加减，也要先化成最简再合并。</p>

  <h3>课后 1 题</h3>
  <p>化简 √((x－3)²)。答：＝|x－3|；当 x≥3 时等于 x－3，当 x＜3 时等于 3－x。</p>

  <h3>离线使用</h3>
  <p>本页单文件，无网络请求；手机竖屏可用，投影模式在右上角，按 T 开教师模式。</p>
"""

SCRIPT = GEO_JS + ALG_JS + FRAC_JS + RAD_JS + r"""
(function () {
  "use strict";
  var $ = C6.$;

  /* ---------- 屏 1：面积模型 ---------- */
  var areaSvg = $("areaStage");
  var scale = 26, baseX = 200, baseY = 320;
  C6.svg("line", { x1: baseX, y1: baseY, x2: baseX + 5 * scale + 30, y2: baseY, stroke: "#96886f", "stroke-width": 1.5 }, areaSvg);
  C6.svg("line", { x1: baseX, y1: baseY, x2: baseX, y2: baseY - 5 * scale - 30, stroke: "#96886f", "stroke-width": 1.5 }, areaSvg);
  var areaRect = C6.svg("rect", { x: baseX, y: baseY, width: 0, height: 0, fill: "#f3dfc0", stroke: "#a3541f", "stroke-width": 2 }, areaSvg);
  var areaSide = G.txt(areaSvg, [baseX + 70, baseY - 70], "", { "font-size": 20, "font-weight": 600 });
  var areaArea = G.txt(areaSvg, [baseX + 70, baseY - 92], "", { "font-size": 16, fill: "#5f5443" });
  G.txt(areaSvg, [baseX - 16, baseY + 22], "0", { "font-size": 13, fill: "#96886f" });
  G.txt(areaSvg, [340, 40], "面积 a²，边长 √(a²)", { "font-size": 15, fill: "#96886f" });
  var areaA = $("areaA");
  var areaChain = G.chain({
    root: $("areaChain"),
    steps: [
      { expr: "正方形面积是 a²，边长是 √(a²)", basis: "依据：算术平方根表示非负边长" },
      { expr: "边长不能为负，所以 √(a²)≥0", basis: "依据：算术平方根的非负性" },
      { expr: "√(a²)＝|a|", basis: "依据：a≥0 时为 a，a＜0 时为 －a" }
    ]
  });
  function areaDraw() {
    var a = parseInt(areaA.value, 10);
    var s = Math.abs(a) * scale;
    areaRect.setAttribute("width", s);
    areaRect.setAttribute("height", s);
    areaRect.setAttribute("y", baseY - s);
    areaSide.setAttribute("x", baseX + s / 2 + 8);
    areaSide.setAttribute("y", baseY - s / 2 + 6);
    areaArea.setAttribute("x", baseX + s / 2 + 8);
    areaArea.setAttribute("y", baseY - s / 2 - 18);
    areaSide.textContent = s > 0 ? "边长 " + Math.abs(a) : "";
    areaArea.textContent = s > 0 ? "面积 " + (a * a) : "";
    $("areaAVal").textContent = "a＝" + String(a).replace("-", "−");
    $("areaReadout").innerHTML = "<b>a＝" + String(a).replace("-", "−") + "：√(a²)＝√" + (a * a) + "＝" + Math.abs(a) + "＝|" + String(a).replace("-", "−") + "|</b><small>边长取非负值，a 是负数时也要变成正数</small>";
  }
  areaA.addEventListener("input", areaDraw);
  areaDraw();

  /* ---------- 屏 2：(√a)² 与 √(a²) ---------- */
  var cmpA = $("cmpA");
  var cmpChain = G.chain({
    root: $("cmpChain"),
    steps: [
      { expr: "(√a)² 先开方，要求 a≥0", basis: "依据：负数没有算术平方根" },
      { expr: "√(a²) 先平方，对任意实数都有意义", basis: "依据：a²≥0" },
      { expr: "两者在 a≥0 时相等，都等于 a；a＜0 时左边无意义", basis: "依据：定义域不同" }
    ]
  });
  function cmpDraw() {
    var a = parseInt(cmpA.value, 10);
    var left = $("cmpLeft"), right = $("cmpRight");
    if (a < 0) {
      left.textContent = "无意义";
      left.className = "big is-bad";
      right.textContent = "√" + (a * a) + "＝" + Math.abs(a);
      right.className = "big";
      $("cmpReadout").className = "readout is-bad";
      $("cmpReadout").innerHTML = "<b>a＝" + String(a).replace("-", "−") + "</b>：√a 没有意义，所以 (√a)² 无意义；√(a²)＝|a|＝" + Math.abs(a);
    } else {
      left.textContent = "(" + "√" + a + ")²＝" + a;
      left.className = "big";
      right.textContent = "√" + (a * a) + "＝" + a;
      right.className = "big";
      $("cmpReadout").className = "readout";
      $("cmpReadout").innerHTML = "<b>a＝" + a + "</b>：a≥0 时 (√a)²＝a，√(a²)＝|a|＝a，两者相等";
    }
    $("cmpAVal").textContent = "a＝" + String(a).replace("-", "−");
  }
  cmpA.addEventListener("input", cmpDraw);
  cmpDraw();
})();
"""

MIS = mis_block([
    ("√((－3)²) 写成 －3", "√9＝<b>3</b>，算术平方根的结果非负；－3 是平方根之一，但不是算术平方根。"),
    ("√(a²) 直接写 a", "√(a²)＝<b>|a|</b>；a 为负时结果是 －a，不是 a。"),
    ("忽略 (√a)² 的前提", "(√a)² 要求 <b>a≥0</b>；a＜0 时 √a 本身无意义。"),
    ("把 |a| 与 a 混为一谈", "a≥0 时 |a|＝a；a＜0 时 |a|＝－a。先判断范围，再去绝对值。"),
])

SECTIONS = SECTIONS.replace("__MIS__", MIS).replace("__QUIZ__", quiz_block(_QUIZ))
