# -*- coding: utf-8 -*-
"""25.2.4 根与系数的关系：两根和积、系数对照、已知一根求另一根。"""

from _base import quiz_block, mis_block
from _func import FUNC_CSS, FUNC_JS
from _frac import FRAC_CSS, FRAC_JS
from _rad import RAD_CSS, RAD_JS
from _eq25 import EQ_CSS, EQ_JS

TITLE = "根与系数的关系"
SUBTITLE = "若 x₁、x₂ 是 ax²＋bx＋c＝0 的两个根，则 x₁＋x₂＝−b/a，x₁x₂＝c/a。"
GOAL = "先由 x²−5x＋6＝0 的两根 2、3 算出和 5、积 6，对照系数归纳韦达定理；再验证 a≠1 时仍成立；最后用两根和、两根积，在已知一根时求另一根与字母系数。对应课本 p17。"

EXTRA_CSS = FUNC_CSS + FRAC_CSS + RAD_CSS + EQ_CSS


def fx(num, den):
    return ('<span class="frac qfrac"><span class="num">%s</span>'
            '<span class="fracbar"></span><span class="den">%s</span></span>') % (num, den)


_QUIZ = [
    {
        "stem": "方程 x²−5x＋6＝0 的两个根之和是（　）",
        "opts": [("5", True), ("−5", False), ("6", False), ("−6", False)],
        "fb": "a＝1，b＝−5，x₁＋x₂＝−b/a＝5。",
    },
    {
        "stem": "方程 x²＋3x−4＝0 的两个根之积是（　）",
        "opts": [("−4", True), ("4", False), ("3", False), ("−3", False)],
        "fb": "a＝1，c＝−4，x₁x₂＝c/a＝−4。",
    },
    {
        "stem": "已知 x²−5x＋k＝0 的一个根是 2，另一个根是（　）",
        "opts": [("3", True), ("−3", False), ("5", False), ("2", False)],
        "fb": "两根之和等于 5，所以 2＋x₂＝5，x₂＝3。",
    },
    {
        "stem": "上题中 k 的值是（　）",
        "opts": [("6", True), ("5", False), ("−6", False), ("3", False)],
        "fb": "两根之积等于 k，所以 k＝2×3＝6。",
    },
    {
        "stem": "方程 2x²−6x＋4＝0 的两个根之和是（　）",
        "opts": [("3", True), ("−3", False), ("6", False), ("2", False)],
        "fb": "a＝2，b＝−6，x₁＋x₂＝−b/a＝−(−6)/2＝6/2＝3。",
    },
]

