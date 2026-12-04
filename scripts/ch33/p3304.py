# -*- coding: utf-8 -*-

TITLE = "由三视图还原几何体"
SUBTITLE = "先由俯视图定位置，再由主视图定左右高度、左视图定前后高度；点格子把 4 个小立方体搭出来。"

SECTION_01 = r"""
<section id="s1">
  <div class="sec-head"><span class="sec-no">01</span><h2>先读目标三视图</h2></div>
  <p class="sec-sub">目标由 4 个相同的小立方体搭成：主视图两列高 2、1，左视图两列高 2、1，俯视图是 3 格的 L 形。</p>
  <div class="stage sim-stage"><svg id="targetStage" viewBox="0 0 680 300" role="img" aria-label="目标三视图"></svg></div>
  <div class="proj-keyrow">
    <div class="proj-key"><small>主视图</small><b>2、1</b></div>
    <div class="proj-key"><small>左视图</small><b>2、1</b></div>
    <div class="proj-key"><small>俯视图</small><b>3 格</b></div>
  </div>
</section>
"""

SECTION_02 = r"""
<section id="s2">
  <div class="sec-head"><span class="sec-no">02</span><h2>点格子，把三视图搭出来</h2></div>
  <p class="sec-sub">点 2×2 底面的格子，高度按 0→1→2 循环；右边的三视图会跟着你搭的形状实时更新。</p>
  <div class="stage sim-stage"><svg id="buildStage" viewBox="0 0 680 470" role="img" aria-label="点格子搭小立方体"></svg></div>
  <p class="trig-readout" id="buildRead"></p>
  <div class="stage sim-stage"><svg id="mineStage" viewBox="0 0 680 260" role="img" aria-label="你搭出的三视图"></svg></div>
  <div class="ctrl" style="margin-top:10px"><button class="btn" id="buildReset" type="button">重来</button><span class="hint">点格子改高度；对上目标后读数会告诉你</span></div>
</section>
"""

SECTION_03 = r"""
<section id="s3">
  <div class="sec-head"><span class="sec-no">03</span><h2>还原顺序与虚线的意义</h2></div>
  <div class="sim-grid">
    <div class="sim-card"><h3>第一步：俯视图定位置</h3><p>俯视图有几格，地面就摆几个位置；空格就是没有立方体。</p></div>
    <div class="sim-card"><h3>第二步：主视图定左右</h3><p>主视图每一列的最高数字，就是那一列（左右方向）的最高层数。</p></div>
    <div class="sim-card"><h3>第三步：左视图定前后</h3><p>左视图每一列的最高数字，对应物体从后到前各排的最高层数。</p></div>
  </div>
  <p class="proj-note">看不见的轮廓用虚线。下图是一个带孔长方体的主视图：外轮廓看得见，画实线；孔的轮廓被前面挡住，画虚线。</p>
  <svg class="proj-mini" viewBox="0 0 320 170" role="img" aria-label="带孔长方体主视图，孔用虚线">
    <rect x="40" y="30" width="220" height="110" class="proj-view"></rect>
    <rect x="110" y="65" width="80" height="40" class="proj-hidden"></rect>
    <text x="160" y="156" class="proj-rule" text-anchor="middle">看不见的孔 → 虚线</text>
  </svg>
</section>
"""

SECTION_04 = r"""
<section id="s4">
  <div class="sec-head"><span class="sec-no">04</span><h2>三个常见错误，先挡住</h2></div>
  <div class="trig-warn">
    <div class="item"><b>错误 1：主视图与左视图方向搞反。</b> 主视图看左右，左视图看前后；把左视图当主视图，就会把前后排的高度搬到左右列。</div>
    <div class="item"><b>错误 2：宽相等用错。</b> 左视图的宽对应俯视图的前后，不是主视图的左右；还原时先确认每个数字属于哪个方向。</div>
    <div class="item"><b>错误 3：小立方体个数算错。</b> 被前面挡住的立方体也要数；先按俯视图定位置，再把每列高度相加。</div>
  </div>
</section>
"""

