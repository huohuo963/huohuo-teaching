# -*- coding: utf-8 -*-
"""24.3 数据的四分位数：排序求 Q1/Q2/Q3、五数概括、箱线图。"""

from _base import quiz_block, mis_block
from _func import FUNC_CSS, FUNC_JS
from _stat24 import STAT_CSS, STAT_JS

TITLE = "数据的四分位数"
SUBTITLE = "把排序后的数据分成四等份，Q₁、Q₂、Q₃ 就是第一、第二、第三四分位数。"

GOAL = "先按「排序→求中位数→求下半部分和上半部分的中位数」四步算出 Q₁、Q₂、Q₃，再画箱线图，最后切换 8 个与 9 个数据看五数概括怎样变。对应课本 p176–181。"

EXTRA_CSS = FUNC_CSS + STAT_CSS

_QUIZ = [
    {
        "stem": "数据 1、3、5、7、9、11、13、15 的中位数 Q₂ 是（　）",
        "opts": [("8", True), ("7", False), ("9", False), ("12", False)],
        "fb": "共 8 个，中间两个是 7 和 9，(7＋9)÷2＝8。",
    },
    {
        "stem": "上组数据的 Q₁ 是（　）",
        "opts": [("4", True), ("3", False), ("5", False), ("7", False)],
        "fb": "下半部分是 1、3、5、7，中位数是 (3＋5)÷2＝4。",
    },
    {
        "stem": "上组数据的 Q₃ 是（　）",
        "opts": [("12", True), ("11", False), ("13", False), ("15", False)],
        "fb": "上半部分是 9、11、13、15，中位数是 (11＋13)÷2＝12。",
    },
    {
        "stem": "数据 1、3、5、7、9、11、13、15、17 的中位数是（　）",
        "opts": [("9", True), ("8", False), ("11", False), ("17", False)],
        "fb": "共 9 个，正中间第 5 个是 9，所以中位数是 9。",
    },
    {
        "stem": "箱线图中，箱体的左右两边分别表示（　）",
        "opts": [("Q₁ 和 Q₃", True), ("最小值和最大值", False), ("平均数和众数", False), ("Q₂ 和最大值", False)],
        "fb": "箱体从 Q₁ 到 Q₃，箱体中间的竖线是 Q₂；须线才连到最小值和最大值。",
    },
]

