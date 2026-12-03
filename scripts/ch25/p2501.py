# -*- coding: utf-8 -*-
"""25.1 一元二次方程的概念：定义三看、一般形式、先化简再判断。"""

from _base import quiz_block, mis_block
from _func import FUNC_CSS, FUNC_JS
from _frac import FRAC_CSS, FRAC_JS
from _rad import RAD_CSS, RAD_JS
from _eq25 import EQ_CSS, EQ_JS

TITLE = "一元二次方程的概念"
SUBTITLE = "只含一个未知数、未知数最高次数是 2 的整式方程，叫一元二次方程。"
GOAL = "先按「一个未知数→最高次是 2→整式方程」三看判断，再把 3x(x−1)＝5 化成一般形式 ax²+bx+c＝0（a≠0），最后练习先化简再判断。对应课本 p2–4。"

EXTRA_CSS = FUNC_CSS + FRAC_CSS + RAD_CSS + EQ_CSS

_QUIZ = [
    {
        "stem": "下列方程中，是一元二次方程的是（　）",
        "opts": [("x²−3x＝0", True), ("2x＋1＝0", False), ("x²＋1/x＝1", False), ("x³−1＝0", False)],
        "fb": "x²−3x＝0 只含一个未知数 x，最高次是 2，两边都是整式；其余分别是一次、分式、三次。",
    },
    {
        "stem": "把 3x(x−1)＝5 化为一般形式后，二次项系数是（　）",
        "opts": [("3", True), ("−3", False), ("5", False), ("1", False)],
        "fb": "去括号得 3x²−3x＝5，移项得 3x²−3x−5＝0，二次项系数是 3。",
    },
    {
        "stem": "方程 2x²−5＝3x 的一般形式中，一次项系数 b 是（　）",
        "opts": [("−3", True), ("3", False), ("−5", False), ("5", False)],
        "fb": "移项得 2x²−3x−5＝0，所以 a＝2，b＝−3，c＝−5。",
    },
    {
        "stem": "关于 x 的方程 (m−1)x²＋3x−2＝0 是一元二次方程，则 m 应满足（　）",
        "opts": [("m≠1", True), ("m＝1", False), ("m＞1", False), ("m≠0", False)],
        "fb": "二次项系数不能为 0，所以 m−1≠0，即 m≠1。",
    },
    {
        "stem": "一个数比它的平方小 6，设这个数为 x，所列方程是（　）",
        "opts": [("x²−x−6＝0", True), ("x²＋x−6＝0", False), ("x−x²＝6", False), ("x²−6＝x²", False)],
        "fb": "这个数比它的平方小 6，即 x＝x²−6，移项得 x²−x−6＝0。",
    },
]

