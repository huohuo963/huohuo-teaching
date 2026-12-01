# -*- coding: utf-8 -*-
"""12.2.3 趋势图（2 屏：折线图与趋势图对比 / 拖趋势线做预测）"""

TITLE = "趋势图"
SUBTITLE = "折线图接的是时间，趋势图连的是两个量：散点铺开，一条线穿过它们，用来预测。"

GOAL = "本节做两件事：把同一批「最高气温—冷饮杯数」的数据，分别画成按日期连的折线图和按气温铺开的趋势图，看两张图各回答什么问题；再亲手拖一条趋势线，看它怎么影响「30℃ 能卖多少杯」这个预测。对应课本 p178–181 趋势图的定义与冷饮店例题。"

EXTRA_CSS = r"""
  .trendwrap { margin-top: 12px; padding: 6px; background: #fffdf8; border: 1px solid var(--line); border-radius: 10px; }
  .trendwrap svg { display: block; width: 100%; height: auto; touch-action: none; }
  @media (max-width: 760px) {
    .trendwrap { overflow-x: auto; -webkit-overflow-scrolling: touch; }
    .trendwrap svg { min-width: 520px; }
  }
"""

SECTIONS = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>折线图接时间，趋势图连两个量</h2></div>
    <p class="sec-sub">某冷饮店连续 12 天卖出的冷饮杯数与当天最高气温。切换两张图，看横轴分别是什么。</p>
    <div class="card">
      <div class="chiprow" id="modeChips">
        <button class="chip is-on" type="button" data-mode="line">折线图（横轴是日期）</button>
        <button class="chip" type="button" data-mode="trend">趋势图（横轴是气温）</button>
      </div>
      <div class="trendwrap"><svg id="trendStage" viewBox="0 0 680 350" role="img" aria-label="冷饮杯数与最高气温的折线图和趋势图"></svg></div>
      <div class="readout" id="modeReadout"></div>
      <p class="note"><b>课本 p178：</b>用一条线（直线或曲线）来描述一个量与另一个量之间关系的统计图，叫作<b>趋势图</b>。它由<b>散点</b>和<b>趋势线</b>组成，可以预测一个量随另一个量的变化。</p>
    </div>
  </section>

  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>拖趋势线，看预测怎么变</h2></div>
    <p class="sec-sub">拖动直线两端的圆点，改变它的位置与倾斜；右上的读数会跟着变。</p>
    <div class="card">
      <div class="trendwrap"><svg id="fitStage" viewBox="0 0 680 360" role="img" aria-label="可拖动的趋势线"></svg></div>
      <div class="stepbtns">
        <button class="btn" type="button" id="snapBtn">让线自动贴合</button>
        <button class="btn" type="button" id="resetLine">恢复初始线</button>
      </div>
      <div class="readout" id="fitReadout"></div>
      <p class="note"><b>课本 p179：</b>趋势线不要求穿过每一个点，它描述的是<b>整体趋势</b>；线越贴近所有点，用来预测就越可靠。</p>
    </div>
  </section>

  <section id="s03">
    <div class="sec-head"><span class="sec-no">03</span><h2>四个常见错误</h2></div>
    <div class="mis-grid">
      <div class="mis"><div class="mis__wrong">错误 01</div><h3>把趋势图当折线图</h3><p>折线图的横轴是时间，点与点之间是「同一天接同一天」；趋势图的横轴是另一个量，点是散开的，线是拟合出来的。</p></div>
      <div class="mis"><div class="mis__wrong">错误 02</div><h3>以为线必须穿过所有点</h3><p>趋势线描述整体，个别点可以偏离；硬把线连遍每个点，反而看不出趋势。</p></div>
      <div class="mis"><div class="mis__wrong">错误 03</div><h3>用趋势图预测超出数据范围太远</h3><p>数据只到 33℃，预测 45℃ 就是外推，可靠性很差；预测要落在数据覆盖的范围内。</p></div>
      <div class="mis"><div class="mis__wrong">错误 04</div><h3>把相关说成因果</h3><p>气温高时冷饮卖得多，只能说两者有同向变化的趋势，不能直接说「气温升高导致多卖」以外的结论。</p></div>
    </div>
  </section>

  <section id="s04">
    <div class="sec-head"><span class="sec-no">04</span><h2>小结与中考连接</h2></div>
    <div class="conclusion">
      三句话：<b>折线图看随时间的变化，趋势图看两个量之间的关系</b>；<b>趋势图＝散点＋一条趋势线</b>；<b>有了趋势线，才能由一量预测另一量</b>。
      <p class="transfer"><b>最容易丢分：</b>两张图混着叫；以为趋势线要穿过每个点；预测值当成准确值。</p>
      <div class="exam">
        <b>长春真题回看：</b>2025 年第 20 题（7 分）给出 20 名男生臂展与身高的<b>散点图</b>，并给出「大部分点落在一条直线附近的狭长带形区域内」，再用直线 l：y＝1.2x−40 预测身高 185 cm 的臂展——这正是趋势图的读法与预测。<br>
        <b>教材例题原型：</b>冷饮店一天卖出的杯数与当天最高气温；由图读出趋势，并预测 30℃ 时约卖 155 杯。
      </div>
    </div>
  </section>

  <section id="quizSec">
    <div class="sec-head"><span class="sec-no">05</span><h2>当堂检测：5 题</h2></div>
    <p class="sec-sub">选中即判对错，下面有解析。做完可重做；不计入任何记录。</p>
    <div class="quiz" id="quiz">
      <div class="q">
        <p class="q__stem">1. 关于趋势图，下列说法正确的是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 趋势图就是折线图</button>
          <button type="button" data-ok="1">B. 趋势图用一条线描述一个量与另一个量之间的关系</button>
          <button type="button" data-ok="0">C. 趋势图的横轴必须是时间</button>
          <button type="button" data-ok="0">D. 趋势线必须穿过每一个点</button>
        </div>
        <div class="q__fb"><b>解析：</b>趋势图由散点和趋势线组成，用来描述两个量之间的关系并预测；横轴不一定是时间，线也不要求穿过每个点。</div>
      </div>
      <div class="q">
        <p class="q__stem">2. 要反映某同学从初一到初三身高的变化，最合适的统计图是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 扇形图</button>
          <button type="button" data-ok="0">B. 条形图</button>
          <button type="button" data-ok="1">C. 折线图</button>
          <button type="button" data-ok="0">D. 趋势图</button>
        </div>
        <div class="q__fb"><b>解析：</b>初一到初三是按时间排列的同一对象，看随时间的变化，用折线图；趋势图用于两个不同量之间的关系。</div>
      </div>
      <div class="q">
        <p class="q__stem">3. 某趋势图描述冷饮杯数 y 与最高气温 x 的关系，趋势线经过 (25, 130) 与 (30, 155)。预测气温 32℃ 时约卖出（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 150 杯</button>
          <button type="button" data-ok="1">B. 165 杯</button>
          <button type="button" data-ok="0">C. 175 杯</button>
          <button type="button" data-ok="0">D. 180 杯</button>
        </div>
        <div class="q__fb"><b>解析：</b>气温每升 1℃ 约多卖 (155−130)÷5＝5 杯，32℃ 时约 130＋5×7＝165 杯。</div>
      </div>
      <div class="q">
        <p class="q__stem">4. 研究「男生身高与臂展的关系」，最合适的统计图是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 扇形图</button>
          <button type="button" data-ok="0">B. 折线图</button>
          <button type="button" data-ok="1">C. 趋势图</button>
          <button type="button" data-ok="0">D. 频数分布直方图</button>
        </div>
        <div class="q__fb"><b>解析：</b>身高与臂展是两个不同的量，要描述它们之间的关系并预测，用趋势图（散点＋趋势线）。</div>
      </div>
      <div class="q">
        <p class="q__stem">5. 关于趋势线，下列说法正确的是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 必须连接最左和最右的两个点</button>
          <button type="button" data-ok="0">B. 必须穿过所有点</button>
          <button type="button" data-ok="1">C. 应尽量贴近所有点，描述整体趋势</button>
          <button type="button" data-ok="0">D. 画得越陡越准确</button>
        </div>
        <div class="q__fb"><b>解析：</b>趋势线描述整体趋势，个别点可以偏离；线越贴近整片点，预测才越可靠。</div>
      </div>
    </div>
    <div class="quiz__bar">
      <span id="quizStat">已答 0 / 5 · 答对 0</span>
      <button class="btn" type="button" id="quizReset">重做</button>
    </div>
  </section>
