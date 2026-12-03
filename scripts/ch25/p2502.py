# -*- coding: utf-8 -*-
"""25.2.1 配方法：直接开平方、配方五步、二次项系数化 1。"""

from _base import quiz_block, mis_block
from _func import FUNC_CSS, FUNC_JS
from _frac import FRAC_CSS, FRAC_JS
from _rad import RAD_CSS, RAD_JS
from _eq25 import EQ_CSS, EQ_JS

TITLE = "配方法"
SUBTITLE = "把方程配成 (x＋m)²＝n，再开平方降次，求出两个一元一次方程的解。"
GOAL = "先解 (x＋5)²＝9，会直接开平方；再按「移项→加一次项系数一半的平方→写成完全平方→开平方」把 x²＋6x＋5＝0 配成 (x＋3)²＝4；最后处理二次项系数不为 1 的情形。对应课本 p5–9。"

EXTRA_CSS = FUNC_CSS + FRAC_CSS + RAD_CSS + EQ_CSS

_QUIZ = [
    {
        "stem": "方程 x²＝9 的解是（　）",
        "opts": [("x＝±3", True), ("x＝3", False), ("x＝−3", False), ("x＝9", False)],
        "fb": "根据平方根的定义，x 是 9 的平方根，所以 x＝3 或 x＝−3，即 x＝±3。",
    },
    {
        "stem": "方程 (x−1)²＝4 的解是（　）",
        "opts": [("x＝3 或 x＝−1", True), ("x＝3", False), ("x＝−1", False), ("x＝5 或 x＝−3", False)],
        "fb": "开平方得 x−1＝±2；x−1＝2 得 x＝3，x−1＝−2 得 x＝−1。",
    },
    {
        "stem": "用配方法解 x²＋4x−1＝0，配方后得到（　）",
        "opts": [("(x＋2)²＝5", True), ("(x＋2)²＝1", False), ("(x＋4)²＝5", False), ("(x−2)²＝5", False)],
        "fb": "移项 x²＋4x＝1；一次项系数 4 的一半是 2，两边加 4，得 (x＋2)²＝5。",
    },
    {
        "stem": "用配方法解 x²−6x＋5＝0，配方后得到（　）",
        "opts": [("(x−3)²＝4", True), ("(x＋3)²＝4", False), ("(x−3)²＝14", False), ("(x−6)²＝4", False)],
        "fb": "移项 x²−6x＝−5；一次项系数 −6 的一半是 −3，两边加 9，得 (x−3)²＝4。",
    },
    {
        "stem": "用配方法解 2x²−4x−6＝0，第一步应把方程化为（　）",
        "opts": [("x²−2x−3＝0", True), ("x²−4x−6＝0", False), ("2x²−2x−3＝0", False), ("x²−2x−6＝0", False)],
        "fb": "二次项系数是 2，两边同时除以 2，得 x²−2x−3＝0，再配方。",
    },
]

