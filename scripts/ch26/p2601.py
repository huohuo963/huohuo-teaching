# -*- coding: utf-8 -*-
"""26.1 二次函数的概念：定义三看、一般式系数、先化简再判断。"""

from _base import quiz_block, mis_block
from _eq25 import EQ_CSS, EQ_JS
from _parab import PARAB_CSS

TITLE = "二次函数的概念"
SUBTITLE = "形如 y＝ax²＋bx＋c（a≠0）的函数叫二次函数；先看次数，再定系数。"
GOAL = "先按「整式、最高次是 2、二次项系数 a≠0」判断二次函数，再把 y＝2x(x−3)＋1 化成一般式并读出 a、b、c，最后判断三个容易看错的式子。对应课本 p30–32。"

EXTRA_CSS = EQ_CSS + PARAB_CSS

_QUIZ = [
    {
        "stem": "下列函数中，是二次函数的是（　）",
        "opts": [("y＝x²＋3x−1", True), ("y＝2x−1", False), ("y＝1/x²", False), ("y＝x³＋1", False)],
        "fb": "y＝x²＋3x−1 是整式，未知数最高次是 2，二次项系数 1≠0；其余分别是一次函数、分式函数、三次函数。",
    },
    {
        "stem": "把 y＝(x−2)(x＋3) 化成一般式后，一次项系数 b 是（　）",
        "opts": [("1", True), ("−1", False), ("6", False), ("−6", False)],
        "fb": "展开得 y＝x²＋x−6，所以 a＝1，b＝1，c＝−6。",
    },
    {
        "stem": "二次函数 y＝ax²＋bx＋c 中，二次项系数 a 必须满足（　）",
        "opts": [("a≠0", True), ("a＞0", False), ("a＜0", False), ("a＝0", False)],
        "fb": "a＝0 时二次项消失，就不是二次函数了；a＞0 或 a＜0 都可以。",
    },
    {
        "stem": "正方形的边长为 x，面积为 y，则 y 与 x 的函数关系是（　）",
        "opts": [("y＝x²", True), ("y＝4x", False), ("y＝2x", False), ("y＝x/2", False)],
        "fb": "正方形面积等于边长的平方，所以 y＝x²，是二次函数。",
    },
    {
        "stem": "若 y＝(m−1)x²＋3x 是二次函数，则 m 应满足（　）",
        "opts": [("m≠1", True), ("m＝1", False), ("m＞1", False), ("m≠0", False)],
        "fb": "二次项系数 m−1≠0，所以 m≠1。",
    },
]

