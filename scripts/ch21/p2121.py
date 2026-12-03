# -*- coding: utf-8 -*-
"""21.2.1 平行四边形的性质：对边、对角、对角线，拖动保持整数关系。"""

from geo import GEO_CSS, GEO_JS, ALG_CSS, ALG_JS
from _base import quiz_block, mis_block
from _quad import QUAD_CSS, QUAD_JS

TITLE = "平行四边形的性质"
SUBTITLE = "对边平行且相等、对角相等、邻角互补、对角线互相平分；拖动时这些关系不变。"

GOAL = "先用一个能拖的平行四边形，把「对边相等、对角相等、邻角互补」看稳；再拖另一条边的端点，看两条对角线始终互相平分。对应课本 p62–67。"

EXTRA_CSS = GEO_CSS + ALG_CSS + QUAD_CSS

_QUIZ = [
    {
        "stem": "在 ▱ABCD 中，∠A＝50°，则 ∠C＝（　）",
        "opts": [("50°", True), ("130°", False), ("40°", False), ("25°", False)],
        "fb": "平行四边形的对角相等，所以 ∠C＝∠A＝50°。",
    },
    {
        "stem": "在 ▱ABCD 中，AB＝6，AD＝4，则它的周长是（　）",
        "opts": [("10", False), ("20", True), ("24", False), ("12", False)],
        "fb": "平行四边形对边相等，所以 CD＝AB＝6，BC＝AD＝4；周长＝2×(6＋4)＝20。",
    },
    {
        "stem": "在 ▱ABCD 中，对角线 AC、BD 交于点 O，AC＝8，则 OA＝（　）",
        "opts": [("4", True), ("8", False), ("2", False), ("不能确定", False)],
        "fb": "平行四边形的对角线互相平分，所以 OA＝OC＝AC÷2＝4。",
    },
    {
        "stem": "在 ▱ABCD 中，∠A＋∠B＝180° 的依据是（　）",
        "opts": [("两直线平行，同旁内角互补", True), ("平行四边形对角相等", False), ("三角形内角和等于 180°", False), ("对顶角相等", False)],
        "fb": "AD∥BC，AB 是截线，∠A 与 ∠B 是同旁内角，所以互补。",
    },
    {
        "stem": "平行四边形一定具有的性质是（　）",
        "opts": [("对角线互相平分", True), ("对角线相等", False), ("对角线互相垂直", False), ("四条边都相等", False)],
        "fb": "平行四边形的对角线一定互相平分；对角线相等是矩形才有的，对角线互相垂直、四条边相等是菱形才有的。",
    },
]

SECTIONS = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>边与角：拖一拖，关系不变</h2></div>
    <p class="sec-sub">拖 B 点左右移动，底边变长变短；对边、对角的相等关系始终成立。</p>
    <div class="card">
      <div class="stage"><svg id="propStage" viewBox="0 0 480 300" role="img" aria-label="平行四边形的边角性质"></svg></div>
      <div class="readout" id="propReadout"></div>
      <p class="quad-hint"><b>图上的关系：</b>同一种刻度表示相等的边；同一种弧表示相等的角。相邻两个角的和恒为 180°。</p>
    </div>
  </section>

  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>对角线：互相平分</h2></div>
    <p class="sec-sub">拖 B 点，两条对角线一起变；交点 O 始终是两条对角线的中点。</p>
    <div class="card">
      <div class="stage"><svg id="diagStage" viewBox="0 0 480 340" role="img" aria-label="平行四边形的对角线互相平分"></svg></div>
      <div class="readout" id="diagReadout"></div>
      <p class="quad-hint"><b>记号：</b>OA 与 OC 用单刻度，OB 与 OD 用双刻度；刻度相同就表示长度相等。</p>
    </div>
  </section>

  <section id="s03">
    <div class="sec-head"><span class="sec-no">03</span><h2>四个常见错误</h2></div>
    __MIS__
  </section>

  <section id="s04">
    <div class="sec-head"><span class="sec-no">04</span><h2>小结与中考连接</h2></div>
    <div class="conclusion">
      平行四边形的性质可以按「边、角、对角线」三条线记：<b>对边平行且相等；对角相等、邻角互补；对角线互相平分</b>。这三条都是「已知平行四边形」才能用的，不能反过来当判定。
      <p class="transfer"><b>最容易丢分：</b>把「对角线互相平分」记成「对角线相等」；求周长时只算一条长边加一条短边；看到邻边也以为相等。</p>
      <div class="exam">
        <b>长春真题回看：</b>2021 年第 18 题在菱形 ABCD 中用对角线交点 O 求线段；2023 年第 15 题先由 ▱ABCD 的对角线得 OA＝OC、OB＝OD，再证菱形；2025 年第 18 题也先证四边形 AFDC 是平行四边形。性质是这些综合题的第一步。
      </div>
    </div>
  </section>

  <section id="quizSec">
    <div class="sec-head"><span class="sec-no">05</span><h2>当堂检测：5 题</h2></div>
    <p class="sec-sub">选中即判对错，下面有解析。做完可重做；不计入任何记录。</p>
    __QUIZ__
    <div class="quiz__bar">
      <span id="quizStat">已答 0 / 5 · 答对 0</span>
      <button class="btn" type="button" id="quizReset">重做</button>
    </div>
  </section>