SECTIONS = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>定义三看：为什么它是一元二次方程</h2></div>
    <p class="sec-sub">以 x²＋3x−40＝0 为例，点「下一步」，逐条核对三个条件。</p>
    <div class="card">
      <div class="eq-main">x²＋3x−40＝0<small>一个含未知数 x 的整式方程</small></div>
      <div class="qsteps" id="defSteps">
        <span><em>看未知数</em>只含一个未知数 <b>x</b>，不是两个或更多。</span>
        <span><em>看次数</em>未知数 x 的最高次数是 <b>2</b>，二次项是 x²。</span>
        <span><em>看式子</em>两边都是<b>整式</b>，未知数不在分母里，也不在根号里。</span>
        <span><em>结论</em>三个条件都满足，所以 x²＋3x−40＝0 是<b>一元二次方程</b>。</span>
      </div>
      <div class="readout" id="defReadout"></div>
      <div class="step-tools">
        <button class="btn btn--primary" type="button" id="defNext">下一步</button>
        <button class="btn" type="button" id="defReset">重来</button>
        <span class="step-count" id="defCount">第 0 / 4 步</span>
      </div>
      <p class="domain-note"><b>三看：</b>一个未知数、最高次是 2、整式方程。三条缺一不可。</p>
    </div>
  </section>

  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>一般形式：ax²＋bx＋c＝0（a≠0）</h2></div>
    <p class="sec-sub">把 3x(x−1)＝5 按「去括号→移项→对照系数」化成一般形式。</p>
    <div class="card">
      <div class="eq-main" id="formEq">3x(x−1)＝5<small>先化成右边为 0 的一般形式</small></div>
      <div class="qsteps" id="formSteps">
        <span><em>去括号</em>3x·x−3x·1＝5，得 <b>3x²−3x＝5</b>。</span>
        <span><em>移项</em>把右边的 5 移到左边，得 <b>3x²−3x−5＝0</b>。</span>
        <span><em>对照</em>与 ax²＋bx＋c＝0 对照：<b>a＝3，b＝−3，c＝−5</b>。</span>
        <span><em>检验</em>二次项系数 a＝3≠0，所以它确实是一元二次方程。</span>
      </div>
      <div class="coef-strip" id="formCoef">
        <div class="coef" id="coefA"><small>二次项系数 a</small><b>3</b></div>
        <div class="coef" id="coefB"><small>一次项系数 b</small><b>−3</b></div>
        <div class="coef" id="coefC"><small>常数项 c</small><b>−5</b></div>
      </div>
      <div class="readout" id="formReadout"></div>
      <div class="step-tools">
        <button class="btn btn--primary" type="button" id="formNext">下一步</button>
        <button class="btn" type="button" id="formReset">重来</button>
        <span class="step-count" id="formCount">第 0 / 4 步</span>
      </div>
      <p class="domain-note"><b>关键：</b>a≠0 是一元二次方程的前提；b、c 可以等于 0，也可以带负号。</p>
    </div>
  </section>

  <section id="s03">
    <div class="sec-head"><span class="sec-no">03</span><h2>先化简，再判断</h2></div>
    <p class="sec-sub">有些式子表面有 x²，化简后 x² 会消失；点按钮切换三个例子。</p>
    <div class="card">
      <div class="qpick" id="casePick">
        <button type="button" data-case="1" class="is-on">① x²＋2x＝0</button>
        <button type="button" data-case="2">② x(x＋1)＝x²</button>
        <button type="button" data-case="3">③ (x＋2)²＝x²＋4</button>
      </div>
      <div class="verdict" id="caseReadout"></div>
      <p class="domain-note"><b>提醒：</b>判断是不是一元二次方程，必须先化成一般形式，不能只看表面有没有 x²。</p>
    </div>
  </section>

  <section id="s04">
    <div class="sec-head"><span class="sec-no">04</span><h2>四个常见错误</h2></div>
    __MIS__
  </section>

  <section id="s05">
    <div class="sec-head"><span class="sec-no">05</span><h2>小结与中考连接</h2></div>
    <div class="conclusion">
      一元二次方程必须同时满足：<b>只含一个未知数</b>、<b>未知数最高次数是 2</b>、<b>两边都是整式</b>。一般形式是 <b>ax²＋bx＋c＝0（a≠0）</b>，其中 a 是二次项系数，b 是一次项系数，c 是常数项。
      <p class="transfer"><b>最容易丢分：</b>不化简就判断；忘记 a≠0；移项后符号写错；把分式方程或三次方程当成一元二次方程。</p>
      <div class="exam">
        <b>长春落点：</b>长春近五年常在选择题、填空题中考查一元二次方程的定义、一般形式与各项系数，也会结合“已知是一元二次方程求字母范围”出题；解答题的第一步通常要求“设未知数并列出方程”，能否正确化成一般形式直接影响后续解法。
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
  <h2>教师模式 · 25.1 一元二次方程的概念</h2>
  <p>2024 人教版九上第二十五章 25.1（p2–4）。核对日期 2026-12-03。</p>

  <h3>本节目标</h3>
  <p>理解一元二次方程的定义；会把方程化成一般形式 ax²＋bx＋c＝0（a≠0），并正确指出 a、b、c；会先化简再判断一个式子是不是一元二次方程。</p>

  <h3>3 分钟开场</h3>
  <p>出示 x²＋3x−40＝0，问“这个方程和以前学的一元一次方程有什么不同”。引导学生数未知数个数、看最高次数、看两边是不是整式，再给出“一元二次方程”的名称。</p>

  <h3>板书提纲</h3>
  <ol>
    <li>三看：一个未知数、最高次是 2、整式方程。</li>
    <li>一般形式：ax²＋bx＋c＝0（a≠0）。</li>
    <li>a 是二次项系数，b 是一次项系数，c 是常数项。</li>
    <li>判断前先化简、移项，化成右边为 0。</li>
  </ol>

  <h3>最容易错的地方</h3>
  <p>学生常只看“有没有 x²”就判断，忽略化简后 x² 可能抵消；也常忘记 a≠0。屏幕上先固定例子，再逐步显示三个条件，最后用“先化简再判断”的三个反例纠正。</p>

  <h3>易错点</h3>
  <ol>
    <li>不化简就判断，把 x(x＋1)＝x² 当成一元二次方程。</li>
    <li>忽略二次项系数 a≠0。</li>
    <li>移项后忘记变号，导致 b、c 写错。</li>
    <li>把分式方程、三次方程当成一元二次方程。</li>
  </ol>

  <h3>与中考的衔接</h3>
  <p>长春卷常在选择题、填空题中考查定义与一般形式，也会问“当 m 为何值时方程是一元二次方程”。要求学生写一般形式时按降幂排列，并单独写出 a、b、c，避免符号错误。</p>

  <h3>课后 1 题</h3>
  <p>把 2x(x＋3)＝5 化成一般形式，并写出 a、b、c。答：2x²＋6x−5＝0，a＝2，b＝6，c＝−5。</p>

  <h3>离线使用</h3>
  <p>本页单文件，无网络请求；手机竖屏可用，投影模式在右上角，按 T 开教师模式。</p>
