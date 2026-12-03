# -*- coding: utf-8 -*-
"""24.2 数据的离散程度：方差五步链、两组波动对比、离散程度滑杆。"""

from _base import quiz_block, mis_block
from _func import FUNC_CSS, FUNC_JS
from _stat24 import STAT_CSS, STAT_JS

TITLE = "数据的离散程度"
SUBTITLE = "方差＝各数据与平均数的偏差平方的平均数；方差越大，波动越大。"

GOAL = "先比较两组平均数相同的数据，按「平均数→偏差→偏差平方→平方和→方差」五步算方差；再拖滑杆看数据拉开时方差怎样变大。对应课本 p168–175。"

EXTRA_CSS = FUNC_CSS + STAT_CSS

_QUIZ = [
    {
        "stem": "一组数据 1、2、3、4、5 的方差是（　）",
        "opts": [("2", True), ("1", False), ("3", False), ("4", False)],
        "fb": "平均数 3；偏差 −2、−1、0、1、2；平方 4、1、0、1、4；平方和 10；10÷5＝2。",
    },
    {
        "stem": "一组数据 2、2、2、2 的方差是（　）",
        "opts": [("0", True), ("1", False), ("2", False), ("4", False)],
        "fb": "每个数都等于平均数 2，偏差全是 0，平方和是 0，所以方差是 0。",
    },
    {
        "stem": "A 组 4、5、6、7、8，B 组 2、4、6、8、10，两组平均数都是 6，哪组波动大（　）",
        "opts": [("B 组", True), ("A 组", False), ("两组一样", False), ("无法比较", False)],
        "fb": "A 组方差 2，B 组方差 8；B 组的数据离平均数更远，波动更大。",
    },
    {
        "stem": "方差越大，说明这组数据（　）",
        "opts": [("波动越大", True), ("波动越小", False), ("平均数越大", False), ("个数越多", False)],
        "fb": "方差刻画的是数据偏离平均数的程度；方差越大，数据越分散、波动越大。",
    },
    {
        "stem": "数据 3、5、7、9 的平均数是 6，方差是（　）",
        "opts": [("5", True), ("4", False), ("6", False), ("20", False)],
        "fb": "偏差 −3、−1、1、3；平方 9、1、1、9；平方和 20；20÷4＝5。",
    },
]

