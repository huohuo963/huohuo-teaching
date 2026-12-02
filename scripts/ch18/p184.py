# -*- coding: utf-8 -*-
"""18.4 整数指数幂（负指数翻转 + 指数相加）"""

from geo import GEO_CSS, GEO_JS, ALG_CSS, ALG_JS
from _base import quiz_block, mis_block
from _frac import FRAC_CSS, FRAC_JS

TITLE = "整数指数幂"
SUBTITLE = "负指数不是「负的乘方」，而是把幂搬到分母：a^−n＝1/a^n。指数相加对负整数同样成立。"

GOAL = "拖指数手柄跨过分数线，看 a^−n 怎样变成 1/a^n；再用滑杆调 m、n，验证 2^m·2^n＝2^(m+n)。对应课本 p158–163。"

EXTRA_CSS = GEO_CSS + ALG_CSS + FRAC_CSS + r"""
  .powhint { margin-top: 8px; font-size: 12.5px; color: var(--ink3); }
  .powhint b { color: var(--brand); }
"""

_QUIZ = [
    {
        "stem": "2^−3 的值是（　）",
        "opts": [("1/8", True), ("－8", False), ("－6", False), ("1/6", False)],
        "fb": "2^−3＝1/2³＝1/8。负指数表示倒数，不是负数。",
    },
    {
        "stem": "当 a≠0 时，a^−n（n 为正整数）等于（　）",
        "opts": [("1/a^n", True), ("－a^n", False), ("a^n", False), ("－1/a^n", False)],
        "fb": "负整数指数幂的定义：a^−n＝1/a^n（a≠0，n 为正整数）。",
    },
    {
        "stem": "计算 2^−3·2^5 的结果是（　）",
        "opts": [("4", True), ("1/4", False), ("－4", False), ("2^−15", False)],
        "fb": "同底数幂相乘，指数相加：2^−3·2^5＝2^(−3＋5)＝2²＝4。",
    },
    {
        "stem": "3^0 的值是（　）",
        "opts": [("1", True), ("0", False), ("3", False), ("无意义", False)],
        "fb": "任何不等于 0 的数的 0 次幂都等于 1。",
    },
    {
        "stem": "下列计算正确的是（　）",
        "opts": [("2^−2＝1/4", True), ("2^−2＝－4", False), ("2^−2＝1/2", False), ("2^−2＝4", False)],
        "fb": "2^−2＝1/2²＝1/4。",
    },
]