SECTIONS = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>直接开平方：(x＋5)²＝9</h2></div>
    <p class="sec-sub">方程左边是一个完全平方，右边是非负数，可以直接开平方降次。</p>
    <div class="card">
      <div class="eq-main" id="sqEq">(x＋5)²＝9<small>右边 9≥0，可以开平方</small></div>
      <div class="qsteps" id="sqSteps">
        <span><em>看结构</em>方程形如 (x＋m)²＝n，这里 m＝5，n＝9，且 9≥0。</span>
        <span><em>开平方</em>根据平方根的定义，<b>x＋5＝±3</b>，正负两个都要写。</span>
        <span><em>降次</em>x＋5＝3 得 x＝−2；x＋5＝−3 得 x＝−8。</span>
        <span><em>写解</em>所以 <b>x₁＝−2，x₂＝−8</b>。</span>
      </div>
      <div class="readout" id="sqReadout"></div>
      <div class="step-tools">
        <button class="btn btn--primary" type="button" id="sqNext">下一步</button>
        <button class="btn" type="button" id="sqReset">重来</button>
        <span class="step-count" id="sqCount">第 0 / 4 步</span>
      </div>
      <p class="domain-note"><b>依据：</b>平方根的定义；开平方时不要漏掉负号，否则会少一个根。</p>
    </div>
  </section>

  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>配方：把 x²＋6x＋5＝0 变成完全平方</h2></div>
    <p class="sec-sub">点「下一步」，看怎样配上“一次项系数一半的平方”。</p>
    <div class="card">
      <div class="eq-main" id="compEq">x²＋6x＋5＝0<small>先移项，再配方</small></div>
      <div class="qsteps" id="compSteps">
        <span><em>移项</em>把常数项 5 移到右边：<b>x²＋6x＝−5</b>。</span>
        <span><em>配方</em>一次项系数 6 的一半是 3，两边加 3²＝9：<b>x²＋6x＋9＝−5＋9</b>。</span>
        <span><em>写平方</em>左边是完全平方：<b>(x＋3)²＝4</b>。</span>
        <span><em>开平方</em>x＋3＝±2，得到两个一元一次方程。</span>
        <span><em>写解</em>x＋3＝2 得 x＝−1；x＋3＝−2 得 x＝−5，所以 <b>x₁＝−1，x₂＝−5</b>。</span>
      </div>
      <div class="readout" id="compReadout"></div>
      <div class="step-tools">
        <button class="btn btn--primary" type="button" id="compNext">下一步</button>
        <button class="btn" type="button" id="compReset">重来</button>
        <span class="step-count" id="compCount">第 0 / 5 步</span>
      </div>
      <p class="domain-note"><b>依据：</b>等式两边同时加同一个数，等式仍成立；完全平方公式 a²＋2ab＋b²＝(a＋b)²。</p>
    </div>
  </section>

  <section id="s03">
    <div class="sec-head"><span class="sec-no">03</span><h2>二次项系数不是 1：先化 1 再配方</h2></div>
    <p class="sec-sub">2x²−8x＋6＝0 的二次项系数是 2，先两边除以 2。</p>
    <div class="card">
      <div class="eq-main" id="twoEq">2x²−8x＋6＝0<small>二次项系数是 2，不是 1</small></div>
      <div class="qsteps" id="twoSteps">
        <span><em>化 1</em>两边同时除以 2：<b>x²−4x＋3＝0</b>。</span>
        <span><em>移项</em>把常数项 3 移到右边：<b>x²−4x＝−3</b>。</span>
        <span><em>配方</em>一次项系数 −4 的一半是 −2，两边加 (−2)²＝4：<b>x²−4x＋4＝−3＋4</b>。</span>
        <span><em>写平方</em>左边是完全平方：<b>(x−2)²＝1</b>。</span>
        <span><em>写解</em>x−2＝±1，所以 <b>x₁＝3，x₂＝1</b>。</span>
      </div>
      <div class="readout" id="twoReadout"></div>
      <div class="step-tools">
        <button class="btn btn--primary" type="button" id="twoNext">下一步</button>
        <button class="btn" type="button" id="twoReset">重来</button>
        <span class="step-count" id="twoCount">第 0 / 5 步</span>
      </div>
      <p class="domain-note"><b>关键：</b>二次项系数不是 1 时，先两边除以它，把二次项系数化成 1，再配方。</p>
    </div>
  </section>

  <section id="s04">
    <div class="sec-head"><span class="sec-no">04</span><h2>四个常见错误</h2></div>
    __MIS__
  </section>

  <section id="s05">
    <div class="sec-head"><span class="sec-no">05</span><h2>小结与中考连接</h2></div>
    <div class="conclusion">
      配方法的核心是把方程变成 <b>(x＋m)²＝n</b>：先移项，再在两边加上<b>一次项系数一半的平方</b>，写成完全平方后开平方降次。二次项系数不是 1 时，先两边除以它。
      <p class="transfer"><b>最容易丢分：</b>开平方只写正根；配方时加错数；忘记两边同时加；二次项系数不为 1 时直接配方。</p>
      <div class="exam">
        <b>长春落点：</b>长春近五年常在填空题中考查“配方后得到什么”，在解答题中要求用配方法解方程或求最值；也会把配方法与完全平方公式、二次函数顶点式结合。要求学生写清“移项—加一半的平方—写平方—开平方”四行。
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
  <h2>教师模式 · 25.2.1 配方法</h2>
  <p>2024 人教版九上第二十五章 25.2.1（p5–9）。核对日期 2026-12-03。</p>

  <h3>本节目标</h3>
  <p>会用直接开平方法解 (x＋m)²＝n 型方程；理解配方法的依据，会按“移项—加一次项系数一半的平方—写完全平方—开平方”解方程；二次项系数不为 1 时会先化 1。</p>

  <h3>3 分钟开场</h3>
  <p>先出示 x²＝9，学生很快说出 x＝±3；再出示 (x＋5)²＝9，引导学生把 x＋5 看成一个整体，开平方后得到两个一元一次方程。接着问“x²＋6x＋5＝0 能不能也变成完全平方”，引出配方。</p>

  <h3>板书提纲</h3>
  <ol>
    <li>直接开平方：(x＋m)²＝n（n≥0）→ x＋m＝±√n。</li>
    <li>配方口诀：移项、加一次项系数一半的平方、写平方、开平方。</li>
    <li>二次项系数不是 1：先两边除以它，再配方。</li>
    <li>开平方一定有两个根（n＞0 时），不要漏负号。</li>
  </ol>

  <h3>最容易错的地方</h3>
  <p>学生开平方时只写正根，漏掉负根；配方时把“一次项系数”直接平方，而不是“一半的平方”；二次项系数不为 1 时忘记先化 1。屏幕上每一步都把加数写出来，并用完全平方公式对照。</p>

  <h3>易错点</h3>
  <ol>
    <li>开平方只取正根。</li>
    <li>配方时加的不是一次项系数一半的平方。</li>
    <li>二次项系数不为 1 时直接配方。</li>
    <li>配方后忘记两边同时加同一个数。</li>
  </ol>

  <h3>与中考的衔接</h3>
  <p>长春卷常在填空题中问“配方后得到什么”，在解答题中要求用配方法解方程；配方法也是后续二次函数顶点式的基础。要求学生按四步书写，不能只写答案。</p>

  <h3>课后 1 题</h3>
  <p>用配方法解 x²−2x−3＝0。答：移项 x²−2x＝3；两边加 1 得 (x−1)²＝4；开平方 x−1＝±2；x₁＝3，x₂＝−1。</p>

  <h3>离线使用</h3>
  <p>本页单文件，无网络请求；手机竖屏可用，投影模式在右上角，按 T 开教师模式。</p>
