# -*- coding: utf-8 -*-
"""24.1.2 中位数和众数：排序定位、频数条形图、三量对比。"""

from _base import quiz_block, mis_block
from _func import FUNC_CSS, FUNC_JS
from _stat24 import STAT_CSS, STAT_JS

TITLE = "中位数和众数"
SUBTITLE = "中位数要先排序再定位；众数是出现次数最多的数据。"

GOAL = "先看中位数怎样「排序→数个数→定位」，再用频数条形图数出众数，最后用一组工资数据比较平均数、中位数、众数该选谁。对应课本 p163–167。"

EXTRA_CSS = FUNC_CSS + STAT_CSS

_QUIZ = [
    {
        "stem": "一组数据 3、5、7、9、11 的中位数是（　）",
        "opts": [("7", True), ("5", False), ("9", False), ("6", False)],
        "fb": "排序后是 3、5、7、9、11，共 5 个，正中间第 3 个是 7。",
    },
    {
        "stem": "一组数据 2、4、6、8 的中位数是（　）",
        "opts": [("5", True), ("4", False), ("6", False), ("7", False)],
        "fb": "共 4 个，中间两个是 4 和 6，(4＋6)÷2＝5。",
    },
    {
        "stem": "一组数据 1、3、3、5、7 的众数是（　）",
        "opts": [("3", True), ("1", False), ("5", False), ("7", False)],
        "fb": "3 出现了 2 次，其他数都只出现 1 次，所以众数是 3。",
    },
    {
        "stem": "一组数据 2、2、3、3、4、4 的众数是（　）",
        "opts": [("2、3、4 都是众数", True), ("只有 2", False), ("只有 4", False), ("没有众数", False)],
        "fb": "2、3、4 都出现了 2 次，出现次数并列最多，所以三个都是众数。",
    },
    {
        "stem": "工资数据 2、2、3、3、3、11（万元）中，更能代表一般水平的是（　）",
        "opts": [("中位数和众数，都是 3", True), ("平均数 4", False), ("最大值 11", False), ("无法判断", False)],
        "fb": "11 把平均数拉高到 4；排序后中间两个都是 3，众数也是 3，中位数和众数更能代表一般水平。",
    },
]

