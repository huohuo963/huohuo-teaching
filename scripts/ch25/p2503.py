# -*- coding: utf-8 -*-
"""25.2.2 公式法：求根公式推导、判别式三种情况、公式法五步。"""

from _base import quiz_block, mis_block
from _func import FUNC_CSS, FUNC_JS
from _frac import FRAC_CSS, FRAC_JS
from _rad import RAD_CSS, RAD_JS
from _eq25 import EQ_CSS, EQ_JS

TITLE = "公式法"
SUBTITLE = "把一般形式配方，得到求根公式 x＝(−b±√(b²−4ac))/(2a)，再用判别式先判断根的情况。"
GOAL = "先看求根公式怎样由配方法推出，再用 Δ＝b²−4ac 判断两个不相等实根、两个相等实根、没有实根三种情况，最后按「定系数→算 Δ→判断→代公式→写解」解 2x²−6x＋4＝0。对应课本 p10–13。"

EXTRA_CSS = FUNC_CSS + FRAC_CSS + RAD_CSS + EQ_CSS


def fx(num, den):
    return ('<span class="frac qfrac"><span class="num">%s</span>'
            '<span class="fracbar"></span><span class="den">%s</span></span>') % (num, den)


_QUIZ = [
    {
        "stem": "方程 x²−5x＋6＝0 中，b²−4ac 的值是（　）",
        "opts": [("1", True), ("−1", False), ("11", False), ("49", False)],
        "fb": "a＝1，b＝−5，c＝6，Δ＝(−5)²−4×1×6＝25−24＝1。",
    },
    {
        "stem": "方程 x²−2x＋1＝0 的根的情况是（　）",
        "opts": [("有两个相等的实数根", True), ("有两个不相等的实数根", False), ("没有实数根", False), ("只有一个实数根", False)],
        "fb": "Δ＝(−2)²−4×1×1＝0，所以有两个相等的实数根 x₁＝x₂＝1。",
    },
    {
        "stem": "方程 x²＋x＋1＝0 的根的情况是（　）",
        "opts": [("没有实数根", True), ("有两个相等的实数根", False), ("有两个不相等的实数根", False), ("无法判断", False)],
        "fb": "Δ＝1²−4×1×1＝−3＜0，所以没有实数根。",
    },
    {
        "stem": "用公式法解 2x²−3x−2＝0 时，Δ 等于（　）",
        "opts": [("25", True), ("7", False), ("−7", False), ("9", False)],
        "fb": "a＝2，b＝−3，c＝−2，Δ＝(−3)²−4×2×(−2)＝9＋16＝25。",
    },
    {
        "stem": "求根公式 x＝(−b±√(b²−4ac))/(2a) 中，分母是（　）",
        "opts": [("2a", True), ("a", False), ("2b", False), ("4a", False)],
        "fb": "配方时左边是 (x＋b/(2a))²，开平方后解出 x，分母是 2a，且 a≠0。",
    },
]