"""

SCRIPT = FUNC_JS + FRAC_JS + RAD_JS + EQ_JS + r"""
(function () {
  "use strict";
  var $ = C6.$;
  var steps = document.querySelectorAll("#sqSteps > span");
  var stage = 0, MAX = 4;

  function sqDraw() {
    Q.reveal(steps, stage);
    if (stage === 0) {
      $("sqReadout").innerHTML = "<b>先看 (x＋5)²＝9。</b><small>点「下一步」，把平方拆成两个一元一次方程。</small>";
    } else if (stage < MAX) {
      $("sqReadout").innerHTML = "<b>已走到第 " + stage + " 步。</b><small>继续开平方、降次，写出两个根。</small>";
    } else {
      $("sqReadout").innerHTML = "<b>(x＋5)²＝9 的解是 x₁＝−2，x₂＝−8。</b><small>开平方时正负都要，所以有两个根。</small>";
    }
    $("sqCount").textContent = "第 " + stage + " / 4 步";
    $("sqNext").disabled = stage >= MAX;
  }
  $("sqNext").addEventListener("click", function () { if (stage < MAX) stage += 1; sqDraw(); });
  $("sqReset").addEventListener("click", function () { stage = 0; sqDraw(); });
  sqDraw();
})();

(function () {
  "use strict";
  var $ = C6.$;
  var steps = document.querySelectorAll("#compSteps > span");
  var stage = 0, MAX = 5;

  function compDraw() {
    Q.reveal(steps, stage);
    if (stage === 0) {
      $("compReadout").innerHTML = "<b>原方程：x²＋6x＋5＝0。</b><small>点「下一步」，先把常数项移到右边。</small>";
    } else if (stage < MAX) {
      $("compReadout").innerHTML = "<b>已走到第 " + stage + " 步。</b><small>继续配方、开平方，写出两个根。</small>";
    } else {
      $("compReadout").innerHTML = "<b>配方得 (x＋3)²＝4，解是 x₁＝−1，x₂＝−5。</b><small>一次项系数 6 的一半是 3，两边加的是 9。</small>";
    }
    $("compCount").textContent = "第 " + stage + " / 5 步";
    $("compNext").disabled = stage >= MAX;
  }
  $("compNext").addEventListener("click", function () { if (stage < MAX) stage += 1; compDraw(); });
  $("compReset").addEventListener("click", function () { stage = 0; compDraw(); });
  compDraw();
})();

(function () {
  "use strict";
  var $ = C6.$;
  var steps = document.querySelectorAll("#twoSteps > span");
  var stage = 0, MAX = 5;

  function twoDraw() {
    Q.reveal(steps, stage);
    if (stage === 0) {
      $("twoReadout").innerHTML = "<b>原方程：2x²−8x＋6＝0。</b><small>二次项系数是 2，点「下一步」先两边除以 2。</small>";
    } else if (stage < MAX) {
      $("twoReadout").innerHTML = "<b>已走到第 " + stage + " 步。</b><small>继续配方、开平方，写出两个根。</small>";
    } else {
      $("twoReadout").innerHTML = "<b>配方得 (x−2)²＝1，解是 x₁＝3，x₂＝1。</b><small>先化 1 再配方，步骤和前一屏一样。</small>";
    }
    $("twoCount").textContent = "第 " + stage + " / 5 步";
    $("twoNext").disabled = stage >= MAX;
  }
  $("twoNext").addEventListener("click", function () { if (stage < MAX) stage += 1; twoDraw(); });
  $("twoReset").addEventListener("click", function () { stage = 0; twoDraw(); });
  twoDraw();
})();
"""

MIS = mis_block([
    ("开平方只写正根", "n＞0 时，(x＋m)²＝n 有两个解 x＝−m±√n；只写正根会<b>丢掉一个根</b>。"),
    ("配方加错数", "两边加的是<b>一次项系数一半的平方</b>，不是一次项系数本身，也不是它的一半。"),
    ("二次项系数不为 1 直接配方", "先两边同时除以二次项系数，把它化成 1，再配方；否则完全平方写不出来。"),
    ("忘记两边同时加", "配方时必须在等式<b>两边同时加</b>同一个数，只加一边会破坏等式。"),
])

SECTIONS = SECTIONS.replace("__MIS__", MIS).replace("__QUIZ__", quiz_block(_QUIZ))