SECTIONS = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>平均数相同，波动不同</h2></div>
    <p class="sec-sub">切换 A、B 两组，点「下一步」看方差怎样一步步算出来。</p>
    <div class="card">
      <div class="chiprow" id="varPick">
        <button class="chip" type="button" data-set="A">A 组：4、5、6、7、8</button>
        <button class="chip is-on" type="button" data-set="B">B 组：2、4、6、8、10</button>
      </div>
      <div class="chart-stage"><svg id="varStage" viewBox="0 0 460 215" role="img" aria-label="两组数据的点图与平均数线"></svg></div>
      <div class="step-lines" id="varSteps">
        <span></span><span></span><span></span><span></span><span></span>
      </div>
      <div class="readout" id="varReadout"></div>
      <div class="step-tools">
        <button class="btn btn--primary" type="button" id="varNext">下一步</button>
        <button class="btn" type="button" id="varReset">重来</button>
        <span class="step-count" id="varCount">第 0 / 5 步</span>
      </div>
      <p class="domain-note"><b>关键：</b>两组平均数都是 6，但 B 组的数据离 6 更远，所以 B 组方差更大、波动更大。</p>
    </div>
  </section>

  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>数据越散，方差越大</h2></div>
    <p class="sec-sub">拖滑杆改变离散程度 k，四个数变成 5−k、5−k、5+k、5+k。</p>
    <div class="card">
      <div class="chart-stage"><svg id="spreadStage" viewBox="0 0 460 215" role="img" aria-label="离散程度滑杆对应的点图"></svg></div>
      <div class="slider-row">
        <label for="spreadRange">离散程度 k</label>
        <input type="range" id="spreadRange" min="0" max="3" step="1" value="2">
        <span class="slider-val" id="spreadVal">2</span>
      </div>
      <div class="readout" id="spreadReadout"></div>
      <p class="domain-note"><b>观察：</b>平均数一直是 5，k 越大，数据离 5 越远，方差就越大。</p>
    </div>
  </section>

  <section id="s03">
    <div class="sec-head"><span class="sec-no">03</span><h2>四个常见错误</h2></div>
    __MIS__
  </section>

  <section id="s04">
    <div class="sec-head"><span class="sec-no">04</span><h2>小结与中考连接</h2></div>
    <div class="conclusion">
      方差衡量<b>波动大小</b>：先求平均数，再求每个数据与平均数的偏差，把偏差平方后求平均。平均数相同，方差越大，数据越分散。
      <p class="transfer"><b>最容易丢分：</b>偏差不平方就直接相加；忘记除以个数；把方差大当成数据大；只比较平均数不看波动。</p>
      <div class="exam">
        <b>长春落点：</b>长春近五年常在选择题、填空题中给出两组数据，要求比较方差或判断哪组更稳定；解答题常与平均数、中位数、众数一起，要求用方差说明成绩或产品的稳定性。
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
  <h2>教师模式 · 24.2 数据的离散程度</h2>
  <p>2024 人教版八下第二十四章 24.2（p168–175）。核对日期 2026-12-03。</p>

  <h3>本节目标</h3>
  <p>理解偏差、偏差平方与方差的意义；会按「平均数→偏差→偏差平方→平方和→除以个数」计算方差；会用方差比较两组数据的波动大小。</p>

  <h3>3 分钟开场</h3>
  <p>出示 A 组 4、5、6、7、8 与 B 组 2、4、6、8、10，先让学生求平均数，发现都是 6。追问「平均数一样，这两组数据一样吗」，引导看数据的分散程度，再引出方差。</p>

  <h3>板书提纲</h3>
  <ol>
    <li>偏差＝每个数据−平均数。</li>
    <li>方差＝偏差平方的平均数。</li>
    <li>计算五步：平均数→偏差→偏差平方→平方和→除以个数。</li>
    <li>方差越大，波动越大；方差越小，数据越稳定。</li>
  </ol>

  <h3>最容易错的地方</h3>
  <p>学生常把偏差直接相加得到 0，就以为没有波动；要强调「先平方再相加」。另一个错误是忘记除以个数。屏幕上把五步分开显示，每一步都保留数字，方便对照。</p>

  <h3>易错点</h3>
  <ol>
    <li>偏差不平方就直接相加。</li>
    <li>平方和后忘记除以数据个数。</li>
    <li>把方差大理解成数据大。</li>
    <li>只比较平均数，不看波动。</li>
  </ol>

  <h3>与中考的衔接</h3>
  <p>长春卷常在选择题、填空题中比较两组数据的方差，判断哪组更稳定；解答题常与平均数、中位数、众数综合，要求「先算统计量，再说明理由」。要求学生写清「平均数—偏差—平方—平均」四行。</p>

  <h3>课后 1 题</h3>
  <p>数据 1、3、5、7、9 的平均数是 5，求方差。答：偏差 −4、−2、0、2、4；平方 16、4、0、4、16；平方和 40；40÷5＝8。</p>

  <h3>离线使用</h3>
  <p>本页单文件，无网络请求；手机竖屏可用，投影模式在右上角，按 T 开教师模式。</p>
"""

SCRIPT = FUNC_JS + STAT_JS + r"""
(function () {
  "use strict";
  var $ = C6.$;
  var svg = $("varStage");
  if (!svg) return;

  var sets = {
    A: { vals: [4, 5, 6, 7, 8], mean: 6, dev: [-2, -1, 0, 1, 2], sq: [4, 1, 0, 1, 4], sum: 10, variance: 2 },
    B: { vals: [2, 4, 6, 8, 10], mean: 6, dev: [-4, -2, 0, 2, 4], sq: [16, 4, 0, 4, 16], sum: 40, variance: 8 }
  };
  var cur = "B", stage = 0, MAX = 5;
  var x0 = 40, ux = 32, axisY = 170;

  S.line(svg, x0, axisY, x0 + ux * 12, axisY, "chart-axis");
  for (var v = 0; v <= 12; v += 2) {
    S.line(svg, x0 + ux * v, axisY, x0 + ux * v, axisY + 4, "chart-axis");
    S.text(svg, x0 + ux * v, axisY + 19, S.num(v), "chart-label", "middle");
  }
  S.line(svg, x0 + ux * 6, 85, x0 + ux * 6, 180, "chart-guide");
  S.text(svg, x0 + ux * 6, 76, "平均数 6", "chart-key", "middle");

  var dots = [], labels = [];
  for (var i = 0; i < 5; i++) {
    dots.push(S.circle(svg, 0, 115, 7, "chart-dot"));
    labels.push(S.text(svg, 0, 140, "", "chart-value", "middle"));
  }
  var steps = document.querySelectorAll("#varSteps span");

  function varDraw() {
    var d = sets[cur], k;
    for (k = 0; k < 5; k++) {
      dots[k].setAttribute("cx", x0 + ux * d.vals[k]);
      labels[k].setAttribute("x", x0 + ux * d.vals[k]);
      labels[k].textContent = S.num(d.vals[k]);
    }
    S.reveal(steps, stage);
    if (stage === 0) {
      $("varReadout").innerHTML = "<b>" + cur + " 组：" + d.vals.join("、") + "，平均数都是 6。</b><small>先点「下一步」，从平均数开始算方差。</small>";
    } else if (stage < 5) {
      $("varReadout").innerHTML = "<b>已走到第 " + stage + " 步。</b><small>继续点「下一步」，把偏差平方后求平均。</small>";
    } else {
      $("varReadout").innerHTML = "<b>" + cur + " 组方差＝" + d.variance + "。</b><small>A 组方差 2，B 组方差 8；B 组波动更大。</small>";
    }
    $("varCount").textContent = "第 " + stage + " / 5 步";
    $("varNext").disabled = stage >= MAX;
  }

  function fillSteps() {
    var d = sets[cur], i;
    var s1 = "平均数＝(" + d.vals.join("＋") + ")÷5＝" + (d.mean * 5) + "÷5＝" + d.mean + "。";
    var devParts = [];
    for (i = 0; i < 5; i++) devParts.push(d.vals[i] + "−" + d.mean + "＝" + S.num(d.dev[i]));
    var s2 = "偏差：" + devParts.join("，") + "。";
    var s3 = "偏差平方：" + d.sq.join("、") + "。";
    var s4 = "平方和：" + d.sq.join("＋") + "＝" + d.sum + "。";
    var s5 = "方差＝" + d.sum + "÷5＝" + d.variance + "。";
    var arr = [s1, s2, s3, s4, s5];
    for (i = 0; i < steps.length; i++) steps[i].textContent = arr[i];
  }

  function varSet(key) {
    cur = key;
    stage = 0;
    document.querySelectorAll("#varPick button").forEach(function (b) {
      b.classList.toggle("is-on", b.getAttribute("data-set") === key);
    });
    fillSteps();
    varDraw();
  }

  document.querySelectorAll("#varPick button").forEach(function (b) {
    b.addEventListener("click", function () { varSet(b.getAttribute("data-set")); });
  });
  $("varNext").addEventListener("click", function () {
    if (stage < MAX) stage += 1;
    varDraw();
  });
  $("varReset").addEventListener("click", function () {
    stage = 0;
    varDraw();
  });
  varSet("B");
})();

