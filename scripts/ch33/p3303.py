# -*- coding: utf-8 -*-

TITLE = "三视图的画法与位置关系"
SUBTITLE = "长对正、高平齐、宽相等：三张视图不是三张孤立的图，尺寸在图上真的对齐。"

SECTION_01 = r"""
<section id="s1">
  <div class="sec-head"><span class="sec-no">01</span><h2>先看立体：长 4、宽 3、高 2</h2></div>
  <p class="sec-sub">等轴测画法：x、y、z 三个方向用同一个绘图单位，所以图上每条 1 m 的棱一样长；背面看不见的三条棱用虚线。</p>
  <div class="stage sim-stage"><svg id="isoStage" viewBox="0 0 680 380" role="img" aria-label="长4米宽3米高2米的等轴测长方体"></svg></div>
  <div class="proj-keyrow">
    <div class="proj-key"><small>长（左右）</small><b>4 m</b></div>
    <div class="proj-key"><small>宽（前后）</small><b>3 m</b></div>
    <div class="proj-key"><small>高（上下）</small><b>2 m</b></div>
  </div>
  <p class="note">从这个方向看，能看到正面、右面和上面；左后方的三条棱被挡住，画成虚线。</p>
</section>
"""

SECTION_02 = r"""
<section id="s2">
  <div class="sec-head"><span class="sec-no">02</span><h2>三张视图按规则摆开</h2></div>
  <p class="sec-sub">点“下一步”依次画出主视图、俯视图、左视图，注意蓝色辅助线怎样把相同的尺寸接起来。</p>
  <div class="stage sim-stage"><svg id="viewsStage" viewBox="0 0 680 360" role="img" aria-label="三视图长对正高平齐宽相等"></svg></div>
  <div class="sim-steps" id="viewSteps">
    <div class="sim-step is-on"><span class="sn">1</span><div><b>主视图：长×高</b><p>从正面看，得到宽 4 m、高 2 m 的长方形。</p><div class="basis">依据：主视图是正面方向的正投影。</div></div></div>
    <div class="sim-step"><span class="sn">2</span><div><b>俯视图：长×宽</b><p>从上面看，得到长 4 m、宽 3 m 的长方形，放在主视图正下方。</p><div class="basis">依据：长对正——俯视图与主视图左右对齐。</div></div></div>
    <div class="sim-step"><span class="sn">3</span><div><b>左视图：宽×高</b><p>从左面看，得到宽 3 m、高 2 m 的长方形，放在主视图右边。</p><div class="basis">依据：高平齐；俯视图的宽 3 等于左视图的宽 3。</div></div></div>
    <div class="sim-step"><span class="sn">4</span><div><b>三条规则一起检查</b><p>长对正、高平齐、宽相等同时成立，三张图才配得上同一个物体。</p><div class="basis">依据：三个方向的正投影共用同一组长、宽、高。</div></div></div>
  </div>
  <div class="ctrl" style="margin-top:10px"><button class="btn" id="viewNext" type="button" data-step="1">下一步</button><span class="hint" id="viewCount">第 1 / 4 步</span></div>
  <p class="trig-readout" id="viewsRead"></p>
</section>
"""

SECTION_03 = r"""
<section id="s3">
  <div class="sec-head"><span class="sec-no">03</span><h2>把三条规则记成一句话</h2></div>
  <table class="trig-table">
    <tr><th>规则</th><th>哪两张图</th><th>对齐的是</th></tr>
    <tr><td><b>长对正</b></td><td>主视图、俯视图</td><td>左右方向的长</td></tr>
    <tr><td><b>高平齐</b></td><td>主视图、左视图</td><td>上下方向的高</td></tr>
    <tr><td><b>宽相等</b></td><td>俯视图、左视图</td><td>前后方向的宽</td></tr>
  </table>
  <div class="conclusion">先定主视图，再用<b>长对正</b>把俯视图放到正下方，用<b>高平齐</b>把左视图放到正右方，最后用 45° 辅助线检查<b>宽相等</b>。</div>
</section>
"""

SECTION_04 = r"""
<section id="s4">
  <div class="sec-head"><span class="sec-no">04</span><h2>三个常见错误，先挡住</h2></div>
  <div class="trig-warn">
    <div class="item"><b>错误 1：主视图与左视图方向搞反。</b> 主视图从正面看，左视图从左面看；左视图的横向宽度对应物体的前后，不是左右。</div>
    <div class="item"><b>错误 2：宽相等用错对象。</b> 宽相等说的是俯视图的宽＝左视图的宽，不是主视图的高＝俯视图的宽。</div>
    <div class="item"><b>错误 3：看不见的轮廓漏画虚线。</b> 被挡住的棱和孔要用虚线画出，否则读图的人不知道内部还有结构。</div>
  </div>
  <svg class="proj-mini" viewBox="0 0 320 170" role="img" aria-label="带孔长方体的主视图，孔的轮廓用虚线">
    <rect x="40" y="30" width="220" height="110" class="proj-view"></rect>
    <rect x="110" y="65" width="80" height="40" class="proj-hidden"></rect>
    <text x="160" y="156" class="proj-rule" text-anchor="middle">孔的轮廓看不见 → 虚线</text>
  </svg>
</section>
"""