SECTIONS = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>中位数：先排序，再找中间</h2></div>
    <p class="sec-sub">选择奇数个或偶数个数据，点「排序」，看中位数落在哪个位置。</p>
    <div class="card">
      <div class="chiprow" id="medPick">
        <button class="chip is-on" type="button" data-set="odd">5 个数（奇数个）</button>
        <button class="chip" type="button" data-set="even">4 个数（偶数个）</button>
      </div>
      <p class="domain-note"><b>原始数据：</b></p>
      <div class="data-row" id="medRaw">
        <div class="data-card"></div>
        <div class="data-card"></div>
        <div class="data-card"></div>
        <div class="data-card"></div>
        <div class="data-card"></div>
      </div>
      <div class="step-tools">
        <button class="btn btn--primary" type="button" id="medSort">排序</button>
        <button class="btn" type="button" id="medReset">重来</button>
      </div>
      <p class="domain-note is-hidden" id="medSortedLabel"><b>从小到大排列：</b></p>
      <div class="data-row is-hidden" id="medSorted">
        <div class="data-card"></div>
        <div class="data-card"></div>
        <div class="data-card"></div>
        <div class="data-card"></div>
        <div class="data-card"></div>
      </div>
      <div class="readout" id="medReadout"></div>
      <div class="work" id="medWork">先点「排序」，再读中位数。</div>
    </div>
  </section>

  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>众数：出现次数最多的数据</h2></div>
    <p class="sec-sub">点条形图的每一根条，看这个数出现了几次；次数最多的就是众数。</p>
    <div class="card">
      <p class="domain-note"><b>数据：</b>2、3、3、5、7、3、2</p>
      <div class="data-row" id="modeRow">
        <div class="data-card">2</div>
        <div class="data-card">3</div>
        <div class="data-card">3</div>
        <div class="data-card">5</div>
        <div class="data-card">7</div>
        <div class="data-card">3</div>
        <div class="data-card">2</div>
      </div>
      <div class="chart-stage"><svg id="modeStage" viewBox="0 0 430 235" role="img" aria-label="各数据出现次数的条形图"></svg></div>
      <div class="readout" id="modeReadout"></div>
      <p class="domain-note"><b>注意：</b>众数是一组数据中出现次数最多的<b>数据</b>，不是它出现的次数。</p>
    </div>
  </section>

  <section id="s03">
    <div class="sec-head"><span class="sec-no">03</span><h2>三个统计量，该选谁</h2></div>
    <p class="sec-sub">同一组工资数据，点三个按钮看平均数、中位数、众数各说明什么。</p>
    <div class="card">
      <p class="domain-note"><b>6 名员工的月工资（万元）：</b>2、2、3、3、3、11</p>
      <div class="data-row" id="salaryRow">
        <div class="data-card">2</div>
        <div class="data-card">2</div>
        <div class="data-card">3</div>
        <div class="data-card">3</div>
        <div class="data-card">3</div>
        <div class="data-card">11</div>
      </div>
      <div class="statpick" id="statPick">
        <button type="button" data-stat="mean"><b>4</b>平均数</button>
        <button type="button" data-stat="median"><b>3</b>中位数</button>
        <button type="button" data-stat="mode"><b>3</b>众数</button>
      </div>
      <div class="readout" id="statReadout"></div>
      <p class="domain-note"><b>选择原则：</b>有极端值时，中位数或众数往往更能代表一般水平；要算总量、平均水平时，用平均数。</p>
    </div>
  </section>

  <section id="s04">
    <div class="sec-head"><span class="sec-no">04</span><h2>四个常见错误</h2></div>
    __MIS__
  </section>

  <section id="s05">
    <div class="sec-head"><span class="sec-no">05</span><h2>小结与中考连接</h2></div>
    <div class="conclusion">
      中位数看「位置」：先排序，奇数个取正中间，偶数个取中间两数的平均数。众数看「次数」：谁出现得最多谁就是众数，可能不唯一。
      <p class="transfer"><b>最容易丢分：</b>不排序就找中位数；偶数个只取一个中间数；把众数写成出现次数；众数不唯一时漏写。</p>
      <div class="exam">
        <b>长春落点：</b>长春近五年常在选择题、填空题中给出数据或统计图，要求求中位数、众数；解答题则常与平均数、方差一起，要求选择合适的统计量说明理由。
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
  <h2>教师模式 · 24.1.2 中位数和众数</h2>
  <p>2024 人教版八下第二十四章 24.1（p163–167）。核对日期 2026-12-03。</p>

  <h3>本节目标</h3>
  <p>理解中位数、众数的意义；会先把数据排序再求中位数，能处理奇数个与偶数个两种情况；会数出现次数求众数；能根据情境选择合适的统计量。</p>

  <h3>3 分钟开场</h3>
  <p>出示 7、3、11、5、9，问「中间那个是几」。学生若直接看原顺序说 11，就追问「中位数要求先做什么」，自然引出排序。再出示 8、2、6、4，让学生发现中间有两个数，讨论怎么办。</p>

  <h3>板书提纲</h3>
  <ol>
    <li>中位数：先从小到大排序；奇数个取正中间，偶数个取中间两数的平均数。</li>
    <li>众数：出现次数最多的数据，可能不止一个，也可能没有。</li>
    <li>平均数受极端值影响大；中位数、众数受极端值影响小。</li>
    <li>选择统计量要看问题：算总量用平均数，看一般水平可用中位数或众数。</li>
  </ol>

  <h3>最容易错的地方</h3>
  <p>学生最常见的是不排序直接找中位数；偶数个时只取左边或右边那个。屏幕上把原始数据和排序后的数据分成两行，排序键按下后才显示中间高亮。众数则常把「3 次」当成众数，要反复强调众数是数据本身。</p>

  <h3>易错点</h3>
  <ol>
    <li>不排序就找中位数。</li>
    <li>偶数个数据只取一个中间数，忘记求平均。</li>
    <li>把众数写成出现次数。</li>
    <li>众数不唯一时漏写。</li>
  </ol>

  <h3>与中考的衔接</h3>
  <p>长春卷常在选择题、填空题中直接考中位数、众数；解答题常与平均数、方差一起出现，要求补全统计量或说明「用哪个统计量描述更合适」。要求学生先写「排序」，再写「位置」，最后写「结果」。</p>

  <h3>课后 1 题</h3>
  <p>数据 4、7、5、9、6、5 的中位数和众数分别是多少？答：排序 4、5、5、6、7、9，中位数 (5＋6)÷2＝5，众数是 5。</p>

  <h3>离线使用</h3>
  <p>本页单文件，无网络请求；手机竖屏可用，投影模式在右上角，按 T 开教师模式。</p>