SECTIONS = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>求根公式从哪来：对一般形式配方</h2></div>
    <p class="sec-sub">从 ax²＋bx＋c＝0（a≠0）出发，点「下一步」，看配方怎样推出求根公式。</p>
    <div class="card">
      <div class="eq-main">ax²＋bx＋c＝0<small>a≠0，两边可以同时除以 a</small></div>
      <div class="qsteps" id="formulaSteps">
        <span><em>除以 a</em>两边同时除以 a：x²＋__FX_BA__x＋__FX_CA__＝0。</span>
        <span><em>移项</em>把常数项移到右边：x²＋__FX_BA__x＝−__FX_CA__。</span>
        <span><em>配方</em>两边加一次项系数一半的平方 __FX_B2A2__：x²＋__FX_BA__x＋__FX_B2A2__＝__FX_DISC__。</span>
        <span><em>写平方</em>左边写成完全平方：(x＋__FX_B2A__)²＝__FX_DISC__。</span>
        <span><em>开平方</em>当 b²−4ac≥0 时，x＋__FX_B2A__＝±√(b²−4ac)/(2a)，所以 <b>x＝(−b±√(b²−4ac))/(2a)</b>。</span>
      </div>
      <div class="readout" id="formulaReadout"></div>
      <div class="step-tools">
        <button class="btn btn--primary" type="button" id="formulaNext">下一步</button>
        <button class="btn" type="button" id="formulaReset">重来</button>
        <span class="step-count" id="formulaCount">第 0 / 5 步</span>
      </div>
      <p class="domain-note"><b>依据：</b>配方法；开平方要求右边 b²−4ac≥0，这正是判别式出现的地方。</p>
    </div>
  </section>

  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>判别式 Δ＝b²−4ac 决定根的情况</h2></div>
    <p class="sec-sub">点按钮切换三种方程，观察 Δ 的符号与根的个数。</p>
    <div class="card">
      <div class="qpick" id="deltaPick">
        <button type="button" data-case="pos" class="is-on">Δ＞0：x²−4x＋3＝0</button>
        <button type="button" data-case="zero">Δ＝0：x²−6x＋9＝0</button>
        <button type="button" data-case="neg">Δ＜0：x²＋x＋1＝0</button>
      </div>
      <div class="coef-strip" id="deltaCoef">
        <div class="coef" id="dA"><small>a</small><b>1</b></div>
        <div class="coef" id="dB"><small>b</small><b>−4</b></div>
        <div class="coef" id="dC"><small>c</small><b>3</b></div>
      </div>
      <div class="verdict" id="deltaReadout"></div>
      <table class="sign-table">
        <tr><th>判别式</th><th>根的情况</th><th>抛物线与 x 轴</th></tr>
        <tr id="rowPos"><td>Δ＞0</td><td>两个不相等实根</td><td>两个交点</td></tr>
        <tr id="rowZero"><td>Δ＝0</td><td>两个相等实根</td><td>一个交点</td></tr>
        <tr id="rowNeg"><td>Δ＜0</td><td>没有实数根</td><td>没有交点</td></tr>
      </table>
      <p class="domain-note"><b>记忆：</b>Δ 只看符号；Δ＞0 两个不等根，Δ＝0 两个相等根，Δ＜0 没有实根。</p>
    </div>
  </section>

  <section id="s03">
    <div class="sec-head"><span class="sec-no">03</span><h2>用公式法解 2x²−6x＋4＝0</h2></div>
    <p class="sec-sub">按「定系数→算 Δ→判断→代公式→写解」五步走，每一步都写依据。</p>
    <div class="card">
      <div class="eq-main" id="fiveEq">2x²−6x＋4＝0<small>先写出 a、b、c</small></div>
      <div class="qsteps" id="fiveSteps">
        <span><em>定系数</em>对照 ax²＋bx＋c＝0，得 <b>a＝2，b＝−6，c＝4</b>。</span>
        <span><em>算 Δ</em>Δ＝b²−4ac＝(−6)²−4×2×4＝36−32＝<b>4</b>。</span>
        <span><em>判断</em>Δ＝4＞0，所以方程有<b>两个不相等的实数根</b>。</span>
        <span><em>代公式</em>x＝(6±√4)/(2×2)＝(6±2)/4。</span>
        <span><em>写解</em>x₁＝(6＋2)/4＝2，x₂＝(6−2)/4＝1，所以 <b>x₁＝2，x₂＝1</b>。</span>
      </div>
      <div class="coef-strip" id="fiveCoef">
        <div class="coef" id="fA"><small>a</small><b>2</b></div>
        <div class="coef" id="fB"><small>b</small><b>−6</b></div>
        <div class="coef" id="fC"><small>c</small><b>4</b></div>
      </div>
      <div class="readout" id="fiveReadout"></div>
      <div class="step-tools">
        <button class="btn btn--primary" type="button" id="fiveNext">下一步</button>
        <button class="btn" type="button" id="fiveReset">重来</button>
        <span class="step-count" id="fiveCount">第 0 / 5 步</span>
      </div>
      <p class="domain-note"><b>顺序：</b>先算 Δ 再代公式；Δ 的符号决定有没有根，代公式时注意 b 的负号。</p>
    </div>
  </section>

  <section id="s04">
    <div class="sec-head"><span class="sec-no">04</span><h2>四个常见错误</h2></div>
    __MIS__
  </section>

  <section id="s05">
    <div class="sec-head"><span class="sec-no">05</span><h2>小结与中考连接</h2></div>
    <div class="conclusion">
      求根公式：<b>x＝(−b±√(b²−4ac))/(2a)</b>，其中 <b>Δ＝b²−4ac</b>。Δ＞0 有两个不相等实根，Δ＝0 有两个相等实根，Δ＜0 没有实数根。公式法适用于所有一元二次方程。
      <p class="transfer"><b>最容易丢分：</b>b、c 的符号代入错误；Δ 算错；Δ＜0 仍写根；分母只写 a。</p>
      <div class="exam">
        <b>长春落点：</b>长春近五年常在选择题、填空题中判断根的情况或求 Δ，在解答题中要求用公式法解方程；也常与“已知根的情况求字母取值范围”结合。要求学生先写 Δ，再下结论，最后代公式。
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
  <h2>教师模式 · 25.2.2 公式法</h2>
  <p>2024 人教版九上第二十五章 25.2.2（p10–13）。核对日期 2026-12-03。</p>

  <h3>本节目标</h3>
  <p>理解求根公式由配方法推出；掌握判别式 Δ＝b²−4ac 与根的情况的对应关系；会用公式法解一元二次方程，并能正确代入 a、b、c。</p>

  <h3>3 分钟开场</h3>
  <p>先复习配方法解 x²＋6x＋5＝0，再把系数换成字母 a、b、c，让学生看着屏幕上的推导步骤说出“下一步做什么”，最后得到求根公式。强调公式不是背出来的，是配出来的。</p>

  <h3>板书提纲</h3>
  <ol>
    <li>求根公式：x＝(−b±√(b²−4ac))/(2a)（a≠0）。</li>
    <li>判别式：Δ＝b²−4ac。</li>
    <li>Δ＞0 两个不等实根；Δ＝0 两个相等实根；Δ＜0 没有实根。</li>
    <li>公式法五步：定系数、算 Δ、判断、代公式、写解。</li>
  </ol>

  <h3>最容易错的地方</h3>
  <p>学生代入 b、c 时经常漏掉负号，尤其是 b 为负数时；算 Δ 时把 −4ac 写成 ＋4ac；Δ＜0 仍继续开平方。屏幕上把 a、b、c 单独列成系数条，先高亮再代入，减少符号错误。</p>

  <h3>易错点</h3>
  <ol>
    <li>b、c 的符号代入错误。</li>
    <li>Δ 算成 b²＋4ac 或漏乘 a。</li>
    <li>Δ＜0 仍写实数根。</li>
    <li>求根公式分母写成 a。</li>
  </ol>

  <h3>与中考的衔接</h3>
  <p>长春卷常在选择题中问“根的情况”，在填空题中求 Δ 或字母范围，在解答题中要求用公式法完整书写。评分点通常在“算 Δ”和“代公式”两步，必须写出 a、b、c 的值。</p>

  <h3>课后 1 题</h3>
  <p>用公式法解 x²−4x＋3＝0。答：a＝1，b＝−4，c＝3；Δ＝16−12＝4；x＝(4±2)/2；x₁＝3，x₂＝1。</p>

  <h3>离线使用</h3>
  <p>本页单文件，无网络请求；手机竖屏可用，投影模式在右上角，按 T 开教师模式。</p>