GOAL = "先看等轴测长方体，再分步画三视图，用辅助线验证长对正、高平齐、宽相等。对应课本 p76–82。"

SUMMARY = r"""
<section id="s5">
  <div class="sec-head"><span class="sec-no">05</span><h2>小结：三张图共用一组长宽高</h2></div>
  <div class="sim-grid">
    <div class="sim-card"><h3>主视图</h3><p>正面看：长×高。</p></div>
    <div class="sim-card"><h3>俯视图</h3><p>上面看：长×宽；与主视图长对正。</p></div>
    <div class="sim-card"><h3>左视图</h3><p>左面看：宽×高；与主视图高平齐，与俯视图宽相等。</p></div>
  </div>
  <div class="sim-tip">易错：先画哪张图都可以，但最后一定要用三条辅助线检查；只凭“看起来差不多”很容易把宽和高弄混。</div>
</section>
"""

TEACH = r"""
<div class="teach-only">
  <h3>教师备注</h3>
  <p>第一屏不要急着画三视图，先让学生数清长方体的长、宽、高，并指出背面三条虚线棱。等轴测图三个方向的单位相同，可以让学生用尺量：沿三个方向各 1 m 的线段一样长。</p>
  <p>第二屏用“下一步”逐张出现。每出现一张，就问一句：这张图和哪张图共用哪个尺寸？把“长对正、高平齐、宽相等”落到具体的两条边上，而不是背口诀。</p>
  <p>长春落点：2024 年第 2 题由航拍照片判断俯视图，2022 年第 1 题由小立方体组合体判断主视图。学生丢分多半不是不会画，而是方向看反或宽高混用，本页的辅助线就是为此设计的。</p>
</div>
"""

QUIZ = [
    ("主视图与俯视图应满足（　）", ["长对正", "高平齐", "宽相等", "面积相等"], 0,
     "主视图与俯视图左右方向都对应物体的长，所以长对正。"),
    ("主视图与左视图应满足（　）", ["长对正", "高平齐", "宽相等", "周长相等"], 1,
     "主视图与左视图上下方向都对应物体的高，所以高平齐。"),
    ("俯视图的宽应与左视图的（　）相等", ["高", "宽", "长", "面积"], 1,
     "宽相等指俯视图的宽与左视图的宽相等，都对应物体的前后方向。"),
    ("三视图中看不见的轮廓应画成（　）", ["实线", "虚线", "点划线", "不画"], 1,
     "被挡住的棱或孔的轮廓用虚线表示，这样读图时才知道内部结构。"),
    ("长方体长 4 m、宽 3 m、高 2 m，它的俯视图是（　）", ["4×2 的长方形", "4×3 的长方形", "3×2 的长方形", "4×4 的正方形"], 1,
     "俯视图从上面看，看到的是长 4、宽 3，所以是 4×3 的长方形。"),
]


