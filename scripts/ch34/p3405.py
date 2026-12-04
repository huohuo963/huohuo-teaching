# -*- coding: utf-8 -*-
"""34.3 用频率估计概率：固定种子抛硬币 2000 次，频率折线。"""

from _base import quiz_block, mis_block
from _func import FUNC_CSS, FUNC_JS
from _eq25 import EQ_CSS, EQ_JS
from _prob import PROB_CSS, PROB_JS

TITLE = "用频率估计概率"
SUBTITLE = "大量重复试验中，事件发生的频率会稳定在概率附近；可以用频率估计概率，但频率不必然等于概率。"
GOAL = "用固定种子的 2000 次抛硬币，按 10、100、500 次逐段增加，观察频率从 70% 波动到 48.4%，理解「稳定于概率附近」而不是「必然等于」。对应课本 p117–122。"

EXTRA_CSS = FUNC_CSS + EQ_CSS + PROB_CSS

_QUIZ = [
    {
        "stem": "抛一枚均匀硬币，随着试验次数增加，正面出现的频率会（　）",
        "opts": [("稳定在 1/2 附近", True), ("一直等于 1/2", False), ("越来越大", False), ("一直等于 1", False)],
        "fb": "大量重复试验下频率稳定在概率 1/2 附近，但每次试验仍有波动，不必然正好等于 1/2。",
    },
    {
        "stem": "抛硬币 10 次，7 次正面，能否说 P(正面)＝7/10？（　）",
        "opts": [("不能，试验次数太少", True), ("能，频率就是概率", False),
                 ("能，7/10 就是答案", False), ("不能，因为正面次数太多", False)],
        "fb": "10 次样本太小，频率波动大；要用大量重复试验的频率估计概率，不能凭 10 次下结论。",
    },
    {
        "stem": "关于频率与概率，下列说法正确的是（　）",
        "opts": [("频率是试验值，概率是理论值", True),
                 ("频率一定等于概率", False),
                 ("概率是试验值，频率是理论值", False),
                 ("试验次数越多，频率一定越大", False)],
        "fb": "频率由试验得到，会波动；概率是理论值。大量试验下频率稳定在概率附近。",
    },
    {
        "stem": "用频率估计概率，最需要保证的是（　）",
        "opts": [("大量重复试验", True), ("只做 1 次", False), ("只做 10 次", False), ("结果必须等于理论值", False)],
        "fb": "频率估计概率依赖大量重复试验；次数太少，频率波动大，估计不可靠。",
    },
    {
        "stem": "某射手射击 1000 次，命中 800 次，估计命中概率约为（　）",
        "opts": [("80%", True), ("20%", False), ("50%", False), ("100%", False)],
        "fb": "用频率估计概率：800÷1000＝80%；这是估计值，不是保证每次命中。",
    },
]

SECTION_01 = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>抛硬币：把频率画出来</h2></div>
    <p class="sec-sub">固定种子的 2000 次抛硬币，点按钮逐段增加试验次数；重置后同一条序列，结果完全一致。</p>
    <div class="card">
      <div class="freq-wrap"><svg id="freqStage" viewBox="0 0 720 340" role="img" aria-label="抛硬币频率随试验次数变化的折线图"></svg></div>
      <p class="scrollhint">手机上可左右滑动查看完整折线图。</p>
      <div class="readout" id="freqReadout"></div>
      <div class="step-tools">
        <button class="btn btn--primary" type="button" id="add10">＋10 次</button>
        <button class="btn" type="button" id="add100">＋100 次</button>
        <button class="btn" type="button" id="add500">＋500 次</button>
        <button class="btn" type="button" id="freqReset">重置</button>
        <span class="step-count" id="freqCount">n＝0</span>
      </div>
      <table class="prob-table" aria-label="抛硬币频率记录">
        <thead><tr><th>试验次数 n</th><th>正面次数</th><th>频率</th></tr></thead>
        <tbody id="freqBody"></tbody>
      </table>
      <p class="cnote"><b>读图：</b>横轴是试验次数（对数刻度），纵轴是正面频率，虚线是理论概率 50%。次数少时点上下跳，次数多时逐渐贴近 50%，但不会每次都正好落在虚线上。</p>
    </div>
  </section>
"""

SECTION_02 = r"""
  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>频率与概率：一字之差</h2></div>
    <div class="prob-grid">
      <div class="prob-card"><h3>频率</h3><p>做 n 次试验，事件发生 m 次，频率＝m/n。它是<b>试验值</b>，会随试验变化。</p></div>
      <div class="prob-card"><h3>概率</h3><p>事件发生的可能性大小的理论值，如均匀硬币 P(正)＝1/2。它不随某一次试验改变。</p></div>
      <div class="prob-card"><h3>联系</h3><p>大量重复试验下，频率会稳定在概率附近；所以可以用频率<b>估计</b>概率。</p></div>
      <div class="prob-card"><h3>区别</h3><p>频率不必然等于概率；10 次里 7 次正面，不能把 P(正) 改成 70%。</p></div>
    </div>
  </section>
