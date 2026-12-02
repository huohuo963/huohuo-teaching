# -*- coding: utf-8 -*-
"""18.1.2 分式的基本性质（同乘同除 + 约分块抵消）"""

from geo import GEO_CSS, GEO_JS, ALG_CSS, ALG_JS
from _base import quiz_block, mis_block
from _frac import FRAC_CSS, FRAC_JS

TITLE = "分式的基本性质"
SUBTITLE = "分子分母同乘或同除以一个不等于 0 的整式，分式的值不变；反过来用就是约分。"

GOAL = "拖滑杆让分子分母同时乘 C，看积木块成倍增加而值不变；再点「约去 3x」，把 6x²/9x 约成最简分式。对应课本 p140–145。"

EXTRA_CSS = GEO_CSS + ALG_CSS + FRAC_CSS + r"""
  .blocklabel { margin: 6px 0 2px; text-align: center; font-size: 12.5px; color: var(--ink3); }
  .blocklabel b { color: var(--brand); }
"""

_QUIZ = [
    {
        "stem": "分式的基本性质中，分子、分母同乘（或同除以）的整式必须（　）",
        "opts": [("大于 0", False), ("不等于 0", True), ("是单项式", False), ("含有字母", False)],
        "fb": "同乘或同除以的整式必须不等于 0，否则分母可能变成 0，分式就无意义了。",
    },
    {
        "stem": "约分 6x²/(9x) 的结果是（　）",
        "opts": [("2x/3", True), ("2x²/3x", False), ("3x/2", False), ("2/3", False)],
        "fb": "6x²＝2·3·x·x，9x＝3·3·x，公因式 3x；同除以 3x 得 2x/3（x≠0）。",
    },
    {
        "stem": "下列分式中，是最简分式的是（　）",
        "opts": [("2x/(4x)", False), ("x²/x", False), ("(x＋1)/(x－1)", True), ("(x＋2)/(x²－4)", False)],
        "fb": "最简分式的分子与分母没有公因式。(x＋1)/(x－1) 不能再约；其余都能约分。",
    },
    {
        "stem": "分式 1/(2x) 与 1/(3x) 的最简公分母是（　）",
        "opts": [("5x", False), ("6x", True), ("6x²", False), ("2x·3x", False)],
        "fb": "系数取 2、3 的最小公倍数 6，字母 x 取最高次幂 1，所以最简公分母是 6x。",
    },
    {
        "stem": "把 (x＋1)/(x－2) 的分子、分母都乘 3，分式的值（　）",
        "opts": [("变大", False), ("变小", False), ("不变", True), ("变为 0", False)],
        "fb": "分子分母同乘 3，相当于乘 3/3＝1，分式的值不变。",
    },
]

