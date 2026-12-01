# -*- coding: utf-8 -*-
"""11.1.2 不等式的性质（2 屏：用具体的数撞反例 / 最后一步除以负数）"""

TITLE = "不等式的性质"
SUBTITLE = "两边乘或除以负数，不等号必须反过来——先用具体的数撞一次，再记这条规则。"

GOAL = "本节做两件事：从 3 < 5 出发，自己选乘数、自己算两边、自己判断谁大，撞到「乘 −2 后 −6 > −10」这个反例；再解 −2x > 6，先决定要不要变号，再用数轴上的 −4、−2、0 验证。对应课本 p131 的性质 1、2、3。"

SECTIONS = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>用具体的数撞反例</h2></div>
    <p class="sec-sub">从 3 &lt; 5 出发，选一个乘数；两边同时算，再自己说哪边大。</p>
    <div class="card">
      <div class="signbox">
        <span class="num" id="lNum">3</span>
        <span class="rel" id="relSign">&lt;</span>
        <span class="num" id="rNum">5</span>
      </div>
      <div class="chips" id="mulChips">
        <button class="chip" type="button" data-c="2">两边 × 2</button>
        <button class="chip" type="button" data-c="3">两边 × 3</button>
        <button class="chip" type="button" data-c="-1">两边 × (−1)</button>
        <button class="chip" type="button" data-c="-2">两边 × (−2)</button>
        <button class="chip" type="button" data-c="0.5">两边 ÷ 2</button>
        <button class="chip" type="button" data-c="-0.5">两边 ÷ (−2)</button>
      </div>
      <div class="opt2 is-hidden" id="whoBox">
        <button type="button" id="whoL">左边大</button>
        <button type="button" id="whoR">右边大</button>
      </div>
      <div class="readout" id="mulReadout">先选一个乘数<small>3 与 5 同时变，看看不等号要不要跟着变。</small></div>
      <table class="log" id="mulLog">
        <thead><tr><th>操作</th><th>左边</th><th>右边</th><th>关系</th><th>变号？</th></tr></thead>
        <tbody></tbody>
      </table>
      <div class="side-note is-hidden" id="ruleNote"><b>撞出来的规则：</b>不等式两边乘（或除以）同一个<b>负数</b>，不等号的方向<b>改变</b>；乘（或除以）同一个<b>正数</b>，方向不变。</div>
      <p class="note"><b>课本 p131：</b>性质 2——不等式两边乘（或除以）同一个正数，不等号的方向不变；性质 3——不等式两边乘（或除以）同一个负数，不等号的方向改变。</p>
    </div>
  </section>

  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>解不等式，最后一步除以负数</h2></div>
    <p class="sec-sub">先选「变号」还是「不变号」，再在数轴上拖游标，用 −4、−2、0 验证。</p>
    <div class="card">
      <div class="signbox">
        <span class="num">−2x</span>
        <span class="rel">&gt;</span>
        <span class="num">6</span>
      </div>
      <div class="opt2" id="flipBox">
        <button type="button" id="flipYes">两边除以 −2，变号 → x &lt; −3</button>
        <button type="button" id="flipNo">两边除以 −2，不变号 → x &gt; −3</button>
      </div>
      <div class="numstage"><svg id="flipStage" viewBox="0 0 680 200" role="img" aria-label="解负系数不等式后的解集与检验"></svg></div>
      <div class="readout" id="flipReadout">还没有选<small>先想：除以 −2 以后，x = −4 还应不应该留在解集里？</small></div>
      <div class="stepbtns"><button class="btn" type="button" id="flipReset">重来</button></div>
      <p class="note"><b>课本 p132–134：</b>解不等式时，系数化为 1 若两边除以负数，不等号方向必须改变。检验的标准只有一个：解集里的每个数都要让原不等式成立。</p>
    </div>
  </section>

  <section id="s03">
    <div class="sec-head"><span class="sec-no">03</span><h2>四个常见错误</h2></div>
    <div class="mis-grid">
      <div class="mis"><div class="mis__wrong">错误 01</div><h3>乘负数不变号</h3><p>3 &lt; 5 两边乘 −2，写成 −6 &lt; −10。可 −6 明明比 −10 大，这句话是错的。</p></div>
      <div class="mis"><div class="mis__wrong">错误 02</div><h3>只对一边乘除</h3><p>−2x &gt; 6 只把左边除以 −2，右边仍是 6，得 x &gt; 6，完全变了样。两边要同时做。</p></div>
      <div class="mis"><div class="mis__wrong">错误 03</div><h3>把「变号」当成改数字</h3><p>变的是<b>不等号的方向</b>（&lt; 变 &gt;），不是把 −3 改成 3。</p></div>
      <div class="mis"><div class="mis__wrong">错误 04</div><h3>不检验</h3><p>解完随手写 x &lt; −3，却不知道 −4 在不在里面。代一个数回去，错法立刻露馅。</p></div>
    </div>
  </section>

  <section id="s04">
    <div class="sec-head"><span class="sec-no">04</span><h2>小结与中考连接</h2></div>
    <div class="conclusion">
      三句话：<b>两边加或减同一个数，方向不变</b>；<b>两边乘或除以同一个正数，方向不变</b>；<b>两边乘或除以同一个负数，方向改变</b>。
      <p class="transfer"><b>最容易丢分：</b>乘负数不变号；只对一边做；把变号当成改数字；解完不检验。</p>
      <div class="exam">
        <b>长春真题回看：</b>2024 年第 5 题（3 分）用「两人身高与台阶」考「a &gt; b，则 a + c &gt; b + c」；2022 年第 4 题在数轴上判断 b − 1 &lt; 0；2021、2024、2025 的含参数范围题，最后都要在系数化为 1 时正确处理不等号方向。<br>
        <b>教材复习题原型：</b>由 a &lt; b 判断变形后的大小；由 −3x &gt; 6 求解集；说明每一步用了哪条性质。
      </div>
    </div>
  </section>

  <section id="quizSec">
    <div class="sec-head"><span class="sec-no">05</span><h2>当堂检测：5 题</h2></div>
    <p class="sec-sub">选中即判对错，下面有解析。做完可重做；不计入任何记录。</p>
    <div class="quiz" id="quiz">
      <div class="q">
        <p class="q__stem">1. 若 a &lt; b，则 a − 3 与 b − 3 的大小关系是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="1">A. a − 3 &lt; b − 3</button>
          <button type="button" data-ok="0">B. a − 3 &gt; b − 3</button>
          <button type="button" data-ok="0">C. a − 3 = b − 3</button>
          <button type="button" data-ok="0">D. 无法确定</button>
        </div>
        <div class="q__fb"><b>解析：</b>两边同时减 3，不等号方向不变，仍是 a − 3 &lt; b − 3。这是性质 1。</div>
      </div>
      <div class="q">
        <p class="q__stem">2. 若 a &gt; b，则 −2a 与 −2b 的大小关系是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. −2a &gt; −2b</button>
          <button type="button" data-ok="1">B. −2a &lt; −2b</button>
          <button type="button" data-ok="0">C. −2a = −2b</button>
          <button type="button" data-ok="0">D. 无法确定</button>
        </div>
        <div class="q__fb"><b>解析：</b>两边同乘 −2，乘的是负数，不等号方向改变：a &gt; b 变成 −2a &lt; −2b。可代 a = 3、b = 2 验证：−6 &lt; −4。</div>
      </div>
      <div class="q">
        <p class="q__stem">3. 由 −3x &gt; 6，解得（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. x &gt; −2</button>
          <button type="button" data-ok="1">B. x &lt; −2</button>
          <button type="button" data-ok="0">C. x &gt; 2</button>
          <button type="button" data-ok="0">D. x &lt; 2</button>
        </div>
        <div class="q__fb"><b>解析：</b>两边除以 −3，不等号方向改变：x &lt; 6 ÷ (−3)，即 x &lt; −2。代 x = −3 验证：−3×(−3) = 9 &gt; 6，成立。</div>
      </div>
      <div class="q">
        <p class="q__stem">4. 若 a &lt; b，则下列一定成立的是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="1">A. a − 2 &lt; b − 2</button>
          <button type="button" data-ok="0">B. −a &lt; −b</button>
          <button type="button" data-ok="0">C. 2a &gt; 2b</button>
          <button type="button" data-ok="0">D. a ÷ (−2) &lt; b ÷ (−2)</button>
        </div>
        <div class="q__fb"><b>解析：</b>两边减 2，方向不变，A 成立。B、D 乘除的是负数，方向应改变；C 乘的是正数，方向不变，应得 2a &lt; 2b。</div>
      </div>
      <div class="q">
        <p class="q__stem">5. 不等式两边都乘 −1，不等号的方向（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 不变</button>
          <button type="button" data-ok="1">B. 改变</button>
          <button type="button" data-ok="0">C. 有时变，有时不变</button>
          <button type="button" data-ok="0">D. 与不等号左边的数有关</button>
        </div>
        <div class="q__fb"><b>解析：</b>−1 是负数，乘负数必须改变方向，没有例外。如 2 &lt; 3，两边乘 −1 得 −2 &gt; −3。</div>
      </div>
    </div>
    <div class="quiz__bar">
      <span id="quizStat">已答 0 / 5 · 答对 0</span>
      <button class="btn" type="button" id="quizReset">重做</button>
    </div>
  </section>
