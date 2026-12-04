# -*- coding: utf-8 -*-

TITLE = "课题学习：制作立体模型"
SUBTITLE = "从三视图到展开图，再折成立体模型；正方体棱长 2 cm，6 个面都是全等正方形。"

SECTION_01 = r"""
<section id="s1">
  <div class="sec-head"><span class="sec-no">01</span><h2>先画展开图，再折成立体</h2></div>
  <p class="sec-sub">正方体棱长 2 cm。展开图由 6 个全等正方形组成，折起来就是右边的正方体。</p>
  <div class="stage sim-stage"><svg id="netStage" viewBox="0 0 680 360" role="img" aria-label="正方体展开图与折成的正方体"></svg></div>
  <p class="trig-readout" id="netRead"></p>
  <p class="note">一个面的面积是 2×2＝4 cm²，6 个面共 24 cm²，正好是正方体的表面积；体积是 2×2×2＝8 cm³。</p>
</section>
"""

SECTION_02 = r"""
<section id="s2">
  <div class="sec-head"><span class="sec-no">02</span><h2>制作四步</h2></div>
  <div class="sim-grid">
    <div class="sim-card"><h3>1. 设计尺寸</h3><p>先定棱长（如 2 cm），算清 6 个面的大小；同一模型所有棱长必须一致。</p></div>
    <div class="sim-card"><h3>2. 画展开图</h3><p>画 6 个全等正方形，按“1-4-1”排好；外轮廓留 5 mm 左右的粘边。</p></div>
    <div class="sim-card"><h3>3. 剪下折叠</h3><p>沿外轮廓剪开，折痕用尺压一下；粘边涂胶后先粘侧面，再合上顶面。</p></div>
    <div class="sim-card"><h3>4. 检验</h3><p>检查相对面是否相邻、棱长是否一致、六个面是否都闭合；有缝隙就补粘。</p></div>
  </div>
  <div class="conclusion">展开图不是随便画 6 个正方形：<b>相对面在展开图中不能相邻</b>，否则折起来会重叠。</div>
</section>
"""

SECTION_03 = r"""
<section id="s3">
  <div class="sec-head"><span class="sec-no">03</span><h2>阅读：视图的产生与应用</h2></div>
  <div class="sim-card">
    <h3>工程图纸为什么用三视图</h3>
    <p>一个方向的正投影只能反映物体一个面的形状。工程师把物体放在三个互相垂直的投影面之间，分别得到主视图、俯视图、左视图，再按“长对正、高平齐、宽相等”摆在同一张图纸上，加工的人就能读出完整尺寸。</p>
    <p>除了三视图，制作立体模型还要把立体表面展开成平面图。圆柱的侧面展开是矩形：长等于底面周长 2πr，宽等于圆柱的高 h；圆锥的侧面展开是扇形。</p>
  </div>
  <p class="proj-note">三视图解决“看清形状和尺寸”，展开图解决“怎样下料制作”；两者合起来，才是从图纸到模型的完整过程。</p>
</section>
"""

SECTION_04 = r"""
<section id="s4">
  <div class="sec-head"><span class="sec-no">04</span><h2>制作要点与常见错误</h2></div>
  <div class="trig-warn">
    <div class="item"><b>错误 1：粘边留得太窄。</b> 粘边一般留 5 mm 左右；太窄粘不牢，太宽折起来会露出纸边。</div>
    <div class="item"><b>错误 2：相对面画成相邻。</b> 正方体每组相对面在展开图中要隔开，折起来才不会重叠。</div>
    <div class="item"><b>错误 3：棱长不统一。</b> 展开图上每个正方形的边长必须相同，否则折成的正方体会歪斜。</div>
  </div>
</section>
"""

GOAL = "读一张正方体展开图，按“设计—画图—剪折—检验”四步制作模型，理解三视图与展开图各自解决什么问题。对应课本 p86–87。"

