# -*- coding: utf-8 -*-
TITLE = "相似三角形的应用"
SUBTITLE = "测高、影长、平面镜三个情境共用一个相似模型；先找相似，再列比例。"

SECTION_01 = r"""
<section id="s1">
  <div class="sec-head"><span class="sec-no">01</span><h2>测高：同一时刻，竿与树影长成比例</h2></div>
  <p class="sec-sub">竿高 2、竿影 3；拖树影 3、6、9、12，看树高怎么变。太阳光线平行，两个直角三角形相似。</p>
  <div class="stage sim-stage"><svg id="sunStage" viewBox="0 0 680 420" role="img" aria-label="同一时刻竿影与树影"></svg></div>
  <div class="slider-row">
    <label for="treeShadow">树影长</label>
    <input id="treeShadow" type="range" min="3" max="12" step="3" value="9" aria-label="树影长">
    <span class="slider-val" id="treeShadowVal">9</span>
  </div>
  <div class="sim-keyrow">
    <div class="sim-key"><small>竿高 : 竿影</small><b>2 : 3</b></div>
    <div class="sim-key"><small>树高 : 树影</small><b id="ratioText">6 : 9</b></div>
    <div class="sim-key"><small>树高</small><b id="treeHeight">6</b></div>
  </div>
  <p class="note" id="sunNote"></p>
</section>
"""

SECTION_02 = r"""
<section id="s2">
  <div class="sec-head"><span class="sec-no">02</span><h2>平面镜：入射角等于反射角，构造相似</h2></div>
  <p class="sec-sub">人眼高 2、人到镜 3；拖镜到树的距离 3、6、9、12，看树高。镜面把两条视线连成一条直线。</p>
  <div class="stage sim-stage"><svg id="mirrorStage" viewBox="0 0 680 400" role="img" aria-label="平面镜测树高"></svg></div>
  <div class="slider-row">
    <label for="mirrorDist">镜到树的距离</label>
    <input id="mirrorDist" type="range" min="3" max="12" step="3" value="9" aria-label="镜到树的距离">
    <span class="slider-val" id="mirrorDistVal">9</span>
  </div>
  <div class="sim-keyrow">
    <div class="sim-key"><small>人眼高 : 人到镜</small><b>2 : 3</b></div>
    <div class="sim-key"><small>树高 : 镜到树</small><b id="mRatio">6 : 9</b></div>
    <div class="sim-key"><small>树高</small><b id="mHeight">6</b></div>
  </div>
  <p class="note" id="mirrorNote"></p>
</section>
"""

SECTION_03 = r"""
<section id="s3">
  <div class="sec-head"><span class="sec-no">03</span><h2>反求影长：把比例式倒过来用</h2></div>
  <p class="sec-sub">树高 8、树影 12，同一时刻竿高 2，求竿影。先写「竿高/竿影＝树高/树影」，再代入。</p>
  <div class="sim-steps" id="appSteps">
    <div class="sim-step is-on"><span class="sn">1</span><div><b>找相似</b><p>太阳光线平行，竿、竿影与树、树影各组成一个直角三角形，两三角形相似。</p><div class="basis">依据：同一时刻太阳光线平行，两个直角三角形的锐角相等，AA 判定。</div></div></div>
    <div class="sim-step"><span class="sn">2</span><div><b>列比例</b><p>竿高/竿影＝树高/树影，即 2/x＝8/12。</p><div class="basis">依据：相似三角形对应边成比例，竖边对竖边、影长对影长。</div></div></div>
    <div class="sim-step"><span class="sn">3</span><div><b>解方程</b><p>8x＝2×12＝24，所以 x＝3。</p><div class="basis">依据：比例的基本性质，交叉相乘得 8x＝24。</div></div></div>
    <div class="sim-step"><span class="sn">4</span><div><b>检验</b><p>竿影 3，竿高 2；树影 12，树高 8。2/3＝8/12，比值都是 2/3。</p><div class="basis">依据：把答案代回原比例式，两边相等；长度单位要统一。</div></div></div>
  </div>
  <div class="ctrl" style="margin-top:10px"><button class="btn" id="appNext" type="button">下一步</button><span class="hint" id="appCount">第 1 / 4 步</span></div>
  <div class="conclusion">答案：竿影 3。</div>
</section>
"""

