# -*- coding: utf-8 -*-
"""24.1.1 平均数、加权平均数：求和÷个数、加权平均、用样本估计总体。"""

from _base import quiz_block, mis_block
from _func import FUNC_CSS, FUNC_JS
from _stat24 import STAT_CSS, STAT_JS

TITLE = "平均数、加权平均数"
SUBTITLE = "平均数＝一组数据的总和÷个数；加权平均数＝各项与权的乘积之和÷权的和。"

GOAL = "先按「逐个相加→求和→除以个数」拆步算平均数，再用两个滑杆体会权的作用，最后用频数表由样本平均数估计总体。对应课本 p155–162。"

EXTRA_CSS = FUNC_CSS + STAT_CSS

_QUIZ = [
    {
        "stem": "一组数据 2、4、6、8、10 的平均数是（　）",
        "opts": [("6", True), ("5", False), ("7", False), ("8", False)],
        "fb": "先求和：2＋4＋6＋8＋10＝30；再除以个数：30÷5＝6。",
    },
    {
        "stem": "一组数据 3、5、7、9 的平均数是（　）",
        "opts": [("6", True), ("5", False), ("7", False), ("8", False)],
        "fb": "3＋5＋7＋9＝24，24÷4＝6。",
    },
    {
        "stem": "平时分 80 权为 2，期末分 90 权为 3，加权平均数是（　）",
        "opts": [("86", True), ("85", False), ("84", False), ("90", False)],
        "fb": "2×80＝160，3×90＝270，160＋270＝430，430÷(2＋3)＝86。",
    },
    {
        "stem": "加权平均数中的「权」，反映的是（　）",
        "opts": [("数据的相对重要程度", True), ("数据的大小", False), ("数据的个数", False), ("数据的最大值", False)],
        "fb": "权越大，这一项在平均数中占的比重越大；权不是数据本身的大小。",
    },
    {
        "stem": "一组数据的每个数都增加 2，这组数据的平均数（　）",
        "opts": [("增加 2", True), ("不变", False), ("增加 1", False), ("变成原来的 2 倍", False)],
        "fb": "每个数都加 2，总和增加 2×个数，再除以个数，平均数正好增加 2。",
    },
]

