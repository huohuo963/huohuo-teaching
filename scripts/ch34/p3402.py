# -*- coding: utf-8 -*-
"""34.1.2 概率：等可能转盘、P(A)=m/n、等可能前提。"""

from _base import quiz_block, mis_block
from _func import FUNC_CSS, FUNC_JS
from _eq25 import EQ_CSS, EQ_JS
from _prob import PROB_CSS, PROB_JS

TITLE = "概率"
SUBTITLE = "在等可能条件下，事件 A 的概率 P(A)＝m/n，其中 n 是所有等可能结果数，m 是 A 包含的结果数。"
GOAL = "先用 4 等份转盘把「所有结果、目标结果、概率」对上，再用 3 红 1 白推出 P(红)＝3/4，最后分清古典概型必须满足的等可能前提。对应课本 p102–105。"

EXTRA_CSS = FUNC_CSS + EQ_CSS + PROB_CSS

_QUIZ = [
    {
        "stem": "袋中装有 3 个红球、1 个白球，除颜色外都相同。任意摸出一个，P(摸到红球)＝（　）",
        "opts": [("3/4", True), ("1/4", False), ("3/1", False), ("1/3", False)],
        "fb": "所有等可能结果 4 个，红球有 3 个，所以 P(红)＝3/4；P(白)＝1/4，二者之和为 1。",
    },
    {
        "stem": "必然事件的概率是（　）",
        "opts": [("0", False), ("1", True), ("1/2", False), ("无法确定", False)],
        "fb": "必然事件一定发生，概率为 1；不可能事件一定不发生，概率为 0。",
    },
    {
        "stem": "不可能事件的概率是（　）",
        "opts": [("0", True), ("1", False), ("1/2", False), ("负数", False)],
        "fb": "不可能事件一定不发生，概率为 0；任何事件的概率都在 0 与 1 之间。",
    },
    {
        "stem": "掷一枚均匀骰子，P(点数大于 4)＝（　）",
        "opts": [("1/3", True), ("1/2", False), ("2/3", False), ("1/6", False)],
        "fb": "所有结果 1–6 共 6 个，大于 4 的有 5、6 两个，所以 P＝2/6＝1/3。",
    },
    {
        "stem": "转盘被平均分成 4 份，其中 1 份红色。转动转盘，P(指针落在红色区域)＝（　）",
        "opts": [("1/4", True), ("1/2", False), ("1/3", False), ("3/4", False)],
        "fb": "4 个扇形大小相同，结果等可能；红色只占 1 份，所以 P(红)＝1/4。",
    },
]

SECTION_01 = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>转盘：先数结果，再算概率</h2></div>
    <p class="sec-sub">转盘平均分成 4 份，红色 1 份。点「转一次」，序列固定，重置后完全重复。</p>
    <div class="card">
      <div class="wheel-wrap"><svg id="wheelStage" viewBox="0 0 500 480" role="img" aria-label="平均分成四份的转盘，其中一份红色"></svg></div>
      <p class="scrollhint">手机上可左右滑动查看完整转盘。</p>
      <div class="draw-line" id="spinLine" aria-live="polite"></div>
      <div class="readout" id="spinReadout"></div>
      <div class="step-tools">
        <button class="btn btn--primary" type="button" id="spinBtn">转一次</button>
        <button class="btn" type="button" id="spinReset">重置</button>
        <span class="step-count" id="spinCount">第 0 / 40 次</span>
      </div>
      <p class="cnote"><b>依据：</b>4 个扇形大小相同，指针落在每个扇形的可能性相等；红色占 1 份，所以 P(红)＝1/4。转 40 次只是试验记录，频率会有波动，不等于概率。</p>
    </div>
  </section>
