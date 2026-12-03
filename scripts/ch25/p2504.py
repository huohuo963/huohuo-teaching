# -*- coding: utf-8 -*-
"""25.2.3 因式分解法：提公因式、十字相乘、方法选择。"""

from _base import quiz_block, mis_block
from _func import FUNC_CSS, FUNC_JS
from _frac import FRAC_CSS, FRAC_JS
from _rad import RAD_CSS, RAD_JS
from _eq25 import EQ_CSS, EQ_JS

TITLE = "因式分解法"
SUBTITLE = "把方程右边化为 0，左边分解成两个因式的积，再令每个因式为 0。"
GOAL = "先解 x²−3x＝0，学会提公因式，注意不能两边同除以 x；再解 x²−5x＋6＝0，学会十字相乘；最后根据方程特点选择最简解法。对应课本 p14–16。"

EXTRA_CSS = FUNC_CSS + FRAC_CSS + RAD_CSS + EQ_CSS

_QUIZ = [
    {
        "stem": "方程 x²−4x＝0 的解是（　）",
        "opts": [("x₁＝0，x₂＝4", True), ("x＝4", False), ("x＝0", False), ("x₁＝0，x₂＝−4", False)],
        "fb": "提公因式 x(x−4)＝0，所以 x＝0 或 x−4＝0，得 x₁＝0，x₂＝4。",
    },
    {
        "stem": "方程 x²−7x＋12＝0 的解是（　）",
        "opts": [("x₁＝3，x₂＝4", True), ("x₁＝−3，x₂＝−4", False), ("x₁＝2，x₂＝6", False), ("x₁＝1，x₂＝12", False)],
        "fb": "十字相乘：3×4＝12，3＋4＝7，分解为 (x−3)(x−4)＝0，所以 x₁＝3，x₂＝4。",
    },
    {
        "stem": "解方程 x²＝5x 时，正确的做法是（　）",
        "opts": [("移项后提公因式，不要直接除以 x", True), ("两边直接除以 x", False), ("两边开平方", False), ("直接写 x＝5", False)],
        "fb": "移项得 x²−5x＝0，提公因式 x(x−5)＝0；若直接除以 x，会丢掉根 x＝0。",
    },
    {
        "stem": "方程 (x−1)(x＋2)＝0 的解是（　）",
        "opts": [("x₁＝1，x₂＝−2", True), ("x₁＝−1，x₂＝2", False), ("x₁＝1，x₂＝2", False), ("x₁＝−1，x₂＝−2", False)],
        "fb": "两个因式的积为 0，至少一个为 0：x−1＝0 或 x＋2＝0，得 x₁＝1，x₂＝−2。",
    },
    {
        "stem": "方程 3x²−6x＝0 的解是（　）",
        "opts": [("x₁＝0，x₂＝2", True), ("x＝2", False), ("x₁＝0，x₂＝−2", False), ("x₁＝3，x₂＝6", False)],
        "fb": "提公因式 3x(x−2)＝0，所以 x＝0 或 x−2＝0，得 x₁＝0，x₂＝2。",
    },
]

