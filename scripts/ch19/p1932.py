# -*- coding: utf-8 -*-
"""19.3.2 二次根式的混合运算（平方差与完全平方）"""

from geo import GEO_CSS, GEO_JS, ALG_CSS, ALG_JS
from _base import quiz_block, mis_block
from _frac import FRAC_CSS, FRAC_JS
from _rad import RAD_CSS, RAD_JS

TITLE = "混合运算与乘法公式"
SUBTITLE = "二次根式也能用平方差、完全平方；先乘方、再乘除、后加减，能用公式就别硬乘。"

GOAL = "给 (√3＋√2)(√3－√2) 选「平方差」或「逐项乘开」，都得到 1；再给 (√5＋2)² 试「只平方两项」，看漏掉中间项会少什么。对应课本 p16–17。"

EXTRA_CSS = GEO_CSS + ALG_CSS + FRAC_CSS + RAD_CSS + r"""
  .tinynote { margin-top: 8px; font-size: 12.5px; color: var(--ink3); }
  .tinynote b { color: var(--brand); }
"""

_QUIZ = [
    {
        "stem": "计算 (√3＋√2)(√3－√2) 的结果是（　）",
        "opts": [("1", True), ("5", False), ("√6", False), ("2√3", False)],
        "fb": "平方差：(√3)²－(√2)²＝3－2＝1。",
    },
    {
        "stem": "计算 (√5＋2)² 的结果是（　）",
        "opts": [("9＋4√5", True), ("9", False), ("5＋4√5", False), ("9＋2√5", False)],
        "fb": "完全平方：(√5)²＋2·√5·2＋2²＝5＋4√5＋4＝9＋4√5；中间项不能漏。",
    },
    {
        "stem": "计算 (√2＋1)² 的结果是（　）",
        "opts": [("3＋2√2", True), ("3", False), ("3＋√2", False), ("2＋2√2", False)],
        "fb": "(√2)²＋2·√2·1＋1²＝2＋2√2＋1＝3＋2√2。",
    },
    {
        "stem": "计算 √2(√8－√2) 的结果是（　）",
        "opts": [("2", True), ("4", False), ("2√2", False), ("4－√2", False)],
        "fb": "√2·√8＝√16＝4，√2·√2＝2，所以 4－2＝2。",
    },
    {
        "stem": "下列运算正确的是（　）",
        "opts": [
            ("(√3＋1)²＝4＋2√3", True),
            ("√2＋√3＝√5", False),
            ("√8÷√2＝4", False),
            ("√(9＋16)＝√9＋√16", False),
        ],
        "fb": "(√3＋1)²＝3＋2√3＋1＝4＋2√3；√2＋√3 不能合并；√8÷√2＝2；√(9＋16)＝√25＝5，不等于 7。",
    },
]

