# -*- coding: utf-8 -*-
"""8.3 实数及其简单运算（3 屏：无理数 / 数轴 / 相反数、绝对值与运算）"""

TITLE = "实数及其简单运算"
SUBTITLE = "无限不循环小数叫无理数；实数与数轴上的点一一对应。"

GOAL = "本节做三件事：点一张数卡片，看它到底循环不循环、能不能写成分数；把 √2、π、−√3 拖到数轴上唯一的位置（π 可以滚过去）；在数轴上点一个实数，看相反数、绝对值，以及 2 + √2 为什么不能合并。分别对应课本 p59、p60、p61–p63。"

SECTIONS = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>无理数：看它循环不循环</h2></div>
    <p class="sec-sub">点一张卡片，下面展开它的小数。循环的部分会标出来。</p>
    <div class="card">
      <div class="cards" id="numCards">
        <button type="button" data-k="r2" class="is-on">√2</button>
        <button type="button" data-k="pi">π</button>
        <button type="button" data-k="fr">22/7</button>
        <button type="button" data-k="odd">0.1010010001…</button>
        <button type="button" data-k="r9">√9</button>
        <button type="button" data-k="f314">3.14</button>
      </div>
      <div class="dec mt" id="numDec"></div>
      <div class="readout" id="numReadout"></div>
      <div class="side-note"><b>课本 p59：</b>无限不循环小数叫做无理数。有理数和无理数统称实数。<br><b>判断只看一件事：</b>能不能写成分数（整数也是分数）。</div>
    </div>
  </section>

  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>数轴：每个实数只有一个位置</h2></div>
    <p class="sec-sub">把三张卡片拖到数轴上它们该在的位置，靠近了会自动吸住。π 也可以让单位圆滚过去。</p>
    <div class="card">
      <div class="stage stage--num"><svg id="lineStage" viewBox="0 0 760 260" role="img" aria-label="实数与数轴"></svg></div>
      <div class="preset-row">
        <button class="btn" type="button" id="btnRoll">让单位圆滚到 π</button>
        <button class="btn" type="button" id="btnLineReset">重来</button>
      </div>
      <div class="readout" id="lineReadout">把卡片拖到数轴上；拖近了会吸住。</div>
      <p class="note"><b>课本 p60：</b>实数与数轴上的点是一一对应的。在数轴上右边的点表示的数总比左边的点表示的数大。</p>
    </div>
  </section>

  <section id="s03">
    <div class="sec-head"><span class="sec-no">03</span><h2>相反数、绝对值与 2 + √2</h2></div>
    <p class="sec-sub">点一个数看它的相反数与绝对值；再按两步走，看 2 + √2 落在哪。</p>
    <div class="card">
      <div class="cards" id="opCards">
        <button type="button" data-v="1.41421356" data-t="√2" class="is-on">√2</button>
        <button type="button" data-v="3.14159265" data-t="π">π</button>
        <button type="button" data-v="-1.7320508" data-t="−√3">−√3</button>
      </div>
      <div class="readout" id="opReadout"></div>
      <div class="stage stage--num"><svg id="opStage" viewBox="0 0 720 200" role="img" aria-label="2 加 √2 的数轴"></svg></div>
      <div class="preset-row">
        <button class="btn btn--primary" type="button" id="btnStep1">① 先走 2</button>
        <button class="btn" type="button" id="btnStep2">② 再走 √2</button>
        <button class="btn" type="button" id="btnOpReset">重来</button>
      </div>
      <div class="readout" id="opStepReadout">0 出发。</div>
      <p class="note"><b>课本 p61：</b>实数范围内的相反数、绝对值，意义与有理数相同。<br><b>课本 p62–63 例 2：</b>实数的运算同样可以用加法结合律、分配律；遇到无理数要取近似值时，先多取一位再算。</p>
    </div>
  </section>

  <section id="s04">
    <div class="sec-head"><span class="sec-no">04</span><h2>四个常见错误</h2></div>
    <div class="mis-grid">
      <div class="mis"><div class="mis__wrong">错误 01</div><h3>无限小数就是无理数</h3><p>无限<b>循环</b>小数是有理数，如 22/7 = 3.1<span style="text-decoration:underline">42857</span>…；只有无限<b>不循环</b>才是无理数。</p></div>
      <div class="mis"><div class="mis__wrong">错误 02</div><h3>带根号就是无理数</h3><p>√9 = 3 是有理数；带根号要先看开得尽不开得尽。</p></div>
      <div class="mis"><div class="mis__wrong">错误 03</div><h3>2 + √2 = √6</h3><p>根号不能与整数合并：2 + √2 ≈ 3.414，而 √6 ≈ 2.449。</p></div>
      <div class="mis"><div class="mis__wrong">错误 04</div><h3>π 在数轴上「占一段」</h3><p>π 是<b>一个确定的点</b>，1.4 < π < 3.2 只是估计范围，不是它的位置。</p></div>
    </div>
  </section>

  <section id="s05">
    <div class="sec-head"><span class="sec-no">05</span><h2>小结与中考连接</h2></div>
    <div class="conclusion">
      两句话：<b>无理数 = 无限不循环小数，判断看能不能写成分数</b>；<b>实数与数轴上的点一一对应，大小、相反数、绝对值都在数轴上看</b>。
      <p class="transfer"><b>最容易丢分：</b>把 22/7 或 √9 判成无理数；把「无限小数」当成「无理数」；2 + √2 合并成 √6。</p>
      <div class="exam">
        <b>长春真题回看：</b><br>
        2022 第 4 题（3 分）：实数 a、b 在数轴上的位置，判断结论——考的就是「右边的数比左边大」。<br>
        2023 第 1 题（3 分）：数轴上四点，找绝对值最小的——绝对值是到原点的距离。<br>
        2021 第 1 题（3 分）：−(−2) 的值，相反数在实数范围内定义不变。
      </div>
      <p class="transfer"><b>命题落点：</b>本章每年 1 道 3 分小题，8.3 是命中最多的一节，形式固定在数轴与绝对值上，不考复杂估算。</p>
    </div>
  </section>

  <section id="quizSec">
    <div class="sec-head"><span class="sec-no">06</span><h2>当堂检测：5 题</h2></div>
    <p class="sec-sub">选中即判对错，下面有解析。做完可重做；不计入任何记录。</p>
    <div class="quiz" id="quiz">
      <div class="q">
        <p class="q__stem">1. 下列各数中，是无理数的是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 22/7</button>
          <button type="button" data-ok="1">B. π</button>
          <button type="button" data-ok="0">C. √9</button>
          <button type="button" data-ok="0">D. 3.14</button>
        </div>
        <div class="q__fb"><b>解析：</b>22/7 是分数，3.14 是有限小数，√9 = 3 是整数；只有 π 是无限不循环小数。</div>
      </div>
      <div class="q">
        <p class="q__stem">2. √9 是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 无理数</button>
          <button type="button" data-ok="1">B. 有理数，等于 3</button>
          <button type="button" data-ok="0">C. 无理数，约等于 3</button>
          <button type="button" data-ok="0">D. 不能确定</button>
        </div>
        <div class="q__fb"><b>解析：</b>√9 = 3，是整数，属于有理数。带根号不等于无理数。</div>
      </div>
      <div class="q">
        <p class="q__stem">3. 在数轴上，√2 位于（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 0 与 1 之间</button>
          <button type="button" data-ok="1">B. 1 与 2 之间</button>
          <button type="button" data-ok="0">C. 2 与 3 之间</button>
          <button type="button" data-ok="0">D. 3 与 4 之间</button>
        </div>
        <div class="q__fb"><b>解析：</b>1² = 1 &lt; 2 &lt; 4 = 2²，所以 1 &lt; √2 &lt; 2。</div>
      </div>
      <div class="q">
        <p class="q__stem">4. −√3 的相反数与绝对值分别是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. −√3，−√3</button>
          <button type="button" data-ok="1">B. √3，√3</button>
          <button type="button" data-ok="0">C. √3，−√3</button>
          <button type="button" data-ok="0">D. −√3，√3</button>
        </div>
        <div class="q__fb"><b>解析：</b>相反数改变符号得 √3；负数绝对值是它的相反数，也是 √3。</div>
      </div>
      <div class="q">
        <p class="q__stem">5. 2 + √2 的值在（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 2 与 3 之间</button>
          <button type="button" data-ok="1">B. 3 与 4 之间</button>
          <button type="button" data-ok="0">C. 4 与 5 之间</button>
          <button type="button" data-ok="0">D. 等于 √6</button>
        </div>
        <div class="q__fb"><b>解析：</b>√2 ≈ 1.414，2 + √2 ≈ 3.414，在 3 与 4 之间；它不等于 √6（≈ 2.449）。</div>
      </div>
    </div>
    <div class="quiz__bar">
      <span id="quizStat">已答 0 / 5 · 答对 0</span>
      <button class="btn" type="button" id="quizReset">重做</button>
    </div>
  </section>