(function () {
  "use strict";
  var $ = C6.$;
  var svg = $("spreadStage");
  if (!svg) return;
  var x0 = 40, ux = 38, axisY = 170;
  S.line(svg, x0, axisY, x0 + ux * 10, axisY, "chart-axis");
  for (var v = 0; v <= 10; v += 2) {
    S.line(svg, x0 + ux * v, axisY, x0 + ux * v, axisY + 4, "chart-axis");
    S.text(svg, x0 + ux * v, axisY + 19, S.num(v), "chart-label", "middle");
  }
  S.line(svg, x0 + ux * 5, 80, x0 + ux * 5, 180, "chart-guide");
  S.text(svg, x0 + ux * 5, 71, "平均数 5", "chart-key", "middle");
  var dots = [];
  for (var i = 0; i < 4; i++) dots.push(S.circle(svg, 0, 0, 7, "chart-dot"));

  function spreadDraw(k) {
    var lo = x0 + ux * (5 - k), hi = x0 + ux * (5 + k);
    dots[0].setAttribute("cx", lo); dots[0].setAttribute("cy", 108);
    dots[1].setAttribute("cx", lo); dots[1].setAttribute("cy", 128);
    dots[2].setAttribute("cx", hi); dots[2].setAttribute("cy", 108);
    dots[3].setAttribute("cx", hi); dots[3].setAttribute("cy", 128);
    $("spreadVal").textContent = S.num(k);
    var sum = 4 * k * k;
    $("spreadReadout").innerHTML = "<b>k＝" + k + "：数据 " + (5 - k) + "、" + (5 - k) + "、" + (5 + k) + "、" + (5 + k)
      + "；平均数 5；偏差 " + S.num(-k) + "、" + S.num(-k) + "、" + k + "、" + k
      + "；平方和 " + sum + "；方差 " + sum + "÷4＝" + (k * k) + "。</b>"
      + "<small>k 越大，数据离平均数 5 越远，方差越大。</small>";
  }

  S.range("spreadRange", spreadDraw);
  spreadDraw(2);
})();
"""

MIS = mis_block([
    ("偏差直接相加", "偏差有正有负，直接相加会抵消成 0；必须先<b>平方</b>，再相加。"),
    ("平方和忘记除以个数", "方差是偏差平方的<b>平均数</b>，平方和后还要除以数据的个数。"),
    ("方差越大，数据越大", "方差描述的是<b>波动大小</b>，不是数据本身的大小；方差大只说明数据更分散。"),
    ("只比平均数不看波动", "平均数相同的两组数据，波动可能差很多；比较稳定性要看方差。"),
])

SECTIONS = SECTIONS.replace("__MIS__", MIS).replace("__QUIZ__", quiz_block(_QUIZ))