GOAL = "先读目标三视图，再点格子搭出 4 个小立方体；用俯视图定位置、主视图定左右、左视图定前后。对应课本 p82–85。"

SUMMARY = r"""
<section id="s5">
  <div class="sec-head"><span class="sec-no">05</span><h2>小结：位置 → 左右 → 前后</h2></div>
  <div class="sim-grid">
    <div class="sim-card"><h3>位置</h3><p>俯视图决定底面哪些格子有立方体。</p></div>
    <div class="sim-card"><h3>左右高度</h3><p>主视图每列的数字，是这一列的最高层数。</p></div>
    <div class="sim-card"><h3>前后高度</h3><p>左视图每列的数字，是这一排（从后到前）的最高层数。</p></div>
  </div>
  <div class="sim-tip">数个数：把每一格的高度相加，不要只数看得见的顶面；被挡住的立方体也在里面。</div>
</section>
"""

TEACH = r"""
<div class="teach-only">
  <h3>教师备注</h3>
  <p>先让学生只看三视图，说出“底面有几格、哪一格最高”，再动手点格子。不要先给答案；学生点错时，三视图会立刻变化，让他自己发现哪一列对不上。</p>
  <p>左视图的方向是难点：左视图从左往右看，横向对应物体的前后。可以让学生站到桌子左侧实际看一看，再回到图上。</p>
  <p>长春落点：2022 年第 1 题由 5 个小正方体判断主视图，2021 年第 3 题由三视图判断几何体。本页把“视图↔立体”的双向转换做扎实。</p>
</div>
"""

QUIZ = [
    ("由三视图还原小立方体堆叠，通常先看（　）", ["主视图", "俯视图", "左视图", "右视图"], 1,
     "俯视图确定底面位置，先知道哪些格子有立方体。"),
    ("主视图主要告诉我们（　）", ["前后各排的高度", "左右各列的高度", "底面有几格", "总共有几个"], 1,
     "主视图从左到右对应物体的左右方向，每列数字是该列最高层数。"),
    ("左视图主要告诉我们（　）", ["左右各列的高度", "前后各排的高度", "底面形状", "长是多少"], 1,
     "左视图从左面看，横向对应物体的前后方向，每列数字是该排最高层数。"),
    ("三视图中看不见的轮廓应画成（　）", ["实线", "虚线", "不画", "加粗实线"], 1,
     "被挡住的棱或孔用虚线表示。"),
    ("后排高度 2、1，前排高度 1、0，共用了几个小立方体（　）", ["3 个", "4 个", "5 个", "6 个"], 1,
     "把每格高度相加：2＋1＋1＋0＝4 个。"),
]