"""

TEACHER = r"""
  <h2>教师模式 · 21.2.1 平行四边形的性质</h2>
  <p>2024 人教版八下第二十一章 21.2 第 1 课时（p62–67）。核对日期 2026-12-03。</p>

  <h3>本节目标</h3>
  <p>掌握平行四边形的边、角、对角线性质；会用「对边相等、对角相等、邻角互补、对角线互相平分」进行简单计算，并知道这些性质的前提是「已知平行四边形」。</p>

  <h3>3 分钟开场</h3>
  <p>先画一个平行四边形，问：不用量角器，能不能看出哪些边相等、哪些角相等？让学生指出来，再拖 B 点改变形状，追问「现在还对吗」。把「形状变了，关系没变」说出来。</p>

  <h3>板书提纲</h3>
  <ol>
    <li>边：AB∥CD，AD∥BC；AB＝CD，AD＝BC。</li>
    <li>角：∠A＝∠C，∠B＝∠D；∠A＋∠B＝180°，∠A＋∠D＝180°。</li>
    <li>对角线：AC 与 BD 交于 O，OA＝OC，OB＝OD。</li>
    <li>前提：已知四边形是平行四边形，才能直接用这些结论。</li>
  </ol>

  <h3>最容易错的地方</h3>
  <p>学生最常把「对角线互相平分」和「对角线相等」混在一起。屏幕上把 OA、OC 标单刻度，OB、OD 标双刻度，只演示平分，不演示相等；再追问「什么时候对角线会相等」，为后面的矩形埋线，但不展开。</p>

  <h3>易错点</h3>
  <ol>
    <li>把对边相等记成邻边相等。</li>
    <li>把对角线互相平分记成对角线相等。</li>
    <li>以为对角相等就四个角都相等。</li>
    <li>求周长时只算 AB＋BC，忘记乘 2。</li>
  </ol>

  <h3>与中考的衔接</h3>
  <p>2021 年长春第 18 题、2023 年第 15 题、2025 年第 18 题都把平行四边形的性质作为综合题的第一步。要求学生先写「∵四边形 ABCD 是平行四边形，∴OA＝OC，OB＝OD」，再进入下一步。</p>

  <h3>课后 1 题</h3>
  <p>▱ABCD 中，∠A＝70°，AB＝8，AD＝5，求 ∠C、∠B 和周长。答：∠C＝70°，∠B＝110°，周长＝26。</p>

  <h3>离线使用</h3>
  <p>本页单文件，无网络请求；手机竖屏可用，投影模式在右上角，按 T 开教师模式。</p>
