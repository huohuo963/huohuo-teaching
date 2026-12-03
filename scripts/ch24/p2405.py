# -*- coding: utf-8 -*-
"""24.4 数据的分组：排序后选切分点，比较组内离差平方和，取最小。"""

from _base import quiz_block, mis_block
from _func import FUNC_CSS, FUNC_JS
from _stat24 import STAT_CSS, STAT_JS

TITLE = "数据的分组"
SUBTITLE = "把排序后的数据分成两组，使组内离差平方和最小，就是最合理的分法。"

GOAL = "先用 6 个数据拖动切分位置，比较每一种分法的组内离差平方和；再看总离差平方和怎样拆成「组内＋组间」。对应课本 p182–187。"

EXTRA_CSS = FUNC_CSS + STAT_CSS + r"""
  .data-card.is-g1 { border-color: var(--brand); background: #fbf5e8; color: var(--brand-deep); font-weight: 600; }
  .data-card.is-g2 { border-color: var(--ochre); background: #f7efdd; color: var(--brand-deep); font-weight: 600; }
  .chart-seg--in { fill: var(--brand); stroke: var(--brand-deep); stroke-width: 1; }
  .chart-seg--out { fill: #dcc4a0; stroke: #c2a67c; stroke-width: 1; }
"""

_QUIZ = [
    {
        "stem": "数据 −3、−1、1、3、5、7 分成 −3、−1、1 和 3、5、7 两组，第一组的离差平方和是（　）",
        "opts": [("8", True), ("4", False), ("16", False), ("20", False)],
        "fb": "第一组平均数 −1；偏差 −2、0、2；平方 4、0、4；平方和 8。",
    },
    {
        "stem": "上题中，两组的组内离差平方和一共是（　）",
        "opts": [("16", True), ("8", False), ("40", False), ("70", False)],
        "fb": "第一组 8，第二组平均数 5，偏差 −2、0、2，平方和也是 8；8＋8＝16。",
    },
    {
        "stem": "把一组数据分成两组时，应选择使（　）的分法",
        "opts": [("组内离差平方和最小", True), ("组内离差平方和最大", False), ("两组平均数相等", False), ("两组个数相等", False)],
        "fb": "组内离差平方和越小，说明同一组内的数据越接近，分组越合理。",
    },
    {
        "stem": "数据 1、3、5、7 分成 1、3 和 5、7 两组，组内离差平方和是（　）",
        "opts": [("4", True), ("2", False), ("8", False), ("16", False)],
        "fb": "第一组平均数 2，平方和 1＋1＝2；第二组平均数 6，平方和 1＋1＝2；共 4。",
    },
    {
        "stem": "一组数据的总离差平方和是 70，组内离差平方和是 16，组间离差平方和是（　）",
        "opts": [("54", True), ("70", False), ("86", False), ("16", False)],
        "fb": "总离差平方和＝组内＋组间，所以组间＝70−16＝54。",
    },
]