SECTIONS = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>从两根算和与积，再对照系数</h2></div>
    <p class="sec-sub">先解 x²−5x＋6＝0，再算两根的和与积，看它们和 a、b、c 有什么关系。</p>
    <div class="card">
      <div class="eq-main" id="vietaEq">x²−5x＋6＝0<small>a＝1，b＝−5，c＝6</small></div>
      <div class="qsteps" id="vietaSteps">
        <span><em>求根</em>十字相乘得 (x−2)(x−3)＝0，所以 <b>x₁＝2，x₂＝3</b>。</span>
        <span><em>算和积</em>x₁＋x₂＝2＋3＝<b>5</b>；x₁x₂＝2×3＝<b>6</b>。</span>
        <span><em>对照系数</em>−b/a＝−(−5)/1＝<b>5</b>；c/a＝6/1＝<b>6</b>，与两根的和、积分别相等。</span>
        <span><em>归纳</em>对 ax²＋bx＋c＝0（a≠0），有 <b>x₁＋x₂＝−b/a，x₁x₂＝c/a</b>。</span>
      </div>
      <div class="coef-strip" id="vietaCoef">
        <div class="coef" id="vA"><small>a</small><b>1</b></div>
        <div class="coef" id="vB"><small>b</small><b>−5</b></div>
        <div class="coef" id="vC"><small>c</small><b>6</b></div>
      </div>
      <div class="readout" id="vietaReadout"></div>
      <div class="step-tools">
        <button class="btn btn--primary" type="button" id="vietaNext">下一步</button>
        <button class="btn" type="button" id="vietaReset">重来</button>
        <span class="step-count" id="vietaCount">第 0 / 4 步</span>
      </div>
      <p class="domain-note"><b>依据：</b>把求根公式的两个根相加、相乘，化简后分别得到 −b/a 与 c/a。</p>
    </div>
  </section>

  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>再验证两个方程</h2></div>
    <p class="sec-sub">点按钮切换，先求根再算和积，最后与 −b/a、c/a 对照。</p>
    <div class="card">
      <div class="qpick" id="checkPick">
        <button type="button" data-case="one" class="is-on">x²＋3x−4＝0</button>
        <button type="button" data-case="two">2x²−6x＋4＝0</button>
      </div>
      <div class="coef-strip" id="checkCoef">
        <div class="coef" id="cA"><small>a</small><b>1</b></div>
        <div class="coef" id="cB"><small>b</small><b>3</b></div>
        <div class="coef" id="cC"><small>c</small><b>−4</b></div>
      </div>
      <div class="verdict" id="checkReadout"></div>
      <table class="sign-table">
        <tr><th>方程</th><th>两根</th><th>两根和</th><th>两根积</th></tr>
        <tr id="rowOne"><td>x²＋3x−4＝0</td><td>1 和 −4</td><td>−3</td><td>−4</td></tr>
        <tr id="rowTwo"><td>2x²−6x＋4＝0</td><td>1 和 2</td><td>3</td><td>2</td></tr>
      </table>
      <p class="domain-note"><b>注意：</b>a≠1 时，两根和是 −b/a，两根积是 c/a，不能直接读 b、c。</p>
    </div>
  </section>

  <section id="s03">
    <div class="sec-head"><span class="sec-no">03</span><h2>已知一根，求另一根与 k</h2></div>
    <p class="sec-sub">x²−5x＋k＝0 的一个根是 2；不解方程，用两根和、两根积求另一根与 k。</p>
    <div class="card">
      <div class="eq-main" id="kEq">x²−5x＋k＝0<small>已知 x₁＝2，a＝1，b＝−5</small></div>
      <div class="qsteps" id="kSteps">
        <span><em>用两根和</em>x₁＋x₂＝−b/a＝5，即 2＋x₂＝5，得 <b>x₂＝3</b>。</span>
        <span><em>用两根积</em>x₁x₂＝c/a＝k，即 2×3＝<b>k</b>，所以 k＝6。</span>
        <span><em>检验</em>把 k＝6 代回，x²−5x＋6＝0 的两根正是 2 和 3，符合题意。</span>
      </div>
      <div class="readout" id="kReadout"></div>
      <div class="step-tools">
        <button class="btn btn--primary" type="button" id="kNext">下一步</button>
        <button class="btn" type="button" id="kReset">重来</button>
        <span class="step-count" id="kCount">第 0 / 3 步</span>
      </div>
      <p class="domain-note"><b>关键：</b>已知一根求另一根，优先用两根和；求字母系数，优先用两根积。</p>
    </div>
  </section>

  <section id="s04">
    <div class="sec-head"><span class="sec-no">04</span><h2>四个常见错误</h2></div>
    __MIS__
  </section>

  <section id="s05">
    <div class="sec-head"><span class="sec-no">05</span><h2>小结与中考连接</h2></div>
    <div class="conclusion">
      韦达定理：若 x₁、x₂ 是 <b>ax²＋bx＋c＝0（a≠0）</b>的两个根，则 <b>x₁＋x₂＝−b/a</b>，<b>x₁x₂＝c/a</b>。它能让我们不解方程就求两根的和、积，或已知一根求另一根与字母系数。
      <p class="transfer"><b>最容易丢分：</b>忘记 −b/a 的负号；a≠1 时直接用 b、c；两根积写成 −c/a；已知一根求另一根时又去解方程。</p>
      <div class="exam">
        <b>长春落点：</b>长春近五年常在填空题中给出方程的一个根求另一个根或字母系数，在解答题中与“根与系数的关系”综合；2024 审定版把这一内容列为必学，考查频率明显上升。要求学生先写出 a、b、c，再代入 −b/a 与 c/a。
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
  <h2>教师模式 · 25.2.4 根与系数的关系</h2>
  <p>2024 人教版九上第二十五章 25.2.4（p17）。核对日期 2026-12-03。</p>

  <h3>本节目标</h3>
  <p>理解并记住韦达定理 x₁＋x₂＝−b/a、x₁x₂＝c/a；会由方程的两个根求系数的关系；会不解方程，用两根和、两根积求另一根或字母系数。</p>

  <h3>3 分钟开场</h3>
  <p>先让学生解 x²−5x＋6＝0，得到 2 和 3；再问“不解放程，能不能直接看出两根的和与积”。引导学生把 5、6 与 −b、c 对照，提出猜想，再用另一个方程验证。</p>

  <h3>板书提纲</h3>
  <ol>
    <li>韦达定理：x₁＋x₂＝−b/a，x₁x₂＝c/a（a≠0）。</li>
    <li>先写 a、b、c，再代入，注意负号。</li>
    <li>已知一根：用两根和求另一根，用两根积求字母系数。</li>
    <li>a≠1 时不能直接读 b、c，要除以 a。</li>
  </ol>

  <h3>最容易错的地方</h3>
  <p>学生常把两根和写成 b/a，忘记负号；a≠1 时直接用 b、c；求积时把 c/a 写成 −c/a。屏幕上把 a、b、c 单独列出，先高亮再代入，并在验证屏用两个不同 a 的方程对照。</p>

  <h3>易错点</h3>
  <ol>
    <li>忘记 −b/a 的负号。</li>
    <li>a≠1 时直接用 b、c。</li>
    <li>两根积写成 −c/a。</li>
    <li>已知一根求另一根时又去解方程，浪费时间且易错。</li>
  </ol>

  <h3>与中考的衔接</h3>
  <p>长春卷常在填空题中给出一个根求另一个根或字母系数，在解答题中与方程、函数综合。2024 审定版把根与系数的关系列为必学，要求学生不仅能背公式，还能说明“由求根公式相加、相乘得到”。</p>

  <h3>课后 1 题</h3>
  <p>已知 x²＋3x＋k＝0 的一个根是 1，求另一个根与 k。答：两根和 −3，所以另一根 −4；两根积 k＝1×(−4)＝−4。</p>

  <h3>离线使用</h3>
  <p>本页单文件，无网络请求；手机竖屏可用，投影模式在右上角，按 T 开教师模式。</p>
