# -*- coding: utf-8 -*-
"""19.2.2 二次根式的除法与分母有理化"""

from geo import GEO_CSS, GEO_JS, ALG_CSS, ALG_JS
from _base import quiz_block, mis_block
from _frac import FRAC_CSS, FRAC_JS
from _rad import RAD_CSS, RAD_JS

TITLE = "除法与分母有理化"
SUBTITLE = "√a÷√b＝√(a/b)；分母有根号，就分子分母同乘有理化因式，不能只乘分母。"

GOAL = "先把 √18÷√2 变成 √(18÷2)；再给 1/(√3＋1) 选对有有理化因式，看只乘分母为什么会让值改变。对应课本 p11–13。"

EXTRA_CSS = GEO_CSS + ALG_CSS + FRAC_CSS + RAD_CSS + r"""
  .tinynote { margin-top: 8px; font-size: 12.5px; color: var(--ink3); }
  .tinynote b { color: var(--brand); }
"""

_QUIZ = [
    {
        "stem": "计算 √18÷√2 的结果是（　）",
        "opts": [("3", True), ("√9 的一半", False), ("9", False), ("√16", False)],
        "fb": "√18÷√2＝√(18÷2)＝√9＝3。",
    },
    {
        "stem": "把 1/√2 分母有理化，结果是（　）",
        "opts": [("√2/2", True), ("1/2", False), ("√2", False), ("2/√2", False)],
        "fb": "分子分母同乘 √2：1/√2＝(1·√2)/(√2·√2)＝√2/2。",
    },
    {
        "stem": "把 1/(√3＋1) 分母有理化，结果是（　）",
        "opts": [("(√3－1)/2", True), ("(√3＋1)/2", False), ("1/2", False), ("√3－1", False)],
        "fb": "同乘共轭 (√3－1)：分母 (√3)²－1²＝2，分子 √3－1，所以是 (√3－1)/2。",
    },
    {
        "stem": "分母有理化时，分子、分母应（　）",
        "opts": [("同乘分母的有理化因式", True), ("只乘分母", False), ("只乘分子", False), ("同加同一个数", False)],
        "fb": "依据分式的基本性质，分子分母要同乘同一个不为 0 的式子；只乘分母会改变分式的值。",
    },
    {
        "stem": "下列说法正确的是（　）",
        "opts": [
            ("√a÷√b＝√(a÷b)，b＞0", True),
            ("√a÷√b＝√(a－b)", False),
            ("分母有理化只乘分母即可", False),
            ("1/(√2＋1)＝√2＋1", False),
        ],
        "fb": "除法法则要求 b＞0；有理化要分子分母同乘；1/(√2＋1)＝√2－1，不是 √2＋1。",
    },
]

SECTIONS = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>除法先合进一个根号：√18÷√2</h2></div>
    <p class="sec-sub">两个二次根式相除，被开方数相除，根号不变。点「下一步」逐步算。</p>
    <div class="card">
      <div class="raddisplay" id="divDisplay"></div>
      <div id="divChain"></div>
      <div class="readout" id="divReadout"></div>
      <p class="note"><b>课本 p11：</b>√a÷√b＝√(a/b)（a≥0，b＞0）。</p>
    </div>
  </section>

  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>分母有理化：1/(√3＋1)</h2></div>
    <p class="sec-sub">分母是两项式，要乘它的共轭 (√3－1)。选错会怎样？三种选法都试一试。</p>
    <div class="card">
      <div class="raddisplay" id="ratDisplay"></div>
      <div class="chiprow">
        <button class="btn btn--primary" type="button" id="ratOk">同乘 (√3－1)</button>
        <button class="btn" type="button" id="ratSame">同乘 (√3＋1)</button>
        <button class="btn" type="button" id="ratOnly">只乘分母</button>
        <button class="btn" type="button" id="ratReset">重置</button>
      </div>
      <div class="readout" id="ratReadout"></div>
      <div id="ratChain"></div>
    </div>
  </section>

  <section id="s03">
    <div class="sec-head"><span class="sec-no">03</span><h2>四个常见错误</h2></div>
    __MIS__
  </section>

  <section id="s04">
    <div class="sec-head"><span class="sec-no">04</span><h2>小结与中考连接</h2></div>
    <div class="conclusion">
      除法一句话：<b>被开方数相除，根号不变</b>。分母有理化：<b>分子分母同乘有理化因式</b>，单项式乘自身，两项式乘共轭。
      <p class="transfer"><b>最容易丢分：</b>只乘分母；共轭符号写同；有理化后不约分；忽略 b＞0。</p>
      <div class="exam">
        <b>长春真题回看：</b>长春卷的二次根式题常在最后一步要求分母有理化或化成最简；2024 年长春第 10 题先化简再合并，除法的化简同样是基础动作。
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
  <h2>教师模式 · 19.2.2 除法与分母有理化</h2>
  <p>2024 人教版八下第十九章 19.2 第 2 课时（p11–13）。核对日期 2026-12-03。</p>

  <h3>本节目标</h3>
  <p>掌握 √a÷√b＝√(a/b)；会把分母中的根号化去；知道单项式分母与两项式分母的有理化方法不同。</p>

  <h3>3 分钟开场</h3>
  <p>先算 √18÷√2，学生可能写成 √9 或 9。引导：被开方数相除，根号不变。再写 1/√2，问：分母有根号，能不能直接写 1/2？用 √2/√2 讲同乘。</p>

  <h3>板书提纲</h3>
  <ol>
    <li>√a÷√b＝√(a/b)，a≥0，b＞0。</li>
    <li>1/√2＝(1·√2)/(√2·√2)＝√2/2。</li>
    <li>1/(√3＋1)：同乘共轭 (√3－1)。</li>
    <li>分母 (√3)²－1²＝2，分子 √3－1。</li>
  </ol>

  <h3>易错点</h3>
  <ol>
    <li>只乘分母，忘记分子同乘，分式的值改变。</li>
    <li>共轭式符号写同，乘完分母仍有根号。</li>
    <li>有理化后忘记约分或化成最简。</li>
    <li>忽略除法法则中 b＞0 的条件。</li>
  </ol>

  <h3>与中考的衔接</h3>
  <p>长春卷的二次根式题常在最后一步要求分母有理化或化成最简；除法与有理化是二次根式运算的收尾动作。</p>

  <h3>课后 1 题</h3>
  <p>计算 1/(√5－2)。答：同乘 (√5＋2)，分母 5－4＝1，结果是 √5＋2。</p>

  <h3>离线使用</h3>
  <p>本页单文件，无网络请求；手机竖屏可用，投影模式在右上角，按 T 开教师模式。</p>
