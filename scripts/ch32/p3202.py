# -*- coding: utf-8 -*-
from _trig import frac, rad

TITLE = "余弦 cos A、正切 tan A"
SUBTITLE = "同一个直角三角形里，邻边比斜边是 cos A，对边比邻边是 tan A；三个比一起看，关系自然出来。"

SECTION_01 = r"""
<section id="s1">
  <div class="sec-head"><span class="sec-no">01</span><h2>三个比，各取两条边</h2></div>
  <p class="sec-sub">点一个比，图上对应的两条边会加粗。先看清每个比用了哪两条边。</p>
  <div class="trig-angles" id="ratioChoices">
    <button class="opt is-on" type="button" data-ratio="sin">sin A＝对边/斜边</button>
    <button class="opt" type="button" data-ratio="cos">cos A＝邻边/斜边</button>
    <button class="opt" type="button" data-ratio="tan">tan A＝对边/邻边</button>
  </div>
  <div class="stage sim-stage"><svg id="ratioStage" viewBox="0 0 680 340" role="img" aria-label="3-4-5 直角三角形中的三个三角比"></svg></div>
  <p class="trig-readout" id="ratioRead"></p>
  <div class="trig-legend"><span><i></i>红线 / 蓝线：当前这个比用到的两条边</span></div>
</section>
"""

SECTION_02 = r"""
<section id="s2">
  <div class="sec-head"><span class="sec-no">02</span><h2>tan A 与 sin A、cos A 的关系</h2></div>
  <p class="sec-sub">不背新公式，用 3-4-5 三角形现场推：先写三个比，再做一次分式除法。</p>
  <div class="sim-steps" id="relSteps">
    <div class="sim-step is-on"><span class="sn">1</span><div><b>先写三个比</b><p>sin A＝BC/AB＝3/5，cos A＝AC/AB＝4/5，tan A＝BC/AC＝3/4。</p><div class="basis">依据：正弦、余弦、正切的定义。</div></div></div>
    <div class="sim-step"><span class="sn">2</span><div><b>把 tan A 写成两个比相除</b><p>tan A＝BC/AC＝(BC/AB)÷(AC/AB)＝sin A÷cos A。</p><div class="basis">依据：同分母的两个分数相除，等于分子相除；也可以直接约去 AB。</div></div></div>
    <div class="sim-step"><span class="sn">3</span><div><b>用数字验一次</b><p>sin A÷cos A＝(3/5)÷(4/5)＝3/4＝tan A。</p><div class="basis">依据：除以一个分数，等于乘它的倒数。</div></div></div>
    <div class="sim-step"><span class="sn">4</span><div><b>再看平方和</b><p>sin²A＋cos²A＝(3/5)²＋(4/5)²＝9/25＋16/25＝1。</p><div class="basis">依据：BC²＋AC²＝AB²（勾股定理），两边同除以 AB²。</div></div></div>
  </div>
  <div class="ctrl" style="margin-top:10px"><button class="btn" id="relNext" type="button">下一步</button><span class="hint" id="relCount">第 1 / 4 步</span></div>
  <div class="trig-formula">
    <div class="line"><b>tan A</b> ＝ %s</div>
    <div class="line"><b>sin²A＋cos²A</b> ＝ 1（由勾股定理推出）</div>
  </div>
</section>
""" % frac("sin A", "cos A")

SECTION_03 = r"""
<section id="s3">
  <div class="sec-head"><span class="sec-no">03</span><h2>角变大，三个比怎么变</h2></div>
  <p class="sec-sub">拖动滑杆让 ∠A 从 10° 走到 80°，斜边保持 10 不变，只看三个比的变化趋势。</p>
  <div class="stage sim-stage"><svg id="trendStage" viewBox="0 0 680 380" role="img" aria-label="锐角变化时三个三角比的趋势"></svg></div>
  <div class="slider-row">
    <label for="trigAngle">∠A 的度数</label>
    <input id="trigAngle" type="range" min="10" max="80" step="1" value="30" aria-label="角 A 的度数">
    <span class="slider-val" id="trigAngleVal">30°</span>
  </div>
  <div class="trig-angles" id="trigPresets">
    <button class="opt" type="button" data-deg="30">30°</button>
    <button class="opt" type="button" data-deg="45">45°</button>
    <button class="opt" type="button" data-deg="60">60°</button>
  </div>
  <p class="trig-readout" id="trendRead"></p>
  <div class="conclusion">∠A 增大时，<b>sin A 增大、tan A 增大，cos A 减小</b>；三个比都在 0 到 1 之间（tan 可以超过 1）。</div>
</section>
"""