"""

SCRIPT = FUNC_JS + FRAC_JS + RAD_JS + EQ_JS + r"""
(function () {
  "use strict";
  var $ = C6.$;
  var steps = document.querySelectorAll("#vietaSteps > span");
  var coefs = [$("vA"), $("vB"), $("vC")];
  var stage = 0, MAX = 4;

  function vietaDraw() {
    Q.reveal(steps, stage);
    Q.hot(coefs, stage >= 3 ? 3 : 0);
    if (stage === 0) {
      $("vietaReadout").innerHTML = "<b>方程：x²−5x＋6＝0。</b><small>点「下一步」，先求出两个根。</small>";
    } else if (stage < MAX) {
      $("vietaReadout").innerHTML = "<b>已走到第 " + stage + " 步。</b><small>继续算和、积，再与系数对照。</small>";
    } else {
      $("vietaReadout").innerHTML = "<b>x₁＋x₂＝5＝−b/a，x₁x₂＝6＝c/a。</b><small>这就是根与系数的关系（韦达定理）。</small>";
    }
    $("vietaCount").textContent = "第 " + stage + " / 4 步";
    $("vietaNext").disabled = stage >= MAX;
  }
  $("vietaNext").addEventListener("click", function () { if (stage < MAX) stage += 1; vietaDraw(); });
  $("vietaReset").addEventListener("click", function () { stage = 0; vietaDraw(); });
  vietaDraw();
})();