SECTIONS = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>负指数翻转：a^−n＝1/a^n</h2></div>
    <p class="sec-sub">拖指数手柄跨过分数线：在分子上写负指数，搬到分母就变成正指数。它不是把结果变成负数。</p>
    <div class="card">
      <div class="stage"><svg id="negStage" viewBox="0 0 680 380" role="img" aria-label="拖动负指数跨过分数线变成正指数"></svg></div>
      <div class="choice-row">
        <button type="button" id="base2" class="is-ok">底数 2</button>
        <button type="button" id="base3">底数 3</button>
        <button type="button" id="base5">底数 5</button>
      </div>
      <div class="slider-row">
        <label for="negN">指数大小 n</label>
        <input id="negN" type="range" min="1" max="5" step="1" value="3">
        <span class="slider-val" id="negNVal">n＝3</span>
      </div>
      <div class="readout" id="negReadout"></div>
      <p class="powhint">手柄只吸附到<b>分子、分母两个位置</b>；拖动后指数由负变正。</p>
      <p class="note"><b>课本 p158：</b>a^−n＝1/a^n（a≠0，n 为正整数）；a^0＝1（a≠0）。</p>
      <div id="negChain"></div>
    </div>
  </section>

  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>指数相加：2^m·2^n＝2^(m+n)</h2></div>
    <p class="sec-sub">m、n 可以是负整数。拖两个滑杆，看指数相加的法则是否仍然成立。</p>
    <div class="card">
      <div class="slider-row">
        <label for="powM">指数 m</label>
        <input id="powM" type="range" min="-4" max="4" step="1" value="-3">
        <span class="slider-val" id="powMVal">m＝−3</span>
      </div>
      <div class="slider-row">
        <label for="powN">指数 n</label>
        <input id="powN" type="range" min="-4" max="4" step="1" value="5">
        <span class="slider-val" id="powNVal">n＝5</span>
      </div>
      <div class="readout" id="powReadout"></div>
      <div class="exprbox"><b>三条法则对整数指数都成立：</b><br>a^m·a^n＝a^(m+n)；　(a^m)^n＝a^(mn)；　(ab)^n＝a^n b^n。</div>
      <div id="powChain"></div>
    </div>
  </section>

  <section id="s03">
    <div class="sec-head"><span class="sec-no">03</span><h2>四个常见错误</h2></div>
    __MIS__
  </section>

  <section id="s04">
    <div class="sec-head"><span class="sec-no">04</span><h2>小结与中考连接</h2></div>
    <div class="conclusion">
      负指数口诀：<b>负指数，搬分母；指数变正，值取倒数</b>。同底数幂相乘仍是「底数不变、指数相加」，负整数也照用。
      <p class="transfer"><b>最容易丢分：</b>把 2^−3 算成 －8；把 a^−n 写成 －a^n；指数相加时符号算错；忘记 a≠0。</p>
      <div class="exam">
        <b>长春真题回看：</b>长春卷常在幂运算选择、科学记数法填空中考整数指数幂。科学记数法里，1/1000＝10^−3，负指数就是用来表示很小的数的。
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
  <h2>教师模式 · 18.4 整数指数幂</h2>
  <p>2024 人教版八上第十八章 18.4（p158–163）。核对日期 2026-12-03。</p>

  <h3>本节目标</h3>
  <p>理解负整数指数幂的定义；会把负指数写成分数；知道整数指数幂的三条运算性质仍然成立；了解科学记数法中的负指数。</p>

  <h3>3 分钟开场</h3>
  <p>先写 2³＝8、2²＝4、2¹＝2，问：指数每次减 1，值除以 2；那 2⁰、2^−1 应该是多少？引出 2⁰＝1、2^−1＝1/2，再给出 a^−n＝1/a^n。</p>

  <h3>板书提纲</h3>
  <ol>
    <li>a^0＝1（a≠0）。</li>
    <li>a^−n＝1/a^n（a≠0，n 为正整数）。</li>
    <li>a^m·a^n＝a^(m+n)，m、n 为整数。</li>
    <li>负指数结果写成分数，不写小数。</li>
  </ol>

  <h3>易错点</h3>
  <ol>
    <li>把 2^−3 当成 －8 或 －6。</li>
    <li>把 a^−n 写成 －a^n。</li>
    <li>指数相加时负号处理错，例如 2^−3·2^5 算成 2^−8。</li>
    <li>忘记底数不为 0 的条件。</li>
  </ol>

  <h3>与中考的衔接</h3>
  <p>长春卷的幂运算选择、科学记数法填空常涉及整数指数幂。科学记数法表示小于 1 的正数时，10 的负指数就是关键。</p>

  <h3>课后 1 题</h3>
  <p>计算 2^−2·2^5。答：＝2^(−2＋5)＝2³＝8。再算 (3^−1)²：＝3^−2＝1/9。</p>

  <h3>离线使用</h3>
  <p>本页单文件，无网络请求；手机竖屏可用，投影模式在右上角，按 T 开教师模式。</p>