SCRIPT = r"""
(function () {
  "use strict";
  var S = window.SIM, P = window.PROJ;

  /* ---------- 等轴测长方体 ---------- */
  var isoStage = document.getElementById("isoStage");
  var isoArt = S.el("g", {}, isoStage);
  var o = [150, 300], u = 34;
  P.cuboid(isoArt, o, u, 0, 4, 0, 3, 0, 2);
  P.txt(isoArt, P.iso(2, 0, 0, o, u), "长 4 m", "proj-dim", 0, 26);
  P.txt(isoArt, P.iso(4, 1.5, 0, o, u), "宽 3 m", "proj-dim", 30, 28);
  P.txt(isoArt, P.iso(4, 0, 1, o, u), "高 2 m", "proj-dim", 30, 0);
  P.txt(isoArt, P.iso(2, 0, 2, o, u), "上面", "proj-rule", 0, -14);
  P.txt(isoArt, P.iso(4, 1.5, 1, o, u), "右面", "proj-rule", 50, 10);
  P.txt(isoArt, P.iso(1, 0, 0.9, o, u), "正面", "proj-rule", -6, 18);

  /* ---------- 三视图 ---------- */
  var vStage = document.getElementById("viewsStage");
  var vg = S.el("g", {}, vStage);
  var X0 = 80, Y0 = 80, U = 34, W = 4 * U, H = 2 * U, D = 3 * U;
  var TOPY = Y0 + H + 40, LX = X0 + W + 80;
  var groups = [];

  function grp(on) {
    var g = S.el("g", { class: "proj-g" + (on ? " is-on" : "") }, vg);
    groups.push(g);
    return g;
  }

  var g1 = grp(true);
  S.el("rect", { x: X0, y: Y0, width: W, height: H, class: "proj-view" }, g1);
  S.txt(g1, X0 + W / 2, Y0 - 12, "主视图", "proj-rule");
  S.txt(g1, X0 + W / 2, Y0 - 30, "长 4 m", "proj-dim");
  S.txt(g1, X0 - 8, Y0 + H / 2 + 4, "正面看", "proj-rule", "end");

  var g2 = grp(false);
  S.el("rect", { x: X0, y: TOPY, width: W, height: D, class: "proj-view--soft" }, g2);
  S.txt(g2, X0 + W / 2, TOPY + D + 20, "俯视图", "proj-rule");
  S.txt(g2, X0 + W / 2, TOPY + D + 38, "长 4 m × 宽 3 m", "proj-dim");
  S.txt(g2, X0 + W + 10, TOPY + D / 2 + 4, "宽 3 m", "proj-dim", "start");
  S.el("line", { x1: X0, y1: Y0 + H, x2: X0, y2: TOPY + D, class: "proj-guide" }, g2);
  S.el("line", { x1: X0 + W, y1: Y0 + H, x2: X0 + W, y2: TOPY + D, class: "proj-guide" }, g2);
  S.txt(g2, X0 + W / 2, Y0 + H + 18, "长对正", "proj-rule");

  var g3 = grp(false);
  S.el("rect", { x: LX, y: Y0, width: D, height: H, class: "proj-view--soft" }, g3);
  S.txt(g3, LX + D / 2, Y0 - 12, "左视图", "proj-rule");
  S.txt(g3, LX + D + 8, Y0 + H / 2 + 4, "高 2 m", "proj-dim", "start");
  S.el("line", { x1: X0 + W, y1: Y0, x2: LX + D, y2: Y0, class: "proj-guide" }, g3);
  S.el("line", { x1: X0 + W, y1: Y0 + H, x2: LX + D, y2: Y0 + H, class: "proj-guide" }, g3);
  S.txt(g3, X0 + W + 14, Y0 - 8, "高平齐", "proj-rule");
  S.txt(g3, LX + D / 2, Y0 + H + 20, "宽 3 m", "proj-dim");
  /* 宽相等：俯视图的竖直宽经 45° 线转到左视图的水平宽 */
  S.el("line", { x1: LX, y1: Y0 + H, x2: LX, y2: TOPY, class: "proj-guide" }, g3);
  S.el("line", { x1: LX + D, y1: Y0 + H, x2: LX + D, y2: TOPY + D, class: "proj-guide" }, g3);
  S.el("line", { x1: X0 + W, y1: TOPY, x2: LX, y2: TOPY, class: "proj-guide" }, g3);
  S.el("line", { x1: X0 + W, y1: TOPY + D, x2: LX + D, y2: TOPY + D, class: "proj-guide" }, g3);
  S.el("line", { x1: LX, y1: TOPY, x2: LX + D, y2: TOPY + D, class: "proj-guide--brand" }, g3);
  S.txt(g3, LX + D / 2 + 12, TOPY + D / 2 - 6, "宽相等", "proj-rule", "start");

  var g4 = grp(false);
  S.txt(g4, 560, 320, "三视图共用同一组长、宽、高", "proj-rule");

  var step = 0;
  var simSteps = document.querySelectorAll("#viewSteps .sim-step");
  var btn = document.getElementById("viewNext");
  var count = document.getElementById("viewCount");
  var read = document.getElementById("viewsRead");
  var texts = [
    "主视图：从正面看，长 4 m、高 2 m。",
    "俯视图放在主视图正下方，左右两边与主视图对齐——长对正。",
    "左视图放在主视图正右方，上下两边与主视图对齐——高平齐；俯视图的宽 3 移到左视图，就是宽相等。",
    "三条规则同时成立：长对正、高平齐、宽相等。"
  ];

  function setStep(k) {
    step = Math.max(0, Math.min(3, k));
    for (var i = 0; i < groups.length; i++) groups[i].classList.toggle("is-on", i <= step);
    for (var j = 0; j < simSteps.length; j++) simSteps[j].classList.toggle("is-on", j === step);
    count.textContent = "第 " + (step + 1) + " / 4 步";
    read.innerHTML = texts[step];
    btn.textContent = step >= 3 ? "已到最后一步" : "下一步";
    btn.disabled = step >= 3;
  }

  btn.addEventListener("click", function () { setStep(step + 1); });
  setStep(0);
})();
"""
