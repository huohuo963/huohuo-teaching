# -*- coding: utf-8 -*-
"""11.2 一元一次不等式（3 屏：解集不变 / 整数解 / 至少最多翻译）"""

TITLE = "一元一次不等式"
SUBTITLE = "每一步只换写法，不换解集；把「至少」「最多」「不超过」翻成不等号。"

GOAL = "本节做三件事：逐步解 2x − 3 < 5 与 −2x + 1 < 7，看不等式文字在变、数轴上的解集不动；在 −1 ≤ x < 3 上数出整数解，分清 −1 算、3 不算；把「最多能买几本」翻成 8x + 20 ≤ 300，用 35 本与 36 本验边界。对应课本 p139 的解法与 p143 的实际问题。"

SECTIONS = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>每一步只换写法，不换解集</h2></div>
    <p class="sec-sub">选一组，按「下一步」；盯住数轴上的带子有没有动。</p>
    <div class="card">
      <div class="chips" id="exChips">
        <button class="chip is-on" type="button" data-ex="A">2x − 3 &lt; 5</button>
        <button class="chip" type="button" data-ex="B">−2x + 1 &lt; 7</button>
      </div>
      <div class="readout" id="stepEq">2x − 3 &lt; 5</div>
      <div class="numstage"><svg id="invStage" viewBox="0 0 680 190" role="img" aria-label="解不等式过程中解集保持不变"></svg></div>
      <div class="steps10" id="invSteps"></div>
      <div class="stepbtns">
        <button class="btn btn--primary" type="button" id="invNext">下一步</button>
        <button class="btn" type="button" id="invReset">重来</button>
      </div>
      <div class="readout" id="invReadout"></div>
      <p class="note"><b>课本 p139–140：</b>解一元一次不等式的步骤是去分母、去括号、移项、合并同类项、系数化为 1。每一步都是把不等式换成<b>同解</b>的写法，所以解集不变；只有两边除以负数时，不等号方向要跟着改。</p>
    </div>
  </section>

  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>数轴上的整数解</h2></div>
    <p class="sec-sub">给定 −1 ≤ x &lt; 3，在数轴上点整数，看它满不满足两个条件。</p>
    <div class="card">
      <div class="task-line">解集：<b>−1 ≤ x &lt; 3</b>。点出其中的整数。</div>
      <div class="numstage"><svg id="intStage" viewBox="0 0 680 210" role="img" aria-label="在数轴上找不等式组的整数解"></svg></div>
      <div class="readout" id="intReadout">还没有点<small>每个数要同时满足 x ≥ −1 与 x &lt; 3。</small></div>
      <div class="stepbtns"><button class="btn" type="button" id="intReset">重来</button></div>
      <p class="note"><b>课本 p141–142：</b>解集在数轴上是带端点的一段；求整数解时，端点算不算由空心/实心决定。<b>中考：</b>2021 年长春第 10 题就在解集上数整数解。</p>
    </div>
  </section>

  <section id="s03">
    <div class="sec-head"><span class="sec-no">03</span><h2>「至少」「最多」「不超过」怎么翻</h2></div>
    <p class="sec-sub">每本 8 元、邮费 20 元、带 300 元，最多买几本？先选关系。</p>
    <div class="card">
      <div class="task-line">设买 <b>x</b> 本，总费用 <b>8x + 20</b> 元。口袋里有 <b>300</b> 元，「<b>最多</b>能买几本」应该列成（　）</div>
      <div class="opt2" id="relBox">
        <button type="button" data-k="le">8x + 20 ≤ 300</button>
        <button type="button" data-k="ge">8x + 20 ≥ 300</button>
        <button type="button" data-k="lt">8x + 20 &lt; 300</button>
        <button type="button" data-k="gt">8x + 20 &gt; 300</button>
      </div>
      <div class="readout" id="relReadout">先想：「最多」是钱花得比 300 多，还是不超过 300？</div>
      <p class="note"><b>课本 p143–144：</b>「至少」对应 ≥，「最多」「不超过」「不超过预算」对应 ≤；解出解集后，还要看取值是否符合实际（本数是整数，且不能为负）。</p>
    </div>
  </section>

  <section id="s04">
    <div class="sec-head"><span class="sec-no">04</span><h2>四个常见错误</h2></div>
    <div class="mis-grid">
      <div class="mis"><div class="mis__wrong">错误 01</div><h3>移项不变号</h3><p>2x − 3 &lt; 5 把 −3 移到右边，要写成 2x &lt; 5 + 3，不是 5 − 3。</p></div>
      <div class="mis"><div class="mis__wrong">错误 02</div><h3>最后一步忘变号</h3><p>−2x &lt; 6 两边除以 −2，得 x &gt; −3；漏掉变号就全反了。</p></div>
      <div class="mis"><div class="mis__wrong">错误 03</div><h3>整数解多数或漏数</h3><p>−1 ≤ x &lt; 3 的整数解是 −1、0、1、2；−1 算，3 不算。</p></div>
      <div class="mis"><div class="mis__wrong">错误 04</div><h3>把「最多」翻成 ≥</h3><p>「最多 300 元」是花掉的钱不超过 300，应写 ≤ 300，不是 ≥ 300。</p></div>
    </div>
  </section>

  <section id="s05">
    <div class="sec-head"><span class="sec-no">05</span><h2>小结与中考连接</h2></div>
    <div class="conclusion">
      三句话：<b>解不等式是换写法，解集始终是同一段</b>；<b>端点决定整数解，−1 算、3 不算</b>；<b>先翻中文再解：至少 ≥，最多/不超过 ≤</b>。
      <p class="transfer"><b>最容易丢分：</b>移项不变号；最后一步漏变号；整数解多数一个；「最多」翻成 ≥。</p>
      <div class="exam">
        <b>长春真题回看：</b>2022 年第 3 题（3 分）解 x + 2 &gt; 3；2023 年第 10 题（3 分）解 3x − 12 ≥ 0；2022 年第 15 题「获利不少于 2000 元，单价至少多少」、2024 年第 21 题「速度不得超过 120 km/h」都是本节应用。<br>
        <b>教材复习题原型：</b>解一元一次不等式；求整数解；由「至少/最多」列不等式并作答。
      </div>
    </div>
  </section>

  <section id="quizSec">
    <div class="sec-head"><span class="sec-no">06</span><h2>当堂检测：5 题</h2></div>
    <p class="sec-sub">选中即判对错，下面有解析。做完可重做；不计入任何记录。</p>
    <div class="quiz" id="quiz">
      <div class="q">
        <p class="q__stem">1. 不等式 2x − 3 &lt; 5 的解集是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="1">A. x &lt; 4</button>
          <button type="button" data-ok="0">B. x &gt; 4</button>
          <button type="button" data-ok="0">C. x &lt; 1</button>
          <button type="button" data-ok="0">D. x &gt; 1</button>
        </div>
        <div class="q__fb"><b>解析：</b>移项得 2x &lt; 5 + 3，即 2x &lt; 8；两边除以 2，x &lt; 4。</div>
      </div>
      <div class="q">
        <p class="q__stem">2. 不等式 −2x + 1 &lt; 7 的解集是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. x &lt; −3</button>
          <button type="button" data-ok="1">B. x &gt; −3</button>
          <button type="button" data-ok="0">C. x &lt; 3</button>
          <button type="button" data-ok="0">D. x &gt; 3</button>
        </div>
        <div class="q__fb"><b>解析：</b>两边减 1 得 −2x &lt; 6；两边除以 −2，变号得 x &gt; −3。</div>
      </div>
      <div class="q">
        <p class="q__stem">3. 不等式 x ≥ −2 的最小整数解是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. −3</button>
          <button type="button" data-ok="1">B. −2</button>
          <button type="button" data-ok="0">C. −1</button>
          <button type="button" data-ok="0">D. 0</button>
        </div>
        <div class="q__fb"><b>解析：</b>x ≥ −2 包含 −2，所以最小的整数解就是 −2；−3 不在解集里。</div>
      </div>
      <div class="q">
        <p class="q__stem">4. 「购买费用不超过 300 元」用不等式表示，正确的是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="1">A. 费用 ≤ 300</button>
          <button type="button" data-ok="0">B. 费用 ≥ 300</button>
          <button type="button" data-ok="0">C. 费用 &lt; 300</button>
          <button type="button" data-ok="0">D. 费用 &gt; 300</button>
        </div>
        <div class="q__fb"><b>解析：</b>「不超过」就是「小于或等于」，写成 ≤ 300；等于 300 也算不超过。</div>
      </div>
      <div class="q">
        <p class="q__stem">5. 每本笔记本 5 元，买 x 本，总价不超过 40 元，则（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="1">A. 5x ≤ 40，x ≤ 8</button>
          <button type="button" data-ok="0">B. 5x ≥ 40，x ≥ 8</button>
          <button type="button" data-ok="0">C. 5x &lt; 40，x &lt; 8</button>
          <button type="button" data-ok="0">D. 5x &gt; 40，x &gt; 8</button>
        </div>
        <div class="q__fb"><b>解析：</b>总价是 5x，「不超过 40」即 5x ≤ 40，两边除以 5 得 x ≤ 8。最多买 8 本。</div>
      </div>
    </div>
    <div class="quiz__bar">
      <span id="quizStat">已答 0 / 5 · 答对 0</span>
      <button class="btn" type="button" id="quizReset">重做</button>
    </div>
  </section>