SECTIONS = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>提公因式：x²−3x＝0</h2></div>
    <p class="sec-sub">右边已经是 0，左边可以提出公因式 x。</p>
    <div class="card">
      <div class="eq-main" id="gcfEq">x²−3x＝0<small>右边为 0，左边提公因式</small></div>
      <div class="qsteps" id="gcfSteps">
        <span><em>看右边</em>右边已经是 <b>0</b>，满足“两个因式的积等于 0”的形式。</span>
        <span><em>提公因式</em>左边提出 x：<b>x(x−3)＝0</b>。</span>
        <span><em>拆因式</em>两个因式的积为 0，至少一个为 0：<b>x＝0 或 x−3＝0</b>。</span>
        <span><em>写解</em>所以 <b>x₁＝0，x₂＝3</b>。</span>
      </div>
      <div class="readout" id="gcfReadout"></div>
      <div class="step-tools">
        <button class="btn btn--primary" type="button" id="gcfNext">下一步</button>
        <button class="btn" type="button" id="gcfReset">重来</button>
        <span class="step-count" id="gcfCount">第 0 / 4 步</span>
      </div>
      <p class="domain-note"><b>易错：</b>两边不能同除以 x。x 可能为 0，除以 x 会丢掉根 x＝0。</p>
    </div>
  </section>

  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>十字相乘：x²−5x＋6＝0</h2></div>
    <p class="sec-sub">找两个数，积是 6，和是 −5；点「下一步」看分解过程。</p>
    <div class="card">
      <div class="eq-main" id="crossEq">x²−5x＋6＝0<small>二次项系数是 1，尝试十字相乘</small></div>
      <div class="qsteps" id="crossSteps">
        <span><em>看右边</em>右边已经是 <b>0</b>，可以直接分解左边。</span>
        <span><em>找两数</em>积为 6、和为 −5 的两个数是 <b>−2 和 −3</b>。</span>
        <span><em>写分解</em>左边分解为 <b>(x−2)(x−3)＝0</b>。</span>
        <span><em>写解</em>x−2＝0 或 x−3＝0，所以 <b>x₁＝2，x₂＝3</b>。</span>
      </div>
      <div class="readout" id="crossReadout"></div>
      <div class="step-tools">
        <button class="btn btn--primary" type="button" id="crossNext">下一步</button>
        <button class="btn" type="button" id="crossReset">重来</button>
        <span class="step-count" id="crossCount">第 0 / 4 步</span>
      </div>
      <p class="domain-note"><b>依据：</b>十字相乘 x²＋(p＋q)x＋pq＝(x＋p)(x＋q)；这里 p＝−2，q＝−3。</p>
    </div>
  </section>

  <section id="s03">
    <div class="sec-head"><span class="sec-no">03</span><h2>选最简方法：先看方程长什么样</h2></div>
    <p class="sec-sub">点按钮切换三个方程，比较直接开平方、完全平方、十字相乘哪一种最快。</p>
    <div class="card">
      <div class="method-grid" id="methodPick">
        <button class="method is-on" type="button" data-m="1"><b>3x²−12＝0</b><em>缺一次项</em></button>
        <button class="method" type="button" data-m="2"><b>x²−4x＋4＝0</b><em>完全平方式</em></button>
        <button class="method" type="button" data-m="3"><b>x²−2x−3＝0</b><em>可十字相乘</em></button>
      </div>
      <div class="verdict" id="methodReadout"></div>
      <p class="domain-note"><b>顺序：</b>先看能不能直接开平方，再看能不能分解；都不行时再用公式法。</p>
    </div>
  </section>

  <section id="s04">
    <div class="sec-head"><span class="sec-no">04</span><h2>四个常见错误</h2></div>
    __MIS__
  </section>

  <section id="s05">
    <div class="sec-head"><span class="sec-no">05</span><h2>小结与中考连接</h2></div>
    <div class="conclusion">
      因式分解法的步骤：<b>右边化为 0 → 左边分解成两个因式的积 → 令每个因式为 0 → 解两个一元一次方程</b>。提公因式、平方差、完全平方、十字相乘都是常用分解方式。
      <p class="transfer"><b>最容易丢分：</b>两边同除以含未知数的因式；分解后不令每个因式为 0；符号写反；没有先化成右边为 0。</p>
      <div class="exam">
        <b>长春落点：</b>长春近五年常在选择题、填空题中考查因式分解法解方程，在解答题中与实际问题结合。命题人常设置“两边同除以 x”的陷阱，考查学生是否注意 x＝0 这个根。
      </div>
    </div>
  </section>

  <section id="quizSec">
    <div class="sec-head"><span class="sec-no">06</span><h2>当堂检测：5 题</h2></div>
    <p class="sec-sub">选中即判对错，下面有解析。做完可重做；不计入任何记录。</p>
    __QUIZ__
    <div class="quiz__bar">
      <span id="quizStat">已答 0 / 5 · 答对 0</span>
      <button class="btn" type="button" id="quizReset">重做</button>
    </div>
  </section>
"""

TEACHER = r"""
  <h2>教师模式 · 25.2.3 因式分解法</h2>
  <p>2024 人教版九上第二十五章 25.2.3（p14–16）。核对日期 2026-12-03。</p>

  <h3>本节目标</h3>
  <p>理解“两个因式的积为 0，至少一个因式为 0”；会用提公因式、十字相乘分解左边；会根据方程特点选择最简解法，避免两边同除以含未知数的因式。</p>

  <h3>3 分钟开场</h3>
  <p>先问“如果 ab＝0，那么 a、b 满足什么”，学生回答至少一个为 0。再出示 x²−3x＝0，引导提公因式；最后出示 x²＝5x，故意问“能不能两边除以 x”，让学生发现会丢掉 x＝0。</p>

  <h3>板书提纲</h3>
  <ol>
    <li>右边化为 0。</li>
    <li>左边分解成两个因式的积。</li>
    <li>令每个因式为 0，解两个一元一次方程。</li>
    <li>不能两边同除以含未知数的因式。</li>
  </ol>

  <h3>最容易错的地方</h3>
  <p>学生最容易在 x²＝5x 这类方程上直接除以 x，丢掉根 x＝0；也常在分解后只令一个因式为 0。屏幕上把“两个因式分别为 0”单独作为一步，强化书写。</p>

  <h3>易错点</h3>
  <ol>
    <li>两边同除以含未知数的因式。</li>
    <li>分解后不令每个因式为 0。</li>
    <li>十字相乘时符号写反。</li>
    <li>没有先化成右边为 0 就分解。</li>
  </ol>

  <h3>与中考的衔接</h3>
  <p>长春卷常在选择题中考查方程的解，在解答题中与面积、增长率等问题结合。评分点包括“移项成右边为 0”“写出分解式”“写出两个根”，缺一不可。</p>

  <h3>课后 1 题</h3>
  <p>解方程 x²−x−6＝0。答：十字相乘得 (x−3)(x＋2)＝0，所以 x₁＝3，x₂＝−2。</p>

  <h3>离线使用</h3>
  <p>本页单文件，无网络请求；手机竖屏可用，投影模式在右上角，按 T 开教师模式。</p>