"""

TEACHER = r"""
  <h2>教师模式 · 8.3 实数及其简单运算</h2>
  <p>2024 人教版七下第八章 8.3（p59–64），教材 2 课时：第 1 课时无理数与实数，第 2 课时实数的运算。核对日期 2026-11-30。</p>

  <h3>本节目标</h3>
  <p>认得出无理数（无限不循环、不能写成分数）；知道实数与数轴上的点一一对应；会在数轴上比较实数大小、求相反数与绝对值；知道 2 + √2 不能合并。</p>

  <h3>3 分钟开场（可直接念）</h3>
  <p>「√2 = 1.41421356…，它的小数永远写不完，而且不循环。这样的数叫无理数。把所有有理数和无理数放在一起，就是实数——数轴上的每一个点，恰好对应一个实数。」</p>

  <h3>5 个追问</h3>
  <ol>
    <li>「22/7 是无理数吗？」期望：不是，它是分数，只是小数在循环。</li>
    <li>「√9 呢？」期望：等于 3，是有理数。</li>
    <li>「0.1010010001… 有规律，是无理数吗？」期望：是，有规律但不循环。</li>
    <li>「π 在数轴上是哪一段？」期望：不是一个范围，是一个点。</li>
    <li>「2 + √2 能不能写成 √6？」期望：不能，数值差很多。</li>
  </ol>

  <h3>3 个预设场景</h3>
  <div class="preset-row">
    <button class="tool-btn" type="button" data-preset="standard" data-target="s01" data-note="标准例：依次点 √2、22/7、√9，看循环与分数。">标准例</button>
    <button class="tool-btn" type="button" data-preset="line" data-target="s02" data-note="数轴例：拖三张卡片，再用单位圆滚到 π。">数轴例</button>
    <button class="tool-btn" type="button" data-preset="op" data-target="s03" data-note="运算例：先点 −√3 看相反数与绝对值，再走 2 + √2。">运算例</button>
  </div>
  <p id="presetNote">标准例：循环与分数；数轴例：唯一位置；运算例：不能合并。</p>

  <h3>常见学生反应</h3>
  <ol>
    <li>「无限小数都是无理数。」→ 展开 22/7，圈出循环节。</li>
    <li>「带根号的就是无理数。」→ 点 √9，卡片变 3。</li>
    <li>「2 + √2 就是 √6。」→ 让他在数轴上走两步，再算 √6 ≈ 2.449。</li>
  </ol>

  <h3>与板书、题单的衔接</h3>
  <p>板书左侧画数轴，标 −√3、√2、π、2+√2 的位置；右侧写「无理数：无限不循环」「实数与数轴一一对应」。题单 6 题：判断无理数、数轴比较、相反数绝对值、估算区间、2+√2、22/7 与 π 辨析。</p>

  <h3>课后 1 题</h3>
  <p>写出一个在 3 与 4 之间的无理数。答案不唯一，如 √10、π、3.1010010001…。</p>

  <h3>长春落点</h3>
  <p>2022 第 4 题（实数在数轴上的位置）、2023 第 1 题（数轴上的绝对值最小）、2021 第 1 题（相反数），都是本节内容，且都只有 3 分、不设难题。</p>

  <h3>离线使用</h3>
  <p>本页单文件，无网络请求；手机竖屏可用，投影模式在右上角，按 T 开教师模式。</p>