SECTIONS = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>定义三看：什么才是二次函数</h2></div>
    <p class="sec-sub">以 y＝ax²＋bx＋c 为例，点「下一步」，逐条核对三个条件。</p>
    <div class="card">
      <div class="eq-main">y＝ax²＋bx＋c（a≠0）<small>二次函数的一般形式</small></div>
      <div class="qsteps" id="defSteps">
        <span><em>看形式</em>右边是<b>整式</b>，未知数 x 不在分母里，也不在根号里。</span>
        <span><em>看次数</em>未知数 x 的<b>最高次数是 2</b>，二次项是 ax²。</span>
        <span><em>看系数</em>二次项系数 <b>a≠0</b>；b、c 可以等于 0，也可以带负号。</span>
        <span><em>结论</em>这样的函数叫<b>二次函数</b>，自变量 x 的取值范围是全体实数。</span>
      </div>
      <div class="readout" id="defReadout"></div>
      <div class="step-tools">
        <button class="btn btn--primary" type="button" id="defNext">下一步</button>
        <button class="btn" type="button" id="defReset">重来</button>
        <span class="step-count" id="defCount">第 0 / 4 步</span>
      </div>
      <p class="domain-note"><b>三看：</b>整式、最高次是 2、a≠0。三条缺一不可。</p>
    </div>
  </section>

  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>化成一般式，读出 a、b、c</h2></div>
    <p class="sec-sub">把 y＝2x(x−3)＋1 按「去括号→合并→对照系数」化成一般式。</p>
    <div class="card">
      <div class="eq-main" id="formEq">y＝2x(x−3)＋1<small>先去掉括号</small></div>
      <div class="qsteps" id="formSteps">
        <span><em>去括号</em>2x·x−2x·3＝2x²−6x，所以 y＝2x²−6x＋1。</span>
        <span><em>合并</em>右边已经没有同类项，得到 <b>y＝2x²−6x＋1</b>。</span>
        <span><em>对照</em>与 y＝ax²＋bx＋c 对照：<b>a＝2，b＝−6，c＝1</b>。</span>
        <span><em>检验</em>二次项系数 a＝2≠0，所以它是二次函数。</span>
      </div>
      <div class="coef-strip" id="formCoef">
        <div class="coef" id="coefA"><small>二次项系数 a</small><b>2</b></div>
        <div class="coef" id="coefB"><small>一次项系数 b</small><b>−6</b></div>
        <div class="coef" id="coefC"><small>常数项 c</small><b>1</b></div>
      </div>
      <div class="readout" id="formReadout"></div>
      <div class="step-tools">
        <button class="btn btn--primary" type="button" id="formNext">下一步</button>
        <button class="btn" type="button" id="formReset">重来</button>
        <span class="step-count" id="formCount">第 0 / 4 步</span>
      </div>
      <p class="domain-note"><b>提醒：</b>写一般式要按 x 的降幂排列，b、c 的负号要保留。</p>
    </div>
  </section>

  <section id="s03">
    <div class="sec-head"><span class="sec-no">03</span><h2>先化简，再判断</h2></div>
    <p class="sec-sub">表面有 x² 不一定是二次函数；点按钮切换三个例子。</p>
    <div class="card">
      <div class="qpick" id="casePick">
        <button type="button" data-case="1" class="is-on">① y＝3x²−2x＋1</button>
        <button type="button" data-case="2">② y＝x²＋1/x</button>
        <button type="button" data-case="3">③ y＝(x＋1)²−x²</button>
      </div>
      <div class="verdict" id="caseReadout"></div>
      <p class="domain-note"><b>关键：</b>判断前先看右边是不是整式，能化简的先化简，再数最高次数。</p>
    </div>
  </section>

  <section id="s04">
    <div class="sec-head"><span class="sec-no">04</span><h2>四个常见错误</h2></div>
    __MIS__
  </section>

  <section id="s05">
    <div class="sec-head"><span class="sec-no">05</span><h2>小结与中考连接</h2></div>
    <div class="conclusion">
      二次函数的一般形式是 <b>y＝ax²＋bx＋c（a≠0）</b>，其中 a 是二次项系数，b 是一次项系数，c 是常数项。判断时要同时满足：<b>整式</b>、<b>最高次是 2</b>、<b>a≠0</b>。
      <p class="transfer"><b>最容易丢分：</b>不化简就判断；忽略 a≠0；去括号或移项时符号写错；把分式函数当成二次函数。</p>
      <div class="exam">
        <b>长春落点：</b>长春近五年常在选择题、填空题中考查二次函数的定义、一般形式与各项系数，也会结合“已知是二次函数求字母范围”出题；解答题的第一步常要求“设出函数关系式”，能否正确化成一般式直接影响后续配方与求最值。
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
  <h2>教师模式 · 26.1 二次函数的概念</h2>
  <p>2024 人教版九上第二十六章 26.1（p30–32）。核对日期 2026-12-03。</p>

  <h3>本节目标</h3>
  <p>理解二次函数的定义；会把函数关系化成一般形式 y＝ax²＋bx＋c（a≠0），并正确指出 a、b、c；会先化简再判断一个函数是不是二次函数。</p>

  <h3>3 分钟开场</h3>
  <p>先复习一次函数 y＝kx＋b（k≠0），再出示 y＝x²、y＝2x²−6x＋1，问“最高次发生了什么变化”。引导学生说出“未知数最高次是 2”，再给出二次函数的名称与一般形式。</p>

  <h3>板书提纲</h3>
  <ol>
    <li>三看：整式、最高次是 2、a≠0。</li>
    <li>一般形式：y＝ax²＋bx＋c（a≠0）。</li>
    <li>a 是二次项系数，b 是一次项系数，c 是常数项。</li>
    <li>判断前先化简，化成一般式再数次数。</li>
  </ol>

  <h3>最容易错的地方</h3>
  <p>学生常只看“有没有 x²”就判断，忽略化简后 x² 可能抵消；也常忘记 a≠0。屏幕上先固定一般式，再逐步核对三个条件，最后用“先化简再判断”的反例纠正。</p>

  <h3>易错点</h3>
  <ol>
    <li>不化简就判断，把 (x＋1)²−x² 当成二次函数。</li>
    <li>忽略二次项系数 a≠0。</li>
    <li>去括号、移项时符号写错。</li>
    <li>把分式函数 y＝x²＋1/x 当成二次函数。</li>
  </ol>

  <h3>与中考的衔接</h3>
  <p>长春卷常在选择题、填空题中考查定义与一般形式，也会问“当 m 为何值时函数是二次函数”。要求学生写一般式时按降幂排列，并单独写出 a、b、c，避免符号错误。</p>

  <h3>课后 1 题</h3>
  <p>把 y＝3x(x＋2)−5 化成一般形式，并写出 a、b、c。答：y＝3x²＋6x−5，a＝3，b＝6，c＝−5。</p>

  <h3>离线使用</h3>
  <p>本页单文件，无网络请求；手机竖屏可用，投影模式在右上角，按 T 开教师模式。</p>