"""

SECTION_02 = r"""
  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>概率公式：P(A)＝m/n</h2></div>
    <p class="sec-sub">袋中 3 红 1 白，点「下一步」依次数总结果、数目标结果、写概率、验算。</p>
    <div class="card">
      <div class="bag-row">
        <span class="pball pball--red">红1</span><span class="pball pball--red">红2</span>
        <span class="pball pball--red">红3</span><span class="pball pball--white">白</span>
      </div>
      <div class="qsteps" id="probSteps">
        <span><em>数总结果</em>4 个球除颜色外都相同，任意摸一个，所有等可能结果有 <b>4</b> 个：红1、红2、红3、白。</span>
        <span><em>数目标结果</em>事件 A「摸到红球」包含 <b>3</b> 个结果：红1、红2、红3。</span>
        <span><em>写概率</em>P(A)＝m/n＝<b>3/4</b>；同理 P(摸到白球)＝<b>1/4</b>。</span>
        <span><em>验算</em>3/4＋1/4＝1，且 0≤P(A)≤1。必然事件 P＝1，不可能事件 P＝0。</span>
      </div>
      <div class="readout" id="probReadout"></div>
      <div class="step-tools">
        <button class="btn btn--primary" type="button" id="probNext">下一步</button>
        <button class="btn" type="button" id="probReset">重来</button>
        <span class="step-count" id="probCount">第 0 / 4 步</span>
      </div>
      <p class="cnote"><b>记：</b>m 是事件 A 包含的结果数，n 是所有等可能结果数；分子分母不能颠倒。P(A) 是一个 0 到 1 之间的数，不是百分数以外的「次数」。</p>
    </div>
  </section>
"""

SECTION_03 = r"""
  <section id="s03">
    <div class="sec-head"><span class="sec-no">03</span><h2>等可能前提：不是所有试验都能直接数个数</h2></div>
    <div class="prob-grid">
      <div class="prob-card"><h3>均匀骰子</h3><p>1–6 点出现的可能性相同。掷出偶数包含 2、4、6 三个结果，P＝3/6＝1/2。</p></div>
      <div class="prob-card"><h3>平均转盘</h3><p>4 个扇形大小相同，结果等可能；红色 1 份，P(红)＝1/4。</p></div>
      <div class="prob-card"><h3>3 红 1 白</h3><p>每个球被摸到的可能性相同；红球 3 个，P(红)＝3/4。</p></div>
      <div class="prob-card"><h3>反例：不均匀</h3><p>若骰子被灌铅、球大小不同，各结果不再等可能，就不能直接按个数写 m/n。</p></div>
    </div>
    <p class="cnote"><b>判断顺序：</b>先确认「每个结果是否等可能」，再数 n 和 m。等可能前提不成立，古典概型公式就不能直接用。</p>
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
      在<b>等可能</b>条件下，若所有结果有 n 个，事件 A 包含其中 m 个，则 <b>P(A)＝m/n</b>。概率的取值范围是 <b>0≤P(A)≤1</b>：必然事件 P＝1，不可能事件 P＝0。概率是理论值，一次试验的结果不能反过来否定概率。
      <p class="transfer"><b>最容易丢分：</b>不检查等可能就直接数个数；分子分母颠倒；把频率当成概率；把「概率小」说成「不可能」。</p>
      <div class="exam">
        <b>长春落点：</b>近五年长春概率解答题都是两步事件，先列所有等可能结果，再数目标结果。2021 年 1/3、2022 年 3/4、2023 与 2024 年 4/9、2025 年 1/3，都是「先 n 后 m」的同一套路。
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
  <h2>教师模式 · 34.1.2 概率</h2>
  <p>2024 人教版九下第三十四章 34.1.2（p102–105）。核对日期 2026-12-04。</p>

  <h3>本节目标</h3>
  <p>理解概率的意义，掌握 P(A)＝m/n 的用法；知道 0≤P(A)≤1，必然事件 P＝1、不可能事件 P＝0；能判断古典概型的等可能前提。</p>

  <h3>3 分钟开场</h3>
  <p>出示 4 等份转盘，先让学生猜红色概率，再一起数「所有结果 4 个、红色 1 个」，写出 1/4。接着把转盘改成 3 红 1 白摸球，问「还是 1/4 吗」，逼学生回到「先数 n 和 m」。</p>

  <h3>板书提纲</h3>
  <ol>
    <li>等可能：每个结果出现的可能性相同。</li>
    <li>n：所有等可能结果数；m：事件 A 包含的结果数。</li>
    <li>P(A)＝m/n。</li>
    <li>0≤P(A)≤1；必然事件 P＝1，不可能事件 P＝0。</li>
    <li>等可能前提不成立时，不能直接数个数。</li>
  </ol>

  <h3>最容易错的地方</h3>
  <p>学生最容易跳过「等可能」三个字，看到 6 个面就写分母 6，看到 3 个红球就把分子写成 3 而不管总数。课堂上先让学生说「每个结果是否等可能」，再说 n，再说 m。</p>

  <h3>易错点</h3>
  <ol>
    <li>不检查等可能就直接用 m/n。</li>
    <li>分子分母颠倒，把 P 写成 n/m。</li>
    <li>把频率当成概率，认为转 40 次红色一定正好 10 次。</li>
    <li>认为概率小就是不可能。</li>
  </ol>

  <h3>与中考的衔接</h3>
  <p>长春近五年概率解答题固定考两步事件。2023、2024 年「两红一绿、有放回两次、颜色不同」都是 4/9；讲清新课时把「n 和 m 分别是什么」说透，比提前刷综合题更有效。</p>

  <h3>课后 1 题</h3>
  <p>袋中 3 红 1 白，任意摸一个，求 P(红)、P(白)，并验算两者之和。答：P(红)＝3/4，P(白)＝1/4，和为 1。</p>

  <h3>离线使用</h3>
  <p>本页单文件，无网络请求；手机竖屏可用，投影模式在右上角，按 T 开教师模式。</p>
