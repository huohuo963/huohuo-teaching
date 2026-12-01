# -*- coding: utf-8 -*-
"""8.1 平方根（3 屏：平方根 / 算术平方根 / 平方与开平方）"""

TITLE = "平方根"
SUBTITLE = "一个数的平方根有两个，算术平方根只有一个——先把「±」和「√」分开。"

GOAL = "本节做三件事：拖一个数，看它有几个平方根、在数轴上的哪两个位置；拖一块面积，看边长为什么只能取非负的那一个；走一遍「平方 → 开平方」，看哪一步回不去。三屏分别对应课本 p47、p51、p52 的定义与例题。"

SECTIONS = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>平方根：一个数，几个根？</h2></div>
    <p class="sec-sub">拖滑块改变被开方数 a，看数轴上亮几个点。拖到负数时点数会变。</p>
    <div class="card">
      <div class="stage stage--num"><svg id="sqStage" viewBox="0 0 720 200" role="img" aria-label="数轴上的平方根"></svg></div>
      <div class="slider-row">
        <label for="aSlider">被开方数 a</label>
        <input id="aSlider" type="range" min="-9" max="100" step="1" value="36">
        <span class="slider-val" id="aVal">36</span>
      </div>
      <div class="readout" id="sqReadout"></div>
      <div class="side-note"><b>课本 p47：</b>如果一个数 x 的平方等于 a，即 x² = a，那么这个数 x 叫作 a 的平方根或二次方根。<br><b>课本 p50：</b>正数有两个平方根，它们互为相反数；0 的平方根是 0；负数没有平方根。</div>
    </div>
  </section>

  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>算术平方根：面积定了，边长只有一个</h2></div>
    <p class="sec-sub">拖面积滑块，正方形跟着长；边长就是算术平方根，它不会取负的。</p>
    <div class="card">
      <div class="grid2">
        <div>
          <svg class="areabox" id="areaStage" viewBox="0 0 420 420" role="img" aria-label="面积为 a 的正方形"></svg>
        </div>
        <div>
          <div class="slider-row" style="margin-top:0">
            <label for="areaSlider">面积 a</label>
            <input id="areaSlider" type="range" min="0" max="100" step="1" value="16">
            <span class="slider-val" id="areaVal">16</span>
          </div>
          <div class="cards" id="areaChips">
            <button type="button" data-a="1">1</button>
            <button type="button" data-a="4">4</button>
            <button type="button" data-a="9">9</button>
            <button type="button" data-a="16">16</button>
            <button type="button" data-a="36">36</button>
            <button type="button" data-a="2">2</button>
            <button type="button" data-a="0">0</button>
          </div>
          <div class="readout" id="areaReadout"></div>
          <p class="note"><b>课本 p51：</b>正数 a 有两个平方根，其中正的平方根叫作 a 的算术平方根。<br><b>规定：</b>0 的算术平方根是 0。</p>
        </div>
      </div>
      <p class="note"><b>看两件事：</b>面积是 4、9、16、36 时格子正好铺满，边长是整数；面积是 2 时边长一直写不完，只能写 √2。面积是 0 时边长为 0，不是「没有」。</p>
    </div>
  </section>

  <section id="s03">
    <div class="sec-head"><span class="sec-no">03</span><h2>平方与开平方：哪一步回不去</h2></div>
    <p class="sec-sub">选一个数，先平方、再开平方。看最后回到的是不是原来那个数。</p>
    <div class="card">
      <div class="cards" id="chainChips">
        <button type="button" data-n="6" class="is-on">6</button>
        <button type="button" data-n="-6">−6</button>
        <button type="button" data-n="7">7</button>
        <button type="button" data-n="0">0</button>
      </div>
      <div class="preset-row">
        <button class="btn btn--primary" type="button" id="btnSquare">① 平方</button>
        <button class="btn" type="button" id="btnRoot">② 开平方（算术平方根）</button>
        <button class="btn" type="button" id="btnChainReset">重来</button>
      </div>
      <div class="steps" id="chainSteps">
        <span class="dim">先选一个数，再按「平方」。</span>
      </div>
      <p class="note"><b>课本 p47：</b>求一个数 a 的平方根的运算，叫作开平方。<br><b>课本 p52 例：</b>因为 10² = 100，所以 100 的算术平方根是 10——教材就是「先平方、后开方」的写法。</p>
      <p class="note"><b>关键：</b>6 平方得 36，开平方回 6；−6 平方也得 36，开平方只能回 6。所以「36 的平方根」是 ±6，「√36」只是 6。</p>
    </div>
  </section>

  <section id="s04">
    <div class="sec-head"><span class="sec-no">04</span><h2>四个常见错误</h2></div>
    <div class="mis-grid">
      <div class="mis"><div class="mis__wrong">错误 01</div><h3>16 的平方根是 4</h3><p>平方根有<b>两个</b>：±4。只写 4，是算术平方根。</p></div>
      <div class="mis"><div class="mis__wrong">错误 02</div><h3>√16 = ±4</h3><p>√ 只表示<b>非负</b>的那一个，√16 = 4；要两个得写 ±√16 = ±4。</p></div>
      <div class="mis"><div class="mis__wrong">错误 03</div><h3>负数也有平方根</h3><p>任何数的平方都不为负，所以<b>负数没有平方根</b>；0 的平方根是 0。</p></div>
      <div class="mis"><div class="mis__wrong">错误 04</div><h3>0 的平方根写 ±0</h3><p>0 只有一个平方根，就是 0，不写 ±0。</p></div>
    </div>
  </section>

  <section id="s05">
    <div class="sec-head"><span class="sec-no">05</span><h2>小结与中考连接</h2></div>
    <div class="conclusion">
      两句话：<b>平方根有两个（正数），算术平方根只有一个（非负）</b>；<b>「√」只取非负的那一个，要两个必须写 ±</b>。
      <p class="transfer"><b>最容易丢分：</b>「16 的平方根」只写 4；「√16」写成 ±4；忘记 0 的平方根是 0。</p>
      <div class="exam">
        <b>长春近年落点：</b>2021–2025 五年里，本章每年 1 道 3 分小题，但没有单独考过「求平方根、算术平方根」；2025 第 9 题考的是<b>立方根</b>（见 8.2）。本节的价值是把符号分清楚，为后面的根式与勾股计算打底。<br>
        <b>教材复习题原型：</b>求 81 的平方根；求 √0.16；求 (−√5)²；已知一个数的算术平方根求这个数。
      </div>
    </div>
  </section>

  <section id="quizSec">
    <div class="sec-head"><span class="sec-no">06</span><h2>当堂检测：5 题</h2></div>
    <p class="sec-sub">选中即判对错，下面有解析。做完可重做；不计入任何记录。</p>
    <div class="quiz" id="quiz">
      <div class="q">
        <p class="q__stem">1. 36 的平方根是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 6</button>
          <button type="button" data-ok="1">B. ±6</button>
          <button type="button" data-ok="0">C. −6</button>
          <button type="button" data-ok="0">D. 18</button>
        </div>
        <div class="q__fb"><b>解析：</b>6² = 36，(−6)² = 36，所以平方根有两个：±6。「6」只是算术平方根。</div>
      </div>
      <div class="q">
        <p class="q__stem">2. √81 的值是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. ±9</button>
          <button type="button" data-ok="1">B. 9</button>
          <button type="button" data-ok="0">C. −9</button>
          <button type="button" data-ok="0">D. 81</button>
        </div>
        <div class="q__fb"><b>解析：</b>√ 表示算术平方根，只取非负的那一个，√81 = 9。</div>
      </div>
      <div class="q">
        <p class="q__stem">3. 下列说法正确的是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 负数有一个平方根</button>
          <button type="button" data-ok="0">B. 0 的平方根是 ±0</button>
          <button type="button" data-ok="1">C. 正数有两个平方根，它们互为相反数</button>
          <button type="button" data-ok="0">D. 一个数的平方根一定是正数</button>
        </div>
        <div class="q__fb"><b>解析：</b>负数没有平方根；0 的平方根是 0；正数的两个平方根互为相反数，一正一负。</div>
      </div>
      <div class="q">
        <p class="q__stem">4. 若 x² = 7，则 x =（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. √7</button>
          <button type="button" data-ok="0">B. −√7</button>
          <button type="button" data-ok="1">C. ±√7</button>
          <button type="button" data-ok="0">D. 49</button>
        </div>
        <div class="q__fb"><b>解析：</b>平方等于 7 的数有两个：√7 与 −√7，合写为 ±√7。</div>
      </div>
      <div class="q">
        <p class="q__stem">5. 一个数的算术平方根是 3，这个数的平方根是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 3</button>
          <button type="button" data-ok="0">B. 9</button>
          <button type="button" data-ok="1">C. ±3</button>
          <button type="button" data-ok="0">D. ±9</button>
        </div>
        <div class="q__fb"><b>解析：</b>算术平方根是 3，这个数是 9；9 的平方根是 ±3。别把「这个数」和「它的平方根」混了。</div>
      </div>
    </div>
    <div class="quiz__bar">
      <span id="quizStat">已答 0 / 5 · 答对 0</span>
      <button class="btn" type="button" id="quizReset">重做</button>
    </div>
  </section>
