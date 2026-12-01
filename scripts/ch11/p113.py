# -*- coding: utf-8 -*-
"""11.3 一元一次不等式组（2 屏：拖区间看交集 / 先分别解再取公共部分）"""

TITLE = "一元一次不等式组"
SUBTITLE = "两个解集取公共部分：拖两条区间，看交集自己缩成一段。"

GOAL = "本节做两件事：在数轴上拖两个端点，让 x > a 与 x < b 两条带子叠在一起，看公共部分怎么随拖动变长、变短、消失；再完整解一组 2x − 1 ≥ 3 与 x − 2 < 1，先分别解，再取公共部分，最后数出整数解。对应课本 p145 的定义与 p146 的公共部分。"

SECTIONS = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>拖两条区间，看交集缩成一段</h2></div>
    <p class="sec-sub">拖上面的 a 和下面的 b；第三条带子是公共部分。</p>
    <div class="card">
      <div class="numstage"><svg id="interStage" viewBox="0 0 680 240" role="img" aria-label="两条不等式区间与它们的公共部分"></svg></div>
      <div class="bandkey">
        <span><i style="background:rgba(163,84,31,.22)"></i>x &gt; a</span>
        <span><i style="background:rgba(185,134,60,.24)"></i>x &lt; b</span>
        <span><i style="background:#a3541f"></i>公共部分</span>
      </div>
      <div class="readout" id="interReadout"></div>
      <div class="stepbtns">
        <button class="btn" type="button" id="interReset">回到 a = −1，b = 3</button>
        <button class="btn" type="button" id="interNo">试一组无解的</button>
      </div>
      <p class="note"><b>课本 p145：</b>几个含有同一个未知数的一元一次不等式合起来，组成一个<b>一元一次不等式组</b>。<b>p146：</b>各个不等式的解集的<b>公共部分</b>，叫作这个不等式组的解集。</p>
    </div>
  </section>

  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>先分别解，再取公共部分</h2></div>
    <p class="sec-sub">依次点「解①」「解②」「取公共部分」，看两条带子怎么叠。</p>
    <div class="card">
      <div class="chips" id="sysChips">
        <button class="chip is-on" type="button" data-sys="A">2x − 1 ≥ 3 与 x − 2 &lt; 1</button>
        <button class="chip" type="button" data-sys="B">x &gt; 3 与 x &lt; 1</button>
      </div>
      <div class="numstage"><svg id="sysStage" viewBox="0 0 680 240" role="img" aria-label="不等式组的解集与公共部分"></svg></div>
      <div class="stepbtns">
        <button class="btn" type="button" id="solve1">解 ①</button>
        <button class="btn" type="button" id="solve2">解 ②</button>
        <button class="btn btn--primary" type="button" id="solveBoth">取公共部分</button>
        <button class="btn" type="button" id="sysReset">重来</button>
      </div>
      <div class="readout" id="sysReadout">还没有解<small>先把每个不等式单独解出来，再找公共部分。</small></div>
      <p class="note"><b>课本 p146 例 1 型：</b>先分别解每个不等式，把解集画在同一条数轴上，公共部分就是不等式组的解集；没有公共部分时，不等式组<b>无解</b>。</p>
    </div>
  </section>

  <section id="s03">
    <div class="sec-head"><span class="sec-no">03</span><h2>四个常见错误</h2></div>
    <div class="mis-grid">
      <div class="mis"><div class="mis__wrong">错误 01</div><h3>把「公共」当成「合并」</h3><p>x &gt; 2 与 x &lt; 5 的公共部分是 2 &lt; x &lt; 5，不是「x &gt; 2 或 x &lt; 5」。</p></div>
      <div class="mis"><div class="mis__wrong">错误 02</div><h3>只解一个不等式</h3><p>不等式组的解要同时满足两个不等式，只解其中一个就作答，必然不完整。</p></div>
      <div class="mis"><div class="mis__wrong">错误 03</div><h3>端点归属弄错</h3><p>x ≥ 2 与 x &lt; 3 的公共部分含 2、不含 3；数轴上 2 实心、3 空心。</p></div>
      <div class="mis"><div class="mis__wrong">错误 04</div><h3>无解时硬写一段</h3><p>x &gt; 3 与 x &lt; 1 没有公共部分，应写「无解」，不能写成 1 &lt; x &lt; 3。</p></div>
    </div>
  </section>

  <section id="s04">
    <div class="sec-head"><span class="sec-no">04</span><h2>小结与中考连接</h2></div>
    <div class="conclusion">
      三句话：<b>不等式组的解集 = 各个解集的公共部分</b>；<b>先分别解，再画同一条数轴</b>；<b>没有公共部分就是无解</b>。
      <p class="transfer"><b>最容易丢分：</b>把交集写成并集；只解一个；端点空心实心画反；无解时硬写区间。</p>
      <div class="exam">
        <b>长春真题回看：</b>2021 年第 10 题（3 分）解不等式组后写所有整数解；2025 年第 10 题（3 分）由判别式得到 m &lt; 1，本质仍是解不等式。长春近五年没有单独的大分值不等式组题，但「取公共部分」是含参数范围题的必备动作。<br>
        <b>教材复习题原型：</b>解不等式组；求整数解；判断无解；由解集反求字母范围。
      </div>
    </div>
  </section>

  <section id="quizSec">
    <div class="sec-head"><span class="sec-no">05</span><h2>当堂检测：5 题</h2></div>
    <p class="sec-sub">选中即判对错，下面有解析。做完可重做；不计入任何记录。</p>
    <div class="quiz" id="quiz">
      <div class="q">
        <p class="q__stem">1. 不等式组 x &gt; 2，x &lt; 5 的解集是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="1">A. 2 &lt; x &lt; 5</button>
          <button type="button" data-ok="0">B. x &gt; 2 或 x &lt; 5</button>
          <button type="button" data-ok="0">C. x &gt; 2</button>
          <button type="button" data-ok="0">D. 无解</button>
        </div>
        <div class="q__fb"><b>解析：</b>要同时满足两个不等式，取公共部分：2 &lt; x &lt; 5。</div>
      </div>
      <div class="q">
        <p class="q__stem">2. 不等式组 x &gt; 3，x &lt; 1 的解集是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 1 &lt; x &lt; 3</button>
          <button type="button" data-ok="0">B. x &gt; 3</button>
          <button type="button" data-ok="1">C. 无解</button>
          <button type="button" data-ok="0">D. x &lt; 1</button>
        </div>
        <div class="q__fb"><b>解析：</b>大于 3 的数不可能同时小于 1，两条区间没有公共部分，所以无解。</div>
      </div>
      <div class="q">
        <p class="q__stem">3. 不等式组 x ≥ −1，x &lt; 2 的整数解是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="1">A. −1、0、1</button>
          <button type="button" data-ok="0">B. −1、0、1、2</button>
          <button type="button" data-ok="0">C. 0、1</button>
          <button type="button" data-ok="0">D. −1、1</button>
        </div>
        <div class="q__fb"><b>解析：</b>解集是 −1 ≤ x &lt; 2；−1 含、2 不含，整数解为 −1、0、1。</div>
      </div>
      <div class="q">
        <p class="q__stem">4. 不等式组 x &gt; 2，x &gt; 5 的解集是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. x &gt; 2</button>
          <button type="button" data-ok="1">B. x &gt; 5</button>
          <button type="button" data-ok="0">C. 2 &lt; x &lt; 5</button>
          <button type="button" data-ok="0">D. 无解</button>
        </div>
        <div class="q__fb"><b>解析：</b>要同时大于 2 和大于 5，公共部分是 x &gt; 5；在数轴上两条向右的带子重叠在 5 右边。</div>
      </div>
      <div class="q">
        <p class="q__stem">5. 不等式组 2x − 1 ≥ 3，x − 2 &lt; 1 的解集是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="1">A. 2 ≤ x &lt; 3</button>
          <button type="button" data-ok="0">B. 2 &lt; x ≤ 3</button>
          <button type="button" data-ok="0">C. x ≥ 2</button>
          <button type="button" data-ok="0">D. 无解</button>
        </div>
        <div class="q__fb"><b>解析：</b>由 2x − 1 ≥ 3 得 x ≥ 2；由 x − 2 &lt; 1 得 x &lt; 3；公共部分 2 ≤ x &lt; 3，2 含、3 不含。</div>
      </div>
    </div>
    <div class="quiz__bar">
      <span id="quizStat">已答 0 / 5 · 答对 0</span>
      <button class="btn" type="button" id="quizReset">重做</button>
    </div>
  </section>