"""

SCRIPT = FUNC_JS + EQ_JS + PROB_JS + r"""
(function () {
  "use strict";
  var C = [250, 240], R = 158;
  var svg = C6.$("wheelStage");
  if (!svg) return;
  var colors = ["#b23a2b", "#c99a2e", "#2f6f8f", "#4f6b3a"];
  var names = ["红", "黄", "蓝", "绿"];
  var labelFill = ["#fff8ec", "#3f3526", "#fff8ec", "#fff8ec"];
  var sectors = [], labels = [];
  var i;
  function sectorPath(a0, a1) {
    var p0 = C6.polar(C[0], C[1], R, a0), p1 = C6.polar(C[0], C[1], R, a1);
    var large = (a1 - a0) > 180 ? 1 : 0;
    return "M" + C[0] + " " + C[1] + " L" + p0[0] + " " + p0[1]
      + " A" + R + " " + R + " 0 " + large + " 0 " + p1[0] + " " + p1[1] + " Z";
  }
  for (i = 0; i < 4; i++) {
    var sec = C6.svg("path", {
      d: sectorPath(i * 90, (i + 1) * 90), fill: colors[i], class: "wheel-sector"
    }, svg);
    sectors.push(sec);
    var lp = C6.polar(C[0], C[1], R * 0.66, i * 90 + 45);
    var tx = C6.svg("text", { x: lp[0], y: lp[1], class: "wheel-label", fill: labelFill[i] }, svg);
    tx.textContent = names[i];
    labels.push(tx);
  }
  var ptr = C6.svg("line", {
    x1: C[0], y1: C[1], x2: C[0], y2: C[1] - R + 18, class: "wheel-pointer"
  }, svg);
  C6.svg("circle", { cx: C[0], cy: C[1], r: 9, class: "wheel-hub" }, svg);

  var seq = P.seq(340102, 40).map(function (x) { return Math.floor(x * 4); });
  var idx = 0, counts = [0, 0, 0, 0], angle = 45, spinning = false;
  var line = C6.$("spinLine"), out = C6.$("spinReadout");
  var cnt = C6.$("spinCount"), btn = C6.$("spinBtn");

  function setPointer(a) {
    var p = C6.polar(C[0], C[1], R - 18, a);
    ptr.setAttribute("x2", p[0]);
    ptr.setAttribute("y2", p[1]);
  }
  function highlight(k) {
    sectors.forEach(function (s, j) { s.classList.toggle("is-hit", j === k); });
  }
  function render(last) {
    cnt.textContent = "第 " + idx + " / 40 次";
    if (idx === 0) {
      out.innerHTML = "<b>转盘 4 等份，红色 1 份。</b><small>点「转一次」开始；重置后沿同一条固定序列重新转。</small>";
    } else {
      var total = idx;
      out.innerHTML = "<b>本次：指针落在" + names[last] + "色区域。</b><small>已转 " + total + " 次：红 " + counts[0]
        + " 次，频率 " + P.pct(counts[0] / total) + "；理论概率 25%。</small>";
    }
    btn.disabled = idx >= 40;
  }
  function addChip(k) {
    var b = document.createElement("span");
    b.className = "pball pball--sm";
    b.style.background = colors[k];
    b.style.color = labelFill[k];
    b.textContent = names[k];
    line.appendChild(b);
    if (line.children.length > 12) line.removeChild(line.firstChild);
  }
  function finish(k) {
    idx += 1;
    counts[k] += 1;
    highlight(k);
    addChip(k);
    spinning = false;
    render(k);
  }
  function spin() {
    if (spinning || idx >= 40) return;
    spinning = true;
    var k = seq[idx];
    var target = 45 + k * 90;
    var start = angle;
    var delta = 720 + (((target - start) % 360) + 360) % 360;
    var reduce = (window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches)
      || location.search.indexOf("probe=") >= 0;
    if (reduce) { angle = target; setPointer(angle); finish(k); return; }
    var t0 = performance.now();
    function frame(t) {
      var u = Math.min(1, (t - t0) / 680);
      var e = 1 - Math.pow(1 - u, 3);
      angle = start + delta * e;
      setPointer(angle);
      if (u < 1) requestAnimationFrame(frame);
      else { angle = target; setPointer(angle); finish(k); }
    }
    requestAnimationFrame(frame);
  }
  btn.addEventListener("click", spin);
  C6.$("spinReset").addEventListener("click", function () {
    idx = 0; counts = [0, 0, 0, 0]; angle = 45; spinning = false;
    setPointer(angle);
    highlight(-1);
    while (line.firstChild) line.removeChild(line.firstChild);
    render(0);
  });
  setPointer(angle);
  render(0);
})();