SECTIONS = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>四分位数：把数据分成四等份</h2></div>
    <p class="sec-sub">数据 1、3、5、7、9、11、13、15；点「下一步」逐步求出 Q₁、Q₂、Q₃。</p>
    <div class="card">
      <div class="data-row" id="qRow">
        <div class="data-card">1</div>
        <div class="data-card">3</div>
        <div class="data-card">5</div>
        <div class="data-card">7</div>
        <div class="data-card">9</div>
        <div class="data-card">11</div>
        <div class="data-card">13</div>
        <div class="data-card">15</div>
      </div>
      <div class="chart-stage"><svg id="boxStage" viewBox="0 0 480 195" role="img" aria-label="八个数据的箱线图"></svg></div>
      <div class="step-lines" id="qSteps">
        <span>第 1 步：排序：1、3、5、7、9、11、13、15，共 <b>8</b> 个。</span>
        <span>第 2 步：中间两个是 7 和 9，<b>Q₂＝(7＋9)÷2＝8</b>。</span>
        <span>第 3 步：下半部分 1、3、5、7，<b>Q₁＝(3＋5)÷2＝4</b>。</span>
        <span>第 4 步：上半部分 9、11、13、15，<b>Q₃＝(11＋13)÷2＝12</b>。</span>
        <span>第 5 步：五数概括：最小值 1、Q₁ 4、Q₂ 8、Q₃ 12、最大值 15；画出箱线图。</span>
      </div>
      <div class="readout" id="qReadout"></div>
      <div class="step-tools">
        <button class="btn btn--primary" type="button" id="qNext">下一步</button>
        <button class="btn" type="button" id="qReset">重来</button>
        <span class="step-count" id="qCount">第 0 / 5 步</span>
      </div>
      <p class="domain-note"><b>记忆：</b>Q₂ 是全体数据的中位数；Q₁ 是下半部分的中位数；Q₃ 是上半部分的中位数。</p>
    </div>
  </section>

  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>8 个数据与 9 个数据：箱线图怎么变</h2></div>
    <p class="sec-sub">切换数据个数，观察中位数与 Q₁、Q₃ 的位置；奇数个时，中位数不算进上、下半部分。</p>
    <div class="card">
      <div class="chiprow" id="qPick">
        <button class="chip is-on" type="button" data-n="8">8 个数</button>
        <button class="chip" type="button" data-n="9">9 个数</button>
      </div>
      <div class="data-row" id="qRow2">
        <div class="data-card">1</div>
        <div class="data-card">3</div>
        <div class="data-card">5</div>
        <div class="data-card">7</div>
        <div class="data-card">9</div>
        <div class="data-card">11</div>
        <div class="data-card">13</div>
        <div class="data-card">15</div>
        <div class="data-card">17</div>
      </div>
      <div class="chart-stage"><svg id="boxStage2" viewBox="0 0 480 195" role="img" aria-label="切换数据个数后的箱线图"></svg></div>
      <div class="readout" id="qReadout2"></div>
      <p class="domain-note"><b>五数概括：</b>最小值、Q₁、Q₂、Q₃、最大值。箱体长度＝Q₃−Q₁，不是最大值减最小值。</p>
    </div>
  </section>

  <section id="s03">
    <div class="sec-head"><span class="sec-no">03</span><h2>四个常见错误</h2></div>
    __MIS__
  </section>

  <section id="s04">
    <div class="sec-head"><span class="sec-no">04</span><h2>小结与中考连接</h2></div>
    <div class="conclusion">
      四分位数把排序后的数据分成四等份：<b>Q₁</b> 是下半部分的中位数，<b>Q₂</b> 是全体数据的中位数，<b>Q₃</b> 是上半部分的中位数。箱线图用五数概括展示数据的分布。
      <p class="transfer"><b>最容易丢分：</b>把 Q₁、Q₃ 当成全体数据的中位数；奇数个时把中位数算进上、下半部分；须线只画到 Q₁、Q₃；把箱体长度当成极差。</p>
      <div class="exam">
        <b>长春落点：</b>四分位数与箱线图是 2024 版新增内容，长春近年的模拟题已开始出现「读箱线图比较两组数据分布」的选择题、填空题；要注意与中位数、方差结合判断。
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
  <h2>教师模式 · 24.3 数据的四分位数</h2>
  <p>2024 人教版八下第二十四章 24.3（p176–181）。核对日期 2026-12-03。</p>

  <h3>本节目标</h3>
  <p>了解百分位数与四分位数的意义；会求一组数据的 Q₁、Q₂、Q₃；知道五数概括，能读懂并画出箱线图。</p>

  <h3>3 分钟开场</h3>
  <p>先让学生求 1、3、5、7、9、11、13、15 的中位数，得到 8。再问「下半部分和上半部分各自的中位数是多少」，引导学生把数据分成四段。强调 Q₂ 就是中位数，Q₁、Q₃ 分别是两半的中位数。</p>

  <h3>板书提纲</h3>
  <ol>
    <li>排序后，Q₂＝全体数据的中位数。</li>
    <li>Q₁＝下半部分的中位数；Q₃＝上半部分的中位数。</li>
    <li>五数概括：最小值、Q₁、Q₂、Q₃、最大值。</li>
    <li>箱线图：箱体从 Q₁ 到 Q₃，中间竖线是 Q₂，须线连到最小值和最大值。</li>
  </ol>

  <h3>最容易错的地方</h3>
  <p>学生常把 Q₁、Q₃ 也当成全体数据的中位数。屏幕上把下半部分、上半部分分开写，并让箱线图的箱体、竖线、须线按步出现。奇数个数据时，要强调中位数本身不算进任何一半。</p>

  <h3>易错点</h3>
  <ol>
    <li>把 Q₁、Q₃ 当成全体数据的中位数。</li>
    <li>奇数个时把中位数算进上半部分或下半部分。</li>
    <li>箱线图的须线只画到 Q₁、Q₃。</li>
    <li>把箱体长度当成极差。</li>
  </ol>

  <h3>与中考的衔接</h3>
  <p>四分位数与箱线图是 2024 版新增内容，长春模拟卷已出现读箱线图比较两组数据的选择题、填空题。要求学生先写「排序」，再写「Q₁、Q₂、Q₃ 各是哪一段的中位数」，最后读图。</p>

  <h3>课后 1 题</h3>
  <p>数据 2、4、6、8、10、12、14、16，求 Q₁、Q₂、Q₃。答：Q₂＝(8＋10)÷2＝9，Q₁＝(4＋6)÷2＝5，Q₃＝(12＋14)÷2＝13。</p>

  <h3>离线使用</h3>
  <p>本页单文件，无网络请求；手机竖屏可用，投影模式在右上角，按 T 开教师模式。</p>
