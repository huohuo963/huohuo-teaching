# -*- coding: utf-8 -*-
"""18.3.2 异分母分式的加减（最简公分母 + 通分）"""

from geo import GEO_CSS, GEO_JS, ALG_CSS, ALG_JS
from _base import quiz_block, mis_block
from _frac import FRAC_CSS, FRAC_JS

TITLE = "异分母分式的加减"
SUBTITLE = "先通分，把分母变成同一个；最简公分母取系数最小公倍数与相同字母最高次幂。"

GOAL = "先给 1/(2x) 与 1/(3x) 选最简公分母，再看通分后的分子；然后把 1/(x−1) 与 1/(x+1) 通分相加。对应课本 p155–157。"

EXTRA_CSS = GEO_CSS + ALG_CSS + FRAC_CSS + r"""
  .fbline { margin-top: 10px; padding: 10px 12px; border-radius: 8px; background: #fbf5e8; font-size: 13.5px; color: var(--ink2); }
  .fbline b { color: var(--brand-deep); }
  .fbline.is-bad { background: #fbeee9; color: var(--err); }
  .fbline.is-bad b { color: var(--err); }
"""

_QUIZ = [
    {
        "stem": "计算 1/(2x)＋1/(3x) 的结果是（　）",
        "opts": [("5/(6x)", True), ("2/(5x)", False), ("5/(5x)", False), ("1/(6x)", False)],
        "fb": "最简公分母 6x：1/(2x)＝3/(6x)，1/(3x)＝2/(6x)，相加得 5/(6x)。",
    },
    {
        "stem": "分式 1/(x－1) 与 1/(x＋1) 的最简公分母是（　）",
        "opts": [("(x－1)(x＋1)", True), ("(x－1)²(x＋1)", False), ("x²－1 的平方", False), ("x＋1", False)],
        "fb": "两个分母分别是 x－1、x＋1，没有公因式，最简公分母就是它们的积 (x－1)(x＋1)。",
    },
    {
        "stem": "通分时，分子、分母要同乘（　）",
        "opts": [("同一个不为 0 的整式", True), ("任意数", False), ("只乘分子", False), ("只乘分母", False)],
        "fb": "依据分式的基本性质，分子分母要同乘同一个不为 0 的整式。",
    },
    {
        "stem": "计算 1/(x－1)＋1/(x＋1) 的结果是（　）",
        "opts": [("2x/(x²－1)", True), ("2/(x²－1)", False), ("x/(x²－1)", False), ("2x/(x²＋1)", False)],
        "fb": "通分后分子 (x＋1)＋(x－1)＝2x，分母 (x－1)(x＋1)＝x²－1。",
    },
    {
        "stem": "异分母分式加减的第一步是（　）",
        "opts": [("通分", True), ("分子相加", False), ("分母相加", False), ("约分", False)],
        "fb": "异分母分式相加减，先通分变成同分母分式，再加减。",
    },
]