SECTION_04 = r"""
<section id="s4">
  <div class="sec-head"><span class="sec-no">04</span><h2>易错：对边、邻边跟着角走</h2></div>
  <div class="trig-warn">
    <div class="item"><b>错误 1：把“横着的边”当邻边。</b> 对边、邻边是相对某个锐角说的；把三角形转一下，横竖会变，但 ∠A 的对边仍是 BC。</div>
    <div class="item"><b>错误 2：tan A 里混进斜边。</b> tan A 只用对边和邻边：tan A＝BC/AC，不带 AB。</div>
    <div class="item"><b>错误 3：sin A 与 cos A 写反。</b> sin 用对边，cos 用邻边；两个分母都是斜边，分子不同。</div>
  </div>
</section>
"""

GOAL = "先点选三个比看清用哪两条边，再推出 tan A＝sin A/cos A，最后用滑杆看角变大时的增减趋势。对应课本 p45–46。"

SUMMARY = r"""
<section id="s5">
  <div class="sec-head"><span class="sec-no">05</span><h2>小结：三个比，两张“边卡”</h2></div>
  <div class="sim-grid">
    <div class="sim-card"><h3>sin 与 cos</h3><p>都拿斜边作分母：sin A＝对边/斜边，cos A＝邻边/斜边。</p></div>
    <div class="sim-card"><h3>tan</h3><p>只拿两条直角边：tan A＝对边/邻边＝sin A/cos A。</p></div>
    <div class="sim-card"><h3>增减趋势</h3><p>锐角增大时，sin A、tan A 增大，cos A 减小。</p></div>
  </div>
  <div class="sim-tip">易错：tan A 没有斜边；判断“对边/邻边”时，先盯住角 A，再看它对面和旁边分别是谁。</div>
</section>
"""

TEACH = r"""
<div class="teach-only">
  <h3>教师备注</h3>
  <p>先让学生点三个按钮，把“同一个三角形、三条边、三个比”对应起来；不要一上来写六个公式。学生能指着图说“sin 用 BC 和 AB”再往下。</p>
  <p>tan A＝sin A/cos A 不要求背，现场用 3-4-5 推一遍；平方和也只做数字验证，不扩展成恒等变换题。</p>
  <p>趋势屏的关键是“斜边不变，角变大”：对边变长、邻边变短，所以 sin、tan 增大，cos 减小。让学生先预测再拖滑杆，出现反差再解释。</p>
</div>
"""

QUIZ = [
    ("在 Rt△ABC 中，∠C＝90°，AC＝8，BC＝6，则 cos A 等于（　）", ["3/5", "4/5", "3/4", "4/3"], 1,
     "AB＝10，∠A 的邻边是 AC＝8，所以 cos A＝8/10＝4/5。"),
    ("在 Rt△ABC 中，∠C＝90°，AC＝8，BC＝6，则 tan A 等于（　）", ["3/5", "4/5", "3/4", "4/3"], 2,
     "tan A＝对边/邻边＝BC/AC＝6/8＝3/4。"),
    ("锐角 A 增大时，sin A 的变化是（　）", ["增大", "减小", "不变", "先增后减"], 0,
     "斜边不变时，角越大，对边越长，所以 sin A 增大。"),
    ("锐角 A 增大时，cos A 的变化是（　）", ["增大", "减小", "不变", "先减后增"], 1,
     "角越大，邻边越短，所以 cos A 减小。"),
    ("已知 sin A＝3/5，cos A＝4/5，则 tan A 等于（　）", ["3/4", "4/3", "3/5", "4/5"], 0,
     "tan A＝sin A/cos A＝(3/5)÷(4/5)＝3/4。"),
]