"""

SCRIPT = FUNC_JS + STAT_JS + r"""
(function () {
  "use strict";
  var $ = C6.$;
  var svg = $("boxStage");
  if (!svg) return;
  var x0 = 50, ux = 26, axisY = 150;
  S.line(svg, x0, axisY, x0 + ux * 15 + 20, axisY, "chart-axis");
  for (var v = 1; v <= 15; v += 2) {
    S.line(svg, x0 + ux * v, axisY, x0 + ux * v, axisY + 4, "chart-axis");
    S.text(svg, x0 + ux * v, axisY + 19, S.num(v), "chart-label", "middle");
  }

  var xMin = x0 + ux * 1, xMax = x0 + ux * 15;
  var xQ1 = x0 + ux * 4, xQ2 = x0 + ux * 8, xQ3 = x0 + ux * 12;
  var whisk = S.line(svg, xMin, 102, xMax, 102, "chart-whisker");
  var capL = S.line(svg, xMin, 88, xMin, 116, "chart-cap");
  var capR = S.line(svg, xMax, 88, xMax, 116, "chart-cap");
  var box = S.rect(svg, xQ1, 80, xQ3 - xQ1, 44, "chart-box");
  var med = S.line(svg, xQ2, 80, xQ2, 124, "chart-median");
  var kids = [whisk, capL, capR, box, med];
  var labels = [];
  labels.push(S.text(svg, xMin, 145, "最小值 1", "chart-key", "middle"));
  labels.push(S.text(svg, xQ1, 70, "Q₁ 4", "chart-key", "middle"));
  labels.push(S.text(svg, xQ2, 70, "Q₂ 8", "chart-key", "middle"));
  labels.push(S.text(svg, xQ3, 70, "Q₃ 12", "chart-key", "middle"));
  labels.push(S.text(svg, xMax, 145, "最大值 15", "chart-key", "middle"));
  kids = kids.concat(labels);
  var hint = S.text(svg, 240, 85, "第 5 步出现箱线图", "chart-label", "middle");

  var steps = document.querySelectorAll("#qSteps span");
  var stage = 0, MAX = 5;

  function qDraw() {
    S.reveal(steps, stage);
    kids.forEach(function (n) { n.style.opacity = stage >= MAX ? "1" : "0"; });
    hint.style.opacity = stage >= MAX ? "0" : "1";
    $("qCount").textContent = "第 " + stage + " / 5 步";
    if (stage === 0) {
      $("qReadout").innerHTML = "<b>先点「下一步」，从排序开始。</b><small>中位数 Q₂ 是第一步要找到的位置。</small>";
    } else if (stage < MAX) {
      $("qReadout").innerHTML = "<b>已走到第 " + stage + " 步。</b><small>继续点「下一步」，看 Q₁、Q₃ 和箱线图。</small>";
    } else {
      $("qReadout").innerHTML = "<b>五数概括：1、4、8、12、15。</b><small>箱体从 Q₁ 到 Q₃，中间的竖线是 Q₂；须线连到最小值和最大值。</small>";
    }
    $("qNext").disabled = stage >= MAX;
  }

  $("qNext").addEventListener("click", function () {
    if (stage < MAX) stage += 1;
    qDraw();
  });
  $("qReset").addEventListener("click", function () {
    stage = 0;
    qDraw();
  });
  qDraw();
})();

