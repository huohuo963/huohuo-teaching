# -*- coding: utf-8 -*-
"""19.1.1 二次根式的概念与有意义条件（拖 x 撞边界）"""

from geo import GEO_CSS, GEO_JS, ALG_CSS, ALG_JS
from _base import quiz_block, mis_block
from _frac import FRAC_CSS, FRAC_JS
from _rad import RAD_CSS, RAD_JS

TITLE = "二次根式的概念"
SUBTITLE = "形如 √a（a≥0）的式子叫二次根式；根号在分母上时，被开方数只能大于 0。"

GOAL = "拖数轴上的 x，让 √(x－2) 从「无意义」走到「有意义」；再让根号落进分母，撞出 x＞1 的边界。对应课本 p2–3。"

EXTRA_CSS = GEO_CSS + ALG_CSS + FRAC_CSS + RAD_CSS + r"""
  .tinynote { margin-top: 8px; font-size: 12.5px; color: var(--ink3); }
  .tinynote b { color: var(--brand); }
"""

_QUIZ = [
    {
        "stem": "下列式子中，一定是二次根式的是（　）",
        "opts": [("√(－3)", False), ("√(x－1)", False), ("√5", True), ("√(x²－1)", False)],
        "fb": "二次根式要求被开方数非负。√5 的被开方数 5≥0；√(－3) 无意义；√(x－1)、√(x²－1) 只有字母取某些值时才有意义，不一定是二次根式。",
    },
    {
        "stem": "若 √(x－2) 在实数范围内有意义，则 x 满足（　）",
        "opts": [("x＞2", False), ("x≥2", True), ("x≤2", False), ("x＜2", False)],
        "fb": "被开方数 x－2≥0，所以 x≥2；x＝2 时 √0＝0，仍然有意义。",
    },
    {
        "stem": "若 1/√(x－1) 有意义，则 x 满足（　）",
        "opts": [("x≥1", False), ("x＞1", True), ("x≠1", False), ("x＜1", False)],
        "fb": "根号在分母上，既要 x－1≥0，又要分母 √(x－1)≠0，所以 x－1＞0，即 x＞1。",
    },
    {
        "stem": "当 x＝2 时，√(x－2) 的值是（　）",
        "opts": [("无意义", False), ("0", True), ("2", False), ("1", False)],
        "fb": "√(2－2)＝√0＝0。被开方数为 0 时，二次根式有意义，值为 0。",
    },
    {
        "stem": "下列说法正确的是（　）",
        "opts": [
            ("被开方数可以为负数", False),
            ("二次根式的值一定是正数", False),
            ("根号在分母上时，被开方数可以等于 0", False),
            ("√a 中 a≥0，且 √a≥0", True),
        ],
        "fb": "二次根式具有双重非负性：被开方数 a≥0，结果 √a≥0；根号在分母上时不能等于 0。",
    },
]