"""

SCRIPT = FUNC_JS + STAT_JS + r"""
(function () {
  "use strict";
  var $ = C6.$;
  var rawRow = $("medRaw");
  if (!rawRow) return;
  var rawCards = rawRow.querySelectorAll(".data-card");
  var sortedRow = $("medSorted");
  var sortedCards = sortedRow.querySelectorAll(".data-card");
  var sets = {
    odd: { raw: [7, 3, 11, 5, 9], sorted: [3, 5, 7, 9, 11], mid: [2], median: "7" },
    even: { raw: [8, 2, 6, 4], sorted: [2, 4, 6, 8], mid: [1, 2], median: "5" }
  };
  var cur = "odd";

  function fill(row, cards, vals) {
    for (var i = 0; i < cards.length; i++) {
      var on = i < vals.length;
      cards[i].classList.toggle("is-hidden", !on);
      cards[i].classList.remove("is-mid");
      if (on) cards[i].innerHTML = S.num(vals[i]) + "<small>第 " + (i + 1) + " 个</small>";
    }
  }

  function medPick(key) {
    cur = key;
    var d = sets[key];
    document.querySelectorAll("#medPick button").forEach(function (b) {
      b.classList.toggle("is-on", b.getAttribute("data-set") === key);
    });
    fill(rawRow, rawCards, d.raw);
    sortedRow.classList.add("is-hidden");
    $("medSortedLabel").classList.add("is-hidden");
    fill(sortedRow, sortedCards, []);
    $("medReadout").innerHTML = "<b>原始数据共 " + d.raw.length + " 个。</b><small>先点「排序」，再找中间位置。</small>";
    $("medWork").innerHTML = "先点「排序」，再读中位数。";
  }

  function medSort() {
    var d = sets[cur];
    fill(rawRow, rawCards, d.raw);
    fill(sortedRow, sortedCards, d.sorted);
    sortedRow.classList.remove("is-hidden");
    $("medSortedLabel").classList.remove("is-hidden");
    d.mid.forEach(function (i) { sortedCards[i].classList.add("is-mid"); });
    if (d.mid.length === 1) {
      $("medWork").innerHTML = "① 排序：3、5、7、9、11<br>② 数个数：共 5 个，奇数个<br>③ 定位：正中间第 3 个<br>④ 读数：中位数是 <b>7</b>";
      $("medReadout").innerHTML = "<b>5 个数据，正中间第 3 个是 7，所以中位数是 7。</b><small>奇数个数据，中位数就是排序后正中间的那个数。</small>";
    } else {
      $("medWork").innerHTML = "① 排序：2、4、6、8<br>② 数个数：共 4 个，偶数个<br>③ 定位：中间两个是第 2、3 个<br>④ 计算：(4＋6)÷2＝<b>5</b>";
      $("medReadout").innerHTML = "<b>中间两个是 4 和 6，(4＋6)÷2＝5，所以中位数是 5。</b><small>偶数个数据，中位数是中间两个数的平均数。</small>";
    }
  }

  document.querySelectorAll("#medPick button").forEach(function (b) {
    b.addEventListener("click", function () { medPick(b.getAttribute("data-set")); });
  });
  $("medSort").addEventListener("click", medSort);
  $("medReset").addEventListener("click", function () { medPick(cur); });
  medPick("odd");
})();

