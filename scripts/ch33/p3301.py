# -*- coding: utf-8 -*-
from _trig import rad

TITLE = "平行投影与中心投影"
SUBTITLE = "太阳光的光线互相平行，灯光的光线交于一点；影子跟着光源的位置变。"

SECTION_01 = r"""
<section id="s1">
  <div class="sec-head"><span class="sec-no">01</span><h2>中心投影：光线从一点发出</h2></div>
  <p class="sec-sub">拖动地面上的影子端点（按 1 m 吸附），点光源会沿着同一条光线移动，影子随之变长或变短。</p>
  <div class="stage sim-stage"><svg id="centralStage" viewBox="0 0 680 380" role="img" aria-label="中心投影：拖动影子端点看点光源"></svg></div>
  <p class="trig-readout" id="centralRead"></p>
  <p class="note">竿高固定 3 m。影子端点向左拖近，光源离竿更近，影子变短；向右拖远，影子变长。所有光线都经过同一个点光源。</p>
</section>
"""

SECTION_02 = r"""
<section id="s2">
  <div class="sec-head"><span class="sec-no">02</span><h2>平行投影：太阳光的光线互相平行</h2></div>
  <p class="sec-sub">拖动滑杆改变太阳高度角，竿高仍是 3 m，看影长怎样跟着变。</p>
  <div class="stage sim-stage"><svg id="parallelStage" viewBox="0 0 680 380" role="img" aria-label="平行投影：太阳高度角与影长"></svg></div>
  <div class="slider-row">
    <label for="sunAngle">太阳高度角</label>
    <input id="sunAngle" type="range" min="30" max="60" step="15" value="45">
    <span class="slider-val" id="sunVal">45°</span>
  </div>
  <div class="preset-row" id="sunPresets">
    <button class="btn opt" type="button" data-preset="30">30°</button>
    <button class="btn opt" type="button" data-preset="45">45°</button>
    <button class="btn opt" type="button" data-preset="60">60°</button>
  </div>
  <p class="trig-readout" id="sunRead"></p>
  <p class="note">太阳高度角越大，光线越“陡”，影子越短。同一时刻，两根不同高的竿，影长与竿高的比相同。</p>
</section>
"""

SECTION_03 = r"""
<section id="s3">
  <div class="sec-head"><span class="sec-no">03</span><h2>两种投影放在一起比</h2></div>
  <table class="trig-table">
    <tr><th>项目</th><th>平行投影</th><th>中心投影</th></tr>
    <tr><td>光线</td><td>互相平行（太阳光）</td><td>交于一点（灯光）</td></tr>
    <tr><td>影长规律</td><td>同一时刻，影长与物高成比例</td><td>随光源位置改变，不成固定比例</td></tr>
    <tr><td>画图</td><td>画一组平行线</td><td>画从点光源出发的射线</td></tr>
  </table>
  <div class="conclusion">判断的关键不是“有没有影子”，而是<b>光线是否互相平行</b>：太阳光下是平行投影，灯光下是中心投影。</div>
</section>
"""

SECTION_04 = r"""
<section id="s4">
  <div class="sec-head"><span class="sec-no">04</span><h2>三个常见错误，先挡住</h2></div>
  <div class="trig-warn">
    <div class="item"><b>错误 1：把灯光当太阳光。</b> 灯光的光线从一点发出，影子会随光源位置改变，不能用“物高∶影长”的固定比例。</div>
    <div class="item"><b>错误 2：认为影子一定比物体长。</b> 太阳高度角为 60° 时，3 m 的竿影子只有 √3 m，比竿短。</div>
    <div class="item"><b>错误 3：把影长与物高相加。</b> 平行投影里两者成比例，应该写“物高∶影长＝物高∶影长”，不是相加。</div>
  </div>
</section>
"""

GOAL = "先拖影子端点看中心投影，再用滑杆看平行投影的影长变化；分清“光线交于一点”和“光线互相平行”。对应课本 p71–72。"