(function () {
  "use strict";
  var $ = C6.$;
  var box = $("checkPick");
  if (!box) return;
  var cases = {
    one: {
      a: 1, b: 3, c: -4, row: "rowOne",
      txt: "<b>x²＋3x−4＝0 的两根是 1 和 −4。</b><small>两根和 1＋(−4)＝−3＝−b/a；两根积 1×(−4)＝−4＝c/a。</small>"
    },
    two: {
      a: 2, b: -6, c: 4, row: "rowTwo",
      txt: "<b>2x²−6x＋4＝0 的两根是 1 和 2。</b><small>两根和 1＋2＝3＝−b/a＝6/2；两根积 1×2＝2＝c/a＝4/2。</small>"
    }
  };
  function setCase(key) {
    var d = cases[key];
    Q.setPick(box, "data-case", key);
    $("cA").querySelector("b").textContent = Q.num(d.a);
    $("cB").querySelector("b").textContent = Q.num(d.b);
    $("cC").querySelector("b").textContent = Q.num(d.c);
    $("checkReadout").innerHTML = d.txt;
    ["rowOne", "rowTwo"].forEach(function (id) {
      $(id).classList.toggle("is-hit", id === d.row);
    });
  }
  box.querySelectorAll("button").forEach(function (b) {
    b.addEventListener("click", function () { setCase(b.getAttribute("data-case")); });
  });
  setCase("one");
})();

(function () {
  "use strict";
  var $ = C6.$;
  var steps = document.querySelectorAll("#kSteps > span");
  var stage = 0, MAX = 3;

  function kDraw() {
    Q.reveal(steps, stage);
    if (stage === 0) {
      $("kReadout").innerHTML = "<b>已知 x₁＝2，a＝1，b＝−5。</b><small>点「下一步」，先用两根和求另一根。</small>";
    } else if (stage < MAX) {
      $("kReadout").innerHTML = "<b>已走到第 " + stage + " 步。</b><small>继续用两根积求 k，并检验。</small>";
    } else {
      $("kReadout").innerHTML = "<b>另一根是 3，k＝6。</b><small>两根和 5，两根积 6；代回方程正是 x²−5x＋6＝0。</small>";
    }
    $("kCount").textContent = "第 " + stage + " / 3 步";
    $("kNext").disabled = stage >= MAX;
  }
  $("kNext").addEventListener("click", function () { if (stage < MAX) stage += 1; kDraw(); });
  $("kReset").addEventListener("click", function () { stage = 0; kDraw(); });
  kDraw();
})();
"""

MIS = mis_block([
    ("忘记负号", "两根和是 <b>−b/a</b>，不是 b/a；b＝−5 时，−b/a＝5。"),
    ("a≠1 时直接用 b、c", "a≠1 时，两根和是 −b/a，两根积是 c/a，必须先除以 a，不能直接读 b、c。"),
    ("两根积符号写错", "两根积是 <b>c/a</b>，不带负号；c 为负时积才是负的。"),
    ("已知一根又去解方程", "已知一根求另一根，直接用两根和；求字母系数，直接用两根积，不必重新解方程。"),
])

# 把文字里的 c/a 等分数写成真正的分数条（只在两处说明中出现）。
SECTIONS = SECTIONS.replace("−b/a＝−(−5)/1", "−b/a＝−(−5)/1")
SECTIONS = SECTIONS.replace("__MIS__", MIS).replace("__QUIZ__", quiz_block(_QUIZ))