GOAL = "测高、平面镜、反求影长三个情境共用一个相似模型；最后用四步建模把过程写完整。对应课本 p40–44。"

SUMMARY = r"""
<section id="s4">
  <div class="sec-head"><span class="sec-no">04</span><h2>小结：先找相似，再列比例</h2></div>
  <div class="sim-grid">
    <div class="sim-card"><h3>测高</h3><p>同一时刻，物高与影长成比例：竿高/竿影＝树高/树影。</p></div>
    <div class="sim-card"><h3>平面镜</h3><p>入射角等于反射角，人眼、镜子、树顶连成一条直线，得到两个相似直角三角形。</p></div>
    <div class="sim-card"><h3>建模四步</h3><p>找相似 → 列比例 → 解方程 → 检验单位与答案。</p></div>
  </div>
  <div class="sim-tip">易错：单位不统一就代数字；不是同一时刻却用「同一时刻」的结论；平面镜题把「人到镜」与「镜到树」相加当成一条直角边。先画图，标清每一条边属于哪个三角形。</div>
</section>
"""

TEACH = r"""
<div class="teach-only">
  <h3>教师备注</h3>
  <p>测高与平面镜都用整数：2、3、9、6，学生可以口算。先让学生说「哪两个三角形相似」，再写比例；比例式写对，答案自然出来。反求影长用四步，最后一步一定要代回检验。</p>
  <p>长春落点：2025 年第 7 题折纸考平行线分线段成比例；相似的实际应用常以测高、影长为背景，与三角函数、圆结合。本页只做模型迁移，不堆题。</p>
</div>
"""

QUIZ = [
    ("同一时刻，竿高 2、竿影 3，树影 9，则树高是（　）", ["4", "5", "6", "7"], 2,
     "2/3＝h/9，交叉相乘得 3h＝18，h＝6。"),
    ("人眼高 2、人到镜 3、镜到树 9，则树高是（　）", ["4", "6", "8", "12"], 1,
     "2/3＝h/9，得 h＝6；注意竖边对竖边、水平距离对水平距离。"),
    ("树高 8、树影 12，同一时刻竿高 2，则竿影是（　）", ["2", "3", "4", "6"], 1,
     "2/x＝8/12，交叉相乘得 8x＝24，x＝3。"),
    ("同一时刻，物体的高与影长（　）", ["相等", "成正比例", "成反比例", "没有关系"], 1,
     "太阳光线平行，物高与影长组成的直角三角形相似，所以物高与影长成正比例。"),
    ("平面镜测高能成立的关键是（　）", ["镜面水平", "入射角等于反射角", "人必须站在镜子上", "树必须比人高"], 1,
     "入射角等于反射角，视线经镜面反射后与树顶共线，才能构造两个相似直角三角形。"),
]

BODY = r"""
<div class="wrap">
  <header class="hero">
    <div class="eyebrow">相似 · 2024 人教版 · 九下第 31 章</div>
    <h1>相似三角形的应用</h1>
    <p class="lead">三屏：<b>测高</b>、<b>平面镜</b>、<b>反求影长</b>；外加四步建模。</p>
    <div class="chips"><span class="chip">竿高与影长</span><span class="chip">平面镜</span><span class="chip">建模四步</span><span class="chip">单位检验</span><span class="chip">5 题检测</span><span class="chip">单文件 · 断网可用</span></div>
    <div class="goal">测高、平面镜、反求影长三个情境共用一个相似模型；最后用四步建模把过程写完整。对应课本 p40–44。</div>
  </header>
  __SECTIONS__
  __TEACH__
  __SUMMARY__
  __QUIZ__
  __FOOT__
</div>
__SCRIPT__
"""