SCRIPT = r"""
(function () {
  "use strict";
  var S = window.SIM, T = window.TRIG;
  var stage = document.getElementById("ratioStage");
  var read = document.getElementById("ratioRead");
  var art = S.el("g", {}, stage);
  var over = S.el("g", {}, stage);
  var A = [80, 300], C = [240, 300], B = [240, 180];

  S.tri(art, [A, B, C], "sim-tri--soft");
  S.right(art, C, A, B, 14);
  S.arc(art, A, B, C, 34, "A");
  S.txt(art, A[0] - 14, A[1] + 20, "A", "sim-vertex", "end");
  S.txt(art, B[0] + 12, B[1] - 6, "B", "sim-vertex", "start");
  S.txt(art, C[0] + 4, C[1] + 22, "C", "sim-vertex", "start");
  S.side(art, B, C, "3", "sim-side--big", -16);
  S.side(art, A, C, "4", "sim-side--big", 18);
  S.side(art, A, B, "5", "sim-side--big", 18);

  function draw(mode) {
    over.innerHTML = "";
    if (mode === "sin") {
      S.seg(over, B, C, "trig-hl");
      S.seg(over, A, B, "trig-hl2");
      read.innerHTML = "<b>sin A</b>＝对边/斜边＝" + T.frac("BC", "AB") + "＝" + T.frac(3, 5) + "＝0.6。只用了 BC 与 AB 两条边。";
    } else if (mode === "cos") {
      S.seg(over, A, C, "trig-hl");
      S.seg(over, A, B, "trig-hl2");
      read.innerHTML = "<b>cos A</b>＝邻边/斜边＝" + T.frac("AC", "AB") + "＝" + T.frac(4, 5) + "＝0.8。分母仍是斜边 AB。";
    } else {
      S.seg(over, B, C, "trig-hl");
      S.seg(over, A, C, "trig-hl2");
      read.innerHTML = "<b>tan A</b>＝对边/邻边＝" + T.frac("BC", "AC") + "＝" + T.frac(3, 4) + "＝0.75。这里没有斜边 AB。";
    }
  }
  document.getElementById("ratioChoices").addEventListener("click", function (e) {
    var b = e.target.closest("button[data-ratio]");
    if (!b) return;
    Array.prototype.forEach.call(this.querySelectorAll("button"), function (n) { n.classList.remove("is-on"); });
    b.classList.add("is-on");
    draw(b.getAttribute("data-ratio"));
  });
  draw("sin");

  var trend = document.getElementById("trendStage");
  var slider = document.getElementById("trigAngle");
  var val = document.getElementById("trigAngleVal");
  var trendRead = document.getElementById("trendRead");
  var A2 = [90, 330], L = 200;

  function drawTrend(deg) {
    trend.innerHTML = "";
    var g = S.el("g", {}, trend);
    var r = deg * Math.PI / 180;
    var C2 = [A2[0] + L * Math.cos(r), A2[1]];
    var B2 = [C2[0], A2[1] - L * Math.sin(r)];
    S.tri(g, [A2, B2, C2], "sim-tri--soft");
    S.right(g, C2, A2, B2, 12);
    S.arc(g, A2, B2, C2, 40, deg + "°");
    S.txt(g, A2[0] - 14, A2[1] + 20, "A", "sim-vertex", "end");
    S.txt(g, B2[0] + 12, B2[1] - 4, "B", "sim-vertex", "start");
    S.txt(g, C2[0] + 4, C2[1] + 22, "C", "sim-vertex", "start");
    S.side(g, A2, B2, "10", "sim-side--big", -16);
    val.textContent = deg + "°";
    var sn = Math.sin(r), cs = Math.cos(r), tn = Math.tan(r);
    trendRead.innerHTML = "∠A＝" + deg + "°：<b>sin A＝" + T.fix(sn, 3) + "</b>，<b>cos A＝" + T.fix(cs, 3) +
      "</b>，<b>tan A＝" + T.fix(tn, 3) + "</b>。角越大，对边越长、邻边越短。";
  }
  slider.addEventListener("input", function () { drawTrend(Number(slider.value)); });
  document.getElementById("trigPresets").addEventListener("click", function (e) {
    var b = e.target.closest("button[data-deg]");
    if (!b) return;
    slider.value = b.getAttribute("data-deg");
    drawTrend(Number(slider.value));
  });
  drawTrend(30);
  S.steps("relSteps", "relNext", "relCount");
})();
"""