SECTIONS = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>找最简公分母：1/(2x)＋1/(3x)</h2></div>
    <p class="sec-sub">分母不同，不能直接加分子。先选最简公分母；选对了，通分会自动展开。</p>
    <div class="card">
      <div class="fracbox">
        <div class="fracrow">
          <div class="frac"><div class="num" id="lcdNumA">1</div><div class="fracbar"></div><div class="den" id="lcdDenA">2x</div></div>
          <span class="op" id="lcdSign">＋</span>
          <div class="frac"><div class="num" id="lcdNumB">1</div><div class="fracbar"></div><div class="den" id="lcdDenB">3x</div></div>
          <span class="op">＝</span>
          <div class="frac"><div class="num" id="lcdNumR">?</div><div class="fracbar"></div><div class="den" id="lcdDenR">?</div></div>
        </div>
      </div>
      <p class="sec-sub">选一个最简公分母：</p>
      <div class="choice-row" id="lcdChoices">
        <button type="button" data-lcd="6x">6x</button>
        <button type="button" data-lcd="6x2">6x²</button>
        <button type="button" data-lcd="5x">5x</button>
      </div>
      <div class="fbline" id="lcdFb">系数取最小公倍数，相同字母取最高次幂。</div>
      <div class="readout" id="lcdReadout"></div>
      <p class="note"><b>课本 p155：</b>异分母分式相加减，先通分，变为同分母的分式，再加减。</p>
      <div id="lcdChain"></div>
    </div>
  </section>

  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>多项式分母：1/(x－1)＋1/(x＋1)</h2></div>
    <p class="sec-sub">两个分母没有公因式，最简公分母就是它们的积。点「通分并相加」看全过程。</p>
    <div class="card">
      <div class="exprbox" id="polyExpr"><div class="fracrow"><div class="frac"><div class="num">1</div><div class="fracbar"></div><div class="den">x－1</div></div><span class="op">＋</span><div class="frac"><div class="num">1</div><div class="fracbar"></div><div class="den">x＋1</div></div></div></div>
      <div class="chiprow">
        <button class="btn btn--primary" type="button" id="polyBtn">通分并相加</button>
        <button class="btn" type="button" id="polyReset">重置</button>
      </div>
      <div class="readout" id="polyReadout"></div>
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
      异分母加减三步：<b>找最简公分母 → 通分 → 分子相加减</b>。最简公分母只取「最小公倍数 + 最高次幂」，不多乘。
      <p class="transfer"><b>最容易丢分：</b>直接把分子分母分别相加；最简公分母多乘了一个因式；通分时只乘分母；分子相减不加括号。</p>
      <div class="exam">
        <b>长春真题回看：</b>2024 年长春第 22 题先做分式减法，通分是第一步；吉林省卷 2023 年第 21 题直接考补全通分。把这页的两个分母类型练熟，分式加减就顺了。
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
  <h2>教师模式 · 18.3.2 异分母分式的加减</h2>
  <p>2024 人教版八上第十八章 18.3 第 2 课时（p155–157）。核对日期 2026-12-03。</p>

  <h3>本节目标</h3>
  <p>会找最简公分母；会把异分母分式通分后相加减；分母是多项式时先看能不能因式分解。</p>

  <h3>3 分钟开场</h3>
  <p>先算 1/2＋1/3。学生说通分，问：为什么公分母取 6，不取 12？把数换成分式：1/(2x)＋1/(3x)，公分母同样取 6x。</p>

  <h3>板书提纲</h3>
  <ol>
    <li>最简公分母：系数最小公倍数，相同字母最高次幂，只在一个分母中出现的字母也要取。</li>
    <li>通分：分子分母同乘缺少的因式。</li>
    <li>同分母后，分母不变，分子相加减。</li>
    <li>分母是多项式：先因式分解，再找最简公分母。</li>
  </ol>

  <h3>易错点</h3>
  <ol>
    <li>直接把分子分母分别相加。</li>
    <li>最简公分母多乘，例如把 (x－1)(x＋1) 写成 (x－1)²(x＋1)。</li>
    <li>只给分母乘，忘了分子也要乘。</li>
    <li>分子相减不加括号。</li>
  </ol>

  <h3>与中考的衔接</h3>
  <p>吉林省卷 2023 年第 21 题以补全通分的形式考最简公分母；2024 年长春第 22 题的分式减法也要先通分。通分是分式加减的核心动作。</p>

  <h3>课后 1 题</h3>
  <p>计算 1/(x－2)＋1/(x＋2)。答：＝(x＋2＋x－2)/(x²－4)＝2x/(x²－4)。</p>

  <h3>离线使用</h3>
  <p>本页单文件，无网络请求；手机竖屏可用，投影模式在右上角，按 T 开教师模式。</p>