"""

TEACHER = r"""
  <h2>教师模式 · 11.2 一元一次不等式</h2>
  <p>2024 人教版七下第十一章 11.2（p138–144），教材 3 课时。核对日期 2026-12-01。</p>

  <h3>本节目标</h3>
  <p>会按五步解一元一次不等式；理解每一步是同解变形、解集不变；会在数轴上取整数解；会把「至少/最多/不超过」翻译成不等号并回到实际作答。</p>

  <h3>3 分钟开场（可直接念）</h3>
  <p>「2x − 3 &lt; 5，我们一步一步解。每写一步，不等式的样子都变了，但它包含的那些数变了吗？没有。就像同一个房间换了个门牌号。今天每走一步，都盯一眼数轴：那段带子不能动。」</p>

  <h3>5 个追问</h3>
  <ol>
    <li>「第一步两边加 3，为什么？」期望：把 −3 消掉，移项。</li>
    <li>「解集变了吗？」期望：没变，还是 x &lt; 4。</li>
    <li>「−2x &lt; 6 除以 −2 时，哪里变了？」期望：不等号方向变了，解集没变。</li>
    <li>「−1 ≤ x &lt; 3 里，−1 算吗？3 算吗？」期望：−1 算，3 不算。</li>
    <li>「最多 300 元，为什么是 ≤ 不是 ≥？」期望：花掉的钱不能超过 300。</li>
  </ol>

  <h3>3 个预设场景</h3>
  <div class="preset-row">
    <button class="tool-btn" type="button" data-preset="stepA" data-target="s01" data-note="例 A：两步，带子始终在 x < 4。">正系数</button>
    <button class="tool-btn" type="button" data-preset="stepB" data-target="s01" data-note="例 B：除以 −2，不等号翻、带子不动。">负系数</button>
    <button class="tool-btn" type="button" data-preset="word" data-target="s03" data-note="最多：≤；35 本刚好，36 本超支。">最多翻译</button>
  </div>
  <p id="presetNote">正系数：带子不动；负系数：符号翻、带子不动；最多翻译：≤ 300。</p>

  <h3>常见学生反应</h3>
  <ol>
    <li>「每步都写不等式，太麻烦。」→ 屏 1 的带子说明：写的是过程，解集只有一个。</li>
    <li>「−1 ≤ x &lt; 3，整数解是 0、1、2 吧？」→ 让他在屏 2 点 −1，两行检验都成立。</li>
    <li>「最多 300，不是至少花 300 吗？」→ 用 35 本与 36 本各算一次总价。</li>
  </ol>

  <h3>与板书、题单的衔接</h3>
  <p>板书五步：去分母 → 去括号 → 移项 → 合并 → 系数化为 1；最后一步旁标「除负变号」。应用题板书三行：设 → 翻（≥/≤）→ 解并作答。题单 6 题：解不等式、求整数解、列式、改错、检验、实际应用。</p>

  <h3>课后 1 题</h3>
  <p>解 3(x − 1) ≤ 2x + 4，并写出最大整数解。答：3x − 3 ≤ 2x + 4，x ≤ 7，最大整数解 7。</p>

  <h3>长春落点</h3>
  <p>2022 年第 3 题、2023 年第 10 题直接考解集；2022 年第 15 题考「不少于 → 至少」；2024 年第 21 题考「不超过 120 km/h」。本节覆盖这三种形态。</p>

  <h3>离线使用</h3>
  <p>本页单文件，无网络请求；手机竖屏可用，投影模式在右上角，按 T 开教师模式。</p>