SECTIONS = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>平方差：(√3＋√2)(√3－√2)</h2></div>
    <p class="sec-sub">两条路都能到 1。先走公式那条，再走逐项乘开，比一比谁快。</p>
    <div class="card">
      <div class="raddisplay" id="dfDisplay">(√3＋√2)(√3－√2)</div>
      <div class="chiprow">
        <button class="btn btn--primary" type="button" id="dfFast">用平方差公式</button>
        <button class="btn" type="button" id="dfSlow">逐项乘开</button>
        <button class="btn" type="button" id="dfReset">重置</button>
      </div>
      <div class="readout" id="dfReadout"></div>
      <p class="note"><b>平方差：</b>(a＋b)(a－b)＝a²－b²。这里 a＝√3，b＝√2。</p>
      <div id="dfChain"></div>
    </div>
  </section>

  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>完全平方：(√5＋2)²</h2></div>
    <p class="sec-sub">先试「只平方两项」，看结果对不对；再换「完全平方公式」，把中间项补回来。</p>
    <div class="card">
      <div class="raddisplay" id="sqDisplay">(√5＋2)²</div>
      <div class="chiprow">
        <button class="btn btn--primary" type="button" id="sqFull">用完全平方公式</button>
        <button class="btn" type="button" id="sqBad">只平方两项</button>
        <button class="btn" type="button" id="sqReset">重置</button>
      </div>
      <div class="readout" id="sqReadout"></div>
      <p class="note"><b>完全平方：</b>(a＋b)²＝a²＋2ab＋b²。中间项 2ab 是漏得最多的一项。</p>
      <div id="sqChain"></div>
    </div>
  </section>

  <section id="s03">
    <div class="sec-head"><span class="sec-no">03</span><h2>四个常见错误</h2></div>
    __MIS__
  </section>

  <section id="s04">
    <div class="sec-head"><span class="sec-no">04</span><h2>小结与中考连接</h2></div>
    <div class="conclusion">
      二次根式的混合运算，顺序仍然是：<b>先乘方、再乘除、后加减</b>。能用乘法公式的，先用公式，比硬乘省一半步骤。
      <p class="transfer"><b>最容易丢分：</b>完全平方漏中间项；平方差把 a²－b² 的顺序做反；√(a²＋b²) 拆成 a＋b；先算加减后算乘除。</p>
      <div class="exam">
        <b>长春真题回看：</b>2025 年长春第 15 题先化简再代值 x＝√3，2021 年长春第 15 题代值 a＝√5＋4，最后都落到「把二次根式代进式子、按顺序算」。乘法公式用熟，代值这一步才稳。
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
  <h2>教师模式 · 19.3.2 混合运算与乘法公式</h2>
  <p>2024 人教版八下第十九章 19.3 第 2 课时（p16–17）。核对日期 2026-12-03。</p>

  <h3>本节目标</h3>
  <p>掌握二次根式的混合运算顺序；会用平方差、完全平方公式简化计算；知道在有理数范围内成立的公式，在二次根式里同样成立。</p>

  <h3>3 分钟开场</h3>
  <p>先写 (a＋b)(a－b)＝a²－b²，把 a、b 换成 √3、√2，问：公式还能用吗？再写 (√5＋2)²，先让学生算，常见答案是 9；追问：中间项去哪了？</p>

  <h3>板书提纲</h3>
  <ol>
    <li>运算顺序：先乘方，再乘除，最后加减。</li>
    <li>平方差：(√3＋√2)(√3－√2)＝3－2＝1。</li>
    <li>完全平方：(√5＋2)²＝5＋4√5＋4＝9＋4√5。</li>
    <li>√(a²＋b²) 不能拆成 a＋b；只有积和商能拆进同一个根号。</li>
  </ol>

  <h3>易错点</h3>
  <ol>
    <li>完全平方只平方首尾两项，漏掉 2ab。</li>
    <li>平方差顺序做反，把 3－2 写成 2－3。</li>
    <li>√(9＋16) 写成 √9＋√16。</li>
    <li>先算加减、后算乘除，顺序错。</li>
  </ol>

  <h3>与中考的衔接</h3>
  <p>2025 年长春第 15 题先化简再代值 x＝√3；2021 年长春第 15 题代值 a＝√5＋4；2021 年吉林第 7 题直接考二次根式计算。乘法公式与运算顺序是这两类题的共同基础。</p>

  <h3>课后 1 题</h3>
  <p>计算 (√7－2)(√7＋2)＋(√2＋1)²。答：(7－4)＋(3＋2√2)＝3＋3＋2√2＝6＋2√2。</p>

  <h3>离线使用</h3>
  <p>本页单文件，无网络请求；手机竖屏可用，投影模式在右上角，按 T 开教师模式。</p>