SCRIPT = r"""
(function () {
  "use strict";
  var S = window.SIM;
  var sunStage = document.getElementById("sunStage");
  var treeShadow = document.getElementById("treeShadow");
  var U = 30;

  function drawSun(sd) {
    sunStage.innerHTML = "";
    var g = S.el("g", {}, sunStage);
    var ground = 360;
    var poleX = 80, poleH = 2 * U, poleS = 3 * U;
    var treeX = 300, treeH = 2 * sd / 3 * U, treeS = sd * U;
    S.seg(g, [30, ground], [650, ground], "sim-ground");
    S.seg(g, [poleX, ground], [poleX, ground - poleH], "sim-seg--brand");
    S.seg(g, [poleX, ground], [poleX + poleS, ground], "sim-shadow");
    S.seg(g, [poleX, ground - poleH], [poleX + poleS, ground], "sim-sun");
    S.seg(g, [treeX, ground], [treeX, ground - treeH], "sim-seg--brand");
    S.seg(g, [treeX, ground], [treeX + treeS, ground], "sim-shadow");
    S.seg(g, [treeX, ground - treeH], [treeX + treeS, ground], "sim-sun");
    S.txt(g, poleX - 12, ground - poleH / 2, "2", "sim-side--big", "end");
    S.txt(g, poleX + poleS / 2, ground + 20, "3", "sim-side--big");
    S.txt(g, treeX - 12, ground - treeH / 2, String(treeH / U), "sim-side--big", "end");
    S.txt(g, treeX + treeS / 2, ground + 20, String(sd), "sim-side--big");
    S.txt(g, treeX + 10, ground - treeH - 10, "树高 " + (treeH / U), "sim-arc-txt", "start");
    document.getElementById("treeShadowVal").textContent = String(sd);
    document.getElementById("ratioText").textContent = (2 * sd / 3) + " : " + sd;
    document.getElementById("treeHeight").textContent = String(2 * sd / 3);
    document.getElementById("sunNote").textContent =
      "竿高/竿影＝2/3；树高/树影＝" + (2 * sd / 3) + "/" + sd + "＝2/3。两个比值相等，所以树高＝" + (2 * sd / 3) + "。";
  }
  treeShadow.addEventListener("input", function () { drawSun(Number(treeShadow.value)); });
  drawSun(9);

  var mirrorStage = document.getElementById("mirrorStage");
  var mirrorDist = document.getElementById("mirrorDist");
  var UU = 20;

  function drawMirror(dd) {
    mirrorStage.innerHTML = "";
    var g = S.el("g", {}, mirrorStage);
    var ground = 340, mx = 160, px = 100, eyeH = 2 * UU;
    var tx = mx + dd * UU, th = 2 * dd / 3 * UU;
    S.seg(g, [30, ground], [650, ground], "sim-ground");
    S.seg(g, [px, ground], [px, ground - eyeH], "sim-seg--brand");
    S.dot(g, px, ground - eyeH, "sim-dot");
    S.seg(g, [mx, ground], [mx, ground - 14], "sim-mirror");
    S.seg(g, [mx, ground], [tx, ground], "sim-seg--dash");
    S.seg(g, [px, ground - eyeH], [mx, ground], "sim-sun");
    S.seg(g, [mx, ground], [tx, ground - th], "sim-sun");
    S.seg(g, [tx, ground], [tx, ground - th], "sim-seg--brand");
    S.txt(g, px - 10, ground - eyeH / 2, "2", "sim-side--big", "end");
    S.txt(g, (px + mx) / 2, ground + 20, "3", "sim-side--big");
    S.txt(g, mx + dd * UU / 2, ground + 20, String(dd), "sim-side--big");
    S.txt(g, tx - 10, ground - th / 2, String(2 * dd / 3), "sim-side--big", "end");
    S.txt(g, mx - 4, ground + 34, "镜", "sim-arc-txt");
    document.getElementById("mirrorDistVal").textContent = String(dd);
    document.getElementById("mRatio").textContent = (2 * dd / 3) + " : " + dd;
    document.getElementById("mHeight").textContent = String(2 * dd / 3);
    document.getElementById("mirrorNote").textContent =
      "人到镜 3、镜到树 " + dd + "；人眼高/人到镜＝2/3，树高/镜到树＝" + (2 * dd / 3) + "/" + dd + "。所以树高＝" + (2 * dd / 3) + "。";
  }
  mirrorDist.addEventListener("input", function () { drawMirror(Number(mirrorDist.value)); });
  drawMirror(9);

  S.steps("appSteps", "appNext", "appCount");
})();
"""