"""

SECTION_03 = r"""
  <section id="s03">
    <div class="sec-head"><span class="sec-no">03</span><h2>什么时候用频率估计概率</h2></div>
    <div class="prob-grid">
      <div class="prob-card"><h3>理论概率不易求</h3><p>图钉落地后针尖朝上、种子发芽、产品合格，结果不完全等可能，难直接数 m/n。</p></div>
      <div class="prob-card"><h3>做法</h3><p>在相同条件下大量重复试验，记录事件发生次数，用频率 m/n 作为概率的估计值。</p></div>
      <div class="prob-card"><h3>估计不是精确值</h3><p>估计值会波动；增加试验次数通常能让估计更稳定，但不能保证恰好等于真实概率。</p></div>
      <div class="prob-card"><h3>不能反推</h3><p>不能用一次或几次试验的频率代替概率，也不能因为频率偏离就否定理论概率。</p></div>
    </div>
  </section>
"""

SECTIONS = SECTION_01 + SECTION_02 + SECTION_03 + r"""
  <section id="s04">
    <div class="sec-head"><span class="sec-no">04</span><h2>四个常见错误</h2></div>
    __MIS__
  </section>

  <section id="s05">
    <div class="sec-head"><span class="sec-no">05</span><h2>小结与中考连接</h2></div>
    <div class="conclusion">
      频率是<b>试验值</b> m/n，概率是<b>理论值</b>。大量重复试验下，频率会稳定在概率附近，因此可以用频率<b>估计</b>概率；但频率不必然等于概率。试验次数越多，频率通常越稳定，估计越可靠。
      <p class="transfer"><b>最容易丢分：</b>把某次频率直接当成概率；认为次数越多频率一定越大；认为频率必须正好等于概率。</p>
      <div class="exam">
        <b>长春落点：</b>长春近五年概率解答题以两步事件求概率为主，频率估计多在选择题、填空题中出现。判断关键词：「大量重复试验」「稳定在」「估计」；看到「一定等于」「次数越多越大」要警惕。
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
  <h2>教师模式 · 34.3 用频率估计概率</h2>
  <p>2024 人教版九下第三十四章 34.3（p117–122）。核对日期 2026-12-04。</p>

  <h3>本节目标</h3>
  <p>理解频率与概率的联系和区别；知道大量重复试验下频率稳定于概率，会用频率估计概率；能判断「频率一定等于概率」等错误说法。</p>

  <h3>3 分钟开场</h3>
  <p>先抛 10 次硬币，记录正面次数；再抛 100 次、500 次。让学生看频率从 70% 跳到 60%、56%，最后贴近 50%，自己说出「次数多了更稳，但不是正好一半」。</p>

  <h3>板书提纲</h3>
  <ol>
    <li>频率＝事件发生次数÷试验总次数。</li>
    <li>频率是试验值，会波动；概率是理论值。</li>
    <li>大量重复试验下，频率稳定在概率附近。</li>
    <li>用频率估计概率：m/n 作为估计值。</li>
    <li>频率不必然等于概率；次数越多通常越稳定。</li>
  </ol>

  <h3>最容易错的地方</h3>
  <p>学生常把「稳定」理解成「固定不变」，或者把 10 次里的 70% 直接当成概率。课堂上把 10、100、500、2000 次的频率同时列在表里，让学生看到波动缩小，但始终在 50% 附近而不是钉死在 50%。</p>

  <h3>易错点</h3>
  <ol>
    <li>把频率当成概率。</li>
    <li>认为试验次数越多，频率一定越大。</li>
    <li>认为频率必须正好等于概率。</li>
    <li>用少量试验的频率下结论。</li>
  </ol>

  <h3>与中考的衔接</h3>
  <p>长春近五年概率解答题以两步事件求概率为主，频率估计多在选择题、填空题中出现。2022 年抛硬币、2021 年摸球都是先列结果再算概率；频率题则常考「稳定在」「估计」等关键词。</p>

  <h3>课后 1 题</h3>
  <p>某射手射击 1000 次，命中 800 次，估计命中概率。答：用频率估计，800÷1000＝80%。</p>

  <h3>离线使用</h3>
  <p>本页单文件，无网络请求；手机竖屏可用，投影模式在右上角，按 T 开教师模式。</p>
