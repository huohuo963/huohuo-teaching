# -*- coding: utf-8 -*-
"""8.2 立方根（2 屏：立方根 / 平方根与立方根对照）"""

TITLE = "立方根"
SUBTITLE = "体积定了，棱长只有一个；体积是负的，棱长也是负的。"

GOAL = "本节做两件事：拖正方体体积，看棱长永远只有一个、而且跟着体积同号；把同一个数拖过正、0、负三段，看平方根和立方根的点数怎么不一样。分别对应课本 p55 的定义与 p56 的三条结论。"

SECTIONS = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>立方根：体积定了，棱长只有一个</h2></div>
    <p class="sec-sub">拖体积滑块，正方体跟着变；拖到负数，看棱长怎么变。</p>
    <div class="card">
      <div class="stage"><svg id="cubeStage" viewBox="0 0 520 380" role="img" aria-label="正方体与它的棱长"></svg></div>
      <div class="slider-row">
        <label for="vSlider">体积 a</label>
        <input id="vSlider" type="range" min="-125" max="1000" step="1" value="8">
        <span class="slider-val" id="vVal">8</span>
      </div>
      <div class="cards" id="vChips">
        <button type="button" data-v="8" class="is-on">8</button>
        <button type="button" data-v="27">27</button>
        <button type="button" data-v="-8">−8</button>
        <button type="button" data-v="0">0</button>
        <button type="button" data-v="1000">1000</button>
        <button type="button" data-v="2">2</button>
      </div>
      <div class="readout" id="cubeReadout"></div>
      <div class="side-note"><b>课本 p55：</b>如果一个数 x 的立方等于 a，即 x³ = a，那么这个数 x 叫作 a 的立方根或三次方根。求一个数的立方根的运算，叫作开立方。<br><b>课本 p56：</b>正数的立方根是正数，负数的立方根是负数，0 的立方根是 0。</div>
    </div>
  </section>

  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>平方根与立方根：同一个数，点数不一样</h2></div>
    <p class="sec-sub">拖 a 过正、0、负三段，看表格里哪一行亮、两列各几个。</p>
    <div class="card">
      <div class="slider-row" style="margin-top:0">
        <label for="cSlider">数 a</label>
        <input id="cSlider" type="range" min="-9" max="25" step="1" value="9">
        <span class="slider-val" id="cVal">9</span>
      </div>
      <table class="mirror" id="cmpTable">
        <tr><th>a 的情况</th><th>平方根个数</th><th>立方根个数</th><th>举例</th></tr>
        <tr data-row="pos"><td><b>a &gt; 0</b></td><td>2 个，互为相反数</td><td>1 个，正数</td><td id="ePos"></td></tr>
        <tr data-row="zero"><td><b>a = 0</b></td><td>1 个：0</td><td>1 个：0</td><td id="eZero"></td></tr>
        <tr data-row="neg"><td><b>a &lt; 0</b></td><td>0 个（没有）</td><td>1 个，负数</td><td id="eNeg"></td></tr>
      </table>
      <div class="readout" id="cmpReadout"></div>
      <p class="note"><b>课本 p57：</b>∛(−a) = −∛a。负号可以从根号里搬到根号外，平方根没有这一条。</p>
    </div>
  </section>

  <section id="s03">
    <div class="sec-head"><span class="sec-no">03</span><h2>四个常见错误</h2></div>
    <div class="mis-grid">
      <div class="mis"><div class="mis__wrong">错误 01</div><h3>负数没有立方根</h3><p>平方根没有，<b>立方根有</b>：−8 的立方根是 −2。</p></div>
      <div class="mis"><div class="mis__wrong">错误 02</div><h3>8 的立方根是 ±2</h3><p>立方根<b>只有一个</b>：2。±2 是 4 的平方根。</p></div>
      <div class="mis"><div class="mis__wrong">错误 03</div><h3>∛8 与 √8 混着念</h3><p>根指数 3 不能省，也不能写成 2；∛8 = 2，√8 ≈ 2.83。</p></div>
      <div class="mis"><div class="mis__wrong">错误 04</div><h3>∛(−8) = −∛8 不会用</h3><p>负号可以搬出来：∛(−8) = −∛8 = −2，运算时可以先把负号提到外面。</p></div>
    </div>
  </section>

  <section id="s05">
    <div class="sec-head"><span class="sec-no">04</span><h2>小结与中考连接</h2></div>
    <div class="conclusion">
      两句话：<b>立方根只有一个，符号跟着被开方数走</b>；<b>负数有立方根，没有平方根</b>。
      <p class="transfer"><b>最容易丢分：</b>把「8 的立方根」写成 ±2；把「负数没有平方根」推到立方根上。</p>
      <div class="exam">
        <b>长春真题回看：</b>2025 第 9 题（3 分，填空）直接考「一个数的立方根」，是本章五年里唯一一道直接考开方的题。<br>
        <b>教材复习题原型：</b>求 −27、8/125、0 的立方根；比较 ∛(−a) 与 −∛a；用计算器求 ∛2 的近似值。
      </div>
    </div>
  </section>

  <section id="quizSec">
    <div class="sec-head"><span class="sec-no">05</span><h2>当堂检测：5 题</h2></div>
    <p class="sec-sub">选中即判对错，下面有解析。做完可重做；不计入任何记录。</p>
    <div class="quiz" id="quiz">
      <div class="q">
        <p class="q__stem">1. −27 的立方根是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 3</button>
          <button type="button" data-ok="0">B. ±3</button>
          <button type="button" data-ok="1">C. −3</button>
          <button type="button" data-ok="0">D. 没有</button>
        </div>
        <div class="q__fb"><b>解析：</b>(−3)³ = −27，负数的立方根是负数，且只有一个。</div>
      </div>
      <div class="q">
        <p class="q__stem">2. ∛64 =（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="1">A. 4</button>
          <button type="button" data-ok="0">B. ±4</button>
          <button type="button" data-ok="0">C. 8</button>
          <button type="button" data-ok="0">D. 2</button>
        </div>
        <div class="q__fb"><b>解析：</b>4³ = 64，所以 ∛64 = 4。8 是 64 的算术平方根，别混。</div>
      </div>
      <div class="q">
        <p class="q__stem">3. 下列说法正确的是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 负数没有立方根</button>
          <button type="button" data-ok="1">B. 负数的立方根是负数</button>
          <button type="button" data-ok="0">C. 正数的立方根有两个</button>
          <button type="button" data-ok="0">D. 0 的立方根不存在</button>
        </div>
        <div class="q__fb"><b>解析：</b>任何数都有且只有一个立方根，符号与原数相同；0 的立方根是 0。</div>
      </div>
      <div class="q">
        <p class="q__stem">4. 若 x³ = −8，则 x =（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 2</button>
          <button type="button" data-ok="0">B. ±2</button>
          <button type="button" data-ok="1">C. −2</button>
          <button type="button" data-ok="0">D. 没有</button>
        </div>
        <div class="q__fb"><b>解析：</b>(−2)³ = −8，所以 x = −2，只有一个值。</div>
      </div>
      <div class="q">
        <p class="q__stem">5. 下列各数中，立方根等于它本身的是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 只有 0</button>
          <button type="button" data-ok="0">B. 0 和 1</button>
          <button type="button" data-ok="1">C. 0、1 和 −1</button>
          <button type="button" data-ok="0">D. 只有 1</button>
        </div>
        <div class="q__fb"><b>解析：</b>∛0 = 0，∛1 = 1，∛(−1) = −1。三个都等于本身；平方根等于本身的只有 0 和 1。</div>
      </div>
    </div>
    <div class="quiz__bar">
      <span id="quizStat">已答 0 / 5 · 答对 0</span>
      <button class="btn" type="button" id="quizReset">重做</button>
    </div>
  </section>