"""

SCRIPT = FUNC_JS + FRAC_JS + RAD_JS + EQ_JS + r"""
(function () {
  "use strict";
  var $ = C6.$;
  var steps = document.querySelectorAll("#formulaSteps > span");
  var stage = 0, MAX = 5;

  function formulaDraw() {
    Q.reveal(steps, stage);
    if (stage === 0) {
      $("formulaReadout").innerHTML = "<b>从 ax²＋bx＋c＝0 出发。</b><small>点「下一步」，先两边除以 a。</small>";
    } else if (stage < MAX) {
      $("formulaReadout").innerHTML = "<b>已走到第 " + stage + " 步。</b><small>继续配方，最后会得到求根公式。</small>";
    } else {
      $("formulaReadout").innerHTML = "<b>求根公式：x＝(−b±√(b²−4ac))/(2a)。</b><small>它由配方法推出；b²−4ac≥0 时才有实数根。</small>";
    }
    $("formulaCount").textContent = "第 " + stage + " / 5 步";
    $("formulaNext").disabled = stage >= MAX;
  }
  $("formulaNext").addEventListener("click", function () { if (stage < MAX) stage += 1; formulaDraw(); });
  $("formulaReset").addEventListener("click", function () { stage = 0; formulaDraw(); });
  formulaDraw();
})();