"""

SCRIPT = FUNC_JS + FRAC_JS + RAD_JS + EQ_JS + r"""
(function () {
  "use strict";
  var $ = C6.$;
  var steps = document.querySelectorAll("#gcfSteps > span");
  var stage = 0, MAX = 4;

  function gcfDraw() {
    Q.reveal(steps, stage);
    if (stage === 0) {
      $("gcfReadout").innerHTML = "<b>方程：x²−3x＝0。</b><small>点「下一步」，先看右边是不是 0。</small>";
    } else if (stage < MAX) {
      $("gcfReadout").innerHTML = "<b>已走到第 " + stage + " 步。</b><small>继续分解、令因式为 0，写出两个根。</small>";
    } else {
      $("gcfReadout").innerHTML = "<b>x(x−3)＝0，解是 x₁＝0，x₂＝3。</b><small>不要两边同除以 x，否则会丢掉 x＝0。</small>";
    }
    $("gcfCount").textContent = "第 " + stage + " / 4 步";
    $("gcfNext").disabled = stage >= MAX;
  }
  $("gcfNext").addEventListener("click", function () { if (stage < MAX) stage += 1; gcfDraw(); });
  $("gcfReset").addEventListener("click", function () { stage = 0; gcfDraw(); });
  gcfDraw();
})();

(function () {
  "use strict";
  var $ = C6.$;
  var steps = document.querySelectorAll("#crossSteps > span");
  var stage = 0, MAX = 4;

  function crossDraw() {
    Q.reveal(steps, stage);
    if (stage === 0) {
      $("crossReadout").innerHTML = "<b>方程：x²−5x＋6＝0。</b><small>点「下一步」，找积为 6、和为 −5 的两个数。</small>";
    } else if (stage < MAX) {
      $("crossReadout").innerHTML = "<b>已走到第 " + stage + " 步。</b><small>继续写分解式、令因式为 0。</small>";
    } else {
      $("crossReadout").innerHTML = "<b>(x−2)(x−3)＝0，解是 x₁＝2，x₂＝3。</b><small>因为 2×3＝6，2＋3＝5，所以两个数都取负号。</small>";
    }
    $("crossCount").textContent = "第 " + stage + " / 4 步";
    $("crossNext").disabled = stage >= MAX;
  }
  $("crossNext").addEventListener("click", function () { if (stage < MAX) stage += 1; crossDraw(); });
  $("crossReset").addEventListener("click", function () { stage = 0; crossDraw(); });
  crossDraw();
})();

(function () {
  "use strict";
  var $ = C6.$;
  var box = $("methodPick");
  if (!box) return;
  var info = {
    "1": "<b>3x²−12＝0：用直接开平方。</b><small>移项得 3x²＝12，两边除以 3 得 x²＝4，开平方得 x＝±2。</small>",
    "2": "<b>x²−4x＋4＝0：用完全平方。</b><small>左边是 (x−2)²，所以 (x−2)²＝0，x₁＝x₂＝2。</small>",
    "3": "<b>x²−2x−3＝0：用十字相乘。</b><small>−3×1＝−3，−3＋1＝−2，分解为 (x−3)(x＋1)＝0，x₁＝3，x₂＝−1。</small>"
  };
  function setMethod(key) {
    Q.setPick(box, "data-m", key);
    box.querySelectorAll("button").forEach(function (b) {
      b.classList.toggle("is-on", b.getAttribute("data-m") === key);
    });
    $("methodReadout").innerHTML = info[key];
  }
  box.querySelectorAll("button").forEach(function (b) {
    b.addEventListener("click", function () { setMethod(b.getAttribute("data-m")); });
  });
  setMethod("1");
})();
"""

MIS = mis_block([
    ("两边同除以 x", "x 可能为 0，直接除以 x 会<b>丢掉根 x＝0</b>；应先移项、提公因式。"),
    ("分解后只令一个因式为 0", "两个因式的积为 0，<b>每个因式都可能为 0</b>，要把两个一元一次方程都解出来。"),
    ("十字相乘符号写反", "积为 6、和为 −5，两个数应都是负数；符号写反会得到错误的根。"),
    ("没有先化成右边为 0", "因式分解法要求右边为 0；右边不是 0 时先移项，再分解。"),
])

SECTIONS = SECTIONS.replace("__MIS__", MIS).replace("__QUIZ__", quiz_block(_QUIZ))