SECTIONS = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>同乘同除：2/3 还是 2/3</h2></div>
    <p class="sec-sub">拖滑杆改变 C，分子、分母各自变成 C 倍，积木块成倍增加；分式的值没有变。</p>
    <div class="card">
      <div class="fracbox">
        <p class="blocklabel">分子 <b>2C</b></p>
        <div class="blocks" id="basicNum"></div>
        <div class="fracln"></div>
        <p class="blocklabel">分母 <b>3C</b></p>
        <div class="blocks" id="basicDen"></div>
      </div>
      <div class="slider-row">
        <label for="basicC">同时乘 C</label>
        <input id="basicC" type="range" min="1" max="4" step="1" value="2">
        <span class="slider-val" id="basicCVal">C＝1</span>
      </div>
      <div class="readout" id="basicReadout"></div>
      <p class="note"><b>课本 p140：</b>分式的分子与分母同乘（或除以）一个不等于 0 的整式，分式的值不变。</p>
      <div id="basicChain"></div>
    </div>
  </section>

  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>约分：把公因式成对划掉</h2></div>
    <p class="sec-sub">6x² 与 9x 都拆成积木块。找一找：分子、分母都有的因式是什么？</p>
    <div class="card">
      <div class="fracbox">
        <div class="chips" id="redNum"></div>
        <div class="fracln"></div>
        <div class="chips" id="redDen"></div>
      </div>
      <div class="chiprow">
        <button class="btn btn--primary" type="button" id="redBtn">约去 3x</button>
        <button class="btn" type="button" id="redReset">重置</button>
      </div>
      <div class="readout" id="redReadout"></div>
      <p class="note"><b>最简分式：</b>分子与分母没有公因式的分式。约分要约到最简为止。</p>
      <div id="redChain"></div>
    </div>
  </section>

  <section id="s03">
    <div class="sec-head"><span class="sec-no">03</span><h2>四个常见错误</h2></div>
    __MIS__
  </section>

  <section id="s04">
    <div class="sec-head"><span class="sec-no">04</span><h2>小结与中考连接</h2></div>
    <div class="conclusion">
      基本性质一句话：<b>同乘同除一个不为 0 的整式，值不变</b>。正着用是通分，反着用是约分。
      <p class="transfer"><b>最容易丢分：</b>只给分子乘、忘了分母；约分时把加减项直接划掉；最简公分母漏掉只在某个分母中出现的字母。</p>
      <div class="exam">
        <b>长春真题回看：</b>2024 年长春第 22 题先做分式的减法，再代入求值，中间要用通分与约分；吉林省卷 2023 年第 21 题直接考补全通分过程。基本性质不熟，这两类题都会卡住。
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
  <h2>教师模式 · 18.1.2 分式的基本性质</h2>
  <p>2024 人教版八上第十八章 18.1.2（p140–145）。核对日期 2026-12-03。</p>

  <h3>本节目标</h3>
  <p>理解分式的基本性质；会用基本性质约分、通分；知道最简分式与最简公分母。</p>

  <h3>3 分钟开场</h3>
  <p>先写 2/3，再写 4/6、6/9，问：这些分数相等吗？为什么？把 2、3 换成含字母的分式，得到同样的性质：分子分母同乘同一个不为 0 的整式，值不变。</p>

  <h3>板书提纲</h3>
  <ol>
    <li>A/B＝(A·C)/(B·C)＝(A÷C)/(B÷C)，C≠0。</li>
    <li>约分：找公因式，分子分母同除以公因式。</li>
    <li>最简分式：分子分母没有公因式。</li>
    <li>通分：找最简公分母，分子分母同乘适当的整式。</li>
  </ol>

  <h3>易错点</h3>
  <ol>
    <li>只乘分子或只乘分母。</li>
    <li>把分子中的加减项直接划掉，例如 (x＋1)/(x＋2) 写成 1/2。</li>
    <li>约分后忘记写 x≠0 等分母条件。</li>
    <li>最简公分母漏掉只在一个分母中出现的字母。</li>
  </ol>

  <h3>与中考的衔接</h3>
  <p>吉林省卷 2023 年第 21 题以补全通分过程的形式考基本性质；2024 年长春第 22 题的分式减法也要先通分。模型里把「同乘」和「约分」分成两屏，先看清值不变，再练约分。</p>

  <h3>课后 1 题</h3>
  <p>约分 (12x²y)/(18xy²)。答：公因式 6xy，结果是 2x/(3y)（x≠0，y≠0）。</p>

  <h3>离线使用</h3>
  <p>本页单文件，无网络请求；手机竖屏可用，投影模式在右上角，按 T 开教师模式。</p>
