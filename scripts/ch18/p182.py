# -*- coding: utf-8 -*-
"""18.2 分式的乘法与除法（先约后乘 + 颠倒相乘）"""

from geo import GEO_CSS, GEO_JS, ALG_CSS, ALG_JS
from _base import quiz_block, mis_block
from _frac import FRAC_CSS, FRAC_JS

TITLE = "分式的乘法与除法"
SUBTITLE = "分子乘分子、分母乘分母；除以一个分式，等于乘它的倒数，能约分的先约分。"

GOAL = "先看乘法里的公共因式 (x−1)，约掉再乘；再把除法颠倒成乘法，分解 x²−4 后约分。对应课本 p146–151。"

EXTRA_CSS = GEO_CSS + ALG_CSS + FRAC_CSS + r"""
  .recip { margin-top: 8px; padding: 10px 12px; border-left: 2px solid var(--ochre); background: #fbf5e8; font-size: 13.5px; color: var(--ink2); }
  .recip b { color: var(--brand-deep); }
"""

_QUIZ = [
    {
        "stem": "分式乘法法则用字母表示是（　）",
        "opts": [("a/b·c/d＝ac/bd", True), ("a/b·c/d＝a＋c/b＋d", False), ("a/b·c/d＝ad/bc", False), ("a/b·c/d＝ac/b＋d", False)],
        "fb": "分子乘分子、分母乘分母：a/b·c/d＝ac/bd。",
    },
    {
        "stem": "分式除法 a/b÷c/d 等于（　）",
        "opts": [("a/b·c/d", False), ("a/b·d/c", True), ("b/a·c/d", False), ("ad/bc 的倒数", False)],
        "fb": "除以一个分式，等于乘它的倒数：a/b÷c/d＝a/b·d/c＝ad/bc。",
    },
    {
        "stem": "约分 (x²－1)/(x＋1) 的结果是（　）",
        "opts": [("x－1", True), ("x＋1", False), ("x", False), ("1", False)],
        "fb": "x²－1＝(x＋1)(x－1)，约去 (x＋1) 得 x－1。",
    },
    {
        "stem": "计算 (x＋1)/(x－1)·(x－1)/(x＋2) 的结果是（　）",
        "opts": [("(x＋1)/(x＋2)", True), ("(x＋1)/(x－1)", False), ("1", False), ("(x＋2)/(x＋1)", False)],
        "fb": "分子分母都有 (x－1)，先约去，剩下 (x＋1)/(x＋2)。",
    },
    {
        "stem": "把除法转化为乘法，正确的是（　）",
        "opts": [("被除式颠倒", False), ("除式颠倒", True), ("两个分式都颠倒", False), ("只颠倒分子", False)],
        "fb": "只把除式颠倒：a/b÷c/d＝a/b·d/c。被除式不变。",
    },
]