"""

TEACHER = r"""
  <h2>教师模式 · 8.1 平方根</h2>
  <p>2024 人教版七下第八章 8.1（p47–54），教材 3 课时。核对日期 2026-11-30。</p>

  <h3>课时顺序（与旧版不同，别讲反）</h3>
  <p>第 1 课时先讲<b>平方根</b>（p47–50），第 2 课时再讲<b>算术平方根</b>（p51–53），第 3 课时用计算器求算术平方根并估算（p54）。2012 版是先算术平方根、后平方根，2024 版正好相反。</p>

  <h3>本节目标</h3>
  <p>能说清一个正数有几个平方根、0 和负数各是什么情况；知道「√」只取非负的那一个；会用「先平方、后开方」的书写顺序求算术平方根。</p>

  <h3>3 分钟开场（可直接念）</h3>
  <p>「一个数的平方是 36，这个数可以是谁？是 6，也可以是 −6。所以『36 的平方根』必须写两个。但如果我们只想要面积 36 的正方形的边长，那就只有 6——这就是算术平方根。」</p>

  <h3>5 个追问</h3>
  <ol>
    <li>「36 的平方根有几个？」期望：两个，±6。</li>
    <li>「那 √36 等于几？」期望：6，只有非负那一个。</li>
    <li>「−9 有平方根吗？」期望：没有，任何数的平方都不为负。</li>
    <li>「0 的平方根写 ±0 行不行？」期望：不行，0 的平方根就是 0。</li>
    <li>「−6 平方再开平方，回到 −6 了吗？」期望：没有，回到 6。</li>
  </ol>

  <h3>3 个预设场景</h3>
  <div class="preset-row">
    <button class="tool-btn" type="button" data-preset="standard" data-target="s01" data-note="标准例：拖 a 从 36 到 40 再到 −9，看点数从 2 到 2 到 0。">标准例</button>
    <button class="tool-btn" type="button" data-preset="error" data-target="s03" data-note="易错例：选 −6 走一遍往返，卡在最后一步。">易错例</button>
    <button class="tool-btn" type="button" data-preset="area" data-target="s02" data-note="面积例：先 16（整数边长），再 2（写不完），再 0。">面积例</button>
  </div>
  <p id="presetNote">标准例：拖点数；易错例：往返回不去；面积例：边长非负。</p>

  <h3>常见学生反应</h3>
  <ol>
    <li>「平方根就是开出来的那个数。」→ 让他写 36 的平方根，再把 √36 单独写一遍，对比两个答案。</li>
    <li>「负数没有平方根，所以负数不能开方。」→ 对，但立方根可以，下一节就讲。</li>
    <li>「0 没有平方根。」→ 拖到 0，数轴上有一个点。</li>
  </ol>

  <h3>与板书、题单的衔接</h3>
  <p>板书左侧写「x² = a」与三种情况（正数 2 个、0 一个、负数没有），右侧写「√a 只取非负」。题单 6 题：求平方根、求算术平方根、判断说法、已知平方根反求、0 与负数、往返运算。</p>

  <h3>课后 1 题</h3>
  <p>已知 2a − 1 的平方根是 ±3，求 a。由 2a − 1 = 9 得 a = 5。</p>

  <h3>离线使用</h3>
  <p>本页单文件，无网络请求；手机竖屏可用，投影模式在右上角，按 T 开教师模式。</p>