"""

TEACHER = r"""
  <h2>教师模式 · 12.2.3 趋势图</h2>
  <p>2024 人教版七下第十二章 12.2.3（p178–181），教材 1 课时。核对日期 2026-12-01。</p>

  <h3>本节目标</h3>
  <p>知道趋势图的定义与组成（散点＋趋势线）；能说出它与折线图的区别；会由趋势图读出关系并做预测。</p>

  <h3>3 分钟开场（可直接念）</h3>
  <p>「前面学的折线图，横轴是时间，点一个接一个。今天这组数据不一样：横轴是气温，纵轴是冷饮杯数，点铺开一片。我们想知道的是——气温每升一度，能多卖几杯？这时候折线图不管用了，要请趋势图。」</p>

  <h3>5 个追问</h3>
  <ol>
    <li>「折线图的横轴是什么？」期望：时间或有序的类别。</li>
    <li>「趋势图的点是散的吗？」期望：是，按另一个量铺开。</li>
    <li>「趋势线要不要穿过每个点？」期望：不用，描述整体。</li>
    <li>「30℃ 大约卖多少？」期望：约 155 杯。</li>
    <li>「能预测 50℃ 吗？」期望：数据只到 33℃，太远的外推不可靠。</li>
  </ol>

  <h3>3 个预设场景</h3>
  <div class="preset-row">
    <button class="tool-btn" type="button" data-preset="line" data-target="s01" data-note="折线：横轴换成日期，看销量起伏。">折线图</button>
    <button class="tool-btn" type="button" data-preset="trend" data-target="s01" data-note="趋势：横轴换成气温，点散开。">趋势图</button>
    <button class="tool-btn" type="button" data-preset="fit" data-target="s02" data-note="拟合：拖歪线，看预测偏离；再点自动贴合。">拖趋势线</button>
  </div>
  <p id="presetNote">折线：横轴是日期；趋势：横轴是气温；拖趋势线：线贴近整片点，预测才可靠。</p>

  <h3>常见学生反应</h3>
  <ol>
    <li>「这不就是把点连起来吗？」→ 让他在折线模式下看：横轴是日期，连的是天与天。</li>
    <li>「线没穿过这个点，画错了吧？」→ 趋势线看整体，个别点偏离正常。</li>
    <li>「气温高所以卖得多。」→ 只能说同向变化，因果要谨慎。</li>
  </ol>

  <h3>与板书、题单的衔接</h3>
  <p>板书两行：折线（横轴时间，看变化）｜趋势（散点＋线，看关系、做预测）。题单 5 题：判图、读趋势、算预测、说区别、判外推是否合理。</p>

  <h3>课后 1 题</h3>
  <p>记录你班 10 名同学的身高与臂展，画散点图并画一条趋势线，估计身高 170 cm 的同学臂展大约多少。</p>

  <h3>长春落点</h3>
  <p>2025 年第 20 题（7 分）以臂展与身高的散点图＋直线 l：y＝1.2x−40 做预测，正是本节内容；2024 年第 19 题则用频数分布直方图。两题合起来覆盖 12.2.2 与 12.2.3。</p>

  <h3>离线使用</h3>
  <p>本页单文件，无网络请求；手机竖屏可用，投影模式在右上角，按 T 开教师模式。</p>