SECTIONS = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>先约后乘：(x＋1)/(x－1)·(x－1)/(x＋2)</h2></div>
    <p class="sec-sub">两个分式相乘，先别急着把分子分母全乘开。找一找：分子、分母有没有相同的因式？</p>
    <div class="card">
      <div class="fracbox">
        <div class="chips" id="mulNum"></div>
        <div class="fracln"></div>
        <div class="chips" id="mulDen"></div>
      </div>
      <div class="chiprow">
        <button class="btn btn--primary" type="button" id="mulBtn">约去 (x－1)</button>
        <button class="btn" type="button" id="mulReset">重置</button>
      </div>
      <div class="readout" id="mulReadout"></div>
      <p class="note"><b>课本 p146：</b>分式乘分式，用分子的积作积的分子，分母的积作积的分母；能约分的先约分。</p>
      <div id="mulChain"></div>
    </div>
  </section>

  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>除法先颠倒：(x²－4)/(x＋3)÷(x－2)/(x＋3)</h2></div>
    <p class="sec-sub">点「下一步」逐步变形。第一步不是算，而是把除号变成乘号。</p>
    <div class="card">
      <div class="exprbox" id="divExpr"></div>
      <div id="divChain"></div>
      <div class="readout" id="divResult"></div>
      <p class="recip"><b>口诀：</b>除法变乘法，只颠倒除式；分子分母是多项式时，先因式分解，再约分。</p>
    </div>
  </section>

  <section id="s03">
    <div class="sec-head"><span class="sec-no">03</span><h2>四个常见错误</h2></div>
    __MIS__
  </section>

  <section id="s04">
    <div class="sec-head"><span class="sec-no">04</span><h2>小结与中考连接</h2></div>
    <div class="conclusion">
      乘法：<b>分子乘分子、分母乘分母</b>；除法：<b>乘除式的倒数</b>。多项式先分解，再约分，最后才乘开。
      <p class="transfer"><b>最容易丢分：</b>除法只颠倒被除式；约分跨加减号；忘记写 x≠… 的条件；把 (x²－4) 直接约成 x－2。</p>
      <div class="exam">
        <b>长春真题回看：</b>吉林省卷 2025 年第 20 题考分式乘法化简求值，第一步就是把分子分解因式再约分；2024 年长春第 22 题的分式减法，也要先通分再约分。乘除是整章运算的地基。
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
  <h2>教师模式 · 18.2 分式的乘法与除法</h2>
  <p>2024 人教版八上第十八章 18.2（p146–151）。核对日期 2026-12-03。</p>

  <h3>本节目标</h3>
  <p>掌握分式乘除法则；会先把分子分母因式分解，再约分；会把除法转化为乘法；了解分式乘方。</p>

  <h3>3 分钟开场</h3>
  <p>先算 (2/3)·(9/4)，问：是先乘还是先约？分数可以先约，分式也一样。把数换成分式，写法不变。</p>

  <h3>板书提纲</h3>
  <ol>
    <li>a/b·c/d＝ac/bd。</li>
    <li>a/b÷c/d＝a/b·d/c＝ad/bc。</li>
    <li>分子分母是多项式：先因式分解，再约分。</li>
    <li>乘除混合：先把除法统一成乘法，再约分。</li>
  </ol>

  <h3>易错点</h3>
  <ol>
    <li>除法把被除式颠倒了。</li>
    <li>没分解因式就硬乘，结果又长又难约。</li>
    <li>把 x²－4 直接写成 x－2，漏掉 (x＋2)。</li>
    <li>约分跨过加减号，例如把 (x＋1)/(x＋2) 写成 1/2。</li>
  </ol>

  <h3>与中考的衔接</h3>
  <p>吉林省卷 2025 年第 20 题考分式乘法化简求值，分解因式与约分是得分点。长春卷常在化简求值中间接考乘除。</p>

  <h3>课后 1 题</h3>
  <p>计算 (x²－1)/(x＋2)÷(x－1)/(x＋2)。答：＝(x²－1)/(x＋2)·(x＋2)/(x－1)＝(x＋1)(x－1)/(x－1)＝x＋1。</p>

  <h3>离线使用</h3>
  <p>本页单文件，无网络请求；手机竖屏可用，投影模式在右上角，按 T 开教师模式。</p>