SCRIPT = r"""
(function () {
  "use strict";
  var S = window.SIM, P = window.PROJ;

  /* ---------- 目标三视图 ---------- */
  var tStage = document.getElementById("targetStage");
  var tg = S.el("g", {}, tStage);
  var U = 34;
  P.viewHeights(tg, 70, 60, [2, 1], U, 2, "proj-target");
  P.viewTop(tg, 70, 170, [[1, 1], [1, 0]], U, "proj-target");
  P.viewHeights(tg, 210, 60, [2, 1], U, 2, "proj-target");
  S.txt(tg, 70 + U, 46, "主视图", "proj-rule");
  S.txt(tg, 70 + U, 258, "俯视图", "proj-rule");
  S.txt(tg, 210 + U, 46, "左视图", "proj-rule");
  S.txt(tg, 70 + 2 * U + 12, 60 + U, "高 2", "proj-dim", "start");
  S.txt(tg, 70 + 2 * U + 12, 170 + U, "宽 2", "proj-dim", "start");

  /* ---------- 搭建立方体 ---------- */
  var bStage = document.getElementById("buildStage");
  var bArt = S.el("g", {}, bStage);
  var mStage = document.getElementById("mineStage");
  var mArt = S.el("g", {}, mStage);
  var read = document.getElementById("buildRead");
  var reset = document.getElementById("buildReset");
  var o = [300, 300], ub = 70;
  var H = [[1, 1], [1, 1]];
  var TARGET = [[2, 1], [1, 0]];

  function frontOf(h) {
    return [Math.max(h[0][0], h[1][0]), Math.max(h[0][1], h[1][1])];
  }
  function leftOf(h) {
    return [Math.max(h[0][0], h[0][1]), Math.max(h[1][0], h[1][1])];
  }
  function topOf(h) {
    return [[h[0][0] > 0 ? 1 : 0, h[0][1] > 0 ? 1 : 0],
            [h[1][0] > 0 ? 1 : 0, h[1][1] > 0 ? 1 : 0]];
  }
  function total(h) {
    var n = 0;
    for (var y = 0; y < 2; y++) for (var x = 0; x < 2; x++) n += h[y][x];
    return n;
  }
  function same(a, b) {
    for (var y = 0; y < 2; y++) for (var x = 0; x < 2; x++) if (a[y][x] !== b[y][x]) return false;
    return true;
  }
  function topCount(h) {
    var n = 0;
    for (var y = 0; y < 2; y++) for (var x = 0; x < 2; x++) if (h[y][x] > 0) n++;
    return n;
  }

  function drawMine() {
    mArt.innerHTML = "";
    var f = frontOf(H), l = leftOf(H), tp = topOf(H);
    P.viewHeights(mArt, 60, 50, f, 30, 2, "proj-view--soft");
    P.viewTop(mArt, 60, 150, tp, 30, "proj-view--soft");
    P.viewHeights(mArt, 210, 50, l, 30, 2, "proj-view--soft");
    S.txt(mArt, 60 + 30, 42, "你的主视图", "proj-rule");
    S.txt(mArt, 60 + 30, 240, "你的俯视图", "proj-rule");
    S.txt(mArt, 210 + 30, 42, "你的左视图", "proj-rule");
  }

  function updateRead() {
    var f = frontOf(H), l = leftOf(H), tp = topCount(H);
    if (same(H, TARGET)) {
      read.innerHTML = "三个视图都对上了：共 <b>4 个</b>。主视图 <b>2、1</b>；左视图 <b>2、1</b>；俯视图 <b>3 格</b>。";
    } else {
      read.innerHTML = "你现在放了 <b>" + total(H) + " 个</b>：主视图 <b>" + f[0] + "、" + f[1] +
        "</b>；左视图 <b>" + l[0] + "、" + l[1] + "</b>；俯视图 <b>" + tp + " 格</b>。" +
        "目标是主视图 2、1，左视图 2、1，俯视图 3 格。";
    }
  }

  function drawBuild() {
    bArt.innerHTML = "";
    P.stack(bArt, o, ub, H, { counts: true });
    for (var y = 0; y < 2; y++) {
      for (var x = 0; x < 2; x++) {
        (function (cx, cy) {
          var p = P.cell(bArt, o, ub, cx, cy, H[cy][cx], "proj-cell--hit");
          p.setAttribute("data-cell", cx + "," + cy);
          p.addEventListener("click", function () {
            H[cy][cx] = (H[cy][cx] + 1) % 3;
            drawBuild();
            drawMine();
            updateRead();
          });
        })(x, y);
      }
    }
    S.txt(bArt, 300, 458, "点顶面：高度 0 → 1 → 2 循环", "proj-rule");
  }

  function redrawAll() {
    drawBuild();
    drawMine();
    updateRead();
  }

  reset.addEventListener("click", function () {
    H = [[1, 1], [1, 1]];
    redrawAll();
  });
  redrawAll();
})();
"""
