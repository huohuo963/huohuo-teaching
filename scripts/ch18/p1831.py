# -*- coding: utf-8 -*-
"""18.3.1 同分母分式的加减（分子合并 + 减号加括号）"""

from geo import GEO_CSS, GEO_JS, ALG_CSS, ALG_JS
from _base import quiz_block, mis_block
from _frac import FRAC_CSS, FRAC_JS

TITLE = "同分母分式的加减"
SUBTITLE = "分母不变，只把分子相加减；分子是多项式时，减号后面先加括号。"

GOAL = "在同一组分母为 x−2 的分式上切换加号、减号，看分子怎样合并；减号后面必须加括号。对应课本 p152–154。"

EXTRA_CSS = GEO_CSS + ALG_CSS + FRAC_CSS + r"""
  .bigop { font-family: var(--serif); font-size: 26px; color: var(--brand-deep); }
"""

_QUIZ = [
    {
        "stem": "同分母分式相加减，分母（　）",
        "opts": [("不变", True), ("相加", False), ("相乘", False), ("取最大", False)],
        "fb": "同分母分式相加减，分母不变，只把分子相加减。",
    },
    {
        "stem": "计算 (x＋1)/(x－2)＋(x－3)/(x－2) 的结果是（　）",
        "opts": [("(2x－2)/(x－2)", True), ("(2x－2)/(2x－4)", False), ("(2x＋2)/(x－2)", False), ("(x－2)/(x－2)", False)],
        "fb": "分母不变，分子相加：(x＋1)＋(x－3)＝2x－2，所以是 (2x－2)/(x－2)。",
    },
    {
        "stem": "计算 (x＋1)/(x－2)－(x－3)/(x－2) 的结果是（　）",
        "opts": [("4/(x－2)", True), ("－2/(x－2)", False), ("(2x－2)/(x－2)", False), ("4/(2x－4)", False)],
        "fb": "分子相减要加括号：(x＋1)－(x－3)＝x＋1－x＋3＝4，所以是 4/(x－2)。",
    },
    {
        "stem": "分子相减时，正确的做法是（　）",
        "opts": [("直接去掉括号", False), ("给第二个分子加括号", True), ("分母也相减", False), ("只减第一项", False)],
        "fb": "减号后面是多项式，先加括号，再按去括号法则变号。",
    },
    {
        "stem": "下列计算正确的是（　）",
        "opts": [
            ("a/c＋b/c＝(a＋b)/c", True),
            ("a/c＋b/c＝(a＋b)/(2c)", False),
            ("a/c－b/c＝(a－b)/c，不用括号", False),
            ("a/c＋b/d＝(a＋b)/(c＋d)", False),
        ],
        "fb": "同分母分母不变，分子相加减；异分母不能直接加分子分母。",
    },
]

