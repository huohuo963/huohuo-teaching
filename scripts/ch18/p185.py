# -*- coding: utf-8 -*-
"""18.5 分式方程（去分母 + 验根 + 增根）"""

from geo import GEO_CSS, GEO_JS, ALG_CSS, ALG_JS
from _base import quiz_block, mis_block
from _frac import FRAC_CSS, FRAC_JS

TITLE = "分式方程"
SUBTITLE = "去分母把分式方程变成整式方程；解完必须验根，使最简公分母为 0 的解是增根。"

GOAL = "点「下一步」看 2/(x−3)＝3/x 怎样去分母、求解、验根；再看 1/(x−5)＝10/(x²−25) 为什么无解。对应课本 p164–169。"

EXTRA_CSS = GEO_CSS + ALG_CSS + FRAC_CSS + r"""
  .eqline { margin-top: 12px; padding: 12px 14px; border: 1px solid var(--line); border-radius: 9px; background: #fffdf8; font-family: var(--serif); font-size: 19px; line-height: 1.9; }
"""

_QUIZ = [
    {
        "stem": "解分式方程的第一步通常是（　）",
        "opts": [("去分母，乘最简公分母", True), ("直接移项", False), ("两边平方", False), ("先约分", False)],
        "fb": "分式方程先去分母，把它化为整式方程；两边同乘最简公分母。",
    },
    {
        "stem": "方程 2/(x－3)＝3/x 的解是（　）",
        "opts": [("x＝9", True), ("x＝3", False), ("x＝0", False), ("无解", False)],
        "fb": "去分母得 2x＝3(x－3)，解得 x＝9；x＝9 时 x(x－3)＝54≠0，所以是原方程的解。",
    },
    {
        "stem": "分式方程验根的方法是（　）",
        "opts": [("代入最简公分母，看是否为 0", True), ("代入原方程左边", False), ("只看分子", False), ("不用验根", False)],
        "fb": "把整式方程的解代入最简公分母；不为 0 才是原方程的解。",
    },
    {
        "stem": "若整式方程的解使最简公分母为 0，则这个解叫作原方程的（　）",
        "opts": [("增根", True), ("正根", False), ("唯一解", False), ("系数", False)],
        "fb": "使最简公分母为 0 的解是增根，必须舍去。",
    },
    {
        "stem": "方程 1/(x－5)＝10/(x²－25) 的解的情况是（　）",
        "opts": [("无解", True), ("x＝5", False), ("x＝－5", False), ("x＝10", False)],
        "fb": "去分母得 x＋5＝10，x＝5；但 x＝5 时 x－5＝0，是增根，所以原方程无解。",
    },
]

SECTIONS = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>去分母、求解、验根：2/(x－3)＝3/x</h2></div>
    <p class="sec-sub">点「下一步」逐步走。注意最后一步：解出来的 x 要代回最简公分母。</p>
    <div class="card">
      <div class="eqline" id="eqLine">原方程：2/(x－3)＝3/x</div>
      <div id="eqChain"></div>
      <div class="readout" id="eqResult"></div>
    </div>
  </section>

  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>增根撞错：1/(x－5)＝10/(x²－25)</h2></div>
    <p class="sec-sub">解出来的 x 让分母变成 0，它就不是原方程的解。看看到底发生了什么。</p>
    <div class="card">
      <div class="eqline" id="incLine">原方程：1/(x－5)＝10/(x²－25)</div>
      <div id="incChain"></div>
      <div class="readout" id="incResult"></div>
      <div id="incBadge" class="statusbad is-mid">等待验根</div>
    </div>
  </section>

  <section id="s03">
    <div class="sec-head"><span class="sec-no">03</span><h2>四个常见错误</h2></div>
    __MIS__
  </section>

  <section id="s04">
    <div class="sec-head"><span class="sec-no">04</span><h2>小结与中考连接</h2></div>
    <div class="conclusion">
      解分式方程三步：<b>去分母 → 解整式方程 → 验根</b>。验根只看最简公分母，等于 0 就是增根，必须舍去。
      <p class="transfer"><b>最容易丢分：</b>去分母漏乘不含分母的项；忘记变号；不验根；把增根当成解写进答案。</p>
      <div class="exam">
        <b>长春真题回看：</b>分式方程是分式化简之后的「方程版」。2024 年长春第 22 题先化简再代入，和这里「先化整式、再代回检验」的顺序是一致的。验根这一步，是分式方程独有的得分点。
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
  <h2>教师模式 · 18.5 分式方程</h2>
  <p>2024 人教版八上第十八章 18.5（p164–169）。核对日期 2026-12-03。</p>

  <h3>本节目标</h3>
  <p>理解分式方程的定义；掌握去分母解分式方程的步骤；理解增根产生的原因，会验根。</p>

  <h3>3 分钟开场</h3>
  <p>先写 2/(x－3)＝3/x，问：分母里有未知数，能不能直接移项？想办法把分母去掉。两边同乘 x(x－3)，得到整式方程，再解。</p>

  <h3>板书提纲</h3>
  <ol>
    <li>分式方程：分母中含未知数的方程。</li>
    <li>去分母：两边同乘最简公分母。</li>
    <li>解整式方程。</li>
    <li>验根：代入最简公分母，等于 0 则为增根。</li>
  </ol>

  <h3>易错点</h3>
  <ol>
    <li>去分母时漏乘不含分母的项。</li>
    <li>去括号、移项时符号错。</li>
    <li>不验根，把增根当解。</li>
    <li>验根只代原方程一边，不代最简公分母。</li>
  </ol>

  <h3>与中考的衔接</h3>
  <p>长春卷的分式题以化简求值为主，但分式方程是「化整式再代回」的同一套思路；验根是分式方程特有的步骤，也是易错点。</p>

  <h3>课后 1 题</h3>
  <p>解方程 1/(x－1)＝2/(x＋1)。答：去分母得 x＋1＝2(x－1)，解得 x＝3；x＝3 时 (x－1)(x＋1)＝8≠0，所以 x＝3 是原方程的解。</p>

  <h3>离线使用</h3>
  <p>本页单文件，无网络请求；手机竖屏可用，投影模式在右上角，按 T 开教师模式。</p>