SECTIONS = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>根号里的数不能为负：√(x－2)</h2></div>
    <p class="sec-sub">拖数轴上的圆点改变 x。根号里的 x－2 一旦变成负数，这个式子在实数范围内就没有意义。</p>
    <div class="card">
      <div class="stage"><svg id="defStage" viewBox="0 0 680 360" role="img" aria-label="拖动 x 观察根号 x 减 2 是否有意义"></svg></div>
      <div class="readout" id="defReadout"></div>
      <div id="defBadge" class="stepbadge">先拖一拖</div>
      <p class="tinynote">圆点吸附到 <b>整数刻度</b>（0–8）。</p>
      <p class="note"><b>课本 p2：</b>一般地，形如 √a（a≥0）的式子叫作二次根式。被开方数必须非负。</p>
      <div id="defChain"></div>
    </div>
  </section>

  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>根号落进分母：1/√(x－1)</h2></div>
    <p class="sec-sub">这回根号在分母上。x＝1 时被开方数是 0，根号本身有意义，但分母变成 0，整个式子仍然无意义。</p>
    <div class="card">
      <div class="stage"><svg id="domStage" viewBox="0 0 680 360" role="img" aria-label="拖动 x 观察 1 除以根号 x 减 1 是否有意义"></svg></div>
      <div class="readout" id="domReadout"></div>
      <div id="domBadge" class="stepbadge">先拖一拖</div>
      <div id="domChain"></div>
    </div>
  </section>

  <section id="s03">
    <div class="sec-head"><span class="sec-no">03</span><h2>四个常见错误</h2></div>
    __MIS__
  </section>

  <section id="s04">
    <div class="sec-head"><span class="sec-no">04</span><h2>小结与中考连接</h2></div>
    <div class="conclusion">
      二次根式看两件事：<b>被开方数≥0</b>；<b>根号在分母上时被开方数＞0</b>。边界能不能取，先看位置再下结论。
      <p class="transfer"><b>最容易丢分：</b>把 x≥2 写成 x＞2；把分母中的根式也取等号；多个根式只解一个条件；忘记根号结果本身也非负。</p>
      <div class="exam">
        <b>长春真题回看：</b>长春卷常在选填里考「二次根式有意义」的取值范围，也会把它放进先化简再求值的代值步骤。2024 年长春第 10 题考二次根式加减，第一步就是保证每个根式有意义。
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
  <h2>教师模式 · 19.1.1 二次根式的概念</h2>
  <p>2024 人教版八下第十九章 19.1 第 1 课时（p2–3）。核对日期 2026-12-03。</p>

  <h3>本节目标</h3>
  <p>理解二次根式的定义；会求被开方数中字母的取值范围；知道根号在分母上时边界从「≥」变成「＞」。</p>

  <h3>3 分钟开场</h3>
  <p>先写 √9、√0、√(－4)，问：哪些能算？为什么负数不行？引出被开方数非负。再写 1/√(x－1)，问：x＝1 行不行？把「根号有意义」与「分母不为 0」叠在一起。</p>

  <h3>板书提纲</h3>
  <ol>
    <li>二次根式：√a，a≥0。</li>
    <li>双重非负性：a≥0，√a≥0。</li>
    <li>根号在分母：被开方数＞0。</li>
    <li>多个条件同时成立，取交集。</li>
  </ol>

  <h3>易错点</h3>
  <ol>
    <li>把 x≥2 写成 x＞2，漏掉等于 2 时 √0＝0 仍然有意义。</li>
    <li>根号在分母上还取等号，忽略分母不能为 0。</li>
    <li>多个二次根式只解其中一个条件。</li>
    <li>认为二次根式的值一定是正数，忘记可以是 0。</li>
  </ol>

  <h3>与中考的衔接</h3>
  <p>长春卷的选填常考二次根式有意义的取值范围；先化简再求值的题，也要先保证代进去的每个根式有意义。</p>

  <h3>课后 1 题</h3>
  <p>当 x 为何值时，√(x＋3)＋1/√(5－x) 有意义？答：x＋3≥0 且 5－x＞0，所以 －3≤x＜5。</p>

  <h3>离线使用</h3>
  <p>本页单文件，无网络请求；手机竖屏可用，投影模式在右上角，按 T 开教师模式。</p>