"""

TEACHER = r"""
  <h2>教师模式 · 8.2 立方根</h2>
  <p>2024 人教版七下第八章 8.2（p55–57），教材 2 课时。核对日期 2026-11-30。</p>

  <h3>本节目标</h3>
  <p>知道立方根的定义与开立方；记住「正数一个正、负数一个负、0 是 0」；会用 ∛(−a) = −∛a；能和平方根的点数对照说清。</p>

  <h3>3 分钟开场（可直接念）</h3>
  <p>「上节课一个正数有两个平方根。今天换成立方：一个正方体的体积是 8，棱长只能是 2，不可能是 −2——因为棱长不能是负的。那体积是 −8 呢？数学上仍然只有一个答案：−2。」</p>

  <h3>5 个追问</h3>
  <ol>
    <li>「8 的立方根有几个？」期望：一个，2。</li>
    <li>「−8 有立方根吗？」期望：有，−2。</li>
    <li>「−8 有平方根吗？」期望：没有。</li>
    <li>「∛(−8) 能不能写成 −∛8？」期望：能，等于 −2。</li>
    <li>「0 的立方根是几？」期望：0。</li>
  </ol>

  <h3>3 个预设场景</h3>
  <div class="preset-row">
    <button class="tool-btn" type="button" data-preset="standard" data-target="s01" data-note="标准例：从 8 拖到 27 再到 1000，看棱长 2、3、10。">标准例</button>
    <button class="tool-btn" type="button" data-preset="error" data-target="s01" data-note="易错例：拖到 −8，看棱长 −2 与虚线正方体。">易错例</button>
    <button class="tool-btn" type="button" data-preset="compare" data-target="s02" data-note="对照例：拖 a 从 9 到 0 到 −9，看两列点数。">对照例</button>
  </div>
  <p id="presetNote">标准例：正体积；易错例：负体积；对照例：两列点数。</p>

  <h3>常见学生反应</h3>
  <ol>
    <li>「立方根也应该有正负两个。」→ 让他找一个数，立方等于 8 且是负的，找不到。</li>
    <li>「负数不能开方。」→ 平方不能，立方可以；拖到 −8 给他看。</li>
    <li>「∛ 和 √ 一样。」→ 看根指数，∛8 = 2，√8 ≈ 2.83。</li>
  </ol>

  <h3>与板书、题单的衔接</h3>
  <p>板书左边写平方根三条结论，右边写立方根三条结论，中间一条竖线隔开。题单 6 题：求立方根、∛(−a)、已知立方根反求、平方根与立方根对照、0 与负数、判断题。</p>

  <h3>课后 1 题</h3>
  <p>已知 ∛(2x − 1) = −3，求 x。由 2x − 1 = −27 得 x = −13。</p>

  <h3>长春落点</h3>
  <p>2025 第 9 题（3 分）直接考立方根，是本章五年里唯一一道直接考开方的题；其余年份的实数小题落在数轴与绝对值（见 8.3）。</p>

  <h3>离线使用</h3>
  <p>本页单文件，无网络请求；手机竖屏可用，投影模式在右上角，按 T 开教师模式。</p>