"""

SCRIPT = GEO_JS + ALG_JS + FRAC_JS + r"""
(function () {
  "use strict";
  var $ = C6.$;

  /* ---------- 屏 1：有解 ---------- */
  var eqChain = G.chain({
    root: $("eqChain"),
    steps: [
      { expr: "原方程：2/(x－3)＝3/x", basis: "依据：分母含未知数，是分式方程" },
      { expr: "最简公分母：x(x－3)", basis: "依据：两个分母 x－3 与 x 的积" },
      { expr: "两边同乘 x(x－3)：2x＝3(x－3)", basis: "依据：去分母，每一项都要乘" },
      { expr: "解整式方程：2x＝3x－9，得 x＝9", basis: "依据：移项、合并同类项" },
      { expr: "验根：x＝9 时，x(x－3)＝54≠0", basis: "依据：代入最简公分母" },
      { expr: "所以 x＝9 是原方程的解", basis: "依据：分母不为 0" }
    ],
    onStep: function (i) {
      var box = $("eqResult");
      if (i >= 4) {
        box.className = "readout";
        box.innerHTML = "<b>x＝9</b><small>验根通过：最简公分母 54≠0，x＝9 是原方程的解</small>";
      } else if (i === 2) {
        box.className = "readout";
        box.innerHTML = "<b>去分母</b><small>每一项都要乘 x(x－3)，右边的 3/x 乘完变成 3(x－3)</small>";
      } else {
        box.className = "readout";
        box.innerHTML = "<b>还没验根</b><small>继续点「下一步」</small>";
      }
    }
  });
  eqChain.go(0);

  /* ---------- 屏 2：增根 ---------- */
  var incChain = G.chain({
    root: $("incChain"),
    steps: [
      { expr: "原方程：1/(x－5)＝10/(x²－25)", basis: "依据：分母含未知数" },
      { expr: "x²－25＝(x－5)(x＋5)，最简公分母 (x－5)(x＋5)", basis: "依据：先把分母因式分解" },
      { expr: "去分母：x＋5＝10", basis: "依据：两边同乘 (x－5)(x＋5)" },
      { expr: "解得 x＝5", basis: "依据：解整式方程" },
      { expr: "验根：x＝5 时，(x－5)(x＋5)＝0", basis: "依据：代入最简公分母" },
      { expr: "x＝5 是增根，原方程无解", basis: "依据：分母为 0，必须舍去" }
    ],
    onStep: function (i) {
      var box = $("incResult"), badge = $("incBadge");
      if (i >= 5) {
        box.className = "readout is-bad";
        box.innerHTML = "<b>原方程无解</b><small>x＝5 使最简公分母为 0，是增根，不是原方程的解</small>";
        badge.className = "statusbad is-bad";
        badge.textContent = "增根：分母为 0，舍去";
      } else if (i === 3) {
        box.className = "readout";
        box.innerHTML = "<b>x＝5</b><small>这只是整式方程的解，还不能算原方程的解</small>";
        badge.className = "statusbad is-mid";
        badge.textContent = "等待验根";
      } else {
        box.className = "readout";
        box.innerHTML = "<b>先别下结论</b><small>继续点「下一步」，最后必须验根</small>";
        badge.className = "statusbad is-mid";
        badge.textContent = "等待验根";
      }
    }
  });
  incChain.go(0);
})();
"""

MIS = mis_block([
    ("去分母漏乘", "两边同乘最简公分母时，<b>每一项</b>都要乘，不含分母的项也不能漏。"),
    ("忘记验根", "解出整式方程的根后，必须代入<b>最简公分母</b>；等于 0 就是增根。"),
    ("把增根当解", "使最简公分母为 0 的解要<b>舍去</b>；舍去后没有其他解，就写「原方程无解」。"),
    ("验根只代一边", "验根看的是<b>最简公分母</b>，不是只看原方程左边或右边。"),
])

SECTIONS = SECTIONS.replace("__MIS__", MIS).replace("__QUIZ__", quiz_block(_QUIZ))