"""

SCRIPT = r"""
(function () {
  "use strict";
  var $ = C6.$, fmt = C6.fmt;

  /* ---------- 01 解集不变 ---------- */
  var inv = $("invStage");
  if (inv) {
    var x0 = 30, unit = 52, min = -6, max = 6, y = 110;
    function IX(v) { return x0 + (v - min) * unit; }
    C6.svg("line", { x1: 20, y1: y, x2: 660, y2: y, stroke: "#a3541f", "stroke-width": 2 }, inv);
    C6.svg("polygon", { points: "666,110 654,105 654,115", fill: "#a3541f" }, inv);
    var ig = C6.svg("g", {}, inv);
    for (var v = min; v <= max; v++) {
      C6.svg("line", { x1: IX(v), y1: y - 5, x2: IX(v), y2: y + 5, stroke: "#c9b892", "stroke-width": 1.3 }, ig);
      if (v % 2 === 0) C6.svg("text", { x: IX(v), y: y + 23, "font-size": 11.5, fill: "#96886f", "text-anchor": "middle" }, ig).textContent = fmt(v);
    }
    var iband = C6.svg("rect", { x: 0, y: 98, width: 0, height: 24, rx: 6, fill: "rgba(163,84,31,.16)", opacity: 0 }, inv);
    var iline = C6.svg("line", { x1: 0, y1: y, x2: 0, y2: y, stroke: "#a3541f", "stroke-width": 4, "stroke-linecap": "round", opacity: 0 }, inv);
    var idot = C6.svg("circle", { cx: 0, cy: y, r: 7, fill: "#fffdf8", stroke: "#a3541f", "stroke-width": 2.5, opacity: 0 }, inv);
    var iarrow = C6.svg("polygon", { points: "", fill: "#a3541f", opacity: 0 }, inv);

    var ex = "A", step = 0;
    var DATA = {
      A: {
        init: "2x − 3 &lt; 5",
        steps: [
          { eq: "2x &lt; 8", op: "两边加 3（移项）：2x &lt; 5 + 3" },
          { eq: "x &lt; 4", op: "两边除以 2：x &lt; 8 ÷ 2" }
        ],
        side: "left", edge: 4, arrowR: false
      },
      B: {
        init: "−2x + 1 &lt; 7",
        steps: [
          { eq: "−2x &lt; 6", op: "两边减 1：−2x &lt; 7 − 1" },
          { eq: "x &gt; −3", op: "两边除以 −2，变号：x &gt; 6 ÷ (−2)" }
        ],
        side: "right", edge: -3, arrowR: true
      }
    };
    function drawInv(d) {
      var ex0 = IX(d.edge), right = d.side === "right";
      iband.setAttribute("opacity", 1);
      iline.setAttribute("opacity", 1);
      idot.setAttribute("opacity", 1);
      iarrow.setAttribute("opacity", 1);
      idot.setAttribute("cx", ex0);
      if (right) {
        iband.setAttribute("x", ex0);
        iband.setAttribute("width", IX(max) + 14 - ex0);
        iline.setAttribute("x1", ex0);
        iline.setAttribute("x2", IX(max) + 6);
        iarrow.setAttribute("points", (IX(max) + 22) + ",110 " + (IX(max) + 8) + ",104 " + (IX(max) + 8) + ",116");
      } else {
        iband.setAttribute("x", 18);
        iband.setAttribute("width", ex0 - 18);
        iline.setAttribute("x1", ex0);
        iline.setAttribute("x2", 26);
        iarrow.setAttribute("points", "12,110 28,104 28,116");
      }
    }
    function renderInv() {
      var d = DATA[ex];
      $("stepEq").innerHTML = step === 0 ? d.init : d.steps[step - 1].eq;
      var html = "";
      for (var i = 0; i < step; i++) {
        html += "<span class='" + (i === step - 1 ? "is-key" : "") + "'>" + (i + 1) + ". " + d.steps[i].op + "，得 <b>" + d.steps[i].eq + "</b>（解集没变）</span>";
      }
      $("invSteps").innerHTML = html;
      if (step === 0) {
        iband.setAttribute("opacity", 0); iline.setAttribute("opacity", 0); idot.setAttribute("opacity", 0); iarrow.setAttribute("opacity", 0);
        $("invReadout").innerHTML = "从 " + d.init + " 开始<small>按「下一步」，每一步都看一眼：不等式的写法变了，数轴上的解集不能变。</small>";
      } else {
        drawInv(d);
        $("invReadout").innerHTML = (step === 2 ? "解完了：" + d.steps[1].eq : "写法变了，解集还是同一段") +
          "<small>" + (ex === "B" && step === 2 ? "这一次不等号翻了面（&lt; 变 &gt;），但带子仍在 −3 的右边——翻的是写法，不是解集。" : "带子的位置从头到尾没动；解不等式就是换写法，换到 x 单独留在一边。") + "</small>";
      }
      $("invNext").textContent = step >= 2 ? "已解完" : "下一步";
      $("invNext").disabled = step >= 2;
    }
    $("invNext").addEventListener("click", function () {
      if (step < 2) { step += 1; renderInv(); }
    });
    $("invReset").addEventListener("click", function () { step = 0; renderInv(); });
    $("exChips").querySelectorAll(".chip").forEach(function (c) {
      c.addEventListener("click", function () {
        $("exChips").querySelectorAll(".chip").forEach(function (x) { x.classList.toggle("is-on", x === c); });
        ex = c.getAttribute("data-ex");
        step = 0;
        renderInv();
      });
    });
    renderInv();
  }

  /* ---------- 02 整数解 ---------- */
  var ints = $("intStage");
  if (ints) {
    var jx0 = 40, ju = 75, jmin = -3, jmax = 5, jy = 120;
    function JX(v) { return jx0 + (v - jmin) * ju; }
    C6.svg("rect", { x: JX(-1), y: jy - 12, width: JX(3) - JX(-1), height: 24, rx: 6, fill: "rgba(163,84,31,.12)" }, ints);
    C6.svg("line", { x1: JX(-1), y1: jy, x2: JX(3), y2: jy, stroke: "#a3541f", "stroke-width": 4, "stroke-linecap": "round" }, ints);
    C6.svg("line", { x1: 20, y1: jy, x2: 660, y2: jy, stroke: "#a3541f", "stroke-width": 2 }, ints);
    var jg = C6.svg("g", {}, ints);
    for (var w = jmin; w <= jmax; w++) {
      C6.svg("line", { x1: JX(w), y1: jy - 5, x2: JX(w), y2: jy + 5, stroke: "#c9b892", "stroke-width": 1.4 }, jg);
      C6.svg("text", { x: JX(w), y: jy + 24, "font-size": 12, fill: "#96886f", "text-anchor": "middle" }, jg).textContent = fmt(w);
    }
    C6.svg("circle", { cx: JX(-1), cy: jy, r: 7, fill: "#a3541f", stroke: "#a3541f", "stroke-width": 2 }, ints);
    C6.svg("circle", { cx: JX(3), cy: jy, r: 7, fill: "#fffdf8", stroke: "#a3541f", "stroke-width": 2.5 }, ints);
    var found = [];
    var dots = {};
    for (var q = -2; q <= 4; q++) {
      (function (val) {
        var gg = C6.svg("g", { cursor: "pointer" }, ints);
        C6.svg("line", { x1: JX(val), y1: jy - 28, x2: JX(val), y2: jy - 8, stroke: "#e0d5be", "stroke-width": 1 }, gg);
        C6.svg("circle", { cx: JX(val), cy: jy - 42, r: 15, fill: "transparent" }, gg);
        var c = C6.svg("circle", { cx: JX(val), cy: jy - 42, r: 6, fill: "#fffdf8", stroke: "#96886f", "stroke-width": 2 }, gg);
        var t = C6.svg("text", { x: JX(val), y: jy - 36, "font-size": 0, fill: "#fff" }, gg);
        dots[val] = { c: c, g: gg };
        gg.addEventListener("pointerdown", function (ev) {
          var ok1 = val >= -1, ok2 = val < 3, ok = ok1 && ok2;
          if (ok && found.indexOf(val) < 0) found.push(val);
          if (ok) {
            c.setAttribute("fill", "#a3541f");
            c.setAttribute("stroke", "#a3541f");
          } else {
            c.setAttribute("fill", "#f1e9d8");
            c.setAttribute("stroke", "#96886f");
          }
          var list = found.slice().sort(function (a, b) { return a - b; }).join("、");
          $("intReadout").innerHTML = "x = " + fmt(val) + "：x ≥ −1 " + (ok1 ? "成立" : "不成立") + "，x &lt; 3 " + (ok2 ? "成立" : "不成立") +
            "<small>" + (ok ? "两个条件都成立，它是解集里的整数。已找到 " + found.length + " 个： " + list + "。" : "至少有一个条件不成立，它不在解集里。") + "</small>";
          if (found.length === 4) {
            $("intReadout").innerHTML = "整数解：−1、0、1、2，共 4 个" +
              "<small>−1 处是实心点，算；3 处是空心圈，不算。端点的空心/实心，直接决定整数解多一个还是少一个。</small>";
          }
          ev.preventDefault();
        });
      })(q);
    }
    $("intReset").addEventListener("click", function () {
      found = [];
      Object.keys(dots).forEach(function (k) {
        dots[k].c.setAttribute("fill", "#fffdf8");
        dots[k].c.setAttribute("stroke", "#96886f");
      });
      $("intReadout").innerHTML = "还没有点<small>每个数要同时满足 x ≥ −1 与 x &lt; 3。</small>";
    });
  }

  /* ---------- 03 至少/最多翻译 ---------- */
  var relBox = $("relBox");
  if (relBox) {
    relBox.querySelectorAll("button").forEach(function (b) {
      b.addEventListener("click", function () {
        var k = b.getAttribute("data-k");
        relBox.querySelectorAll("button").forEach(function (x) { x.classList.remove("is-on", "is-ok", "is-bad"); });
        if (k === "le") {
          b.classList.add("is-ok");
          $("relReadout").innerHTML = "8x + 20 ≤ 300，解得 x ≤ 35" +
            "<small>「最多」=「不超过」= ≤。x = 35 时总价 8×35 + 20 = 300 元，刚好；x = 36 时 8×36 + 20 = 308 元，超了 8 元，不行。所以最多买 35 本。</small>";
        } else {
          b.classList.add("is-on");
          var map = {
            ge: "≥ 300 表示「至少花 300 元」，与「最多」相反。",
            lt: "&lt; 300 表示「严格少于 300」，会把刚好花 300 元的 35 本排除掉。",
            gt: "&gt; 300 表示「超过 300 元」，直接超支。"
          };
          $("relReadout").innerHTML = "再想想：8x + 20 " + b.textContent.replace("8x + 20 ", "") +
            "<small>" + (map[k] || "") + "「最多」是花掉的钱不能超过 300，应写 ≤ 300。</small>";
        }
      });
    });
  }
})();
"""