"""

SCRIPT = GEO_JS + ALG_JS + QUAD_JS + r"""
(function () {
  "use strict";
  var $ = C6.$;
  var st = $("propStage");
  if (!st) return;

  /* ---------- 屏 1：边与角 ---------- */
  var A = [80, 220], k = 10;
  var propDyn = C6.svg("g", {}, st);
  var propUi = C6.svg("g", {}, st);
  var propHit = G.circle(propUi, [0, 0], 14, { fill: "transparent", "data-snap": "20", stroke: "none" });

  function propDraw() {
    Q.clear(propDyn);
    var B = [80 + 20 * k, 220];
    var D = [160, 220 - 160 * Math.sin(Math.PI / 3)];
    var C = [B[0] + 80, D[1]];
    Q.poly(propDyn, [A, B, C, D], { fill: "#fbf5e8", stroke: "#83401a", "stroke-width": 2.2 });
    Q.tick(propDyn, A, B, 1, "#a3541f");
    Q.tick(propDyn, C, D, 1, "#a3541f");
    Q.tick(propDyn, A, D, 2, "#a3541f");
    Q.tick(propDyn, B, C, 2, "#a3541f");

    Q.angleArc(propDyn, A, B, D, 26, 1, "#4f6b3a");
    Q.angleArc(propDyn, B, A, C, 30, 2, "#4f6b3a");
    Q.angleArc(propDyn, C, B, D, 26, 1, "#4f6b3a");
    Q.angleArc(propDyn, D, A, C, 30, 2, "#4f6b3a");

    var center = [(A[0] + B[0] + C[0] + D[0]) / 4, (A[1] + B[1] + C[1] + D[1]) / 4];
    G.vertexLabel(propDyn, A, center, "A", { "font-size": 18 });
    G.vertexLabel(propDyn, B, center, "B", { "font-size": 18 });
    G.vertexLabel(propDyn, C, center, "C", { "font-size": 18 });
    G.vertexLabel(propDyn, D, center, "D", { "font-size": 18 });

    G.txt(propDyn, [(A[0] + B[0]) / 2, 244], String(k), { "font-size": 19, "font-weight": 600 });
    G.txt(propDyn, [(C[0] + D[0]) / 2, 66], String(k), { "font-size": 19, "font-weight": 600 });
    G.txt(propDyn, [96, 160], "8", { "font-size": 19, "font-weight": 600 });
    G.txt(propDyn, [(B[0] + C[0]) / 2 + 20, (B[1] + C[1]) / 2], "8", { "font-size": 19, "font-weight": 600 });

    propHit.setAttribute("cx", B[0]);
    propHit.setAttribute("cy", B[1]);
    $("propReadout").innerHTML = "<b>AB＝CD＝" + k + "，AD＝BC＝8</b>" +
      "<small>∠A＝∠C＝60°，∠B＝∠D＝120°；∠A＋∠B＝180°。</small>";
  }

  G.drag(st, propHit, function (p) {
    k = Math.max(6, Math.min(13, Math.round((p.x - 80) / 20)));
    propDraw();
  });
  propDraw();

  /* ---------- 屏 2：对角线互相平分 ---------- */
  var st2 = $("diagStage");
  if (!st2) return;
  var A2 = [100, 270], C2 = [300, 150], O2 = [200, 210];
  var bx = 100, by = 140;
  var diagDyn = C6.svg("g", {}, st2);
  var diagUi = C6.svg("g", {}, st2);
  var diagHit = G.circle(diagUi, [0, 0], 14, { fill: "transparent", "data-snap": "20", stroke: "none" });

  function diagDraw() {
    Q.clear(diagDyn);
    var B2 = [bx, by], D2 = [400 - bx, 420 - by];
    Q.poly(diagDyn, [A2, B2, C2, D2], { fill: "#fbf5e8", stroke: "#83401a", "stroke-width": 2.2 });
    G.line(diagDyn, A2, C2, { stroke: "#a3541f", "stroke-width": 1.8 });
    G.line(diagDyn, B2, D2, { stroke: "#a3541f", "stroke-width": 1.8 });
    Q.tick(diagDyn, A2, O2, 1, "#2f6f8f");
    Q.tick(diagDyn, C2, O2, 1, "#2f6f8f");
    Q.tick(diagDyn, B2, O2, 2, "#a3541f");
    Q.tick(diagDyn, D2, O2, 2, "#a3541f");
    G.circle(diagDyn, O2, 4.5, { fill: "#83401a", stroke: "#fffdf8", "stroke-width": 1.5 });
    G.txt(diagDyn, [O2[0] + 12, O2[1] - 10], "O", { "font-size": 16, "font-weight": 600 });

    var center2 = [(A2[0] + B2[0] + C2[0] + D2[0]) / 4, (A2[1] + B2[1] + C2[1] + D2[1]) / 4];
    G.vertexLabel(diagDyn, A2, center2, "A", { "font-size": 18 });
    G.vertexLabel(diagDyn, B2, center2, "B", { "font-size": 18 });
    G.vertexLabel(diagDyn, C2, center2, "C", { "font-size": 18 });
    G.vertexLabel(diagDyn, D2, center2, "D", { "font-size": 18 });

    diagHit.setAttribute("cx", B2[0]);
    diagHit.setAttribute("cy", B2[1]);
    $("diagReadout").innerHTML = "<b>OA＝OC，OB＝OD</b>" +
      "<small>O 是两条对角线的交点，也是它们的中点；拖 B 点，平分关系不变。</small>";
  }

  G.drag(st2, diagHit, function (p) {
    bx = Math.max(60, Math.min(200, Math.round(p.x / 20) * 20));
    by = Math.max(120, Math.min(180, Math.round(p.y / 20) * 20));
    diagDraw();
  });
  diagDraw();
})();
"""

MIS = mis_block([
    ("把邻边当对边", "平行四边形的<b>对边</b>相等，邻边不一定相等；四条边都相等的是菱形，不是所有平行四边形。"),
    ("把对角线相等当性质", "平行四边形的对角线<b>互相平分</b>，但不一定相等；对角线相等是矩形才有的性质。"),
    ("以为四个角都相等", "只有<b>对角</b>相等，邻角互补（和为 180°）；四个角都是直角的是矩形。"),
    ("周长漏乘 2", "周长是两组对边的和：<b>2×(AB＋BC)</b>；只算 AB＋BC 会少一半。"),
])

SECTIONS = SECTIONS.replace("__MIS__", MIS).replace("__QUIZ__", quiz_block(_QUIZ))