"""

TEACHER = r"""
  <h2>教师模式 · 11.1.2 不等式的性质</h2>
  <p>2024 人教版七下第十一章 11.1.2（p130–135），教材 2 课时。核对日期 2026-12-01。</p>

  <h3>本节目标</h3>
  <p>说出三条性质；对「乘除负数变号」能给出一个具体数的反例，而不是只背结论；解负系数不等式时会检验。</p>

  <h3>3 分钟开场（可直接念）</h3>
  <p>「3 小于 5，这没问题。现在两边都乘 −2：左边 −6，右边 −10。−6 和 −10，谁大？−6 大。可如果不等号不变，就要写成 −6 小于 −10，这句话对吗？不对。所以乘负数时，不等号非翻不可。今天先不记规则，先用数把它撞出来。」</p>

  <h3>5 个追问</h3>
  <ol>
    <li>「两边乘 2，不等号变吗？」期望：不变，6 &lt; 10。</li>
    <li>「两边乘 −2 呢？」期望：变，−6 &gt; −10。</li>
    <li>「为什么 −6 比 −10 大？」期望：在数轴上 −6 在 −10 右边。</li>
    <li>「−2x &gt; 6，x = 0 行吗？」期望：不行，0 &gt; 6 不成立。</li>
    <li>「那 x 应该在哪边？」期望：小于 −3 的那边；代 −4 得 8 &gt; 6。</li>
  </ol>

  <h3>3 个预设场景</h3>
  <div class="preset-row">
    <button class="tool-btn" type="button" data-preset="pos" data-target="s01" data-note="先试 ×2：6 < 10，方向不变。">乘正数</button>
    <button class="tool-btn" type="button" data-preset="neg" data-target="s01" data-note="再试 ×(−2)：−6 > −10，方向改变。">乘负数</button>
    <button class="tool-btn" type="button" data-preset="flip" data-target="s02" data-note="解 −2x > 6：变号后拖到 −4 验证。">最后一步</button>
  </div>
  <p id="presetNote">乘正数：方向不变；乘负数：方向改变；最后一步：变号后用 −4 验证。</p>

  <h3>常见学生反应</h3>
  <ol>
    <li>「−6 比 −10 小吧？」→ 让他在数轴上找 −6 与 −10，右为大。</li>
    <li>「口诀我记住了，就是老忘。」→ 回到屏 1 的试验记录，让他自己再算一次。</li>
    <li>「不变号也能解出个数啊。」→ 屏 2 选「不变号」，拖到 0，0 &gt; 6 不成立。</li>
  </ol>

  <h3>与板书、题单的衔接</h3>
  <p>板书三行：加/减同数 → 不变；乘/除正数 → 不变；乘/除负数 → 改变。每题旁边写「用了哪条」。题单 6 题：判变形、解负系数不等式、填不等号、检验、说明理由、改错。</p>

  <h3>课后 1 题</h3>
  <p>由 −4x ≤ 12 求解集。答：两边除以 −4，变号，x ≥ −3。代 x = −3 得 12 ≤ 12，成立。</p>

  <h3>长春落点</h3>
  <p>2024 年第 5 题直接考性质 1 的辨析；2022 年第 4 题在数轴上判断不等关系；含参数范围题最后一步都落在「系数化为 1 时是否变号」。</p>

  <h3>离线使用</h3>
  <p>本页单文件，无网络请求；手机竖屏可用，投影模式在右上角，按 T 开教师模式。</p>