SECTIONS = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>算术平均数：先把所有数加起来</h2></div>
    <p class="sec-sub">点「下一步」，看 2、4、6、8、10 怎样一步步加出总和，再除以个数。</p>
    <div class="card">
      <div class="data-row" id="meanRow">
        <div class="data-card" data-i="0">2<small>第 1 个</small></div>
        <div class="data-card" data-i="1">4<small>第 2 个</small></div>
        <div class="data-card" data-i="2">6<small>第 3 个</small></div>
        <div class="data-card" data-i="3">8<small>第 4 个</small></div>
        <div class="data-card" data-i="4">10<small>第 5 个</small></div>
      </div>
      <div class="step-lines" id="meanSteps">
        <span>第 1 步：这组数据是 2、4、6、8、10，一共 <b>5</b> 个。</span>
        <span>第 2 步：先加前两个，<b>2＋4＝6</b>。</span>
        <span>第 3 步：再加 6，<b>6＋6＝12</b>。</span>
        <span>第 4 步：再加 8，<b>12＋8＝20</b>。</span>
        <span>第 5 步：再加 10，<b>20＋10＝30</b>，总和是 30。</span>
        <span>第 6 步：平均数＝总和÷个数＝<b>30÷5＝6</b>。</span>
      </div>
      <div class="readout" id="meanReadout"><b>平均数＝总和÷个数。</b><small>先求总和，再除以数据的个数。</small></div>
      <div class="step-tools">
        <button class="btn btn--primary" type="button" id="meanNext">下一步</button>
        <button class="btn" type="button" id="meanReset">重来</button>
        <span class="step-count" id="meanCount">第 0 / 6 步</span>
      </div>
    </div>
  </section>

  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>加权平均数：权大的项更重要</h2></div>
    <p class="sec-sub">拖两个滑杆改变平时分和期末分；权分别是 2 和 3。</p>
    <div class="card">
      <div class="expr-line" id="wExpr"><b>加权平均数＝(平时分×2＋期末分×3)÷(2＋3)</b></div>
      <div class="slider-row">
        <label for="wA">平时分 a</label>
        <input type="range" id="wA" min="70" max="90" step="10" value="80">
        <span class="slider-val" id="wAVal">80</span>
      </div>
      <div class="slider-row">
        <label for="wB">期末分 b</label>
        <input type="range" id="wB" min="80" max="100" step="10" value="90">
        <span class="slider-val" id="wBVal">90</span>
      </div>
      <div class="chart-stage"><svg id="wStage" viewBox="0 0 460 250" role="img" aria-label="平时分与期末分的加权贡献"></svg></div>
      <div class="readout" id="wReadout"></div>
      <p class="domain-note"><b>权的作用：</b>权越大，这一项在平均数里占的比重越大。权可以是次数、人数，也可以是比例。</p>
    </div>
  </section>

  <section id="s03">
    <div class="sec-head"><span class="sec-no">03</span><h2>用样本平均数估计总体</h2></div>
    <p class="sec-sub">每个分数出现的人数就是它的权；先算样本平均数，再估计总体。</p>
    <div class="card">
      <div class="chart-stage"><svg id="freqStage" viewBox="0 0 420 215" role="img" aria-label="各分数出现人数的条形图"></svg></div>
      <table class="dtable">
        <tr><th>分数</th><th>人数（权）</th><th>分数×人数</th></tr>
        <tr><td>2</td><td>2</td><td>4</td></tr>
        <tr><td>4</td><td>1</td><td>4</td></tr>
        <tr><td>8</td><td>1</td><td>8</td></tr>
        <tr class="is-hit"><td>合计</td><td>4</td><td>16</td></tr>
      </table>
      <div class="readout">
        <b>样本平均数＝(2×2＋4×1＋8×1)÷4＝16÷4＝4。</b>
        <small>如果样本有代表性，就可以用 4 估计总体的平均数。</small>
      </div>
      <p class="domain-note"><b>注意：</b>用样本估计总体，前提是样本要有代表性；样本偏了，估计值也会整体偏。</p>
    </div>
  </section>

  <section id="s04">
    <div class="sec-head"><span class="sec-no">04</span><h2>四个常见错误</h2></div>
    __MIS__
  </section>

  <section id="s05">
    <div class="sec-head"><span class="sec-no">05</span><h2>小结与中考连接</h2></div>
    <div class="conclusion">
      平均数刻画一组数据的<b>集中趋势</b>：先把所有数据加起来，再除以个数。加权平均数把「权」乘到每一项上，再除以权的和。
      <p class="transfer"><b>最容易丢分：</b>求和时漏数；个数数错；把权当成数据本身；用样本估计总体时忽略样本的代表性。</p>
      <div class="exam">
        <b>长春落点：</b>长春近五年常在选择题、填空题中直接考平均数与加权平均数的计算，解答题则常给出频数表或统计图，要求先算样本平均数，再估计总体。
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
  <h2>教师模式 · 24.1.1 平均数、加权平均数</h2>
  <p>2024 人教版八下第二十四章 24.1（p155–162）。核对日期 2026-12-03。</p>

  <h3>本节目标</h3>
  <p>理解算术平均数与加权平均数的意义；会按「求和÷个数」算平均数，会按「各项乘积之和÷权和」算加权平均数；知道权表示相对重要程度，能用样本平均数估计总体。</p>

  <h3>3 分钟开场</h3>
  <p>先问「5 次测验分别是 2、4、6、8、10 分，平均几次」，让学生自己把所有数加起来再除以 5。再把「平时分占 2 份、期末分占 3 份」摆出来，追问「直接相加除以 2 行不行」，引出加权平均数。</p>

  <h3>板书提纲</h3>
  <ol>
    <li>平均数＝总和÷个数。</li>
    <li>加权平均数＝(x₁w₁＋x₂w₂＋…＋xₙwₙ)÷(w₁＋w₂＋…＋wₙ)。</li>
    <li>权表示相对重要程度，可以是次数、人数或比例。</li>
    <li>用样本平均数估计总体平均数，样本要有代表性。</li>
  </ol>

  <h3>最容易错的地方</h3>
  <p>学生算平均数时容易漏加或把个数数错。屏幕上让「和」与「个数」同时可见，每一步都写出累加结果。加权平均数则常把权当成数据本身，要强调「权乘到数据上，最后除以权的和」。</p>

  <h3>易错点</h3>
  <ol>
    <li>求和时漏掉某个数据。</li>
    <li>数据的个数数错，尤其是含重复数据时。</li>
    <li>加权平均数没有除以权的和，或把权当成数据。</li>
    <li>用样本估计总体时，样本没有代表性。</li>
  </ol>

  <h3>与中考的衔接</h3>
  <p>长春卷常在选择题、填空题中直接考平均数与加权平均数的计算；解答题常给出频数表、直方图或抽样数据，先求样本平均数，再估计总体。要求学生写清「总和」「个数」「权」三个量。</p>

  <h3>课后 1 题</h3>
  <p>某小组 5 人的成绩为：2 分 2 人、4 分 2 人、8 分 1 人，求平均成绩。答：(2×2＋4×2＋8×1)÷5＝20÷5＝4。</p>

  <h3>离线使用</h3>
  <p>本页单文件，无网络请求；手机竖屏可用，投影模式在右上角，按 T 开教师模式。</p>