(function () {
  "use strict";
  var steps = document.querySelectorAll("#probSteps > span");
  var stage = 0, MAX = 4;
  var out = C6.$("probReadout");
  var cnt = C6.$("probCount");
  var next = C6.$("probNext");

  function render() {
    Q.reveal(steps, stage);
    if (stage === 0) {
      out.innerHTML = "<b>3 红 1 白，任意摸一个。</b><small>点「下一步」，先数所有等可能结果，再数红球个数。</small>";
    } else if (stage === 1) {
      out.innerHTML = "<b>n＝4：红1、红2、红3、白。</b><small>依据：4 个球除颜色外都相同，每个球被摸到的可能性相等。</small>";
    } else if (stage === 2) {
      out.innerHTML = "<b>m＝3：红1、红2、红3。</b><small>事件 A「摸到红球」包含 3 个结果。</small>";
    } else if (stage === 3) {
      out.innerHTML = "<b>P(红)＝3/4，P(白)＝1/4。</b><small>P(A)＝m/n＝3/4；分子是目标结果数，分母是所有等可能结果数。</small>";
    } else {
      out.innerHTML = "<b>3/4＋1/4＝1，0≤P≤1。</b><small>必然事件 P＝1，不可能事件 P＝0；概率在 0 与 1 之间。</small>";
    }
    cnt.textContent = "第 " + stage + " / 4 步";
    next.disabled = stage >= MAX;
  }
  next.addEventListener("click", function () { if (stage < MAX) stage += 1; render(); });
  C6.$("probReset").addEventListener("click", function () { stage = 0; render(); });
  render();
})();
"""

MIS = mis_block([
    ("不检查等可能就直接数个数", "古典概型公式 P(A)＝m/n 的前提是<b>每个结果等可能</b>。骰子不均匀、球大小不同，就不能直接按个数写概率。"),
    ("分子分母颠倒", "n 是<b>所有</b>等可能结果数，m 是事件 A <b>包含</b>的结果数。3 红 1 白中 P(红)＝3/4，不是 4/3。"),
    ("把频率当成概率", "转 40 次红色出现 9 次，频率是 22.5%，理论概率仍是 25%；频率会波动，概率是理论值。"),
    ("认为概率小就是不可能", "概率小仍然是随机事件，仍可能发生；只有概率为 0 的不可能事件才一定不发生。"),
])

SECTIONS = SECTIONS.replace("__MIS__", MIS).replace("__QUIZ__", quiz_block(_QUIZ))