"""

SCRIPT = r"""
(function () {
  "use strict";
  var $ = C6.$, fmt = C6.fmt;

  /* ---------- 01 撞反例 ---------- */
  var chips = $("mulChips");
  if (chips) {
    var lNum = $("lNum"), rNum = $("rNum"), rel = $("relSign");
    var whoBox = $("whoBox"), logBody = $("mulLog").querySelector("tbody");
    var cur = null;

    function opText(c) {
      if (c === 0.5) return "两边同时除以 2";
      if (c === -0.5) return "两边同时除以 (−2)";
      return "两边同时乘 " + fmt(c);
    }
    function showValues(c) {
      cur = c;
      lNum.textContent = fmt(3 * c);
      rNum.textContent = fmt(5 * c);
      rel.textContent = "<";
      rel.classList.remove("is-flip");
      whoBox.classList.remove("is-hidden");
      $("mulReadout").innerHTML = opText(c) + "：左边 " + fmt(3 * c) + "，右边 " + fmt(5 * c) +
        "<small>先别管符号，自己比一比：这两个数，哪边大？</small>";
    }
    chips.querySelectorAll(".chip").forEach(function (b) {
      b.addEventListener("click", function () {
        chips.querySelectorAll(".chip").forEach(function (x) { x.classList.toggle("is-on", x === b); });
        showValues(parseFloat(b.getAttribute("data-c")));
      });
    });

    function answer(choice) {
      if (cur === null) return;
      var l = 3 * cur, r = 5 * cur, leftBig = l > r, flip = leftBig;
      rel.classList.toggle("is-flip", flip);
      var tr = document.createElement("tr");
      var opText2 = cur === 0.5 ? "÷ 2" : (cur === -0.5 ? "÷ (−2)" : "× " + (cur < 0 ? "(" + fmt(cur) + ")" : fmt(cur)));
      tr.innerHTML = "<td>" + opText2 + "</td><td>" + fmt(l) + "</td><td>" + fmt(r) + "</td><td class='" + (flip ? "on" : "") + "'>" + (l > r ? "&gt;" : (l < r ? "&lt;" : "=")) + "</td><td class='" + (flip ? "on" : "no") + "'>" + (flip ? "变" : "不变") + "</td>";
      logBody.appendChild(tr);
      whoBox.classList.add("is-hidden");
      if (cur < 0) $("ruleNote").classList.remove("is-hidden");
      var said = choice === "L" ? "左边" : "右边";
      $("mulReadout").innerHTML = "两边乘 " + fmt(cur) + "：左边 " + fmt(l) + "，右边 " + fmt(r) + "；<b>" + (l > r ? "左边大" : "右边大") + "</b>" +
        "<small>你刚才选的是「" + said + "大」。写成不等式是 " + fmt(l) + (l > r ? " &gt; " : " &lt; ") + fmt(r) +
        (cur < 0 ? "；乘负数后，不等号方向确实反了。若还写 " + fmt(l) + " &lt; " + fmt(r) + "，就是错的。" : "；乘正数，方向不变。") + "</small>";
    }
    $("whoL").addEventListener("click", function () { answer("L"); });
    $("whoR").addEventListener("click", function () { answer("R"); });
  }

  /* ---------- 02 最后一步除以负数 ---------- */
  var fs = $("flipStage");
  if (fs) {
    var x0 = 60, unit = 72, min = -6, max = 2, y = 110;
    function X(v) { return x0 + (v - min) * unit; }
    C6.svg("line", { x1: 30, y1: y, x2: 650, y2: y, stroke: "#a3541f", "stroke-width": 2 }, fs);
    C6.svg("polygon", { points: "656,110 644,105 644,115", fill: "#a3541f" }, fs);
    var tickG = C6.svg("g", {}, fs);
    for (var v = min; v <= max; v++) {
      C6.svg("line", { x1: X(v), y1: y - 5, x2: X(v), y2: y + 5, stroke: "#c9b892", "stroke-width": 1.5 }, tickG);
      C6.svg("text", { x: X(v), y: y + 24, "font-size": 12, fill: "#96886f", "text-anchor": "middle" }, tickG).textContent = fmt(v);
    }
    var band = C6.svg("rect", { x: 0, y: 98, width: 0, height: 24, rx: 6, fill: "rgba(163,84,31,.16)", opacity: 0 }, fs);
    var bline = C6.svg("line", { x1: 0, y1: y, x2: 0, y2: y, stroke: "#a3541f", "stroke-width": 4, "stroke-linecap": "round", opacity: 0 }, fs);
    var bdot = C6.svg("circle", { cx: X(-3), cy: y, r: 7, fill: "#fffdf8", stroke: "#a3541f", "stroke-width": 2.5, opacity: 0 }, fs);
    var barrow = C6.svg("polygon", { points: "", fill: "#a3541f", opacity: 0 }, fs);
    var marker = C6.svg("circle", { cx: X(-4), cy: y - 30, r: 9, fill: "#a3541f", stroke: "#fffdf8", "stroke-width": 2, cursor: "ew-resize", opacity: 0 }, fs);
    var mLabel = C6.svg("text", { x: X(-4), y: y - 46, "font-size": 13, fill: "#83401a", "text-anchor": "middle", opacity: 0 }, fs);
    var dragging = false, solved = null, testX = -4;

    function drawBand(correct) {
      band.setAttribute("opacity", 1);
      bline.setAttribute("opacity", 1);
      bdot.setAttribute("opacity", 1);
      barrow.setAttribute("opacity", 1);
      if (correct) {
        band.setAttribute("x", 20);
        band.setAttribute("width", X(-3) - 20);
        bline.setAttribute("x1", X(-3));
        bline.setAttribute("x2", 28);
        barrow.setAttribute("points", "14,110 30,104 30,116");
      } else {
        band.setAttribute("x", X(-3));
        band.setAttribute("width", X(max) + 16 - X(-3));
        bline.setAttribute("x1", X(-3));
        bline.setAttribute("x2", X(max) + 8);
        barrow.setAttribute("points", (X(max) + 24) + ",110 " + (X(max) + 10) + ",104 " + (X(max) + 10) + ",116");
      }
      bdot.setAttribute("cx", X(-3));
    }
    function testUpd() {
      var val = -2 * testX, ok = val > 6;
      marker.setAttribute("cx", X(testX));
      mLabel.setAttribute("x", X(testX));
      mLabel.textContent = "x = " + fmt(testX);
      $("flipReadout").innerHTML = "检验 x = " + fmt(testX) + "：−2 × (" + fmt(testX) + ") = " + fmt(val) + "，" + fmt(val) + (ok ? " &gt; " : " &lt; ") + "6，" + (ok ? "原不等式<b>成立</b>" : "原不等式<b>不成立</b>") +
        "<small>" + (solved === "yes" ? "解集是 x &lt; −3：−4 在里面，−2 和 0 都在外面，与检验一致。" : "解集若写成 x &gt; −3，就会把 0 也包进去，可 0 让原式不成立——所以不变号是错的。") + "</small>";
    }
    function pickFlips(correct) {
      solved = correct ? "yes" : "no";
      testX = correct ? -4 : 0;
      drawBand(correct);
      marker.setAttribute("opacity", 1);
      mLabel.setAttribute("opacity", 1);
      $("flipYes").classList.toggle("is-on", correct);
      $("flipNo").classList.toggle("is-on", !correct);
      testUpd();
    }
    $("flipYes").addEventListener("click", function () { pickFlips(true); });
    $("flipNo").addEventListener("click", function () { pickFlips(false); });
    fs.addEventListener("pointerdown", function (ev) {
      if (solved === null) return;
      dragging = true;
      var p = C6.pt(fs, ev);
      testX = C6.clamp(Math.round((p.x - x0) / unit) + min, -5, 1);
      testUpd();
      ev.preventDefault();
      if (fs.setPointerCapture) fs.setPointerCapture(ev.pointerId);
    });
    fs.addEventListener("pointermove", function (ev) {
      if (!dragging) return;
      var p = C6.pt(fs, ev);
      testX = C6.clamp(Math.round((p.x - x0) / unit) + min, -5, 1);
      testUpd();
    });
    fs.addEventListener("pointerup", function () { dragging = false; });
    fs.addEventListener("pointercancel", function () { dragging = false; });
    $("flipReset").addEventListener("click", function () {
      solved = null;
      testX = -4;
      band.setAttribute("opacity", 0); bline.setAttribute("opacity", 0); bdot.setAttribute("opacity", 0); barrow.setAttribute("opacity", 0);
      marker.setAttribute("opacity", 0); mLabel.setAttribute("opacity", 0);
      $("flipYes").classList.remove("is-on"); $("flipNo").classList.remove("is-on");
      $("flipReadout").innerHTML = "还没有选<small>先想：除以 −2 以后，x = −4 还应不应该留在解集里？</small>";
    });
  }
})();
"""