"""

SCRIPT = GEO_JS + ALG_JS + FRAC_JS + r"""
(function () {
  "use strict";
  var $ = C6.$;

  /* ---------- 屏 1：同乘 C ---------- */
  var basicNum = $("basicNum"), basicDen = $("basicDen");
  var basicC = $("basicC");
  var basicChain = G.chain({
    root: $("basicChain"),
    steps: [
      { expr: "2/3 的分子、分母同乘 C", basis: "依据：分式的基本性质" },
      { expr: "＝(2C)/(3C)，C≠0", basis: "依据：同乘一个不为 0 的整式" },
      { expr: "积木块变多，分式的值不变", basis: "依据：3C 分之 2C 仍等于 2/3" }
    ]
  });
  function renderBasic() {
    var c = parseInt(basicC.value, 10);
    var htmlN = "", htmlD = "", k;
    for (k = 0; k < 2 * c; k++) htmlN += '<span class="blk"></span>';
    for (k = 0; k < 3 * c; k++) htmlD += '<span class="blk blk--den"></span>';
    basicNum.innerHTML = htmlN;
    basicDen.innerHTML = htmlD;
    $("basicCVal").textContent = "C＝" + c;
    $("basicReadout").innerHTML = "<b>2/3 ＝ " + (2 * c) + "/" + (3 * c) + "</b><small>分子分母都乘 " + c + "，分式的值不变</small>";
  }
  basicC.addEventListener("input", renderBasic);
  renderBasic();

  /* ---------- 屏 2：约分 6x²/9x ---------- */
  var redNum = $("redNum"), redDen = $("redDen");
  var redDone = false;
  var numFactors = ["2", "x", "3", "x"];
  var denFactors = ["3", "3", "x"];
  var numGone = [false, false, false, false];
  var denGone = [false, false, false];
  var redChain = G.chain({
    root: $("redChain"),
    steps: [
      { expr: "6x²＝2·3·x·x，9x＝3·3·x", basis: "依据：把分子、分母分别写成积" },
      { expr: "公因式是 3x", basis: "依据：系数最大公约数 3，相同字母 x 取最低次幂" },
      { expr: "同除以 3x，得 2x/3（x≠0）", basis: "依据：分式的基本性质" }
    ]
  });
  function renderRed() {
    var hn = "", hd = "", k;
    var dot = '<span class="chipdot">·</span>';
    for (k = 0; k < numFactors.length; k++) {
      if (k) hn += dot;
      hn += '<span class="chipf' + (numGone[k] ? " is-gone" : "") + '">' + numFactors[k] + "</span>";
    }
    for (k = 0; k < denFactors.length; k++) {
      if (k) hd += dot;
      hd += '<span class="chipf' + (denGone[k] ? " is-gone" : "") + '">' + denFactors[k] + "</span>";
    }
    redNum.innerHTML = hn;
    redDen.innerHTML = hd;
    if (redDone) {
      $("redReadout").className = "readout";
      $("redReadout").innerHTML = "<b>6x²/9x ＝ (2·x)/3</b><small>公因式 3x 已约去，结果是 2x/3（x≠0）</small>";
      $("redBtn").disabled = true;
      redChain.go(2);
    } else {
      $("redReadout").className = "readout";
      $("redReadout").innerHTML = "<b>6x²/9x ＝ (2·3·x·x)/(3·3·x)</b><small>分子 2·3·x·x，分母 3·3·x；先找公因式</small>";
      $("redBtn").disabled = false;
      redChain.go(0);
    }
  }
  $("redBtn").addEventListener("click", function () {
    if (redDone) return;
    redDone = true;
    numGone[2] = true; numGone[3] = true;
    denGone[1] = true; denGone[2] = true;
    renderRed();
  });
  $("redReset").addEventListener("click", function () {
    redDone = false;
    numGone = [false, false, false, false];
    denGone = [false, false, false];
    renderRed();
  });
  renderRed();
})();
"""

MIS = mis_block([
    ("只乘分子或只乘分母", "同乘 C 时，分子分母都要乘。只乘一边，分式的值就变了。"),
    ("把加减项直接划掉", "(x＋1)/(x＋2) <b>不能</b>约成 1/2；约分约的是<b>公因式</b>，不是相同的项。"),
    ("约分不约到最简", "6x²/9x 只约 x 得 6x/9，还没完；要继续约 3，得 <b>2x/3</b>。"),
    ("最简公分母漏字母", "1/(2x) 与 1/(3x) 的最简公分母是 <b>6x</b>，不是 6x²；字母取最高次幂。"),
])

SECTIONS = SECTIONS.replace("__MIS__", MIS).replace("__QUIZ__", quiz_block(_QUIZ))