SECTIONS = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>分子合并：(x＋1)/(x－2) 与 (x－3)/(x－2)</h2></div>
    <p class="sec-sub">分母都是 x－2，分母不动。切换加号、减号，看分子怎样合并；减号时注意括号。</p>
    <div class="card">
      <div class="fracbox">
        <div class="fracrow">
          <div class="frac"><div class="num">x＋1</div><div class="fracbar"></div><div class="den">x－2</div></div>
          <span class="op" id="opSign">＋</span>
          <div class="frac"><div class="num">x－3</div><div class="fracbar"></div><div class="den">x－2</div></div>
          <span class="op">＝</span>
          <div class="frac"><div class="num" id="sumNum">2x－2</div><div class="fracbar"></div><div class="den">x－2</div></div>
        </div>
      </div>
      <div class="choice-row">
        <button class="btn btn--primary" type="button" id="plusBtn">用加号 ＋</button>
        <button class="btn" type="button" id="minusBtn">用减号 －</button>
      </div>
      <div class="readout" id="sameReadout"></div>
      <p class="note"><b>课本 p152：</b>同分母分式相加减，分母不变，把分子相加减。</p>
      <div id="sameChain"></div>
    </div>
  </section>

  <section id="s03">
    <div class="sec-head"><span class="sec-no">03</span><h2>四个常见错误</h2></div>
    __MIS__
  </section>

  <section id="s04">
    <div class="sec-head"><span class="sec-no">04</span><h2>小结与中考连接</h2></div>
    <div class="conclusion">
      同分母加减只有一句话：<b>分母不变，分子相加减</b>。分子是多项式，先加括号，再去括号合并。
      <p class="transfer"><b>最容易丢分：</b>分母也相加；减号后面不加括号；合并同类项时符号错；结果能约分却不约。</p>
      <div class="exam">
        <b>长春真题回看：</b>吉林省卷 2021 年第 25 题直接考同分母分式加减；2024 年长春第 22 题的分式减法，也要先通分再合并分子。先把同分母这一关走稳，异分母才不会乱。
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
  <h2>教师模式 · 18.3.1 同分母分式的加减</h2>
  <p>2024 人教版八上第十八章 18.3 第 1 课时（p152–154）。核对日期 2026-12-03。</p>

  <h3>本节目标</h3>
  <p>掌握同分母分式加减法则；分子是多项式时会加括号、去括号、合并同类项；结果能约分时会约分。</p>

  <h3>3 分钟开场</h3>
  <p>先算 2/7＋3/7，再算 5/9－2/9。问：分母变了吗？把数换成分式，法则完全一样：分母不变，分子相加减。</p>

  <h3>板书提纲</h3>
  <ol>
    <li>a/c±b/c＝(a±b)/c，c≠0。</li>
    <li>分子是多项式：先加括号，再去括号。</li>
    <li>合并同类项，结果化成最简。</li>
    <li>减号后面尤其要加括号。</li>
  </ol>

  <h3>易错点</h3>
  <ol>
    <li>分母也相加，写成 (a＋b)/(2c)。</li>
    <li>减法不加括号，把 x＋1－x－3 算成 －2。</li>
    <li>只减第一项，后面的项忘记变号。</li>
    <li>结果能约分却没有约到最简。</li>
  </ol>

  <h3>与中考的衔接</h3>
  <p>吉林省卷 2021 年第 25 题直接考同分母分式加减；长春卷的分式化简求值也常以同分母加减为最后一步。</p>

  <h3>课后 1 题</h3>
  <p>计算 (2x＋1)/(x－1)－(x－2)/(x－1)。答：＝(2x＋1－x＋2)/(x－1)＝(x＋3)/(x－1)。</p>

  <h3>离线使用</h3>
  <p>本页单文件，无网络请求；手机竖屏可用，投影模式在右上角，按 T 开教师模式。</p>
"""

SCRIPT = GEO_JS + ALG_JS + FRAC_JS + r"""
(function () {
  "use strict";
  var $ = C6.$;
  var sameChain = G.chain({
    root: $("sameChain"),
    steps: [
      { expr: "分母不变，只把分子相加减", basis: "依据：同分母分式加减法则" },
      { expr: "减号后面先加括号：(x＋1)－(x－3)", basis: "依据：括号前是减号，去括号要变号" },
      { expr: "加：2x－2；减：4", basis: "依据：合并同类项" }
    ]
  });

  function setOp(op) {
    $("opSign").textContent = op;
    var plus = op === "＋";
    $("plusBtn").className = plus ? "btn btn--primary" : "btn";
    $("minusBtn").className = plus ? "btn" : "btn btn--primary";
    if (plus) {
      $("sumNum").textContent = "2x－2";
      $("sameReadout").className = "readout";
      $("sameReadout").innerHTML = "<b>(2x－2)/(x－2)</b><small>分子相加：x＋1＋x－3＝2x－2；分母 x－2 不变</small>";
    } else {
      $("sumNum").textContent = "4";
      $("sameReadout").className = "readout";
      $("sameReadout").innerHTML = "<b>4/(x－2)</b><small>先加括号：x＋1－(x－3)＝x＋1－x＋3＝4；分母不变</small>";
    }
  }
  $("plusBtn").addEventListener("click", function () { setOp("＋"); });
  $("minusBtn").addEventListener("click", function () { setOp("－"); });
  setOp("＋");
})();
"""

MIS = mis_block([
    ("分母也相加", "(a/c)＋(b/c) <b>不是</b> (a＋b)/(2c)；同分母时分母保持不变。"),
    ("减法不加括号", "(x＋1)－(x－3)＝x＋1－x＋3＝<b>4</b>，不是 x＋1－x－3＝－2。"),
    ("只减第一项", "减号后面每一项都要变号，不能只改第一项。"),
    ("结果不约分", "合并后若分子分母还有公因式，要<b>约到最简</b>。"),
])

SECTIONS = SECTIONS.replace("__MIS__", MIS).replace("__QUIZ__", quiz_block(_QUIZ))