(function () {
  "use strict";
  var $ = C6.$;
  var svg = $("boxStage2");
  if (!svg) return;
  var x0 = 45, ux = 24, axisY = 160;
  S.line(svg, x0, axisY, x0 + ux * 17 + 15, axisY, "chart-axis");
  for (var v = 1; v <= 17; v += 2) {
    S.line(svg, x0 + ux * v, axisY, x0 + ux * v, axisY + 4, "chart-axis");
    S.text(svg, x0 + ux * v, axisY + 19, S.num(v), "chart-label", "middle");
  }

  var whisk = S.line(svg, 0, 102, 0, 102, "chart-whisker");
  var capL = S.line(svg, 0, 88, 0, 116, "chart-cap");
  var capR = S.line(svg, 0, 88, 0, 116, "chart-cap");
  var box = S.rect(svg, 0, 80, 10, 44, "chart-box");
  var med = S.line(svg, 0, 80, 0, 124, "chart-median");
  var labs = [
    S.text(svg, 0, 145, "", "chart-key", "middle"),
    S.text(svg, 0, 70, "", "chart-key", "middle"),
    S.text(svg, 0, 70, "", "chart-key", "middle"),
    S.text(svg, 0, 70, "", "chart-key", "middle"),
    S.text(svg, 0, 145, "", "chart-key", "middle")
  ];
  var cards = $("qRow2").querySelectorAll(".data-card");
  var sets = {
    "8": { vals: [1, 3, 5, 7, 9, 11, 13, 15], q1: 4, q2: 8, q3: 12, min: 1, max: 15 },
    "9": { vals: [1, 3, 5, 7, 9, 11, 13, 15, 17], q1: 4, q2: 9, q3: 14, min: 1, max: 17 }
  };

  function qSet(key) {
    var d = sets[key];
    document.querySelectorAll("#qPick button").forEach(function (b) {
      b.classList.toggle("is-on", b.getAttribute("data-n") === key);
    });
    cards.forEach(function (c, i) { c.classList.toggle("is-hidden", i >= d.vals.length); });
    var xMin = x0 + ux * d.min, xMax = x0 + ux * d.max;
    var xQ1 = x0 + ux * d.q1, xQ2 = x0 + ux * d.q2, xQ3 = x0 + ux * d.q3;
    whisk.setAttribute("x1", xMin); whisk.setAttribute("x2", xMax);
    capL.setAttribute("x1", xMin); capL.setAttribute("x2", xMin);
    capR.setAttribute("x1", xMax); capR.setAttribute("x2", xMax);
    box.setAttribute("x", xQ1);
    box.setAttribute("width", xQ3 - xQ1);
    med.setAttribute("x1", xQ2); med.setAttribute("x2", xQ2);
    labs[0].setAttribute("x", xMin); labs[0].textContent = "最小值 " + d.min;
    labs[1].setAttribute("x", xQ1); labs[1].textContent = "Q₁ " + d.q1;
    labs[2].setAttribute("x", xQ2); labs[2].textContent = "Q₂ " + d.q2;
    labs[3].setAttribute("x", xQ3); labs[3].textContent = "Q₃ " + d.q3;
    labs[4].setAttribute("x", xMax); labs[4].textContent = "最大值 " + d.max;
    $("qReadout2").innerHTML = "<b>" + d.vals.length + " 个数：五数概括 " + d.min + "、"
      + d.q1 + "、" + d.q2 + "、" + d.q3 + "、" + d.max + "。</b>"
      + "<small>Q₂ 是全体数据的中位数；Q₁、Q₃ 分别是下半部分、上半部分的中位数。</small>";
  }

  document.querySelectorAll("#qPick button").forEach(function (b) {
    b.addEventListener("click", function () { qSet(b.getAttribute("data-n")); });
  });
  qSet("8");
})();
"""

MIS = mis_block([
    ("Q₁、Q₃ 当成全体中位数", "Q₂ 才是全体数据的中位数；Q₁ 是<b>下半部分</b>的中位数，Q₃ 是<b>上半部分</b>的中位数。"),
    ("奇数个时中位数算进一半", "数据有奇数个时，正中间的中位数<b>不属于</b>上半部分，也不属于下半部分，要把它排除后再求 Q₁、Q₃。"),
    ("须线只画到 Q₁、Q₃", "箱线图的须线从箱体两端一直连到<b>最小值</b>和<b>最大值</b>，不是只连到 Q₁、Q₃。"),
    ("箱体长度当成极差", "箱体长度是 <b>Q₃−Q₁</b>（四分位距）；最大值减最小值才是极差。"),
])

SECTIONS = SECTIONS.replace("__MIS__", MIS).replace("__QUIZ__", quiz_block(_QUIZ))