"""

SCRIPT = GEO_JS + ALG_JS + FRAC_JS + RAD_JS + r"""
(function () {
  "use strict";
  var $ = C6.$;

  /* ---------- 屏 1：平方差 ---------- */
  var dfChain = G.chain({
    root: $("dfChain"),
    steps: [
      { expr: "(a＋b)(a－b)＝a²－b²", basis: "依据：平方差公式" },
      { expr: "＝(√3)²－(√2)²", basis: "依据：a＝√3，b＝√2" },
      { expr: "＝3－2＝1", basis: "依据：(√3)²＝3，(√2)²＝2" }
    ],
    onStep: function (i) {
      var box = $("dfReadout");
      if (i >= 2) {
        box.className = "readout";
        box.innerHTML = "<b>(√3＋√2)(√3－√2)＝1</b><small>(√3)²－(√2)²＝3－2＝1</small>";
      } else {
        box.className = "readout";
        box.innerHTML = "<b>平方差：a²－b²</b><small>把 √3 当 a，√2 当 b</small>";
      }
    }
  });
  $("dfFast").addEventListener("click", function () {
    dfChain.go(2);
    $("dfDisplay").innerHTML = "(√3＋√2)(√3－√2)";
  });
  $("dfSlow").addEventListener("click", function () {
    dfChain.go(0);
    $("dfReadout").className = "readout";
    $("dfReadout").innerHTML = "<b>逐项乘开：3－√6＋√6－2＝1</b><small>中间两项 √6 与 －√6 抵消，结果同样是 1，但多写了两步</small>";
  });
  $("dfReset").addEventListener("click", function () {
    dfChain.go(0);
    $("dfDisplay").innerHTML = "(√3＋√2)(√3－√2)";
  });
  dfChain.go(0);

  /* ---------- 屏 2：完全平方 ---------- */
  var sqChain = G.chain({
    root: $("sqChain"),
    steps: [
      { expr: "(a＋b)²＝a²＋2ab＋b²", basis: "依据：完全平方公式" },
      { expr: "＝(√5)²＋2·√5·2＋2²", basis: "依据：a＝√5，b＝2" },
      { expr: "＝5＋4√5＋4＝9＋4√5", basis: "依据：合并同类项" }
    ],
    onStep: function (i) {
      var box = $("sqReadout");
      if (i >= 2) {
        box.className = "readout";
        box.innerHTML = "<b>(√5＋2)²＝9＋4√5</b><small>三项都要算：5＋4√5＋4</small>";
      } else {
        box.className = "readout";
        box.innerHTML = "<b>完全平方有三项</b><small>a²、2ab、b² 一个都不能少</small>";
      }
    }
  });
  $("sqFull").addEventListener("click", function () {
    sqChain.go(2);
    $("sqDisplay").innerHTML = "5＋4√5＋4";
  });
  $("sqBad").addEventListener("click", function () {
    sqChain.go(0);
    $("sqDisplay").innerHTML = "5＋4＝9";
    $("sqReadout").className = "readout is-bad";
    $("sqReadout").innerHTML = "<b>9 是错的</b><small>只算了 (√5)²＋2²，漏掉中间项 2·√5·2＝4√5；完全平方有三项</small>";
  });
  $("sqReset").addEventListener("click", function () {
    sqChain.go(0);
    $("sqDisplay").innerHTML = "(√5＋2)²";
  });
  sqChain.go(0);
})();
"""

MIS = mis_block([
    ("完全平方漏中间项", "(√5＋2)²＝5＋<b>4√5</b>＋4，不是 9；中间项 2ab 最容易漏。"),
    ("平方差顺序做反", "(a＋b)(a－b)＝<b>a²－b²</b>，减的顺序不能反；这里 3－2＝1。"),
    ("√(a²＋b²) 拆成 a＋b", "√(9＋16)＝√25＝5，<b>不等于</b> √9＋√16＝7；只有积和商能拆。"),
    ("运算顺序颠倒", "先乘方、再乘除、后加减；不能先算加法再乘。"),
])

SECTIONS = SECTIONS.replace("__MIS__", MIS).replace("__QUIZ__", quiz_block(_QUIZ))