"""

SCRIPT = FUNC_JS + EQ_JS + PROB_JS + r"""
(function () {
  "use strict";
  var svg = C6.$("freqStage");
  if (!svg) return;
  var seq = P.seq(340300, 2000);
  var prefix = [0], acc = 0, i;
  for (i = 0; i < seq.length; i++) {
    if (seq[i] < 0.5) acc += 1;
    prefix.push(acc);
  }
  var CHECK = [10, 20, 50, 100, 200, 500, 1000, 2000];
  var n = 0;
  var X0 = 64, X1 = 690, Y0 = 40, Y1 = 270;
  var FMIN = 0.4, FMAX = 0.8;

  function px(k) {
    return X0 + (Math.log(k) / Math.LN10 - 1) / (Math.log(2000) / Math.LN10 - 1) * (X1 - X0);
  }
  function py(f) { return Y1 - (f - FMIN) / (FMAX - FMIN) * (Y1 - Y0); }

  C6.svg("rect", { x: X0, y: Y0, width: X1 - X0, height: Y1 - Y0, fill: "#fffdf8", stroke: "#e0d5be" }, svg);
  var fy;
  for (fy = 40; fy <= 80; fy += 10) {
    var yy = py(fy / 100);
    C6.svg("line", { x1: X0, y1: yy, x2: X1, y2: yy, class: "freq-grid" }, svg);
    var yl = C6.svg("text", { x: X0 - 8, y: yy + 4, class: "freq-label", "text-anchor": "end" }, svg);
    yl.textContent = fy + "%";
  }
  [10, 50, 100, 500, 2000].forEach(function (k) {
    var x = px(k);
    C6.svg("line", { x1: x, y1: Y0, x2: x, y2: Y1, class: "freq-grid" }, svg);
    var t = C6.svg("text", { x: x, y: Y1 + 18, class: "freq-label", "text-anchor": "middle" }, svg);
    t.textContent = "n=" + k;
  });
  C6.svg("line", { x1: X0, y1: py(0.5), x2: X1, y2: py(0.5), class: "freq-half" }, svg);
  var half = C6.svg("text", { x: X1 - 4, y: py(0.5) - 6, class: "freq-label", "text-anchor": "end" }, svg);
  half.textContent = "理论 50%";

  var path = C6.svg("path", { d: "", class: "freq-line" }, svg);
  var dots = C6.svg("g", {}, svg);
  var out = C6.$("freqReadout"), cnt = C6.$("freqCount"), body = C6.$("freqBody");

  function currentPoints() {
    var pts = [], k;
    for (k = 0; k < CHECK.length; k++) {
      if (CHECK[k] <= n) pts.push(CHECK[k]);
    }
    if (n > 0 && CHECK.indexOf(n) < 0) pts.push(n);
    return pts;
  }

  function render() {
    var pts = currentPoints(), d = "", k, heads, freq;
    while (dots.firstChild) dots.removeChild(dots.firstChild);
    pts.forEach(function (k) {
      heads = prefix[k];
      freq = heads / k;
      d += (d ? " L" : "M") + px(k) + " " + py(freq);
      var c = C6.svg("circle", { cx: px(k), cy: py(freq), r: 4, class: "freq-dot" }, dots);
      if (k === n) c.classList.add("is-last");
    });
    path.setAttribute("d", d);

    while (body.firstChild) body.removeChild(body.firstChild);
    pts.forEach(function (k) {
      var tr = document.createElement("tr");
      if (k === n) tr.className = "is-row-hot";
      var h = prefix[k], f = h / k;
      tr.innerHTML = "<td>" + k + "</td><td>" + h + "</td><td>" + P.pct(f) + "</td>";
      body.appendChild(tr);
    });

    cnt.textContent = "n＝" + n;
    if (n === 0) {
      out.innerHTML = "<b>还没有开始试验。</b><small>点「＋10 次」「＋100 次」「＋500 次」，看频率怎样随 n 变化。</small>";
    } else {
      heads = prefix[n];
      freq = heads / n;
      var tail = n < 100 ? "次数还少，频率上下跳得厉害。" : (n < 1000 ? "次数增加，频率开始在 50% 附近收拢。" : "次数很多，频率已经贴近 50%，但仍不正好等于 50%。");
      out.innerHTML = "<b>n＝" + n + "，正面 " + heads + " 次，频率 " + P.pct(freq) + "。</b><small>" + tail + "理论概率是 50%。</small>";
    }
  }

  function add(k) {
    n = Math.min(2000, n + k);
    render();
  }
  C6.$("add10").addEventListener("click", function () { add(10); });
  C6.$("add100").addEventListener("click", function () { add(100); });
  C6.$("add500").addEventListener("click", function () { add(500); });
  C6.$("freqReset").addEventListener("click", function () { n = 0; render(); });
  render();
})();
"""

MIS = mis_block([
    ("把频率当成概率", "频率是 n 次试验得到的值，会波动；概率是理论值。10 次里 7 次正面，频率 70%，不能把 P(正) 改成 70%。"),
    ("认为次数越多频率一定越大", "次数增加时频率可能上升也可能下降，只是波动通常变小，逐渐稳定在概率附近。"),
    ("认为频率必须正好等于概率", "大量重复试验下频率稳定在概率<b>附近</b>，不是每次、每个 n 都正好等于概率。"),
    ("用少量试验下结论", "次数太少时频率波动大，不能用来估计概率；要用大量重复试验。"),
])

SECTIONS = SECTIONS.replace("__MIS__", MIS).replace("__QUIZ__", quiz_block(_QUIZ))