"""

SCRIPT = GEO_JS + ALG_JS + FRAC_JS + RAD_JS + r"""
(function () {
  "use strict";
  var $ = C6.$;
  var U = 64, X0 = 128, Y = 256;

  function lineBase(svg) {
    C6.svg("line", { x1: 100, y1: Y, x2: 656, y2: Y, stroke: "#96886f", "stroke-width": 1.6 }, svg);
    for (var i = 0; i <= 8; i++) {
      G.line(svg, [X0 + i * U, Y - 8], [X0 + i * U, Y + 8], { stroke: "#96886f", "stroke-width": 1.4 });
      G.txt(svg, [X0 + i * U, Y + 30], String(i), { "font-size": 14, fill: "#5f5443" });
    }
  }

  /* ---------- 屏 1：√(x-2) ---------- */
  var defSvg = $("defStage");
  lineBase(defSvg);
  G.line(defSvg, [X0 + 2 * U, Y - 110], [X0 + 2 * U, Y + 16], { stroke: "#4f6b3a", "stroke-width": 1.4, "stroke-dasharray": "5 5" });
  G.txt(defSvg, [X0 + 2 * U, Y + 54], "x=2 开始有意义", { "font-size": 12.5, fill: "#4f6b3a" });
  G.txt(defSvg, [340, 62], "√(x－2)", { "font-size": 36, "font-weight": 600 });
  var defHit = G.circle(defSvg, [X0, Y], 18, { fill: "transparent", "data-snap": "64" });
  var defRing = G.circle(defSvg, [X0, Y], 9, { fill: "#fffdf8", stroke: "#a3541f", "stroke-width": 2 });
  var defX = 0;
  var defChain = G.chain({
    root: $("defChain"),
    steps: [
      { expr: "√a 是二次根式，要求 a≥0", basis: "依据：二次根式的定义" },
      { expr: "x－2≥0，得 x≥2", basis: "依据：被开方数非负" },
      { expr: "x＝2 时 √0＝0，仍然有意义", basis: "依据：0 是非负数" }
    ]
  });

  function defDraw() {
    var n = defX - 2, badge = $("defBadge");
    defHit.setAttribute("cx", X0 + defX * U);
    defRing.setAttribute("cx", X0 + defX * U);
    if (n < 0) {
      $("defReadout").className = "readout is-bad";
      $("defReadout").innerHTML = "<b>x＝" + defX + "</b>：x－2＝" + n + "＜0，√(" + n + ") 在实数范围内无意义";
      badge.className = "stepbadge is-bad";
      badge.textContent = "无意义：被开方数为负";
    } else {
      $("defReadout").className = "readout";
      $("defReadout").innerHTML = "<b>x＝" + defX + "</b>：x－2＝" + n + "≥0，√" + n + " 有意义" + (n === 4 ? "，值为 2" : (n === 1 ? "，值为 1" : (n === 0 ? "，值为 0" : "")));
      badge.className = "stepbadge is-ok";
      badge.textContent = n === 0 ? "有意义：√0＝0" : "有意义";
    }
  }
  G.drag(defSvg, defHit, function (p) {
    var x = C6.clamp(p.x, X0, X0 + 8 * U);
    x = G.snap(x, U, X0);
    defX = Math.round((x - X0) / U);
    defDraw();
  });
  defDraw();

  /* ---------- 屏 2：1/√(x-1) ---------- */
  var domSvg = $("domStage");
  lineBase(domSvg);
  G.line(domSvg, [X0 + U, Y - 110], [X0 + U, Y + 16], { stroke: "#a33b24", "stroke-width": 1.4, "stroke-dasharray": "5 5" });
  G.txt(domSvg, [X0 + U, Y + 54], "x=1 分母为 0", { "font-size": 12.5, fill: "#a33b24" });
  G.txt(domSvg, [340, 62], "1 / √(x－1)", { "font-size": 36, "font-weight": 600 });
  var domHit = G.circle(domSvg, [X0, Y], 18, { fill: "transparent", "data-snap": "64" });
  var domRing = G.circle(domSvg, [X0, Y], 9, { fill: "#fffdf8", stroke: "#a3541f", "stroke-width": 2 });
  var domX = 0;
  var domChain = G.chain({
    root: $("domChain"),
    steps: [
      { expr: "根号在分母上：既要 x－1≥0，又要分母≠0", basis: "依据：分式有意义的条件" },
      { expr: "所以 x－1＞0，得 x＞1", basis: "依据：被开方数必须为正" },
      { expr: "x＝1 时 1/√0 无意义，不能取等号", basis: "依据：分母不能为 0" }
    ]
  });

  function domDraw() {
    var n = domX - 1, badge = $("domBadge");
    domHit.setAttribute("cx", X0 + domX * U);
    domRing.setAttribute("cx", X0 + domX * U);
    if (n <= 0) {
      $("domReadout").className = "readout is-bad";
      $("domReadout").innerHTML = "<b>x＝" + domX + "</b>：x－1＝" + n + (n < 0 ? "＜0，根号内为负" : "＝0，分母为 0") + "，1/√(x－1) 无意义";
      badge.className = "stepbadge is-bad";
      badge.textContent = n < 0 ? "无意义：根号内为负" : "无意义：分母为 0";
    } else {
      $("domReadout").className = "readout";
      $("domReadout").innerHTML = "<b>x＝" + domX + "</b>：x－1＝" + n + "＞0，1/√" + n + " 有意义";
      badge.className = "stepbadge is-ok";
      badge.textContent = "有意义：x＞1";
    }
  }
  G.drag(domSvg, domHit, function (p) {
    var x = C6.clamp(p.x, X0, X0 + 8 * U);
    x = G.snap(x, U, X0);
    domX = Math.round((x - X0) / U);
    domDraw();
  });
  domDraw();
})();
"""

MIS = mis_block([
    ("把 x≥2 写成 x＞2", "x＝2 时 √0＝0，仍然有意义；被开方数<b>可以等于 0</b>。"),
    ("分母中的根式取等号", "1/√(x－1) 中，x＝1 时根号是 0，分母为 0，必须写成 <b>x＞1</b>。"),
    ("多个根式只解一个", "√(x＋3)＋1/√(5－x) 要同时满足 x＋3≥0 与 5－x＞0，取<b>交集</b>。"),
    ("认为二次根式一定是正数", "√a≥0，<b>可以是 0</b>；只有 a＞0 时结果才为正。"),
])

SECTIONS = SECTIONS.replace("__MIS__", MIS).replace("__QUIZ__", quiz_block(_QUIZ))