"""

SCRIPT = FUNC_JS + FRAC_JS + RAD_JS + EQ_JS + r"""
(function () {
  "use strict";
  var $ = C6.$;
  var steps = document.querySelectorAll("#defSteps > span");
  var stage = 0, MAX = 4;

  function defDraw() {
    Q.reveal(steps, stage);
    if (stage === 0) {
      $("defReadout").innerHTML = "<b>先看这个方程：x²＋3x−40＝0。</b><small>点「下一步」，逐条核对三个条件。</small>";
    } else if (stage < MAX) {
      $("defReadout").innerHTML = "<b>已经核对到第 " + stage + " 条。</b><small>继续点「下一步」，把三个条件核完。</small>";
    } else {
      $("defReadout").innerHTML = "<b>三看都满足，所以它是一元二次方程。</b><small>一个未知数、最高次是 2、两边都是整式。</small>";
    }
    $("defCount").textContent = "第 " + stage + " / 4 步";
    $("defNext").disabled = stage >= MAX;
  }
  $("defNext").addEventListener("click", function () {
    if (stage < MAX) stage += 1;
    defDraw();
  });
  $("defReset").addEventListener("click", function () {
    stage = 0;
    defDraw();
  });
  defDraw();
})();

(function () {
  "use strict";
  var $ = C6.$;
  var steps = document.querySelectorAll("#formSteps > span");
  var coefs = [$("coefA"), $("coefB"), $("coefC")];
  var stage = 0, MAX = 4;

  function formDraw() {
    Q.reveal(steps, stage);
    Q.hot(coefs, stage >= 3 ? 3 : 0);
    $("formEq").innerHTML = stage >= 2 ? "3x²−3x−5＝0<small>右边化为 0 后的一般形式</small>"
      : (stage === 1 ? "3x²−3x＝5<small>去括号后，右边还不是 0</small>"
        : "3x(x−1)＝5<small>先化成右边为 0 的一般形式</small>");
    if (stage === 0) {
      $("formReadout").innerHTML = "<b>原方程：3x(x−1)＝5。</b><small>点「下一步」，先去掉括号。</small>";
    } else if (stage < MAX) {
      $("formReadout").innerHTML = "<b>已走到第 " + stage + " 步。</b><small>继续化简，直到右边为 0。</small>";
    } else {
      $("formReadout").innerHTML = "<b>一般形式：3x²−3x−5＝0，a＝3，b＝−3，c＝−5。</b><small>a≠0，所以是一元二次方程。</small>";
    }
    $("formCount").textContent = "第 " + stage + " / 4 步";
    $("formNext").disabled = stage >= MAX;
  }
  $("formNext").addEventListener("click", function () {
    if (stage < MAX) stage += 1;
    formDraw();
  });
  $("formReset").addEventListener("click", function () {
    stage = 0;
    formDraw();
  });
  formDraw();
})();

(function () {
  "use strict";
  var $ = C6.$;
  var box = $("casePick");
  if (!box) return;
  var info = {
    "1": "<b>① x²＋2x＝0：是一元二次方程。</b><small>已经是一般形式，a＝1，b＝2，c＝0，最高次是 2。</small>",
    "2": "<b>② x(x＋1)＝x²：不是一元二次方程。</b><small>去括号得 x²＋x＝x²，两边减去 x² 得 x＝0，最高次变成 1。</small>",
    "3": "<b>③ (x＋2)²＝x²＋4：不是一元二次方程。</b><small>展开得 x²＋4x＋4＝x²＋4，两边减去 x² 和 4 得 4x＝0，是一元一次方程。</small>"
  };
  function setCase(key) {
    Q.setPick(box, "data-case", key);
    $("caseReadout").innerHTML = info[key];
  }
  box.querySelectorAll("button").forEach(function (b) {
    b.addEventListener("click", function () { setCase(b.getAttribute("data-case")); });
  });
  setCase("1");
})();
"""

MIS = mis_block([
    ("不化简就判断", "有些式子表面有 x²，如 x(x＋1)＝x²，化简后 x² 会抵消，变成一元一次方程；必须<b>先化成一般形式</b>。"),
    ("忽略 a≠0", "一元二次方程的一般形式要求<b>二次项系数 a≠0</b>；a＝0 时就变成一次方程，不再是一元二次方程。"),
    ("移项不变号", "把右边的项移到左边要<b>改变符号</b>；例如 3x²−3x＝5 移项后是 3x²−3x−5＝0。"),
    ("把分式方程当整式方程", "未知数出现在分母里，如 x²＋1/x＝1，是<b>分式方程</b>，不是一元二次方程。"),
])

SECTIONS = SECTIONS.replace("__MIS__", MIS).replace("__QUIZ__", quiz_block(_QUIZ))