"""

SCRIPT = GEO_JS + ALG_JS + FRAC_JS + r"""
(function () {
  "use strict";
  var $ = C6.$;

  /* ---------- 屏 1：选最简公分母 ---------- */
  var lcdDone = false;
  var lcdChain = G.chain({
    root: $("lcdChain"),
    steps: [
      { expr: "最简公分母是 6x", basis: "依据：系数 2、3 的最小公倍数是 6，字母 x 取一次" },
      { expr: "1/(2x)＝3/(6x)，1/(3x)＝2/(6x)", basis: "依据：分子分母同乘缺少的因式" },
      { expr: "3/(6x)＋2/(6x)＝5/(6x)", basis: "依据：同分母相加，分母不变" }
    ]
  });
  function resetLcd() {
    lcdDone = false;
    $("lcdNumA").textContent = "1";
    $("lcdDenA").textContent = "2x";
    $("lcdNumB").textContent = "1";
    $("lcdDenB").textContent = "3x";
    $("lcdNumR").textContent = "?";
    $("lcdDenR").textContent = "?";
    $("lcdReadout").className = "readout";
    $("lcdReadout").innerHTML = "<b>分母不同，先通分</b><small>选一个最简公分母</small>";
    var bs = $("lcdChoices").querySelectorAll("button");
    for (var i = 0; i < bs.length; i++) bs[i].className = "";
  }
  $("lcdChoices").addEventListener("click", function (ev) {
    var b = ev.target;
    if (!b || b.tagName !== "BUTTON" || lcdDone) return;
    var key = b.getAttribute("data-lcd");
    var fb = $("lcdFb");
    if (key === "6x") {
      lcdDone = true;
      b.className = "is-ok";
      $("lcdNumA").textContent = "3";
      $("lcdDenA").textContent = "6x";
      $("lcdNumB").textContent = "2";
      $("lcdDenB").textContent = "6x";
      $("lcdNumR").textContent = "5";
      $("lcdDenR").textContent = "6x";
      $("lcdReadout").className = "readout";
      $("lcdReadout").innerHTML = "<b>5/(6x)</b><small>3/(6x)＋2/(6x)＝5/(6x)</small>";
      fb.className = "fbline";
      fb.innerHTML = "<b>对。</b>6x 是最简公分母：3/(6x) 与 2/(6x) 分母相同，分子相加得 5。";
      lcdChain.go(2);
    } else {
      b.className = "is-bad";
      fb.className = "fbline is-bad";
      fb.innerHTML = key === "6x2"
        ? "<b>6x² 不是最简。</b>字母 x 取最高次幂一次就够，多乘了 x。"
        : "<b>5x 不是公分母。</b>5 不是 2 与 3 的公倍数，通分后分母不统一。";
    }
  });
  resetLcd();

  /* ---------- 屏 2：多项式分母 ---------- */
  var polyDone = false;
  var polyChain = G.chain({
    root: $("polyChain"),
    steps: [
      { expr: "最简公分母是 (x－1)(x＋1)", basis: "依据：两个分母没有公因式" },
      { expr: "1/(x－1)＝(x＋1)/(x²－1)，1/(x＋1)＝(x－1)/(x²－1)", basis: "依据：分子分母同乘缺少的因式" },
      { expr: "分子相加：(x＋1)＋(x－1)＝2x", basis: "依据：同分母相加，合并同类项" },
      { expr: "＝2x/(x²－1)", basis: "依据：结果化成最简" }
    ]
  });
  function resetPoly() {
    polyDone = false;
    $("polyExpr").innerHTML = '<div class="fracrow"><div class="frac"><div class="num">1</div><div class="fracbar"></div><div class="den">x－1</div></div><span class="op">＋</span><div class="frac"><div class="num">1</div><div class="fracbar"></div><div class="den">x＋1</div></div></div>';
    $("polyReadout").className = "readout";
    $("polyReadout").innerHTML = "<b>先找最简公分母</b><small>两个分母没有公因式，取它们的积</small>";
    $("polyBtn").disabled = false;
  }
  $("polyBtn").addEventListener("click", function () {
    if (polyDone) return;
    polyDone = true;
    $("polyExpr").innerHTML = '<div class="fracrow"><div class="frac"><div class="num">x＋1</div><div class="fracbar"></div><div class="den">(x－1)(x＋1)</div></div><span class="op">＋</span><div class="frac"><div class="num">x－1</div><div class="fracbar"></div><div class="den">(x－1)(x＋1)</div></div><span class="op">＝</span><div class="frac"><div class="num">2x</div><div class="fracbar"></div><div class="den">x²－1</div></div></div>';
    $("polyReadout").className = "readout";
    $("polyReadout").innerHTML = "<b>2x/(x²－1)</b><small>通分后分子 (x＋1)＋(x－1)＝2x，分母 (x－1)(x＋1)＝x²－1</small>";
    $("polyBtn").disabled = true;
    polyChain.go(3);
  });
  $("polyReset").addEventListener("click", resetPoly);
  resetPoly();
})();
"""

MIS = mis_block([
    ("分子分母分别相加", "1/(2x)＋1/(3x) <b>不是</b> 2/(5x)；异分母要先通分。"),
    ("最简公分母多乘", "1/(x－1) 与 1/(x＋1) 的最简公分母是 <b>(x－1)(x＋1)</b>，不是 (x－1)²(x＋1)。"),
    ("只乘分母", "通分时分子也要乘同一个因式，否则分式的值变了。"),
    ("通分后忘加括号", "分子相减时，(x＋1)－(x－1) 要先加括号，再去括号。"),
])

SECTIONS = SECTIONS.replace("__MIS__", MIS).replace("__QUIZ__", quiz_block(_QUIZ))