SUMMARY = r"""
<section id="s5">
  <div class="sec-head"><span class="sec-no">05</span><h2>小结：先看光线，再算影长</h2></div>
  <div class="sim-grid">
    <div class="sim-card"><h3>平行投影</h3><p>太阳光，光线互相平行；同一时刻，物高与影长成比例。</p></div>
    <div class="sim-card"><h3>中心投影</h3><p>灯光，光线交于一点；光源位置改变，影长跟着改变。</p></div>
    <div class="sim-card"><h3>正投影</h3><p>投影线垂直于投影面时，叫正投影；下一屏专门研究它。</p></div>
  </div>
  <div class="sim-tip">易错：先判断光线是否平行，再决定用“比例”还是“光线交点”来作图。</div>
</section>
"""

TEACH = r"""
<div class="teach-only">
  <h3>教师备注</h3>
  <p>第一屏先让学生拖影子端点，观察光源也沿着光线移动：所有光线都经过同一个点，这就是中心投影。第二屏再换成太阳光，滑杆只改高度角，光线始终保持平行。</p>
  <p>不要把“影子”直接等同于“视图”。影子是投影，视图是正投影；下一节的正投影才是三视图的基础。</p>
  <p>长春落点：2021 年第 3 题由三视图判断圆柱，2022 年第 1 题判断主视图，2024 年第 2 题由航拍图判断俯视图，2025 年第 2 题识别圆锥。本页把“看光线、看方向”的底子打牢。</p>
</div>
"""

QUIZ = [
    ("平行投影的光线（　）", ["互相平行", "交于一点", "互相垂直", "没有方向"], 0,
     "太阳光可看作平行光，所以平行投影的光线互相平行。"),
    ("中心投影的光线（　）", ["互相平行", "交于一点", "都垂直于地面", "都水平"], 1,
     "灯光从一点发出，中心投影的光线交于这个点光源。"),
    ("同一时刻，竿高 2 m 的影长是 3 m；竿高 4 m 的影长是（　）", ["3 m", "4 m", "6 m", "8 m"], 2,
     "平行投影中物高与影长成比例：2∶3＝4∶6，所以影长是 6 m。"),
    ("下列现象属于平行投影的是（　）", ["路灯下人的影子", "手电筒照出的手影", "太阳光下旗杆的影子", "台灯下书的影子"], 2,
     "太阳光的光线互相平行，属于平行投影；其余是点光源形成的中心投影。"),
    ("中心投影中，点光源离物体越近，影子通常（　）", ["越短", "越长", "不变", "消失"], 0,
     "同一高度下，光源向物体靠近，光线与地面的夹角变大，影子变短。"),
]