SECTIONS = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>选切分点：比一比组内离差平方和</h2></div>
    <p class="sec-sub">数据 −3、−1、1、3、5、7 已经排好序；拖滑杆改变切分位置 m，看哪一种分法最合理。</p>
    <div class="card">
      <div class="data-row" id="grpRow">
        <div class="data-card">−3<small>第 1 个</small></div>
        <div class="data-card">−1<small>第 2 个</small></div>
        <div class="data-card">1<small>第 3 个</small></div>
        <div class="data-card">3<small>第 4 个</small></div>
        <div class="data-card">5<small>第 5 个</small></div>
        <div class="data-card">7<small>第 6 个</small></div>
      </div>
      <div class="chart-stage"><svg id="grpStage" viewBox="0 0 460 230" role="img" aria-label="不同切分位置的组内离差平方和"></svg></div>
      <div class="slider-row">
        <label for="cutRange">切分位置 m</label>
        <input type="range" id="cutRange" min="1" max="5" step="1" value="3">
        <span class="slider-val" id="cutVal">3</span>
      </div>
      <div class="readout" id="grpReadout"></div>
      <p class="domain-note"><b>方法：</b>先排序，再在相邻两个数据的间隔处切开；对每种切法算「组内离差平方和」，取最小的那一种。</p>
    </div>
  </section>

  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>总离差平方和＝组内＋组间</h2></div>
    <p class="sec-sub">取最优分法 m＝3；点三个按钮，看总离差平方和怎样拆开。</p>
    <div class="card">
      <div class="data-row" id="ssRow">
        <div class="data-card is-g1">−3</div>
        <div class="data-card is-g1">−1</div>
        <div class="data-card is-g1">1</div>
        <div class="data-card is-g2">3</div>
        <div class="data-card is-g2">5</div>
        <div class="data-card is-g2">7</div>
      </div>
      <div class="chart-stage"><svg id="ssStage" viewBox="0 0 460 140" role="img" aria-label="总离差平方和拆成组内与组间"></svg></div>
      <div class="statpick" id="ssPick">
        <button type="button" data-ss="within"><b>16</b>组内</button>
        <button type="button" data-ss="between"><b>54</b>组间</button>
        <button type="button" data-ss="total"><b>70</b>总</button>
      </div>
      <div class="readout" id="ssReadout"></div>
      <p class="domain-note"><b>关系：</b>总离差平方和是固定的；组内越小，组间就越大。所以「组内最小」也等价于「组间最大」。</p>
    </div>
  </section>

  <section id="s03">
    <div class="sec-head"><span class="sec-no">03</span><h2>四个常见错误</h2></div>
    __MIS__
  </section>

  <section id="s04">
    <div class="sec-head"><span class="sec-no">04</span><h2>小结与中考连接</h2></div>
    <div class="conclusion">
      数据分组按三步走：<b>排序→在间隔处切分→比较组内离差平方和，取最小</b>。组内离差平方和越小，同一组的数据越接近，分组越合理。
      <p class="transfer"><b>最容易丢分：</b>不排序就分组；把组内离差平方和算成偏差和；只看平均数差，不算平方和；忘记总离差平方和＝组内＋组间。</p>
      <div class="exam">
        <b>长春落点：</b>数据的分组是 2024 版新增内容，长春模拟卷已出现「按组内离差平方和最小分组」的阅读题、填空题；常与平均数、方差一起考查，要先排序再比较。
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
  <h2>教师模式 · 24.4 数据的分组</h2>
  <p>2024 人教版八下第二十四章 24.4（p182–187）。核对日期 2026-12-03。</p>

  <h3>本节目标</h3>
  <p>理解离差平方和、组内离差平方和、组间离差平方和的意义；会先排序再在间隔处切分，计算并比较不同分法的组内离差平方和，选择最小的一种；知道总离差平方和＝组内＋组间。</p>

  <h3>3 分钟开场</h3>
  <p>出示 −3、−1、1、3、5、7，问「如果要把它们分成两组，怎么分最自然」。学生凭直觉会说前三个一组、后三个一组。追问「为什么不是前两个一组」，引出「组内数据要尽量接近」，再用离差平方和量化。</p>

  <h3>板书提纲</h3>
  <ol>
    <li>离差平方和＝各数据与平均数的偏差平方之和。</li>
    <li>分组步骤：排序→在相邻数据的间隔处切分→比较组内离差平方和。</li>
    <li>组内离差平方和最小，分组最合理。</li>
    <li>总离差平方和＝组内离差平方和＋组间离差平方和。</li>
  </ol>

  <h3>最容易错的地方</h3>
  <p>学生常不排序就直接按原顺序分组，或者把「偏差和」当成「离差平方和」。屏幕上先固定排序后的数据，再让切分位置在间隔处移动；每一步都同时显示两组平均数和平方和，避免只给结论。</p>

  <h3>易错点</h3>
  <ol>
    <li>不排序就分组。</li>
    <li>把偏差和当成离差平方和，忘记平方。</li>
    <li>只看两组平均数的差，不算组内平方和。</li>
    <li>忘记总离差平方和＝组内＋组间。</li>
  </ol>

  <h3>与中考的衔接</h3>
  <p>数据的分组是 2024 版新增内容，长春模拟卷已出现按「组内离差平方和最小」分组的阅读题、填空题。要求学生先写「排序」，再写「切分位置」，最后比较平方和，不能只报结论。</p>

  <h3>课后 1 题</h3>
  <p>数据 1、3、5、7 分成 1、3 和 5、7 两组，求组内离差平方和。答：第一组平均数 2，平方和 2；第二组平均数 6，平方和 2；共 4。</p>

  <h3>离线使用</h3>
  <p>本页单文件，无网络请求；手机竖屏可用，投影模式在右上角，按 T 开教师模式。</p>