"""

SCRIPT = EQ_JS + r"""
(function () {
  "use strict";
  var $ = C6.$;
  var steps = document.querySelectorAll("#defSteps > span");
  var stage = 0, MAX = 4;

  function defDraw() {
    Q.reveal(steps, stage);
    if (stage === 0) {
      $("defReadout").innerHTML = "<b>先看这个函数：y＝ax²＋bx＋c。</b><small>点「下一步」，逐条核对三个条件。</small>";
    } else if (stage < MAX) {
      $("defReadout").innerHTML = "<b>已经核对到第 " + stage + " 条。</b><small>继续点「下一步」，把三个条件核完。</small>";
    } else {
      $("defReadout").innerHTML = "<b>三看都满足，所以它是二次函数。</b><small>整式、最高次是 2、a≠0。</small>";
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
    $("formEq").innerHTML = stage >= 1 ? "y＝2x²−6x＋1<small>去括号并合并后的结果</small>"
      : "y＝2x(x−3)＋1<small>先去掉括号</small>";
    if (stage === 0) {
      $("formReadout").innerHTML = "<b>原函数：y＝2x(x−3)＋1。</b><small>点「下一步」，先去掉括号。</small>";
    } else if (stage < MAX) {
      $("formReadout").innerHTML = "<b>已经走到第 " + stage + " 步。</b><small>继续化简，并对照 a、b、c。</small>";
    } else {
      $("formReadout").innerHTML = "<b>一般式：y＝2x²−6x＋1，a＝2，b＝−6，c＝1。</b><small>a≠0，所以它是二次函数。</small>";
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
    "1": "<b>① y＝3x²−2x＋1：是二次函数。</b><small>右边是整式，最高次是 2，二次项系数 3≠0；a＝3，b＝−2，c＝1。</small>",
    "2": "<b>② y＝x²＋1/x：不是二次函数。</b><small>1/x 的分母里有未知数，右边不是整式，它是分式函数。</small>",
    "3": "<b>③ y＝(x＋1)²−x²：不是二次函数。</b><small>展开得 x²＋2x＋1−x²＝2x＋1，x² 抵消，最高次变成 1，是一次函数。</small>"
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
    ("不化简就判断", "有些式子表面有 x²，如 (x＋1)²−x²，化简后 x² 会抵消，变成一次函数；必须<b>先化成一般式</b>。"),
    ("忽略 a≠0", "二次函数的一般形式要求<b>二次项系数 a≠0</b>；a＝0 时二次项消失，就不再是二次函数。"),
    ("去括号、移项写错符号", "去括号时括号前是负号要<b>逐项变号</b>；例如 −2x(x−3) 展开为 −2x²＋6x。"),
    ("把分式函数当二次函数", "未知数出现在分母里，如 y＝x²＋1/x，右边不是整式，<b>不是二次函数</b>。"),
])

SECTIONS = SECTIONS.replace("__MIS__", MIS).replace("__QUIZ__", quiz_block(_QUIZ))