"""

SCRIPT = r"""
(function () {
  "use strict";
  var $ = C6.$, fmt = C6.fmt;

  /* ---------- 01 平方根数轴 ---------- */
  var svg = $("sqStage");
  if (svg) {
    var unit = 32, ox = 360, oy = 120, W = 720;
    var g = C6.svg("g", {}, svg);
    C6.svg("line", { x1: 20, y1: oy, x2: W - 20, y2: oy, stroke: "#a3541f", "stroke-width": 2 }, g);
    C6.svg("path", { d: "M" + (W - 20) + " " + oy + " l-11 -5 l0 10 z", fill: "#a3541f" }, g);
    for (var t = -10; t <= 10; t++) {
      var x = ox + t * unit;
      C6.svg("line", { x1: x, y1: oy - 4, x2: x, y2: oy + 4, stroke: "#96886f", "stroke-width": 1.2 }, g);
      if (t % 5 === 0) {
        var tl = C6.svg("text", { x: x, y: oy + 24, "font-size": 13, fill: "#5f5443", "text-anchor": "middle" }, g);
        tl.textContent = String(t).replace("-", "−");
      }
    }
    var zeroLab = C6.svg("text", { x: ox - 4, y: oy + 40, "font-size": 12, fill: "#96886f", "text-anchor": "middle" }, g);
    zeroLab.textContent = "0";
    var pPos = C6.svg("circle", { r: 7, fill: "#a3541f" }, g);
    var pNeg = C6.svg("circle", { r: 7, fill: "#4f6b3a" }, g);
    var tPos = C6.svg("text", { "font-size": 14, fill: "#83401a", "text-anchor": "middle", "font-weight": 600 }, g);
    var tNeg = C6.svg("text", { "font-size": 14, fill: "#4f6b3a", "text-anchor": "middle", "font-weight": 600 }, g);
    var tSqrt = C6.svg("text", { "font-size": 13, fill: "#5f5443", "text-anchor": "middle" }, g);

    function isSq(n) { var r = Math.sqrt(n); return Math.abs(r - Math.round(r)) < 1e-9; }

    function upd() {
      var a = Number($("aSlider").value);
      $("aVal").textContent = String(a).replace("-", "−");
      var box = $("sqReadout");
      if (a < 0) {
        pPos.setAttribute("opacity", 0); pNeg.setAttribute("opacity", 0);
        tPos.setAttribute("opacity", 0); tNeg.setAttribute("opacity", 0); tSqrt.setAttribute("opacity", 0);
        box.classList.add("is-bad");
        box.innerHTML = "a = " + fmt(a) + "：没有平方根<small>任何数的平方都不为负，所以负数没有平方根</small>";
        return;
      }
      box.classList.remove("is-bad");
      var r = Math.sqrt(a);
      var exact = isSq(a);
      var rp = exact ? Math.round(r) : Math.round(r * 1000) / 1000;
      var xp = ox + rp * unit, xn = ox - rp * unit;
      pPos.setAttribute("cx", xp); pPos.setAttribute("cy", oy);
      pNeg.setAttribute("cx", xn); pNeg.setAttribute("cy", oy);
      pPos.setAttribute("opacity", 1); pNeg.setAttribute("opacity", 1);
      tPos.setAttribute("x", xp); tPos.setAttribute("y", oy - 14);
      tNeg.setAttribute("x", xn); tNeg.setAttribute("y", oy - 14);
      tPos.textContent = exact ? fmt(rp) : "√" + a;
      tNeg.textContent = exact ? "−" + fmt(rp) : "−√" + a;
      tPos.setAttribute("opacity", 1); tNeg.setAttribute("opacity", 1);
      tSqrt.setAttribute("x", ox); tSqrt.setAttribute("y", oy - 60);
      tSqrt.setAttribute("opacity", a === 0 ? 0 : 1);

      if (a === 0) {
        box.innerHTML = "0 只有一个平方根，就是 0<small>0² = 0，不写 ±0</small>";
      } else {
        box.innerHTML = a + " 的平方根是 ±" + (exact ? fmt(rp) : "√" + a) +
          (exact ? "（" + fmt(rp) + "² = " + a + "，" + "(−" + fmt(rp) + ")² = " + a + "）" : "（≈ " + rp + "，写不完，只能写根号）") +
          "<small>正数有两个平方根，它们互为相反数；两个点到 0 的距离一样</small>";
      }
    }
    $("aSlider").addEventListener("input", upd);
    upd();
  }

  /* ---------- 02 面积与算术平方根 ---------- */
  var asv = $("areaStage");
  if (asv) {
    var cell = 36, bx = 30, by = 30, K = 10;
    var ag = C6.svg("g", {}, asv);
    C6.svg("rect", { x: bx, y: by, width: cell * K, height: cell * K, fill: "#fffdf8", stroke: "#e0d5be" }, ag);
    for (var i = 1; i < K; i++) {
      C6.svg("line", { x1: bx + i * cell, y1: by, x2: bx + i * cell, y2: by + cell * K, stroke: "#ece3d0" }, ag);
      C6.svg("line", { x1: bx, y1: by + i * cell, x2: bx + cell * K, y2: by + i * cell, stroke: "#ece3d0" }, ag);
    }
    var fillRect = C6.svg("rect", { x: bx, y: by + cell * K, width: 0, height: 0, fill: "#e7d3ae", stroke: "#a3541f", "stroke-width": 2 }, ag);
    var sideLab = C6.svg("text", { "font-size": 14, fill: "#83401a", "text-anchor": "middle", "font-weight": 600 }, ag);
    var areaLab = C6.svg("text", { "font-size": 13, fill: "#5f5443", "text-anchor": "middle" }, ag);

    function updArea() {
      var a = Number($("areaSlider").value);
      $("areaVal").textContent = String(a);
      var side = Math.sqrt(a), px = side * cell;
      fillRect.setAttribute("x", bx);
      fillRect.setAttribute("y", by + cell * K - px);
      fillRect.setAttribute("width", px);
      fillRect.setAttribute("height", px);
      sideLab.setAttribute("x", bx + px / 2);
      sideLab.setAttribute("y", by + cell * K - px - 10);
      sideLab.textContent = a === 0 ? "边长 0" : "边长 " + (Math.abs(side - Math.round(side)) < 1e-9 ? fmt(side) : "√" + a + " ≈ " + (Math.round(side * 100) / 100));
      areaLab.setAttribute("x", bx + px / 2);
      areaLab.setAttribute("y", by + cell * K - px / 2 + 5);
      areaLab.textContent = a === 0 ? "" : "面积 " + a;
      var box = $("areaReadout");
      box.classList.remove("is-bad");
      if (a === 0) {
        box.innerHTML = "面积 0 → 边长 0<small>0 的算术平方根是 0，不是「没有」</small>";
      } else if (Math.abs(side - Math.round(side)) < 1e-9) {
        box.innerHTML = "面积 " + a + " → 边长 " + fmt(side) + "<small>格子正好铺满；平方回代：" + fmt(side) + "² = " + a + "</small>";
      } else {
        box.innerHTML = "面积 " + a + " → 边长 √" + a + " ≈ " + (Math.round(side * 1000) / 1000) + "<small>格子铺不满；平方回代：(√" + a + ")² = " + a + "，边长不会取负的</small>";
      }
    }
    $("areaSlider").addEventListener("input", updArea);
    $("areaChips").addEventListener("click", function (e) {
      var b = e.target.closest("button[data-a]");
      if (!b) return;
      $("areaSlider").value = b.getAttribute("data-a");
      Array.prototype.forEach.call($("areaChips").querySelectorAll("button"), function (x) {
        x.classList.toggle("is-on", x === b);
      });
      updArea();
    });
    updArea();
  }

  /* ---------- 03 平方与开平方往返 ---------- */
  (function () {
    var n = 6, sq = null;
    var steps = $("chainSteps");
    function render() {
      var html = "";
      html += "<span>原数：<b>" + String(n).replace("-", "−") + "</b></span>";
      if (sq === null) {
        html += '<span class="dim">按「① 平方」继续。</span>';
      } else {
        html += "<span>平方：" + (n < 0 ? "(" + String(n).replace("-", "−") + ")" : String(n)) + "² = " + sq + "</span>";
        var back = Math.sqrt(sq);
        html += "<span>开平方：√" + sq + " = " + back + "</span>";
        if (back === n) {
          html += "<span>回到原数 <b>" + fmt(n) + "</b>。</span>";
        } else {
          html += '<span style="color:#a33b24">没有回到 ' + String(n).replace("-", "−") + "：负数平方后变成正数，开平方只能取非负的那一个。</span>";
        }
      }
      steps.innerHTML = html;
    }
    $("chainChips").addEventListener("click", function (e) {
      var b = e.target.closest("button[data-n]");
      if (!b) return;
      n = Number(b.getAttribute("data-n")); sq = null;
      Array.prototype.forEach.call($("chainChips").querySelectorAll("button"), function (x) {
        x.classList.toggle("is-on", x === b);
      });
      render();
    });
    $("btnSquare").addEventListener("click", function () { sq = n * n; render(); });
    $("btnRoot").addEventListener("click", function () {
      if (sq === null) sq = n * n;
      render();
    });
    $("btnChainReset").addEventListener("click", function () { n = 6; sq = null; render(); });
    render();
  })();
})();
"""