SCRIPT = r"""
(function () {
  "use strict";
  var S = window.SIM;

  function radHTML(n) {
    return '<span class="rad"><span class="sym">√</span><span class="body">' + n + "</span></span>";
  }

  /* ---------- 中心投影 ---------- */
  var cStage = document.getElementById("centralStage");
  var cRead = document.getElementById("centralRead");
  var cArt = S.el("g", {}, cStage);
  var A = [200, 320], Tp = [200, 200], SC = 40;
  var shadowM = 4;
  var hit = S.handle(cStage, A[0] + shadowM * SC, 320, 1);

  function drawCentral() {
    cArt.innerHTML = "";
    S.seg(cArt, [50, 320], [630, 320], "sim-ground");
    for (var n = 1; n <= 8; n++) {
      var tx = A[0] + n * SC;
      S.seg(cArt, [tx, 314], [tx, 326], "sim-grid-line");
      S.txt(cArt, tx, 344, String(n), "sim-arc-txt");
    }
    var sx = A[0] + shadowM * SC;
    S.seg(cArt, [A[0], 320], [sx, 320], "sim-shadow");
    S.seg(cArt, [A[0], 320], [Tp[0], Tp[1]], "sim-seg--brand");
    S.dot(cArt, Tp[0], Tp[1], "sim-dot");
    S.txt(cArt, A[0] - 14, 340, "A", "sim-vertex", "end");
    S.txt(cArt, Tp[0] - 14, Tp[1] - 6, "B", "sim-vertex", "end");

    var k = 0.55;
    var lx = Tp[0] + k * (Tp[0] - sx);
    var ly = Tp[1] + k * (Tp[1] - 320);
    S.el("circle", { cx: S.fmt(lx), cy: S.fmt(ly), r: 17, class: "proj-glow" }, cArt);
    S.dot(cArt, lx, ly, "sim-dot--soft", 6);
    S.txt(cArt, lx + 20, ly - 8, "点光源", "sim-arc-txt", "start");
    S.seg(cArt, [lx, ly], [sx, 320], "sim-ray");
    S.seg(cArt, [lx, ly], [A[0], 320], "sim-ray");

    S.side(cArt, [A[0], 320], [Tp[0], Tp[1]], "3 m", "sim-side--big", 20);
    S.txt(cArt, (A[0] + sx) / 2, 364, "影子 " + shadowM + " m", "sim-arc-txt");
    S.dot(cArt, sx, 320, "sim-dot--soft");

    cRead.innerHTML = "竿高 <b>3 m</b>，影子 <b>" + shadowM + " m</b>；影长∶竿高＝<b>" +
      shadowM + "∶3</b>。所有光线都经过左边的点光源。";
    hit.setAttribute("cx", sx);
    hit.setAttribute("cy", 320);
  }

  S.drag(cStage, hit, function (x) {
    var n = Math.round((x - A[0]) / SC);
    n = Math.max(1, Math.min(8, n));
    if (n !== shadowM) {
      shadowM = n;
      drawCentral();
    }
  });
  drawCentral();

  /* ---------- 平行投影 ---------- */
  var pStage = document.getElementById("parallelStage");
  var pArt = S.el("g", {}, pStage);
  var sun = document.getElementById("sunAngle");
  var sunVal = document.getElementById("sunVal");
  var sunRead = document.getElementById("sunRead");
  var presets = document.querySelectorAll("#sunPresets [data-preset]");

  function ray(g, xg, lpx) {
    var yG = 320, yTop = 30, xTop = xg - (yG - yTop) * lpx / 120;
    if (xTop < 20) {
      xTop = 20;
      yTop = yG - (xg - 20) * 120 / lpx;
    }
    S.seg(g, [xTop, yTop], [xg, yG], "sim-sun");
  }

  function drawParallel() {
    var deg = Number(sun.value);
    var th = deg * Math.PI / 180;
    var lpx = 120 / Math.tan(th);
    var sx = A[0] + lpx;
    pArt.innerHTML = "";
    S.seg(pArt, [60, 320], [640, 320], "sim-ground");
    for (var n = 1; n <= 6; n++) {
      var tx = A[0] + n * SC;
      S.seg(pArt, [tx, 314], [tx, 326], "sim-grid-line");
      S.txt(pArt, tx, 344, String(n), "sim-arc-txt");
    }
    S.seg(pArt, [A[0], 320], [Tp[0], Tp[1]], "sim-seg--brand");
    S.dot(pArt, Tp[0], Tp[1], "sim-dot");
    S.txt(pArt, A[0] - 14, 340, "A", "sim-vertex", "end");
    S.txt(pArt, Tp[0] - 14, Tp[1] - 6, "B", "sim-vertex", "end");
    var offs = [-120, -60, 0, 60, 120], i;
    for (i = 0; i < offs.length; i++) ray(pArt, sx + offs[i], lpx);
    S.seg(pArt, [A[0], 320], [sx, 320], "sim-shadow");
    S.dot(pArt, sx, 320, "sim-dot--soft");
    S.side(pArt, [A[0], 320], [Tp[0], Tp[1]], "3 m", "sim-side--big", 20);
    S.txt(pArt, (A[0] + sx) / 2, 364, "影长", "sim-arc-txt");
    S.txt(pArt, 520, 28, "太阳光线互相平行", "sim-arc-txt");

    sunVal.textContent = deg + "°";
    var value;
    if (deg === 30) value = "3" + radHTML("3");
    else if (deg === 45) value = "3";
    else value = radHTML("3");
    sunRead.innerHTML = "太阳高度角 <b>" + deg + "°</b>：竿高 3 m，影长＝3÷tan " + deg +
      "°＝<b>" + value + " m</b>。" +
      (deg === 30 ? "影长比竿高长。" : deg === 45 ? "影长与竿高相等。" : "影长比竿高短。");
    for (var p = 0; p < presets.length; p++) {
      presets[p].classList.toggle("is-on", Number(presets[p].getAttribute("data-preset")) === deg);
    }
  }

  sun.addEventListener("input", drawParallel);
  for (var pi = 0; pi < presets.length; pi++) {
    presets[pi].addEventListener("click", function () {
      sun.value = this.getAttribute("data-preset");
      drawParallel();
    });
  }
  drawParallel();
})();
"""