"""

TEACHER = r"""
  <h2>教师模式 · 11.3 一元一次不等式组</h2>
  <p>2024 人教版七下第十一章 11.3（p145–147），教材 2 课时。核对日期 2026-12-01。</p>

  <h3>本节目标</h3>
  <p>说清不等式组的解集是各个解集的公共部分；会先分别解、再画同一条数轴取交集；知道没有公共部分时无解；会数整数解。</p>

  <h3>3 分钟开场（可直接念）</h3>
  <p>「x &gt; 2 是 2 右边一大段，x &lt; 5 是 5 左边一大段。把它们同时放在数轴上，两边都占的地方是哪一段？2 到 5 之间。这个『两边都占』就是公共部分。今天你们自己拖端点，看这段公共部分怎么变。」</p>

  <h3>5 个追问</h3>
  <ol>
    <li>「x &gt; 2 与 x &lt; 5 的公共部分是什么？」期望：2 &lt; x &lt; 5。</li>
    <li>「把 b 拖到 a 左边，还剩什么？」期望：什么都不剩，无解。</li>
    <li>「2x − 1 ≥ 3 先解成什么？」期望：x ≥ 2。</li>
    <li>「x − 2 &lt; 1 呢？」期望：x &lt; 3。</li>
    <li>「公共部分的整数解有几个？」期望：2 ≤ x &lt; 3，只有 2 一个。</li>
  </ol>

  <h3>3 个预设场景</h3>
  <div class="preset-row">
    <button class="tool-btn" type="button" data-preset="drag" data-target="s01" data-note="拖 a、b，看公共段伸缩。">拖区间</button>
    <button class="tool-btn" type="button" data-preset="none" data-target="s01" data-note="无解：把 b 拖到 a 左边。">无解</button>
    <button class="tool-btn" type="button" data-preset="full" data-target="s02" data-note="完整解：分别解，再取公共部分。">完整解</button>
  </div>
  <p id="presetNote">拖区间：交集伸缩；无解：两段错开；完整解：2 ≤ x &lt; 3。</p>

  <h3>常见学生反应</h3>
  <ol>
    <li>「x &gt; 2 与 x &lt; 5 不是所有数吗？」→ 让他在屏 1 看第三条带子，只有中间一截。</li>
    <li>「为什么要先解两个？」→ 屏 2 点「取公共部分」前，两条带子必须先画出来。</li>
    <li>「2 ≤ x &lt; 3 里 2 算不算？」→ 2 处实心，算；3 处空心，不算。</li>
  </ol>

  <h3>与板书、题单的衔接</h3>
  <p>板书三步：解① → 解② → 取公共部分（画同一条数轴）。无解时写「无解」两个大字。题单 6 题：解不等式组、整数解、判断无解、由解集求参数、改错、实际应用。</p>

  <h3>课后 1 题</h3>
  <p>解不等式组 x − 1 &gt; 1，2x &lt; 8，并写出整数解。答：x &gt; 2 与 x &lt; 4，解集 2 &lt; x &lt; 4，整数解 3。</p>

  <h3>长春落点</h3>
  <p>2021 年第 10 题（3 分）解不等式组后写所有整数解（0、1）；这是本节最直接的对应。2025 年第 10 题由判别式得 m &lt; 1，仍是解不等式的工具。</p>

  <h3>离线使用</h3>
  <p>本页单文件，无网络请求；手机竖屏可用，投影模式在右上角，按 T 开教师模式。</p>