(function () {
  "use strict";
  var $ = C6.$;
  var box = $("deltaPick");
  if (!box) return;
  var cases = {
    pos: { a: 1, b: -4, c: 3, d: 4, txt: "<b>Δ＝(−4)²−4×1×3＝16−12＝4＞0。</b><small>有两个不相等的实数根：x₁＝3，x₂＝1。</small>", row: "rowPos" },
    zero: { a: 1, b: -6, c: 9, d: 0, txt: "<b>Δ＝(−6)²−4×1×9＝36−36＝0。</b><small>有两个相等的实数根：x₁＝x₂＝3。</small>", row: "rowZero" },
    neg: { a: 1, b: 1, c: 1, d: -3, txt: "<b>Δ＝1²−4×1×1＝1−4＝−3＜0。</b><small>在实数范围内没有根，不能开平方。</small>", row: "rowNeg" }
  };
  function setCase(key) {
    var d = cases[key];
    Q.setPick(box, "data-case", key);
    $("dA").querySelector("b").textContent = Q.num(d.a);
    $("dB").querySelector("b").textContent = Q.num(d.b);
    $("dC").querySelector("b").textContent = Q.num(d.c);
    $("deltaReadout").innerHTML = d.txt;
    ["rowPos", "rowZero", "rowNeg"].forEach(function (id) {
      $(id).classList.toggle("is-hit", id === d.row);
    });
  }
  box.querySelectorAll("button").forEach(function (b) {
    b.addEventListener("click", function () { setCase(b.getAttribute("data-case")); });
  });
  setCase("pos");
})();

(function () {
  "use strict";
  var $ = C6.$;
  var steps = document.querySelectorAll("#fiveSteps > span");
  var coefs = [$("fA"), $("fB"), $("fC")];
  var stage = 0, MAX = 5;

  function fiveDraw() {
    Q.reveal(steps, stage);
    Q.hot(coefs, stage >= 1 ? 3 : 0);
    if (stage === 0) {
      $("fiveReadout").innerHTML = "<b>方程：2x²−6x＋4＝0。</b><small>点「下一步」，先定 a、b、c。</small>";
    } else if (stage < MAX) {
      $("fiveReadout").innerHTML = "<b>已走到第 " + stage + " 步。</b><small>继续算 Δ、代公式，写出两个根。</small>";
    } else {
      $("fiveReadout").innerHTML = "<b>Δ＝4，x₁＝2，x₂＝1。</b><small>先判断 Δ＞0，再代求根公式；两个根都是整数。</small>";
    }
    $("fiveCount").textContent = "第 " + stage + " / 5 步";
    $("fiveNext").disabled = stage >= MAX;
  }
  $("fiveNext").addEventListener("click", function () { if (stage < MAX) stage += 1; fiveDraw(); });
  $("fiveReset").addEventListener("click", function () { stage = 0; fiveDraw(); });
  fiveDraw();
})();
"""

MIS = mis_block([
    ("符号代入错误", "b＝−6 时，−b＝6；算 Δ 时 b²＝(−6)²＝36。符号要先带括号再平方、再取相反数。"),
    ("Δ 算错", "Δ＝b²−4ac，注意是<b>减去</b> 4ac，且 a、c 都要带符号；漏乘 a 或把减号写成加号都会错。"),
    ("Δ＜0 仍写根", "Δ＜0 时右边是负数，不能开平方，方程<b>没有实数根</b>；不要写成“无解”以外的根。"),
    ("分母写错", "求根公式的分母是 <b>2a</b>，不是 a，也不是 2b；代入时先把分母算出来。"),
])

# 把推导链里的分数占位替换成分数条；先替换长占位，避免前缀误伤。
SECTIONS = (SECTIONS
            .replace("__FX_B2A2__", fx("b", "2a") + "<sup>2</sup>")
            .replace("__FX_B2A__", fx("b", "2a"))
            .replace("__FX_BA__", fx("b", "a"))
            .replace("__FX_CA__", fx("c", "a"))
            .replace("__FX_DISC__", fx("b²−4ac", "4a²")))
SECTIONS = SECTIONS.replace("__MIS__", MIS).replace("__QUIZ__", quiz_block(_QUIZ))