"""

SCRIPT = FUNC_JS + STAT_JS + r"""
(function () {
  "use strict";
  var $ = C6.$;
  var svg = $("grpStage");
  if (!svg) return;

  var vals = [-3, -1, 1, 3, 5, 7];
  var totals = [40, 22, 16, 22, 40];
  var chart = S.bars(svg, {
    x0: 50, x1: 440, y0: 190, y1: 25, ymax: 40, step: 10,
    barW: 52, gap: 22, values: totals, labels: ["1", "2", "3", "4", "5"]
  });
  var cards = $("grpRow").querySelectorAll(".data-card");

  function groupStat(arr) {
    var sum = 0, mean, ss = 0, i;
    for (i = 0; i < arr.length; i++) sum += arr[i];
    mean = sum / arr.length;
    for (i = 0; i < arr.length; i++) ss += (arr[i] - mean) * (arr[i] - mean);
    return { mean: mean, ss: ss };
  }

  function devText(arr, mean) {
    var out = [], i;
    for (i = 0; i < arr.length; i++) out.push(S.num(arr[i] - mean));
    return out;
  }

  function cutDraw(m) {
    var g1 = vals.slice(0, m), g2 = vals.slice(m);
    var s1 = groupStat(g1), s2 = groupStat(g2), total = s1.ss + s2.ss;
    var k;
    for (k = 0; k < cards.length; k++) {
      cards[k].classList.toggle("is-g1", k < m);
      cards[k].classList.toggle("is-g2", k >= m);
    }
    chart.bars.forEach(function (b, i) { b.rect.classList.toggle("is-hot", i === m - 1); });
    $("cutVal").textContent = S.num(m);

    var d1 = devText(g1, s1.mean), d2 = devText(g2, s2.mean);
    var sq1 = d1.map(function (v) { return "(" + v + ")²"; }).join("＋");
    var sq2 = d2.map(function (v) { return "(" + v + ")²"; }).join("＋");
    var best = total === 16 ? "<small>16 是这 5 种分法中最小的，所以 m＝3 最合理。</small>"
      : "<small>比最小的 16 大，换一个切分位置再试试。</small>";
    $("grpReadout").innerHTML = "<b>m＝" + m + "：第一组 " + g1.map(S.num).join("、") + "，平均数 " + S.num(s1.mean)
      + "，离差平方和 " + sq1 + "＝" + s1.ss + "；第二组 " + g2.map(S.num).join("、") + "，平均数 " + S.num(s2.mean)
      + "，离差平方和 " + sq2 + "＝" + s2.ss + "；组内离差平方和 " + s1.ss + "＋" + s2.ss + "＝" + total + "。</b>" + best;
  }

  S.range("cutRange", cutDraw);
  cutDraw(3);
})();

(function () {
  "use strict";
  var $ = C6.$;
  var svg = $("ssStage");
  if (!svg) return;
  var x0 = 40, wIn = 80, wOut = 270, h = 36, y0 = 55;

  S.rect(svg, x0, y0, wIn, h, "chart-seg--in");
  S.rect(svg, x0 + wIn, y0, wOut, h, "chart-seg--out");
  S.text(svg, x0 + wIn / 2, y0 - 8, "组内 16", "chart-key", "middle");
  S.text(svg, x0 + wIn + wOut / 2, y0 - 8, "组间 54", "chart-key", "middle");
  S.text(svg, x0, y0 + h + 24, "总离差平方和 70", "chart-key", "start");
  S.line(svg, x0, y0 + h + 4, x0 + wIn + wOut, y0 + h + 4, "chart-axis");

  var box = $("ssPick");
  var info = {
    within: "<b>组内离差平方和 16＝第一组的 8＋第二组的 8。</b><small>每组内数据都离本组平均数 2，平方和是 4＋0＋4＝8。</small>",
    between: "<b>组间离差平方和 54＝3×(−1−2)²＋3×(5−2)²＝27＋27＝54。</b><small>它衡量两组平均数离总平均数 2 有多远。</small>",
    total: "<b>总离差平方和 70＝组内 16＋组间 54。</b><small>总平方和固定，组内越小，组间就越大。</small>"
  };

  function ssPick(key) {
    box.querySelectorAll("button").forEach(function (b) {
      b.classList.toggle("is-on", b.getAttribute("data-ss") === key);
    });
    $("ssReadout").innerHTML = info[key];
  }

  box.querySelectorAll("button").forEach(function (b) {
    b.addEventListener("click", function () { ssPick(b.getAttribute("data-ss")); });
  });
  ssPick("total");
})();
"""

MIS = mis_block([
    ("不排序就分组", "分组要在排序后的数据上，从相邻两个数的间隔处切开；按原始顺序切，组内数据可能并不接近。"),
    ("把偏差和当成离差平方和", "偏差有正有负，直接相加会抵消；离差平方和要先<b>平方</b>再相加。"),
    ("只看平均数差", "两组平均数差得远不代表分组就合理，还要算组内每个数据离本组平均数有多远。"),
    ("忘记总平方和的拆分", "总离差平方和＝组内离差平方和＋组间离差平方和，三者可以互相验算。"),
])

SECTIONS = SECTIONS.replace("__MIS__", MIS).replace("__QUIZ__", quiz_block(_QUIZ))