"""

SCRIPT = GEO_JS + ALG_JS + FRAC_JS + r"""
(function () {
  "use strict";
  var $ = C6.$;

  /* ---------- 屏 1：负指数翻转 ---------- */
  var negSvg = $("negStage");
  C6.svg("line", { x1: 220, y1: 180, x2: 460, y2: 180, stroke: "#83401a", "stroke-width": 2.4 }, negSvg);
  G.txt(negSvg, [340, 80], "把指数拖过分数线", { "font-size": 13, fill: "#96886f" });
  var negNum = G.txt(negSvg, [340, 120], "", { "font-size": 34, "font-weight": 600 });
  var negDen = G.txt(negSvg, [340, 240], "", { "font-size": 34, "font-weight": 600 });
  G.circle(negSvg, [480, 120], 24, { fill: "none", stroke: "#e0d5be", "stroke-width": 1.6, "stroke-dasharray": "4 4" });
  G.circle(negSvg, [480, 240], 24, { fill: "none", stroke: "#e0d5be", "stroke-width": 1.6, "stroke-dasharray": "4 4" });
  G.txt(negSvg, [540, 116], "分子", { "font-size": 12.5, fill: "#96886f" });
  G.txt(negSvg, [540, 236], "分母", { "font-size": 12.5, fill: "#96886f" });
  var negHit = G.circle(negSvg, [480, 120], 20, { fill: "transparent", "data-snap": "60" });
  var negRing = G.circle(negSvg, [480, 120], 11, { fill: "#fffdf8", stroke: "#a3541f", "stroke-width": 2 });
  var negLab = G.txt(negSvg, [480, 125], "−3", { "font-size": 14, "font-weight": 600, fill: "#a3541f" });
  var negA = 2, negN = 3, negFlipped = false;

  var negChain = G.chain({
    root: $("negChain"),
    steps: [
      { expr: "a^−n 表示 1/a^n，不是负数", basis: "依据：负整数指数幂的定义" },
      { expr: "把指数搬到分母，负号去掉", basis: "依据：a^−n＝1/a^n" },
      { expr: "2^−3＝1/2³＝1/8", basis: "依据：代入底数与指数" }
    ]
  });

  function negDraw() {
    var p = Math.pow(negA, negN);
    if (!negFlipped) {
      negNum.textContent = negA + "^(−" + negN + ")";
      negDen.textContent = "1";
      negLab.textContent = "−" + negN;
      negHit.setAttribute("cy", 120); negRing.setAttribute("cy", 120); negLab.setAttribute("y", 125);
      $("negReadout").className = "readout";
      $("negReadout").innerHTML = "<b>" + negA + "^(−" + negN + ")</b><small>负指数还在分子上；把指数拖到分母，就变成 1/" + negA + "^" + negN + "</small>";
    } else {
      negNum.textContent = "1";
      negDen.textContent = negA + "^" + negN;
      negLab.textContent = "+" + negN;
      negHit.setAttribute("cy", 240); negRing.setAttribute("cy", 240); negLab.setAttribute("y", 245);
      $("negReadout").className = "readout";
      $("negReadout").innerHTML = "<b>" + negA + "^(−" + negN + ")＝1/" + negA + "^" + negN + "＝1/" + p + "</b><small>指数变正，值取倒数；结果是 1/" + p + "</small>";
    }
    $("negNVal").textContent = "n＝" + negN;
    var bs = ["base2", "base3", "base5"];
    for (var i = 0; i < bs.length; i++) {
      var b = $(bs[i]);
      b.className = (parseInt(b.textContent.replace(/\D/g, ""), 10) === negA) ? "is-ok" : "";
    }
  }
  G.drag(negSvg, negHit, function (pt) {
    var y = C6.clamp(pt.y, 120, 240);
    y = G.snap(y, 60, 0);
    negFlipped = y >= 240;
    negDraw();
  });
  $("base2").addEventListener("click", function () { negA = 2; negDraw(); });
  $("base3").addEventListener("click", function () { negA = 3; negDraw(); });
  $("base5").addEventListener("click", function () { negA = 5; negDraw(); });
  $("negN").addEventListener("input", function () { negN = parseInt($("negN").value, 10); negDraw(); });
  negDraw();

  /* ---------- 屏 2：指数相加 ---------- */
  var powM = $("powM"), powN = $("powN");
  var powChain = G.chain({
    root: $("powChain"),
    steps: [
      { expr: "同底数幂相乘，底数不变，指数相加", basis: "依据：a^m·a^n＝a^(m+n)" },
      { expr: "m、n 取负整数时，法则仍成立", basis: "依据：整数指数幂的运算性质" },
      { expr: "结果是负指数时，写成 1/2^k", basis: "依据：a^−n＝1/a^n" }
    ]
  });
  function powDraw() {
    var m = parseInt(powM.value, 10), n = parseInt(powN.value, 10);
    var k = m + n;
    $("powMVal").textContent = "m＝" + String(m).replace("-", "−");
    $("powNVal").textContent = "n＝" + String(n).replace("-", "−");
    var val = FR.power(2, k);
    $("powReadout").innerHTML = "<b>2^(" + String(m).replace("-", "−") + ")·2^(" + String(n).replace("-", "−") + ")＝2^(" + String(k).replace("-", "−") + ")＝" + val + "</b><small>指数相加：" + String(m).replace("-", "−") + "＋" + String(n).replace("-", "−") + "＝" + String(k).replace("-", "−") + "</small>";
  }
  powM.addEventListener("input", powDraw);
  powN.addEventListener("input", powDraw);
  powDraw();
})();
"""

MIS = mis_block([
    ("2^−3 算成 －8", "负指数表示<b>倒数</b>：2^−3＝1/2³＝1/8，不是 －8，也不是 －6。"),
    ("a^−n 写成 －a^n", "a^−n＝<b>1/a^n</b>；负号在指数上，不是整个幂的符号。"),
    ("指数相加符号错", "2^−3·2^5＝2^(−3＋5)＝2²＝4；不要把指数相乘或漏掉负号。"),
    ("忘记底数不为 0", "a^0＝1、a^−n＝1/a^n 都要求 <b>a≠0</b>；0 不能作底数。"),
])

SECTIONS = SECTIONS.replace("__MIS__", MIS).replace("__QUIZ__", quiz_block(_QUIZ))