"""

SCRIPT = r"""
(function () {
  "use strict";
  var $ = C6.$, fmt = C6.fmt;

  /* ---------- 01 正方体 ---------- */
  var svg = $("cubeStage");
  if (svg) {
    var g = C6.svg("g", {}, svg);
    var front = C6.svg("rect", { fill: "#e7d3ae", stroke: "#a3541f", "stroke-width": 2.4 }, g);
    var top = C6.svg("polygon", { fill: "#f0e2c4", stroke: "#a3541f", "stroke-width": 2.4 }, g);
    var right = C6.svg("polygon", { fill: "#dcc49a", stroke: "#a3541f", "stroke-width": 2.4 }, g);
    var lab = C6.svg("text", { "font-size": 16, fill: "#83401a", "text-anchor": "middle", "font-weight": 600 }, g);
    var lab2 = C6.svg("text", { "font-size": 13, fill: "#5f5443", "text-anchor": "middle" }, g);

    function upd() {
      var a = Number($("vSlider").value);
      $("vVal").textContent = String(a).replace("-", "−");
      var c = Math.cbrt(a);
      var s = 22 * Math.abs(c) + 26;
      var X = 130, Y = 190 - s, dx = s * 0.38, dy = s * 0.26;
      front.setAttribute("x", X); front.setAttribute("y", Y);
      front.setAttribute("width", s); front.setAttribute("height", s);
      front.setAttribute("stroke-dasharray", a < 0 ? "8 6" : "none");
      top.setAttribute("points", X + "," + Y + " " + (X + s) + "," + Y + " " + (X + s + dx) + "," + (Y - dy) + " " + (X + dx) + "," + (Y - dy));
      right.setAttribute("points", (X + s) + "," + Y + " " + (X + s + dx) + "," + (Y - dy) + " " + (X + s + dx) + "," + (Y - dy + s) + " " + (X + s) + "," + (Y + s));
      lab.setAttribute("x", X + s / 2); lab.setAttribute("y", Y + s / 2 + 5);
      lab.textContent = a === 0 ? "棱长 0" : "棱长 " + (Math.abs(c - Math.round(c)) < 1e-9 ? String(Math.round(c)).replace("-", "−") : (Math.round(c * 100) / 100));
      lab2.setAttribute("x", X + s / 2 + dx / 2); lab2.setAttribute("y", Y + s + 30);
      lab2.textContent = "体积 " + String(a).replace("-", "−");

      var box = $("cubeReadout");
      box.classList.remove("is-bad");
      if (a === 0) {
        box.innerHTML = "0 的立方根是 0<small>0³ = 0</small>";
      } else if (Math.abs(c - Math.round(c)) < 1e-9) {
        box.innerHTML = a + " 的立方根是 " + String(Math.round(c)).replace("-", "−") +
          "<small>(" + (c < 0 ? "(" + Math.round(c) + ")" : Math.round(c)) + ")³ = " + a + "；只有一个</small>";
      } else {
        box.innerHTML = a + " 的立方根是 ∛" + a + " ≈ " + (Math.round(c * 1000) / 1000) + "<small>写不完，只能写根号；它仍然只有一个</small>";
      }
    }
    $("vSlider").addEventListener("input", upd);
    $("vChips").addEventListener("click", function (e) {
      var b = e.target.closest("button[data-v]");
      if (!b) return;
      $("vSlider").value = b.getAttribute("data-v");
      Array.prototype.forEach.call($("vChips").querySelectorAll("button"), function (x) {
        x.classList.toggle("is-on", x === b);
      });
      upd();
    });
    upd();
  }

  /* ---------- 02 对照表 ---------- */
  var table = $("cmpTable");
  if (table) {
    var rows = { pos: table.querySelector('[data-row="pos"]'), zero: table.querySelector('[data-row="zero"]'), neg: table.querySelector('[data-row="neg"]') };
    function updCmp() {
      var a = Number($("cSlider").value);
      $("cVal").textContent = String(a).replace("-", "−");
      Object.keys(rows).forEach(function (k) { rows[k].style.background = ""; });
      var key = a > 0 ? "pos" : (a < 0 ? "neg" : "zero");
      rows[key].style.background = "#fbf5e8";
      $("ePos").textContent = "a = 9：±3；∛9 ≈ 2.08";
      $("eZero").textContent = "a = 0：0；∛0 = 0";
      $("eNeg").textContent = "a = −8：无；∛(−8) = −2";
      var box = $("cmpReadout");
      box.classList.remove("is-bad");
      if (a > 0) {
        box.innerHTML = "a = " + a + "：平方根 2 个 ±" + (Math.abs(Math.sqrt(a) - Math.round(Math.sqrt(a))) < 1e-9 ? fmt(Math.sqrt(a)) : "√" + a) +
          "；立方根 1 个 ≈ " + (Math.round(Math.cbrt(a) * 100) / 100) + "<small>正数：平方两个、立方一个</small>";
      } else if (a === 0) {
        box.innerHTML = "a = 0：平方根 1 个（0）；立方根 1 个（0）<small>0 只有一个平方根，不写 ±0</small>";
      } else {
        box.classList.add("is-bad");
        box.innerHTML = "a = " + fmt(a) + "：平方根没有；立方根 1 个，是负数<small>负数没有平方根，但有立方根，且符号为负</small>";
      }
    }
    $("cSlider").addEventListener("input", updCmp);
    updCmp();
  }
})();
"""