(function () {
  "use strict";
  var $ = C6.$;
  var svg = $("modeStage");
  if (!svg) return;
  var vals = [2, 3, 5, 7], freq = [2, 3, 1, 1];
  var chart = S.bars(svg, {
    x0: 50, x1: 410, y0: 190, y1: 30, ymax: 3, step: 1,
    barW: 60, gap: 35, values: freq, labels: ["2", "3", "5", "7"]
  });
  var cards = $("modeRow").querySelectorAll(".data-card");

  function modePick(i) {
    chart.bars.forEach(function (b, k) { b.rect.classList.toggle("is-hot", k === i); });
    cards.forEach(function (c, k) {
      c.classList.toggle("is-on", parseInt(c.textContent, 10) === vals[i]);
    });
    if (freq[i] === 3) {
      $("modeReadout").innerHTML = "<b>数字 3 出现 3 次，次数最多，所以众数是 3。</b><small>众数是出现次数最多的数据，不是出现次数 3。</small>";
    } else {
      $("modeReadout").innerHTML = "<b>数字 " + vals[i] + " 出现 " + freq[i] + " 次，不是最多的。</b><small>3 出现了 3 次，次数最多，所以众数是 3。</small>";
    }
  }

  chart.bars.forEach(function (b, i) {
    b.rect.style.cursor = "pointer";
    b.rect.addEventListener("click", function () { modePick(i); });
  });
  modePick(1);
})();

(function () {
  "use strict";
  var $ = C6.$;
  var box = $("statPick");
  if (!box) return;
  var cards = $("salaryRow").querySelectorAll(".data-card");
  var info = {
    mean: {
      hl: [0, 1, 2, 3, 4, 5],
      read: "<b>平均数＝(2＋2＋3＋3＋3＋11)÷6＝24÷6＝4。</b><small>11 这个极端值把平均数从 3 拉高到 4，平均数对极端值敏感。</small>"
    },
    median: {
      hl: [2, 3],
      read: "<b>排序后中间两个都是 3，中位数是 3。</b><small>11 只影响两端的位置，不影响正中间，所以中位数不受极端值影响。</small>"
    },
    mode: {
      hl: [2, 3, 4],
      read: "<b>3 出现了 3 次，次数最多，所以众数是 3。</b><small>众数也不受极端值 11 的影响。</small>"
    }
  };

  function statPick(key) {
    box.querySelectorAll("button").forEach(function (b) {
      b.classList.toggle("is-on", b.getAttribute("data-stat") === key);
    });
    var d = info[key];
    cards.forEach(function (c, i) { c.classList.toggle("is-on", d.hl.indexOf(i) >= 0); });
    $("statReadout").innerHTML = d.read;
  }

  box.querySelectorAll("button").forEach(function (b) {
    b.addEventListener("click", function () { statPick(b.getAttribute("data-stat")); });
  });
  statPick("mean");
})();
"""

MIS = mis_block([
    ("不排序就找中位数", "中位数是<b>排序后</b>正中间的数；按原始顺序直接找，十有八九会错。"),
    ("偶数个只取一个中间数", "数据有偶数个时，中间有两个数，中位数是这两个数的<b>平均数</b>。"),
    ("把众数写成出现次数", "众数是出现次数最多的<b>数据本身</b>，例如 3 出现 3 次，众数是 3，不是 3 次。"),
    ("众数不唯一时漏写", "可能有多个数据并列出现次数最多，这时它们<b>都是众数</b>，要全部写出。"),
])

SECTIONS = SECTIONS.replace("__MIS__", MIS).replace("__QUIZ__", quiz_block(_QUIZ))