"""

SCRIPT = r"""
(function () {
  "use strict";
  var $ = C6.$, fmt = C6.fmt;

  /* ---------- 01 无理数卡片 ---------- */
  var DATA = {
    r2: { name: "√2", dec: "1.41421356237309504880…", kind: "无理数", why: "无限不循环，写不成分数", cls: "bad" },
    pi: { name: "π", dec: "3.14159265358979323846…", kind: "无理数", why: "无限不循环，写不成分数", cls: "bad" },
    fr: { name: "22/7", dec: "3.142857142857142857…", kind: "有理数", why: "它本身就是分数；小数是 142857 循环", cls: "ok", cyc: "142857" },
    odd: { name: "0.1010010001…", dec: "0.101001000100001000001…", kind: "无理数", why: "有规律，但不循环", cls: "bad" },
    r9: { name: "√9", dec: "3.000000…", kind: "有理数", why: "√9 = 3，是整数，3 = 3/1", cls: "ok" },
    f314: { name: "3.14", dec: "3.140000…", kind: "有理数", why: "有限小数，3.14 = 157/50", cls: "ok" }
  };

  function paint(k) {
    var d = DATA[k];
    var dec = d.dec;
    if (d.cyc) {
      var i = dec.indexOf(d.cyc);
      if (i >= 0) dec = dec.slice(0, i) + "<i>" + d.cyc + "</i>" + dec.slice(i + d.cyc.length);
    }
    $("numDec").innerHTML = "<div>" + d.name + " = " + dec + "</div>";
    var box = $("numReadout");
    box.classList.toggle("is-bad", d.cls === "bad");
    box.innerHTML = d.name + " 是 <b>" + d.kind + "</b><small>" + d.why + "</small>";
  }
  $("numCards").addEventListener("click", function (e) {
    var b = e.target.closest("button[data-k]");
    if (!b) return;
    Array.prototype.forEach.call($("numCards").querySelectorAll("button"), function (x) {
      x.classList.toggle("is-on", x === b);
    });
    paint(b.getAttribute("data-k"));
  });
  paint("r2");

  /* ---------- 02 数轴拖放 ---------- */
  var svg = $("lineStage");
  if (svg) {
    var unit = 105, ox = 250, oy = 200, GOAL = { r2: 1.41421356, pi: 3.14159265, nr3: -1.7320508 };
    var g = C6.svg("g", {}, svg);
    C6.svg("line", { x1: 40, y1: oy, x2: 720, y2: oy, stroke: "#a3541f", "stroke-width": 2 }, g);
    C6.svg("path", { d: "M720 " + oy + " l-11 -5 l0 10 z", fill: "#a3541f" }, g);
    for (var t = -2; t <= 4; t++) {
      var x = ox + t * unit;
      C6.svg("line", { x1: x, y1: oy - 5, x2: x, y2: oy + 5, stroke: "#96886f", "stroke-width": 1.2 }, g);
      var tl = C6.svg("text", { x: x, y: oy + 24, "font-size": 13, fill: "#5f5443", "text-anchor": "middle" }, g);
      tl.textContent = String(t).replace("-", "−");
    }
    var rollG = C6.svg("g", { opacity: 0 }, g);
    var circle = C6.svg("circle", { cx: 0, cy: oy - unit / 2, r: unit / 2, fill: "none", stroke: "#b9863c", "stroke-width": 2 }, rollG);
    var spoke = C6.svg("line", { x1: 0, y1: oy - unit / 2, x2: 0, y2: oy, stroke: "#b9863c", "stroke-width": 1.6 }, rollG);

    function mkCard(key, label) {
      var cg = C6.svg("g", { "class": "axis-hit" }, g);
      var r = C6.svg("rect", { x: -46, y: -22, width: 92, height: 44, rx: 10, fill: "#fffdf8", stroke: "#a3541f", "stroke-width": 1.6 }, cg);
      var tx = C6.svg("text", { x: 0, y: 6, "font-size": 17, fill: "#83401a", "text-anchor": "middle", "font-weight": 600 }, cg);
      tx.textContent = label;
      cg.dataset.key = key;
      cg.dataset.done = "";
      return cg;
    }
    var cards = { r2: mkCard("r2", "√2"), pi: mkCard("pi", "π"), nr3: mkCard("nr3", "−√3") };
    function place(key, val, y) {
      cards[key].setAttribute("transform", "translate(" + (ox + val * unit) + "," + y + ")");
    }
    place("r2", -0.9, 90); place("pi", 1.9, 90); place("nr3", -1.85, 140);

    var dragging = null;
    function toSvgX(evt) {
      var r = svg.getBoundingClientRect();
      return (evt.clientX - r.left) / r.width * 760;
    }
    Object.keys(cards).forEach(function (k) {
      var cg = cards[k];
      cg.addEventListener("pointerdown", function (e) {
        if (cg.dataset.done === "1") return;
        dragging = { k: k, y: Number((cg.getAttribute("transform").match(/,([\d.]+)\)/) || [0, 90])[1]) };
        cg.setPointerCapture(e.pointerId);
      });
      cg.addEventListener("pointermove", function (e) {
        if (!dragging || dragging.k !== k) return;
        var sx = toSvgX(e);
        cg.setAttribute("transform", "translate(" + sx + "," + dragging.y + ")");
      });
      cg.addEventListener("pointerup", function (e) {
        if (!dragging || dragging.k !== k) return;
        var sx = toSvgX(e), val = (sx - ox) / unit, goal = GOAL[k], cy = dragging.y;
        dragging = null;
        if (Math.abs(val - goal) < 0.16) {
          var exact = k === "pi" ? 3.14 : (k === "r2" ? 1.41 : -1.73);
          place(k, exact, 90);
          cg.dataset.done = "1";
          cg.querySelector("rect").setAttribute("fill", "#f3dfc0");
          var box = $("lineReadout");
          box.classList.remove("is-bad");
          box.innerHTML = "放对了：" + (k === "pi" ? "3.14 < π < 3.15" : (k === "r2" ? "1.41 < √2 < 1.42" : "−1.74 < −√3 < −1.73")) +
            "<small>每个实数在数轴上只有一个位置</small>";
        } else {
          cg.setAttribute("transform", "translate(" + sx + "," + cy + ")");
          var b2 = $("lineReadout");
          b2.classList.add("is-bad");
          b2.innerHTML = "还没到：看清它落在哪两个整数之间，再靠近一点。";
        }
      });
    });

    /* 单位圆滚到 π */
    var raf = null;
    $("btnRoll").addEventListener("click", function () {
      if (raf) return;
      var t0 = null, dur = 2200;
      rollG.setAttribute("opacity", 1);
      function step(ts) {
        if (!t0) t0 = ts;
        var p = Math.min(1, (ts - t0) / dur);
        var cx = ox + (Math.PI * unit) * p;
        circle.setAttribute("cx", cx);
        spoke.setAttribute("transform", "rotate(" + (360 * p) + " " + cx + " " + (oy - unit / 2) + ")");
        if (p < 1) { raf = requestAnimationFrame(step); }
        else {
          raf = null;
          place("pi", 3.14, 90);
          cards.pi.dataset.done = "1";
          cards.pi.querySelector("rect").setAttribute("fill", "#f3dfc0");
          $("lineReadout").innerHTML = "单位圆滚了一周，落点就是 π<small>圆周长 = 2πr，取 r = 1/2，周长正好是 π</small>";
        }
      }
      raf = requestAnimationFrame(step);
    });
    $("btnLineReset").addEventListener("click", function () {
      Object.keys(cards).forEach(function (k) {
        cards[k].dataset.done = "";
        cards[k].querySelector("rect").setAttribute("fill", "#fffdf8");
      });
      place("r2", -0.9, 90); place("pi", 1.9, 90); place("nr3", -1.85, 140);
      rollG.setAttribute("opacity", 0);
      raf = null;
      $("lineReadout").innerHTML = "把卡片拖到数轴上；拖近了会吸住。";
      $("lineReadout").classList.remove("is-bad");
    });
  }

  /* ---------- 03 相反数、绝对值、2+√2 ---------- */
  var opSvg = $("opStage");
  if (opSvg) {
    var ou = 150, oox = 60, ooy = 140, MAX = 4;
    var og = C6.svg("g", {}, opSvg);
    C6.svg("line", { x1: 30, y1: ooy, x2: 690, y2: ooy, stroke: "#a3541f", "stroke-width": 2 }, og);
    for (var i2 = 0; i2 <= MAX; i2++) {
      var xx = oox + i2 * ou;
      C6.svg("line", { x1: xx, y1: ooy - 5, x2: xx, y2: ooy + 5, stroke: "#96886f", "stroke-width": 1.2 }, og);
      var tx2 = C6.svg("text", { x: xx, y: ooy + 24, "font-size": 13, fill: "#5f5443", "text-anchor": "middle" }, og);
      tx2.textContent = String(i2);
    }
    var dot = C6.svg("circle", { cx: oox, cy: ooy, r: 7, fill: "#a3541f" }, og);
    var arrow = C6.svg("line", { x1: oox, y1: ooy - 30, x2: oox, y2: ooy - 30, stroke: "#b9863c", "stroke-width": 2, "stroke-dasharray": "6 5" }, og);
    var note = C6.svg("text", { x: oox, y: ooy - 46, "font-size": 14, fill: "#83401a", "text-anchor": "middle" }, og);

    function setPos(v, label) {
      var x = oox + v * ou;
      dot.setAttribute("cx", x);
      arrow.setAttribute("x2", x);
      note.setAttribute("x", x);
      note.textContent = label;
    }
    $("btnStep1").addEventListener("click", function () {
      setPos(2, "2");
      $("opStepReadout").innerHTML = "先走 2 步，到 2。";
    });
    $("btnStep2").addEventListener("click", function () {
      setPos(2 + Math.SQRT2, "2 + √2 ≈ 3.414");
      $("opStepReadout").innerHTML = "再走 √2 ≈ 1.414 步，落在 3.414<small>2 + √2 不能合并：它不等于 √6（≈ 2.449），也不等于 2√2（≈ 2.828）</small>";
    });
    $("btnOpReset").addEventListener("click", function () {
      setPos(0, "0");
      $("opStepReadout").textContent = "0 出发。";
    });
    $("opCards").addEventListener("click", function (e) {
      var b = e.target.closest("button[data-v]");
      if (!b) return;
      Array.prototype.forEach.call($("opCards").querySelectorAll("button"), function (x) {
        x.classList.toggle("is-on", x === b);
      });
      var v = Number(b.getAttribute("data-v")), t = b.getAttribute("data-t");
      var abs = Math.abs(v);
      var absT = t.charAt(0) === "−" ? t.slice(1) : t;
      var oppT = t.charAt(0) === "−" ? t.slice(1) : "−" + t;
      $("opReadout").innerHTML = t + " ≈ " + (Math.round(v * 1000) / 1000) +
        "；相反数 " + oppT + "；绝对值 " + absT + " = " + (Math.round(abs * 1000) / 1000) +
        "<small>相反数关于 0 对称；绝对值是到 0 的距离，永远非负</small>";
    });
    $("opCards").querySelector("button").click();
  }
})();
"""