SUMMARY = r"""
<section id="s5">
  <div class="sec-head"><span class="sec-no">05</span><h2>小结：图纸上的两条路</h2></div>
  <div class="sim-grid">
    <div class="sim-card"><h3>三视图</h3><p>从三个方向正投影，解决“形状与尺寸”；规则是长对正、高平齐、宽相等。</p></div>
    <div class="sim-card"><h3>展开图</h3><p>把表面摊平，解决“怎样下料”；正方体展开图由 6 个全等正方形组成。</p></div>
    <div class="sim-card"><h3>制作</h3><p>设计尺寸→画展开图→留粘边剪折→检验相对面与棱长。</p></div>
  </div>
  <div class="sim-tip">易错：只画 6 个正方形还不够，相对面不能相邻；粘边和折痕方向要在下料前想清楚。</div>
</section>
"""

TEACH = r"""
<div class="teach-only">
  <h3>教师备注</h3>
  <p>这是一节课题学习，不要求交互。先让学生看展开图想象折起来的样子，再动手做；做错的最常见原因是相对面画成了相邻，折到最后一个面时重叠。</p>
  <p>可以把“三视图—展开图—模型”三件事并排写在黑板上：三视图用来读，展开图用来做，模型用来检验。长春卷 2023 年第 4 题考正四面体展开图，2025 年第 2 题考几何体识别，都指向空间想象。</p>
</div>
"""

QUIZ = [
    ("正方体的展开图由几个全等正方形组成（　）", ["4 个", "5 个", "6 个", "8 个"], 2,
     "正方体有 6 个面，展开图由 6 个全等正方形组成。"),
    ("棱长 2 cm 的正方体，表面积是（　）", ["8 cm²", "16 cm²", "24 cm²", "32 cm²"], 2,
     "一个面 2×2＝4 cm²，6 个面共 24 cm²。"),
    ("棱长 2 cm 的正方体，体积是（　）", ["4 cm³", "6 cm³", "8 cm³", "12 cm³"], 2,
     "体积＝2×2×2＝8 cm³。"),
    ("圆柱的侧面展开图是（　）", ["圆", "三角形", "矩形", "扇形"], 2,
     "圆柱侧面展开是矩形，长等于底面周长 2πr，宽等于高 h。"),
    ("正方体展开图中，一组相对面（　）", ["一定相邻", "不能相邻", "必须隔一个面以上才算相邻", "可以重合"], 1,
     "相对面在展开图中不能相邻，否则折起来会重叠。"),
]


SCRIPT = r"""
(function () {
  "use strict";
  var S = window.SIM, P = window.PROJ;

  var stage = document.getElementById("netStage");
  var art = S.el("g", {}, stage);
  var U = 80, X0 = 90, Y0 = 110;

  function sq(x, y, label) {
    S.el("rect", { x: x, y: y, width: U, height: U, class: "proj-view" }, art);
    if (label) S.txt(art, x + U / 2, y + U / 2 + 5, label, "proj-rule");
  }

  var i;
  for (i = 0; i < 4; i++) sq(X0 + i * U, Y0, ["前", "右", "后", "左"][i]);
  sq(X0 + U, Y0 - U, "上");
  sq(X0 + U, Y0 + U, "下");
  S.txt(art, X0 + 2 * U, Y0 - U - 14, "正方体展开图（1-4-1）", "proj-rule");
  S.txt(art, X0 + U / 2, Y0 + U + 26, "边长 2 cm", "proj-dim");
  S.txt(art, X0, Y0 + 2 * U + 34, "6 个全等正方形", "proj-rule", "start");

  var o = [495, 285], u = 80;
  P.cuboid(art, o, u, 0, 1, 0, 1, 0, 1);
  P.txt(art, P.iso(0.5, 0, 0, o, u), "2 cm", "proj-dim", 0, 22);
  P.txt(art, P.iso(0.5, 0.5, 1, o, u), "正方体", "proj-rule", 0, -12);
  S.txt(art, 410, 330, "折起来 →", "proj-rule");

  document.getElementById("netRead").innerHTML =
    "一个面 <b>4 cm²</b>，6 个面共 <b>24 cm²</b>；正方体表面积 <b>24 cm²</b>，体积 <b>8 cm³</b>。";
})();
"""