"""

SCRIPT = FUNC_JS + STAT_JS + r"""
(function () {
  "use strict";
  var $ = C6.$;
  var row = $("meanRow");
  if (!row) return;
  var cards = row.querySelectorAll(".data-card");
  var steps = document.querySelectorAll("#meanSteps span");
  var stage = 0, MAX = 6;

  function meanDraw() {
    S.reveal(steps, stage);
    var lit = stage >= 2 ? Math.min(stage - 1, 5) : 0;
    cards.forEach(function (c, i) { c.classList.toggle("is-on", i < lit); });
    $("meanCount").textContent = "第 " + stage + " / 6 步";
    if (stage === 0) {
      $("meanReadout").innerHTML = "<b>平均数＝总和÷个数。</b><small>先点「下一步」，从第一个数开始累加。</small>";
    } else if (stage < 6) {
      $("meanReadout").innerHTML = "<b>已经加到第 " + stage + " 个数。</b><small>继续点「下一步」，直到所有数都加完。</small>";
    } else {
      $("meanReadout").innerHTML = "<b>5 个数相加得 30，30÷5＝6，所以平均数是 6。</b><small>先求和，再除以个数，两步都不能少。</small>";
    }
    $("meanNext").disabled = stage >= MAX;
  }

  $("meanNext").addEventListener("click", function () {
    if (stage < MAX) stage += 1;
    meanDraw();
  });
  $("meanReset").addEventListener("click", function () {
    stage = 0;
    meanDraw();
  });
  meanDraw();
})();

(function () {
  "use strict";
  var $ = C6.$;
  var svg = $("wStage");
  if (!svg) return;
  var y0 = 210, y1 = 30, ymax = 300;
  var chart = S.bars(svg, {
    x0: 50, x1: 440, y0: y0, y1: y1, ymax: ymax, step: 50,
    barW: 90, gap: 90, values: [160, 270], labels: ["平时×2", "期末×3"]
  });
  var a = 80, b = 90;

  function setBar(bar, v) {
    var y = chart.yFor(v);
    bar.rect.setAttribute("y", y);
    bar.rect.setAttribute("height", y0 - y);
    bar.val.setAttribute("y", y - 6);
    bar.val.textContent = S.num(v);
  }

  function wDraw() {
    var ca = 2 * a, cb = 3 * b, total = ca + cb, avg = total / 5;
    setBar(chart.bars[0], ca);
    setBar(chart.bars[1], cb);
    $("wAVal").textContent = S.num(a);
    $("wBVal").textContent = S.num(b);
    $("wReadout").innerHTML = "<b>2×" + a + "＝" + ca + "；3×" + b + "＝" + cb + "；" + ca + "＋" + cb + "＝" + total + "；" + total + "÷5＝" + avg + "。</b>"
      + "<small>权 2 和 3 表示平时分、期末分在总评中的比重，所以期末分对结果影响更大。</small>";
  }

  S.range("wA", function (v) { a = v; wDraw(); });
  S.range("wB", function (v) { b = v; wDraw(); });
  wDraw();
})();

(function () {
  "use strict";
  var svg = C6.$("freqStage");
  if (!svg) return;
  S.bars(svg, {
    x0: 45, x1: 400, y0: 175, y1: 25, ymax: 3, step: 1,
    barW: 60, gap: 55, values: [2, 1, 1], labels: ["2 分", "4 分", "8 分"]
  });
})();
"""

MIS = mis_block([
    ("求和时漏加", "平均数要把<b>所有数据</b>都加进去，漏一个数，和就小了，平均数也跟着错。"),
    ("把权当成数据", "权表示这一项占的比重，不是数据本身；要算「数据×权」，再除以权的和。"),
    ("以为平均数一定在数据里", "平均数不一定是数据中的某一个，例如 1、2、6 的平均数是 3，而 3 不在这组数据里。"),
    ("样本没有代表性", "用样本估计总体，样本要能代表总体；只在一个偏的地方抽样，估计值会整体偏。"),
])

SECTIONS = SECTIONS.replace("__MIS__", MIS).replace("__QUIZ__", quiz_block(_QUIZ))