"""

SCRIPT = r"""
(function () {
  "use strict";
  var $ = C6.$;
  var TEMP = [22, 24, 23, 26, 25, 28, 30, 27, 31, 29, 32, 33];
  var CUPS = [110, 123, 117, 136, 137, 137, 159, 148, 154, 154, 168, 166];
  var DAYS = ["6/1", "6/2", "6/3", "6/4", "6/5", "6/6", "6/7", "6/8", "6/9", "6/10", "6/11", "6/12"];

  function clear(svg) { while (svg.firstChild) svg.removeChild(svg.firstChild); }
  function txt(svg, x, y, s, size, fill, anchor, weight) {
    var t = C6.svg("text", { x: x, y: y, "font-size": size, fill: fill, "text-anchor": anchor || "middle" }, svg);
    if (weight) t.setAttribute("font-weight", weight);
    t.textContent = s;
    return t;
  }

  var L = 64, R = 26, T = 34, B = 50, W = 680, H = 350;
  var PW = W - L - R, PH = H - T - B;

  function frame(svg) {
    C6.svg("line", { x1: L, y1: T, x2: L, y2: T + PH, stroke: "#a3541f", "stroke-width": 2 }, svg);
    C6.svg("line", { x1: L, y1: T + PH, x2: W - R, y2: T + PH, stroke: "#a3541f", "stroke-width": 2 }, svg);
    [100, 120, 140, 160, 180].forEach(function (v) {
      var y = T + PH - PH * (v - 100) / 80;
      C6.svg("line", { x1: L, y1: y, x2: W - R, y2: y, stroke: "#ece3d0", "stroke-width": 1 }, svg);
      txt(svg, L - 8, y + 4, String(v), 11, "#96886f", "end");
    });
    txt(svg, L - 8, T - 12, "杯数", 11, "#96886f", "end");
  }
  function XT(t) { return L + PW * (t - 21.5) / 12.5; }
  function YT(v) { return T + PH - PH * (v - 100) / 80; }

  /* ---------- 01 折线 / 趋势 ---------- */
  var stage = $("trendStage");
  if (stage) {
    var out = $("modeReadout");
    var btns = $("modeChips").querySelectorAll("button");

    function drawLineMode() {
      clear(stage);
      frame(stage);
      for (var i = 0; i < 12; i++) txt(stage, L + PW * (i + 0.5) / 12, T + PH + 20, DAYS[i], 10.5, "#5f5443");
      var pts = CUPS.map(function (v, i) { return [L + PW * (i + 0.5) / 12, YT(v)]; });
      C6.svg("path", {
        d: pts.map(function (p, i) { return (i ? "L" : "M") + p[0] + "," + p[1]; }).join(" "),
        fill: "none", stroke: "#a3541f", "stroke-width": 2.2, "stroke-linejoin": "round"
      }, stage);
      pts.forEach(function (p, i) {
        C6.svg("circle", { cx: p[0], cy: p[1], r: 4, fill: "#fffdf8", stroke: "#a3541f", "stroke-width": 2 }, stage);
        txt(stage, p[0], p[1] - 10, String(CUPS[i]), 10.5, "#83401a");
      });
      txt(stage, L + PW / 2, H - 8, "横轴：日期（6 月 1 日—6 月 12 日）", 12, "#96886f");
    }
    function drawTrendMode() {
      clear(stage);
      frame(stage);
      for (var t = 22; t <= 33; t += 2) {
        txt(stage, XT(t), T + PH + 20, t + "℃", 11, "#5f5443");
      }
      var xs = TEMP, ys = CUPS, n = xs.length;
      var sx = 0, sy = 0;
      for (var i = 0; i < n; i++) { sx += xs[i]; sy += ys[i]; }
      var mx = sx / n, my = sy / n, num = 0, den = 0;
      for (var j = 0; j < n; j++) { num += (xs[j] - mx) * (ys[j] - my); den += (xs[j] - mx) * (xs[j] - mx); }
      var k = num / den, b = my - k * mx;
      var x1 = 21.5, x2 = 34;
      C6.svg("line", { x1: XT(x1), y1: YT(k * x1 + b), x2: XT(x2), y2: YT(k * x2 + b), stroke: "#4f6b3a", "stroke-width": 2.4, "stroke-dasharray": "7 5" }, stage);
      for (var m = 0; m < n; m++) {
        C6.svg("circle", { cx: XT(TEMP[m]), cy: YT(CUPS[m]), r: 5, fill: "#cd6a2e", "fill-opacity": 0.85, stroke: "#fffdf8", "stroke-width": 1.5 }, stage);
      }
      var py = k * 30 + b;
      C6.svg("circle", { cx: XT(30), cy: YT(py), r: 6, fill: "#fffdf8", stroke: "#4f6b3a", "stroke-width": 2.5 }, stage);
      C6.svg("line", { x1: XT(30), y1: YT(py), x2: XT(30), y2: T + PH, stroke: "#4f6b3a", "stroke-width": 1, "stroke-dasharray": "4 4" }, stage);
      txt(stage, XT(30) + 34, YT(py) - 8, "30℃ 约 " + Math.round(py) + " 杯", 12, "#4f6b3a", "start", 600);
      txt(stage, L + PW / 2, H - 8, "横轴：当天最高气温（℃）", 12, "#96886f");
    }
    function setMode(mode) {
      if (mode === "line") {
        drawLineMode();
        out.textContent = "折线图：横轴是日期，点与点是「昨天接今天」。它告诉你这 12 天销量怎么起伏，可天气一冷一热混在一起，说不清气温和杯数到底什么关系。";
      } else {
        drawTrendMode();
        out.textContent = "趋势图：横轴换成最高气温，12 天变成 12 个散点；一条趋势线穿过去，读出「气温每升 1℃，大约多卖 5 杯」，还能预测 30℃ 约 155 杯。";
      }
      btns.forEach(function (b) { b.classList.toggle("is-on", b.getAttribute("data-mode") === mode); });
    }
    btns.forEach(function (b) {
      b.addEventListener("click", function () { setMode(b.getAttribute("data-mode")); });
    });
    setMode("line");
  }

  /* ---------- 02 拖趋势线 ---------- */
  var fit = $("fitStage");
  if (fit) {
    var out2 = $("fitReadout");
    var xs2 = TEMP, ys2 = CUPS, n2 = xs2.length;
    var sx = 0, sy = 0, i;
    for (i = 0; i < n2; i++) { sx += xs2[i]; sy += ys2[i]; }
    var mx = sx / n2, my = sy / n2, num = 0, den = 0;
    for (i = 0; i < n2; i++) { num += (xs2[i] - mx) * (ys2[i] - my); den += (xs2[i] - mx) * (xs2[i] - mx); }
    var kFit = num / den, bFit = my - kFit * mx;

    var p1 = { x: 22, y: 108 }, p2 = { x: 33, y: 176 };
    var dragging = -1;

    function drawFit() {
      clear(fit);
      frame(fit);
      for (var t = 22; t <= 33; t += 2) txt(fit, XT(t), T + PH + 20, t + "℃", 11, "#5f5443");
      var k = (p2.y - p1.y) / (p2.x - p1.x), b = p1.y - k * p1.x;
      for (var m = 0; m < n2; m++) {
        var px = XT(xs2[m]), py = YT(ys2[m]);
        C6.svg("line", { x1: px, y1: py, x2: px, y2: YT(k * xs2[m] + b), stroke: "#d8c9ac", "stroke-width": 1, "stroke-dasharray": "3 3" }, fit);
        C6.svg("circle", { cx: px, cy: py, r: 5, fill: "#cd6a2e", "fill-opacity": 0.85, stroke: "#fffdf8", "stroke-width": 1.5 }, fit);
      }
      var x1 = 21.5, x2 = 34;
      C6.svg("line", { x1: XT(x1), y1: YT(k * x1 + b), x2: XT(x2), y2: YT(k * x2 + b), stroke: "#a3541f", "stroke-width": 3 }, fit);
      C6.svg("circle", { cx: XT(p1.x), cy: YT(p1.y), r: 9, fill: "#fffdf8", stroke: "#a3541f", "stroke-width": 3, cursor: "grab" }, fit);
      C6.svg("circle", { cx: XT(p2.x), cy: YT(p2.y), r: 9, fill: "#fffdf8", stroke: "#a3541f", "stroke-width": 3, cursor: "grab" }, fit);
      var pred = k * 30 + b;
      C6.svg("line", { x1: XT(30), y1: YT(pred), x2: XT(30), y2: T + PH, stroke: "#83401a", "stroke-width": 1, "stroke-dasharray": "4 4" }, fit);
      C6.svg("circle", { cx: XT(30), cy: YT(pred), r: 6, fill: "#fffdf8", stroke: "#83401a", "stroke-width": 2.5 }, fit);
      txt(fit, XT(30) + 10, YT(pred) - 10, Math.round(pred) + " 杯", 12, "#83401a", "start", 600);

      var mae = 0;
      for (var q = 0; q < n2; q++) mae += Math.abs(ys2[q] - (k * xs2[q] + b));
      mae = mae / n2;
      var fitPred = kFit * 30 + bFit;
      out2.textContent = "这条线：气温每升 1℃ 约" + (k >= 0 ? "多卖 " : "少卖 ") + (Math.round(Math.abs(k) * 10) / 10) +
        " 杯；预测 30℃ 约 " + Math.round(pred) + " 杯。12 个点平均偏离 " + (Math.round(mae * 10) / 10) +
        " 杯。自动贴合的线预测 " + Math.round(fitPred) + " 杯，平均偏离 " + (Math.round(
          (function () {
            var s = 0;
            for (var r = 0; r < n2; r++) s += Math.abs(ys2[r] - (kFit * xs2[r] + bFit));
            return s / n2;
          })() * 10) / 10) + " 杯。";
    }
    function move(ev) {
      if (dragging < 0) return;
      var p = C6.pt(fit, ev);
      var yv = 100 + (T + PH - p.y) / PH * 80;
      yv = C6.clamp(yv, 90, 195);
      if (dragging === 1) p1.y = yv; else p2.y = yv;
      drawFit();
      ev.preventDefault();
    }
    fit.addEventListener("pointerdown", function (ev) {
      var p = C6.pt(fit, ev);
      var d1 = Math.sqrt(Math.pow(p.x - XT(p1.x), 2) + Math.pow(p.y - YT(p1.y), 2));
      var d2 = Math.sqrt(Math.pow(p.x - XT(p2.x), 2) + Math.pow(p.y - YT(p2.y), 2));
      dragging = d1 < d2 ? 1 : 2;
      if (fit.setPointerCapture && ev.pointerId !== undefined) fit.setPointerCapture(ev.pointerId);
      move(ev);
      ev.preventDefault();
    });
    fit.addEventListener("pointermove", move);
    fit.addEventListener("pointerup", function () { dragging = -1; });
    fit.addEventListener("pointercancel", function () { dragging = -1; });
    $("snapBtn").addEventListener("click", function () {
      p1 = { x: 22, y: kFit * 22 + bFit };
      p2 = { x: 33, y: kFit * 33 + bFit };
      drawFit();
    });
    $("resetLine").addEventListener("click", function () {
      p1 = { x: 22, y: 108 };
      p2 = { x: 33, y: 176 };
      drawFit();
    });
    drawFit();
  }
})();
"""