"""

SCRIPT = GEO_JS + ALG_JS + FRAC_JS + RAD_JS + r"""
(function () {
  "use strict";
  var $ = C6.$;

  /* ---------- 屏 1：√18÷√2 ---------- */
  $("divDisplay").innerHTML = R.rad(18, "radbig") + '<span class="op"> ÷ </span>' + R.rad(2, "radbig");
  var divChain = G.chain({
    root: $("divChain"),
    steps: [
      { expr: "√18÷√2", basis: "依据：二次根式除法" },
      { expr: "＝√(18÷2)", basis: "依据：√a÷√b＝√(a/b)" },
      { expr: "＝√9", basis: "依据：先算被开方数" },
      { expr: "＝3", basis: "依据：√9 表示 9 的算术平方根" }
    ],
    onStep: function (i) {
      var box = $("divReadout");
      if (i >= 3) {
        box.className = "readout";
        box.innerHTML = "<b>√18÷√2＝3</b><small>被开方数相除，根号不变</small>";
      } else {
        box.className = "readout";
        box.innerHTML = "<b>先合进一个根号</b><small>点「下一步」看每一步</small>";
      }
    }
  });
  divChain.go(0);

  /* ---------- 屏 2：1/(√3+1) ---------- */
  var ratDone = false;
  var ratChain = G.chain({
    root: $("ratChain"),
    steps: [
      { expr: "单项式分母：1/√2＝√2/2", basis: "依据：分子分母同乘 √2" },
      { expr: "两项式分母：同乘共轭 (√3－1)", basis: "依据：(√3＋1)(√3－1)＝3－1" },
      { expr: "1/(√3＋1)＝(√3－1)/2", basis: "依据：分母变 2，分子是 √3－1" }
    ]
  });
  function showRat(kind) {
    var box = $("ratDisplay"), fb = $("ratReadout");
    if (kind === "ok") {
      box.innerHTML = '<div class="fracrow"><div class="frac"><div class="num">√3－1</div><div class="fracbar"></div><div class="den">2</div></div></div>';
      fb.className = "readout";
      fb.innerHTML = "<b>(√3－1)/2</b><small>分母 (√3＋1)(√3－1)＝3－1＝2，分子 1·(√3－1)＝√3－1</small>";
      ratChain.go(2);
    } else if (kind === "same") {
      box.innerHTML = '<div class="fracrow"><div class="frac"><div class="num">√3＋1</div><div class="fracbar"></div><div class="den">2</div></div></div>';
      fb.className = "readout is-bad";
      fb.innerHTML = "<b>(√3＋1)/2</b><small>分母乘成 2，但分子也乘了 (√3＋1)，值变了；共轭符号必须相反</small>";
      ratChain.go(1);
    } else {
      box.innerHTML = '<div class="fracrow"><div class="frac"><div class="num">1</div><div class="fracbar"></div><div class="den">2</div></div></div>';
      fb.className = "readout is-bad";
      fb.innerHTML = "<b>1/2</b><small>只乘分母，分子没同乘，分式的值从 1/(√3＋1) 变成 1/2，已经变了</small>";
      ratChain.go(1);
    }
    ratDone = true;
    R.deco(box);
    R.deco(fb);
  }
  $("ratOk").addEventListener("click", function () { showRat("ok"); });
  $("ratSame").addEventListener("click", function () { showRat("same"); });
  $("ratOnly").addEventListener("click", function () { showRat("only"); });
  $("ratReset").addEventListener("click", function () {
    ratDone = false;
    $("ratDisplay").innerHTML = '<div class="fracrow"><div class="frac"><div class="num">1</div><div class="fracbar"></div><div class="den">√3＋1</div></div></div>';
    $("ratReadout").className = "readout";
    $("ratReadout").innerHTML = "<b>分母有根号，先有理化</b><small>选一种同乘方式试试</small>";
    R.deco($("ratDisplay"));
    R.deco($("ratReadout"));
    ratChain.go(0);
  });
  $("ratReset").click();
})();
"""

MIS = mis_block([
    ("只乘分母", "分母有理化要<b>分子分母同乘</b>；只乘分母，分式的值就变了。"),
    ("共轭符号写同", "(√3＋1) 的共轭是 (√3－1)，符号必须<b>相反</b>；写成同号乘不出平方差。"),
    ("有理化后不化简", "分母变成 2 后，分子也要检查能不能约分，结果要化成最简。"),
    ("忽略 b＞0", "√a÷√b＝√(a/b) 要求 <b>b＞0</b>；b＝0 时分母无意义。"),
])

SECTIONS = SECTIONS.replace("__MIS__", MIS).replace("__QUIZ__", quiz_block(_QUIZ))