"""

SCRIPT = r"""
(function () {
  "use strict";
  var $ = C6.$, fmt = C6.fmt;

  /* ---------- 01 拖区间 ---------- */
  var st = $("interStage");
  if (st) {
    var x0 = 40, u = 55, mn = -5, mx = 6;
    function X(v) { return x0 + (v - mn) * u; }
    var R1 = 100, R2 = 145, R3 = 190;
    C6.svg("line", { x1: 20, y1: R3, x2: 660, y2: R3, stroke: "#a3541f", "stroke-width": 2 }, st);
    var g = C6.svg("g", {}, st);
    for (var v = mn; v <= mx; v++) {
      C6.svg("line", { x1: X(v), y1: R3 - 5, x2: X(v), y2: R3 + 5, stroke: "#c9b892", "stroke-width": 1.3 }, g);
      C6.svg("text", { x: X(v), y: R3 + 23, "font-size": 11.5, fill: "#96886f", "text-anchor": "middle" }, g).textContent = fmt(v);
    }
    C6.svg("text", { x: 16, y: R1 + 4, "font-size": 13, fill: "#83401a", "text-anchor": "end" }, st).textContent = "x > a";
    C6.svg("text", { x: 16, y: R2 + 4, "font-size": 13, fill: "#83401a", "text-anchor": "end" }, st).textContent = "x < b";
    C6.svg("text", { x: 16, y: R3 + 4, "font-size": 13, fill: "#83401a", "text-anchor": "end" }, st).textContent = "公共";

    var b1 = C6.svg("rect", { y: R1 - 7, height: 14, rx: 5, fill: "rgba(163,84,31,.22)" }, st);
    var l1 = C6.svg("line", { y1: R1, y2: R1, stroke: "#a3541f", "stroke-width": 3 }, st);
    var d1 = C6.svg("circle", { cy: R1, r: 7, fill: "#fffdf8", stroke: "#a3541f", "stroke-width": 2.5 }, st);
    var b2 = C6.svg("rect", { y: R2 - 7, height: 14, rx: 5, fill: "rgba(185,134,60,.24)" }, st);
    var l2 = C6.svg("line", { y1: R2, y2: R2, stroke: "#b9863c", "stroke-width": 3 }, st);
    var d2 = C6.svg("circle", { cy: R2, r: 7, fill: "#fffdf8", stroke: "#b9863c", "stroke-width": 2.5 }, st);
    var b3 = C6.svg("rect", { y: R3 - 9, height: 18, rx: 6, fill: "#a3541f" }, st);
    var l3 = C6.svg("line", { y1: R3, y2: R3, stroke: "#83401a", "stroke-width": 5, "stroke-linecap": "round" }, st);
    var d3a = C6.svg("circle", { cy: R3, r: 7, fill: "#fffdf8", stroke: "#83401a", "stroke-width": 2.5 }, st);
    var d3b = C6.svg("circle", { cy: R3, r: 7, fill: "#fffdf8", stroke: "#83401a", "stroke-width": 2.5 }, st);
    var empty = C6.svg("text", { x: 340, y: R3 + 5, "font-size": 13, fill: "#a33b24", "text-anchor": "middle", opacity: 0 }, st);
    empty.textContent = "没有公共部分";
    var hA = C6.svg("circle", { cy: 60, r: 14, fill: "#a3541f", stroke: "#fffdf8", "stroke-width": 2, cursor: "ew-resize" }, st);
    var hAT = C6.svg("text", { y: 65, "font-size": 14, fill: "#fff8ec", "text-anchor": "middle", "pointer-events": "none" }, st);
    hAT.textContent = "a";
    var hB = C6.svg("circle", { cy: 118, r: 14, fill: "#b9863c", stroke: "#fffdf8", "stroke-width": 2, cursor: "ew-resize" }, st);
    var hBT = C6.svg("text", { y: 123, "font-size": 14, fill: "#fff8ec", "text-anchor": "middle", "pointer-events": "none" }, st);
    hBT.textContent = "b";
    var a = -1, b = 3, drag = null;

    function upd() {
      var xa = X(a), xb = X(b);
      b1.setAttribute("x", xa); b1.setAttribute("width", X(mx) + 14 - xa);
      l1.setAttribute("x1", xa); l1.setAttribute("x2", X(mx) + 6);
      d1.setAttribute("cx", xa);
      b2.setAttribute("x", 20); b2.setAttribute("width", xb - 20);
      l2.setAttribute("x1", xb); l2.setAttribute("x2", 26);
      d2.setAttribute("cx", xb);
      hA.setAttribute("cx", xa); hB.setAttribute("cx", xb);
      hAT.setAttribute("x", xa); hBT.setAttribute("x", xb);
      if (a < b) {
        b3.setAttribute("opacity", 1); l3.setAttribute("opacity", 1); d3a.setAttribute("opacity", 1); d3b.setAttribute("opacity", 1);
        empty.setAttribute("opacity", 0);
        b3.setAttribute("x", xa); b3.setAttribute("width", xb - xa);
        l3.setAttribute("x1", xa); l3.setAttribute("x2", xb);
        d3a.setAttribute("cx", xa); d3b.setAttribute("cx", xb);
        $("interReadout").innerHTML = "x &gt; " + fmt(a) + " 与 x &lt; " + fmt(b) + " 的公共部分：<b>" + fmt(a) + " &lt; x &lt; " + fmt(b) + "</b>" +
          "<small>两条带子都覆盖的只有中间这一截；a 与 b 靠得越近，它越短。</small>";
      } else {
        b3.setAttribute("opacity", 0); l3.setAttribute("opacity", 0); d3a.setAttribute("opacity", 0); d3b.setAttribute("opacity", 0);
        empty.setAttribute("opacity", 1);
        $("interReadout").innerHTML = "x &gt; " + fmt(a) + " 与 x &lt; " + fmt(b) + " 没有公共部分：<b>不等式组无解</b>" +
          "<small>大于 " + fmt(a) + " 的数不可能同时小于 " + fmt(b) + "；两条带子完全错开了。</small>";
      }
    }
    function moveTo(which, ev) {
      var p = C6.pt(st, ev);
      var val = C6.clamp(Math.round((p.x - x0) / u) + mn, -4, 5);
      if (which === "a") a = val; else b = val;
      upd();
    }
    st.addEventListener("pointerdown", function (ev) {
      var p = C6.pt(st, ev);
      var da = Math.abs(p.x - X(a)) + Math.abs(p.y - 60);
      var db = Math.abs(p.x - X(b)) + Math.abs(p.y - 118);
      drag = da <= db ? "a" : "b";
      moveTo(drag, ev);
      ev.preventDefault();
      if (st.setPointerCapture) st.setPointerCapture(ev.pointerId);
    });
    st.addEventListener("pointermove", function (ev) { if (drag) moveTo(drag, ev); });
    st.addEventListener("pointerup", function () { drag = null; });
    st.addEventListener("pointercancel", function () { drag = null; });
    $("interReset").addEventListener("click", function () { a = -1; b = 3; upd(); });
    $("interNo").addEventListener("click", function () { a = 3; b = 1; upd(); });
    upd();
  }

  /* ---------- 02 先分别解，再取公共部分 ---------- */
  var ss = $("sysStage");
  if (ss) {
    var sx0 = 50, su = 75, smn = -2, smx = 6;
    function SX(v) { return sx0 + (v - smn) * su; }
    var S1 = 100, S2 = 145, S3 = 190;
    C6.svg("line", { x1: 24, y1: S3, x2: 660, y2: S3, stroke: "#a3541f", "stroke-width": 2 }, ss);
    var sg = C6.svg("g", {}, ss);
    for (var w = smn; w <= smx; w++) {
      C6.svg("line", { x1: SX(w), y1: S3 - 5, x2: SX(w), y2: S3 + 5, stroke: "#c9b892", "stroke-width": 1.3 }, sg);
      C6.svg("text", { x: SX(w), y: S3 + 23, "font-size": 11.5, fill: "#96886f", "text-anchor": "middle" }, sg).textContent = fmt(w);
    }
    var sb1 = C6.svg("rect", { y: S1 - 7, height: 14, rx: 5, fill: "rgba(163,84,31,.22)", opacity: 0 }, ss);
    var sl1 = C6.svg("line", { y1: S1, y2: S1, stroke: "#a3541f", "stroke-width": 3, opacity: 0 }, ss);
    var sd1 = C6.svg("circle", { cy: S1, r: 7, fill: "#fffdf8", stroke: "#a3541f", "stroke-width": 2.5, opacity: 0 }, ss);
    var sb2 = C6.svg("rect", { y: S2 - 7, height: 14, rx: 5, fill: "rgba(185,134,60,.24)", opacity: 0 }, ss);
    var sl2 = C6.svg("line", { y1: S2, y2: S2, stroke: "#b9863c", "stroke-width": 3, opacity: 0 }, ss);
    var sd2 = C6.svg("circle", { cy: S2, r: 7, fill: "#fffdf8", stroke: "#b9863c", "stroke-width": 2.5, opacity: 0 }, ss);
    var sb3 = C6.svg("rect", { y: S3 - 9, height: 18, rx: 6, fill: "#a3541f", opacity: 0 }, ss);
    var sl3 = C6.svg("line", { y1: S3, y2: S3, stroke: "#83401a", "stroke-width": 5, opacity: 0 }, ss);
    var sd3a = C6.svg("circle", { cy: S3, r: 7, fill: "#fffdf8", stroke: "#83401a", "stroke-width": 2.5, opacity: 0 }, ss);
    var sd3b = C6.svg("circle", { cy: S3, r: 7, fill: "#fffdf8", stroke: "#83401a", "stroke-width": 2.5, opacity: 0 }, ss);
    var snone = C6.svg("text", { x: 340, y: S3 + 5, "font-size": 13, fill: "#a33b24", "text-anchor": "middle", opacity: 0 }, ss);
    snone.textContent = "没有公共部分";
    var sdot2 = C6.svg("circle", { cx: SX(2), cy: S3 - 26, r: 6, fill: "#a3541f", opacity: 0 }, ss);
    var sdotT = C6.svg("text", { x: SX(2), y: S3 - 34, "font-size": 12, fill: "#83401a", "text-anchor": "middle", opacity: 0 }, ss);
    sdotT.textContent = "整数 2";

    var sys = "A", stp = 0;
    function drawsys() {
      var d = sys === "A";
      var xa = SX(d ? 2 : 3), xb = SX(d ? 3 : 1);
      if (stp >= 1) {
        sb1.setAttribute("opacity", 1); sl1.setAttribute("opacity", 1); sd1.setAttribute("opacity", 1);
        sd1.setAttribute("cx", xa);
        sd1.setAttribute("fill", d ? "#a3541f" : "#fffdf8");
        sb1.setAttribute("x", xa); sb1.setAttribute("width", SX(smx) + 12 - xa);
        sl1.setAttribute("x1", xa); sl1.setAttribute("x2", SX(smx) + 4);
      }
      if (stp >= 2) {
        sb2.setAttribute("opacity", 1); sl2.setAttribute("opacity", 1); sd2.setAttribute("opacity", 1);
        sd2.setAttribute("cx", xb);
        sb2.setAttribute("x", 26); sb2.setAttribute("width", xb - 26);
        sl2.setAttribute("x1", xb); sl2.setAttribute("x2", 32);
      }
      if (stp >= 3) {
        var ok = d;
        sb3.setAttribute("opacity", ok ? 1 : 0);
        sl3.setAttribute("opacity", ok ? 1 : 0);
        sd3a.setAttribute("opacity", ok ? 1 : 0);
        sd3b.setAttribute("opacity", ok ? 1 : 0);
        snone.setAttribute("opacity", ok ? 0 : 1);
        sdot2.setAttribute("opacity", ok ? 1 : 0);
        sdotT.setAttribute("opacity", ok ? 1 : 0);
        if (ok) {
          sb3.setAttribute("x", SX(2)); sb3.setAttribute("width", SX(3) - SX(2));
          sl3.setAttribute("x1", SX(2)); sl3.setAttribute("x2", SX(3));
          sd3a.setAttribute("cx", SX(2));
          sd3b.setAttribute("cx", SX(3));
        }
      }
      if (stp === 0) {
        $("sysReadout").innerHTML = (d ? "2x − 1 ≥ 3，x − 2 &lt; 1" : "x &gt; 3，x &lt; 1") +
          "<small>先把每个不等式单独解出来，再取公共部分。</small>";
      } else if (stp === 1) {
        $("sysReadout").innerHTML = (d ? "解①：2x ≥ 4，x ≥ 2" : "解①：x &gt; 3") +
          "<small>第一条带子画出来了：2 处实心，向右。" + (d ? "" : "3 处空心，向右。") + "</small>";
      } else if (stp === 2) {
        $("sysReadout").innerHTML = (d ? "解②：x − 2 &lt; 1，x &lt; 3" : "解②：x &lt; 1") +
          "<small>" + (d ? "第二条带子：3 处空心，向左。两条带子已经能看出重叠了。" : "两条带子方向相反，看看还有没有重叠。") + "</small>";
      } else {
        $("sysReadout").innerHTML = (d ? "公共部分：<b>2 ≤ x &lt; 3</b>，整数解只有 2" : "没有公共部分：<b>不等式组无解</b>") +
          "<small>" + (d ? "2 处实心、3 处空心；整数解要同时满足两个不等式，只有 2。" : "大于 3 且小于 1 的数不存在，不能硬写 1 &lt; x &lt; 3。") + "</small>";
      }
    }
    $("solve1").addEventListener("click", function () { if (stp < 1) stp = 1; drawsys(); });
    $("solve2").addEventListener("click", function () { if (stp < 2) stp = 2; drawsys(); });
    $("solveBoth").addEventListener("click", function () {
      if (stp < 2) {
        $("sysReadout").innerHTML = "还没解完两个不等式<small>先把 ① 和 ② 分别解出来，再取公共部分。</small>";
        return;
      }
      stp = 3;
      drawsys();
    });
    $("sysReset").addEventListener("click", function () { stp = 0; drawsys(); });
    $("sysChips").querySelectorAll(".chip").forEach(function (c) {
      c.addEventListener("click", function () {
        $("sysChips").querySelectorAll(".chip").forEach(function (x) { x.classList.toggle("is-on", x === c); });
        sys = c.getAttribute("data-sys");
        stp = 0;
        sb1.setAttribute("opacity", 0); sl1.setAttribute("opacity", 0); sd1.setAttribute("opacity", 0);
        sb2.setAttribute("opacity", 0); sl2.setAttribute("opacity", 0); sd2.setAttribute("opacity", 0);
        sb3.setAttribute("opacity", 0); sl3.setAttribute("opacity", 0); sd3a.setAttribute("opacity", 0); sd3b.setAttribute("opacity", 0);
        snone.setAttribute("opacity", 0); sdot2.setAttribute("opacity", 0); sdotT.setAttribute("opacity", 0);
        drawsys();
      });
    });
    drawsys();
  }
})();
"""