"""

SCRIPT = GEO_JS + ALG_JS + FRAC_JS + r"""
(function () {
  "use strict";
  var $ = C6.$;

  /* ---------- 屏 1：先约后乘 ---------- */
  var mulNum = $("mulNum"), mulDen = $("mulDen");
  var mulDone = false;
  var mulChain = G.chain({
    root: $("mulChain"),
    steps: [
      { expr: "分子乘分子，分母乘分母", basis: "依据：分式乘法法则" },
      { expr: "(x＋1)(x－1) / (x－1)(x＋2)", basis: "依据：把两个分式写成一个分式" },
      { expr: "约去公因式 (x－1)", basis: "依据：分子分母同除以 (x－1)" },
      { expr: "＝(x＋1)/(x＋2)", basis: "依据：最简结果" }
    ]
  });
  function renderMul() {
    if (mulDone) {
      mulNum.innerHTML = '<span class="chipf">(x＋1)</span><span class="chipf is-gone">(x－1)</span>';
      mulDen.innerHTML = '<span class="chipf is-gone">(x－1)</span><span class="chipf">(x＋2)</span>';
      $("mulReadout").className = "readout";
      $("mulReadout").innerHTML = "<b>(x＋1)/(x＋2)</b><small>约去 (x－1)，比先乘开更简单</small>";
      $("mulBtn").disabled = true;
      mulChain.go(3);
    } else {
      mulNum.innerHTML = '<span class="chipf">(x＋1)</span><span class="chipf">(x－1)</span>';
      mulDen.innerHTML = '<span class="chipf">(x－1)</span><span class="chipf">(x＋2)</span>';
      $("mulReadout").className = "readout";
      $("mulReadout").innerHTML = "<b>(x＋1)/(x－1) · (x－1)/(x＋2)</b><small>分子、分母里都出现了 (x－1)</small>";
      $("mulBtn").disabled = false;
      mulChain.go(0);
    }
  }
  $("mulBtn").addEventListener("click", function () {
    if (mulDone) return;
    mulDone = true;
    renderMul();
  });
  $("mulReset").addEventListener("click", function () {
    mulDone = false;
    renderMul();
  });
  renderMul();

  /* ---------- 屏 2：除法颠倒 ---------- */
  var divChain = G.chain({
    root: $("divChain"),
    steps: [
      { expr: "原式 ＝ (x²－4)/(x＋3) ÷ (x－2)/(x＋3)", basis: "依据：分式除法" },
      { expr: "＝ (x²－4)/(x＋3) · (x＋3)/(x－2)", basis: "依据：除以一个分式，等于乘它的倒数" },
      { expr: "＝ (x＋2)(x－2)/(x＋3) · (x＋3)/(x－2)", basis: "依据：x²－4＝(x＋2)(x－2)" },
      { expr: "＝ x＋2", basis: "依据：约去 (x－2) 与 (x＋3)" }
    ],
    onStep: function (i) {
      var box = $("divResult");
      if (i >= 3) {
        box.className = "readout";
        box.innerHTML = "<b>结果：x＋2</b><small>除法先颠倒，再分解、约分</small>";
      } else if (i === 1) {
        box.className = "readout";
        box.innerHTML = "<b>除号变乘号</b><small>只颠倒除式，被除式不动</small>";
      } else {
        box.className = "readout";
        box.innerHTML = "<b>继续点「下一步」</b><small>先转化，再分解，最后约分</small>";
      }
    }
  });
  $("divExpr").innerHTML = '<div class="fracrow"><div class="frac"><div class="num">x²－4</div><div class="fracbar"></div><div class="den">x＋3</div></div><span class="op">÷</span><div class="frac"><div class="num">x－2</div><div class="fracbar"></div><div class="den">x＋3</div></div></div>';
  divChain.go(0);
})();
"""

MIS = mis_block([
    ("除法颠倒了被除式", "只颠倒<b>除式</b>：a/b÷c/d＝a/b·d/c；被除式 a/b 不变。"),
    ("没分解就硬乘", "分子分母是多项式时，先<b>因式分解</b>再约分；硬乘会把式子越乘越长。"),
    ("x²－4 写成 x－2", "x²－4＝<b>(x＋2)(x－2)</b>，漏掉 (x＋2) 就会约错。"),
    ("约分跨加减号", "(x＋1)/(x＋2) <b>不能</b>约成 1/2；约分只能约公因式。"),
])

SECTIONS = SECTIONS.replace("__MIS__", MIS).replace("__QUIZ__", quiz_block(_QUIZ))
