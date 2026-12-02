# -*- coding: utf-8 -*-
"""15.3.1 等腰三角形（3 屏：等边对等角与三线合一 / 等角对等边 / 分类讨论）"""

from geo import GEO_CSS, GEO_JS
from _base import quiz_block, mis_block

TITLE = "等腰三角形"
SUBTITLE = "等边对等角；顶角平分线、底边中线、底边高线三线合一；反过来，等角对等边。"

GOAL = "本节抓三条：由两边相等等到两角相等（性质）；三线合一怎么用；由两角相等等到两边相等（判定）。最后用三边关系处理「已知两边或一角」的分类讨论。对应课本 p78–81。"

EXTRA_CSS = GEO_CSS + r"""
  .case-table { width: 100%; border-collapse: collapse; margin-top: 10px; font-size: 13.5px; }
  .case-table th, .case-table td { border: 1px solid var(--line); padding: 8px 9px; text-align: left; vertical-align: top; }
  .case-table th { background: #f7f1e4; color: var(--brand-deep); }
  .case-table tr.is-hot td { background: #fbf5e8; }
  .case-table tr.is-bad td { color: var(--ink3); }
"""

_QUIZ = [
    {
        "stem": "等腰三角形的顶角为 40°，则底角为（　）",
        "opts": [
            ("40°", False),
            ("70°", True),
            ("100°", False),
            ("140°", False),
        ],
        "fb": "两底角相等，设为 x，则 40＋2x＝180，x＝70°。",
    },
    {
        "stem": "等腰三角形的一边长为 3，另一边长为 7，则周长为（　）",
        "opts": [
            ("13", False),
            ("17", True),
            ("13 或 17", False),
            ("无法确定", False),
        ],
        "fb": "若 3 为腰，则三边 3、3、7，3＋3＜7，围不成三角形；只能 7 为腰，三边 7、7、3，周长 17。",
    },
    {
        "stem": "在 △ABC 中，AB＝AC，AD⊥BC 于 D，则下列结论不一定成立的是（　）",
        "opts": [
            ("BD＝CD", False),
            ("∠BAD＝∠CAD", False),
            ("AD 平分∠BAC", False),
            ("AD＝BC", True),
        ],
        "fb": "三线合一给出 BD＝CD、∠BAD＝∠CAD、AD 平分∠BAC；但 AD 与 BC 的长度没有固定关系。",
    },
    {
        "stem": "在 △ABC 中，∠B＝∠C，则（　）",
        "opts": [
            ("AB＝AC", True),
            ("AB＝BC", False),
            ("AC＝BC", False),
            ("无法判断", False),
        ],
        "fb": "等角对等边：∠B 所对的边是 AC，∠C 所对的边是 AB，两角相等则 AC＝AB。",
    },
    {
        "stem": "等腰三角形一个角为 100°，则另外两个角为（　）",
        "opts": [
            ("40°、40°", True),
            ("100°、40°", False),
            ("50°、50°", False),
            ("80°、80°", False),
        ],
        "fb": "100° 只能是顶角（若为底角，两底角和已超过 180°），所以两底角各为 (180−100)÷2＝40°。",
    },
]

SECTIONS = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>等边对等角与三线合一</h2></div>
    <p class="sec-sub">顶点 A 只能沿底边的垂直平分线上下拖动，所以 AB 始终等于 AC。盯住两个底角和中间那条 AD。</p>
    <div class="card">
      <div class="stage"><svg id="isoStage" viewBox="0 0 680 400" role="img" aria-label="等腰三角形三线合一"></svg></div>
      <div class="readout" id="isoReadout"></div>
      <p class="note"><b>课本 p78–79：</b>等腰三角形的两个底角相等（简写成「<b>等边对等角</b>」）。等腰三角形的顶角平分线、底边上的中线、底边上的高互相重合（简写成「<b>三线合一</b>」）。</p>
      <table class="proof3" style="width:100%;border-collapse:collapse;margin-top:10px;font-size:13.5px;">
        <thead><tr><th style="border:1px solid var(--line);padding:8px;background:#f7f1e4;text-align:left;">因为（条件）</th><th style="border:1px solid var(--line);padding:8px;background:#f7f1e4;text-align:left;">所以（结论）</th><th style="border:1px solid var(--line);padding:8px;background:#f7f1e4;text-align:left;">依据</th></tr></thead>
        <tbody>
          <tr><td style="border:1px solid var(--line);padding:8px;">AB＝AC，AD 平分∠BAC</td><td style="border:1px solid var(--line);padding:8px;">∠BAD＝∠CAD</td><td style="border:1px solid var(--line);padding:8px;">角平分线的定义</td></tr>
          <tr><td style="border:1px solid var(--line);padding:8px;">AB＝AC，∠BAD＝∠CAD，AD＝AD</td><td style="border:1px solid var(--line);padding:8px;">△ABD≌△ACD</td><td style="border:1px solid var(--line);padding:8px;">SAS</td></tr>
          <tr><td style="border:1px solid var(--line);padding:8px;">△ABD≌△ACD</td><td style="border:1px solid var(--line);padding:8px;">∠B＝∠C，BD＝CD，∠ADB＝∠ADC＝90°</td><td style="border:1px solid var(--line);padding:8px;">全等三角形的对应角、对应边相等</td></tr>
        </tbody>
      </table>
    </div>
  </section>

  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>等角对等边：判定</h2></div>
    <p class="sec-sub">拖动滑杆改变底角 α，三角形按「∠B＝∠C＝α」构造。看两条腰是不是始终相等——这就是判定的作用。</p>
    <div class="card">
      <div class="slider-row">
        <label for="baseAngle">底角 α</label>
        <input id="baseAngle" type="range" min="20" max="85" step="1" value="50">
        <span class="slider-val" id="baseAngleVal">50°</span>
      </div>
      <div class="stage"><svg id="convStage" viewBox="0 0 680 400" role="img" aria-label="等角对等边"></svg></div>
      <div class="readout" id="convReadout"></div>
      <p class="note"><b>课本 p80：</b>有两个角相等的三角形是等腰三角形（简写成「<b>等角对等边</b>」）。它与「等边对等角」是互逆关系：前者由边得角，后者由角得边。</p>
    </div>
  </section>

  <section id="s03">
    <div class="sec-head"><span class="sec-no">03</span><h2>分类讨论：已知两边或一角</h2></div>
    <p class="sec-sub">等腰三角形没说是「哪条边为腰」「哪个角为顶角」，就要分情况；分完还要用三边关系或内角和筛掉不成立的。</p>
    <div class="card">
      <div class="chiprow" id="casePick">
        <button class="chip is-on" type="button" data-case="leg3">两边 3 和 7：3 为腰</button>
        <button class="chip" type="button" data-case="leg7">两边 3 和 7：7 为腰</button>
        <button class="chip" type="button" data-case="apex40">一角 40°：作顶角</button>
        <button class="chip" type="button" data-case="base40">一角 40°：作底角</button>
        <button class="chip" type="button" data-case="apex100">一角 100°：作顶角</button>
      </div>
      <div class="readout" id="caseReadout"></div>
      <table class="case-table">
        <thead><tr><th>已知</th><th>分法</th><th>三边 / 三角</th><th>结论</th></tr></thead>
        <tbody>
          <tr data-row="leg3"><td>两边 3、7</td><td>3 为腰</td><td>3、3、7</td><td>3＋3＜7，围不成三角形，舍去</td></tr>
          <tr data-row="leg7"><td>两边 3、7</td><td>7 为腰</td><td>7、7、3</td><td>成立，周长 17</td></tr>
          <tr data-row="apex40"><td>一角 40°</td><td>40° 为顶角</td><td>40°、70°、70°</td><td>成立</td></tr>
          <tr data-row="base40"><td>一角 40°</td><td>40° 为底角</td><td>100°、40°、40°</td><td>成立</td></tr>
          <tr data-row="apex100"><td>一角 100°</td><td>100° 为顶角</td><td>100°、40°、40°</td><td>成立</td></tr>
        </tbody>
      </table>
      <p class="note"><b>补充：</b>100° 不能作底角，因为两个底角都是 100° 时内角和已经 200°，超过 180°。所以「一个角 100°」只有一种情况。</p>
    </div>
  </section>

  <section id="s04">
    <div class="sec-head"><span class="sec-no">04</span><h2>四个常见错误</h2></div>
    __MIS__
  </section>

  <section id="s05">
    <div class="sec-head"><span class="sec-no">05</span><h2>小结与中考连接</h2></div>
    <div class="conclusion">
      三句话：<b>等边对等角</b>；<b>三线合一</b>（顶角平分线、底边中线、底边高线重合）；<b>等角对等边</b>。分类讨论最后一定要筛。
      <p class="transfer"><b>最容易丢分：</b>漏掉一种情况；不检验三边关系；把三线合一当成任意三角形都成立；顶角、底角混用。</p>
      <div class="exam">
        <b>长春真题回看：</b>2022 年第 22 题 A4 纸折叠、2024 年第 22 题矩形翻折，最后都要用「等角对等边」证等腰；2024 年第 23 题、2025 年第 23 题在等腰三角形中研究动点、动线段，第一步都是三线合一。<br>
        <b>教材复习题原型：</b>已知等腰三角形两边求周长；已知一角求另外两角；用三线合一证明线段相等或垂直。
      </div>
    </div>
  </section>

  <section id="quizSec">
    <div class="sec-head"><span class="sec-no">06</span><h2>当堂检测：5 题</h2></div>
    <p class="sec-sub">选中即判对错，下面有解析。做完可重做；不计入任何记录。</p>
    __QUIZ__
    <div class="quiz__bar">
      <span id="quizStat">已答 0 / 5 · 答对 0</span>
      <button class="btn" type="button" id="quizReset">重做</button>
    </div>
  </section>
"""

TEACHER = r"""
  <h2>教师模式 · 15.3.1 等腰三角形</h2>
  <p>2024 人教版八上第十五章 15.3（p78–81），教材约 2 课时。核对日期 2026-12-02。</p>

  <h3>本节目标</h3>
  <p>掌握「等边对等角」「三线合一」「等角对等边」；能用三线合一证明线段相等、角相等、垂直；会处理已知两边或一角的分类讨论。</p>

  <h3>3 分钟开场</h3>
  <p>剪一个等腰三角形，对折使两腰重合：哪些线段重合？哪些角相等？把折痕画出来，引出三线合一。</p>

  <h3>板书提纲</h3>
  <ol>
    <li>性质：AB＝AC ⇒ ∠B＝∠C（等边对等角）。</li>
    <li>三线合一：顶角平分线、底边中线、底边高线是同一条线。</li>
    <li>判定：∠B＝∠C ⇒ AB＝AC（等角对等边）。</li>
    <li>分类：已知两边看谁为腰，用三边关系筛；已知一角看谁为顶角，用内角和筛。</li>
  </ol>

  <h3>易错点</h3>
  <ol>
    <li>已知两边只算一种情况，漏掉另一种。</li>
    <li>不检验「两边之和大于第三边」。</li>
    <li>把三线合一用在一般三角形上。</li>
    <li>顶角、底角混用，100° 还当成底角。</li>
  </ol>

  <h3>与中考的衔接</h3>
  <p>长春卷的第 22、23 题常以等腰三角形为背景：2022 第 22 题折叠后证等腰，2024 第 22 题矩形翻折，2025 第 23 题等腰直角三角形动线段。三线合一是破题的第一工具。</p>

  <h3>课后 1 题</h3>
  <p>等腰三角形一腰上的高与另一腰的夹角为 30°，求顶角。答：分锐角、钝角两种情况，顶角为 60° 或 120°。</p>

  <h3>离线使用</h3>
  <p>本页单文件，无网络请求；手机竖屏可用，投影模式在右上角，按 T 开教师模式。</p>
"""

SCRIPT = GEO_JS + r"""
(function () {
  "use strict";
  var $ = C6.$;
  function setLine(n, P, Q) { n.setAttribute("x1", P[0]); n.setAttribute("y1", P[1]); n.setAttribute("x2", Q[0]); n.setAttribute("y2", Q[1]); }
  function setT(n, P, s) { n.setAttribute("x", P[0]); n.setAttribute("y", P[1]); n.textContent = s; }
  function fmt(v) { return C6.fmt(v); }

  /* ================= 01 等边对等角与三线合一 ================= */
  var s1Svg = $("isoStage");
  if (s1Svg) {
    var s1B = [180, 330], s1C = [500, 330], s1D = [340, 330];
    var s1A = [340, 110];
    var s1Tri = C6.svg("polygon", { fill: "rgba(163,84,31,.07)", stroke: "#a3541f", "stroke-width": 2.4 }, s1Svg);
    var s1AD = G.line(s1Svg, s1A, s1D, { stroke: "#2f6f8f", "stroke-width": 2 });
    var s1RM = C6.svg("path", { d: "", fill: "none", stroke: "#83401a", "stroke-width": 1.5 }, s1Svg);
    var s1Tick1 = G.circle(s1Svg, [0, 0], 3, { fill: "#2f6f8f" });
    var s1Tick2 = G.circle(s1Svg, [0, 0], 3, { fill: "#2f6f8f" });
    var s1ArcB = C6.svg("path", { d: "", fill: "none", stroke: "#4f6b3a", "stroke-width": 1.6 }, s1Svg);
    var s1ArcC = C6.svg("path", { d: "", fill: "none", stroke: "#4f6b3a", "stroke-width": 1.6 }, s1Svg);
    var s1LabA = G.txt(s1Svg, [0, 0], "A", { "font-size": 15, "font-weight": 600 });
    var s1LabB = G.txt(s1Svg, [0, 0], "B", { "font-size": 15, "font-weight": 600 });
    var s1LabC = G.txt(s1Svg, [0, 0], "C", { "font-size": 15, "font-weight": 600 });
    var s1LabD = G.txt(s1Svg, [0, 0], "D", { "font-size": 14, "font-weight": 600, fill: "#2f6f8f" });
    var s1AngB = G.txt(s1Svg, [0, 0], "", { "font-size": 12, fill: "#4f6b3a" });
    var s1AngC = G.txt(s1Svg, [0, 0], "", { "font-size": 12, fill: "#4f6b3a" });
    var s1SideA = G.txt(s1Svg, [0, 0], "", { "font-size": 12, fill: "#a3541f" });
    var s1SideB = G.txt(s1Svg, [0, 0], "", { "font-size": 12, fill: "#a3541f" });
    var s1Hit = G.circle(s1Svg, s1A, 14, { fill: "transparent" });

    function s1Draw() {
      var A = s1A;
      s1Tri.setAttribute("points", A.join(",") + " " + s1B.join(",") + " " + s1C.join(","));
      setLine(s1AD, A, s1D);
      s1RM.setAttribute("d", G.rightMark(s1D, [1, 0], [0, -1], 11));
      s1Tick1.setAttribute("cx", 260); s1Tick1.setAttribute("cy", 326);
      s1Tick2.setAttribute("cx", 420); s1Tick2.setAttribute("cy", 326);
      s1ArcB.setAttribute("d", G.arc(s1B, A, s1C, 34));
      s1ArcC.setAttribute("d", G.arc(s1C, s1B, A, 34));
      setT(s1LabA, [A[0], A[1] - 18], "A");
      setT(s1LabB, [s1B[0] - 20, s1B[1] + 6], "B");
      setT(s1LabC, [s1C[0] + 20, s1C[1] + 6], "C");
      setT(s1LabD, [s1D[0] + 12, s1D[1] + 18], "D");
      var angB = G.angle(s1B, A, s1C), angC = G.angle(s1C, s1B, A);
      setT(s1AngB, G.arcLabel(s1B, A, s1C, 34), fmt(angB) + "°");
      setT(s1AngC, G.arcLabel(s1C, s1B, A, 34), fmt(angC) + "°");
      setT(s1SideA, [G.mid(A, s1B)[0] - 24, G.mid(A, s1B)[1]], "AB=" + fmt(G.dist(A, s1B)));
      setT(s1SideB, [G.mid(A, s1C)[0] + 24, G.mid(A, s1C)[1]], "AC=" + fmt(G.dist(A, s1C)));
      s1Hit.setAttribute("cx", A[0]); s1Hit.setAttribute("cy", A[1]);
      $("isoReadout").innerHTML = "<b>读数：</b>AB＝AC＝" + fmt(G.dist(A, s1B)) + "，∠B＝" + fmt(angB) + "°，∠C＝" + fmt(angC) +
        "°。<b>三线合一：</b>AD 既是顶角平分线，又是底边 BC 的中线（BD＝DC），还是底边 BC 的高线（AD⊥BC）。";
    }
    G.drag(s1Svg, s1Hit, function (p) {
      s1A = [340, C6.clamp(p.y, 70, 300)];
      s1Draw();
    });
    s1Draw();
  }

  /* ================= 02 等角对等边 ================= */
  var s2Svg = $("convStage");
  if (s2Svg) {
    var s2L = 240, s2BaseY = 340, s2Alpha = 50;
    var s2Tri = C6.svg("polygon", { fill: "rgba(47,111,143,.07)", stroke: "#2f6f8f", "stroke-width": 2.4 }, s2Svg);
    var s2SideAB = G.line(s2Svg, [0, 0], [0, 0], { stroke: "#a3541f", "stroke-width": 2.6 });
    var s2SideAC = G.line(s2Svg, [0, 0], [0, 0], { stroke: "#a3541f", "stroke-width": 2.6 });
    var s2ArcB = C6.svg("path", { d: "", fill: "none", stroke: "#4f6b3a", "stroke-width": 1.6 }, s2Svg);
    var s2ArcC = C6.svg("path", { d: "", fill: "none", stroke: "#4f6b3a", "stroke-width": 1.6 }, s2Svg);
    var s2ArcA = C6.svg("path", { d: "", fill: "none", stroke: "#b9863c", "stroke-width": 1.6 }, s2Svg);
    var s2LabA = G.txt(s2Svg, [0, 0], "A", { "font-size": 15, "font-weight": 600 });
    var s2LabB = G.txt(s2Svg, [0, 0], "B", { "font-size": 15, "font-weight": 600 });
    var s2LabC = G.txt(s2Svg, [0, 0], "C", { "font-size": 15, "font-weight": 600 });
    var s2AngB = G.txt(s2Svg, [0, 0], "", { "font-size": 12, fill: "#4f6b3a" });
    var s2AngC = G.txt(s2Svg, [0, 0], "", { "font-size": 12, fill: "#4f6b3a" });
    var s2AngA = G.txt(s2Svg, [0, 0], "", { "font-size": 12, fill: "#b9863c" });
    var s2LenAB = G.txt(s2Svg, [0, 0], "", { "font-size": 12, fill: "#a3541f" });
    var s2LenAC = G.txt(s2Svg, [0, 0], "", { "font-size": 12, fill: "#a3541f" });
    function s2Draw() {
      var rad = s2Alpha * Math.PI / 180;
      var half = s2L * Math.cos(rad), h = s2L * Math.sin(rad);
      var A = [340, s2BaseY - h], B = [340 - half, s2BaseY], C = [340 + half, s2BaseY];
      s2Tri.setAttribute("points", A.join(",") + " " + B.join(",") + " " + C.join(","));
      setLine(s2SideAB, A, B); setLine(s2SideAC, A, C);
      s2ArcB.setAttribute("d", G.arc(B, A, C, 34));
      s2ArcC.setAttribute("d", G.arc(C, B, A, 34));
      s2ArcA.setAttribute("d", G.arc(A, B, C, 30));
      setT(s2LabA, [A[0], A[1] - 16], "A");
      setT(s2LabB, [B[0] - 18, B[1] + 8], "B");
      setT(s2LabC, [C[0] + 18, C[1] + 8], "C");
      setT(s2AngB, G.arcLabel(B, A, C, 34), fmt(s2Alpha) + "°");
      setT(s2AngC, G.arcLabel(C, B, A, 34), fmt(s2Alpha) + "°");
      setT(s2AngA, G.arcLabel(A, B, C, 30), fmt(180 - 2 * s2Alpha) + "°");
      setT(s2LenAB, [G.mid(A, B)[0] - 20, G.mid(A, B)[1]], "AB=" + fmt(G.dist(A, B)));
      setT(s2LenAC, [G.mid(A, C)[0] + 20, G.mid(A, C)[1]], "AC=" + fmt(G.dist(A, C)));
      $("baseAngleVal").textContent = s2Alpha + "°";
      $("convReadout").innerHTML = "<b>读数：</b>∠B＝∠C＝" + fmt(s2Alpha) + "°，顶角∠A＝" + fmt(180 - 2 * s2Alpha) +
        "°；AB＝AC＝" + fmt(G.dist(A, B)) + "。<b>等角对等边：</b>只要两个角相等，它们所对的边就相等。";
    }
    var s2Range = $("baseAngle");
    s2Range.addEventListener("input", function () { s2Alpha = +this.value; s2Draw(); });
    s2Draw();
  }

  /* ================= 03 分类讨论 ================= */
  var s3Pick = $("casePick");
  if (s3Pick) {
    var s3Text = {
      leg3: "<b>3 为腰：</b>三边 3、3、7。因为 3＋3＝6＜7，不满足「两边之和大于第三边」，所以这种情况<b>不成立</b>。",
      leg7: "<b>7 为腰：</b>三边 7、7、3。7＋3＞7，成立，周长＝7＋7＋3＝<b>17</b>。",
      apex40: "<b>40° 为顶角：</b>两底角各 (180−40)÷2＝<b>70°</b>，成立。",
      base40: "<b>40° 为底角：</b>另一底角也是 40°，顶角＝180−40−40＝<b>100°</b>，成立。",
      apex100: "<b>100° 为顶角：</b>两底角各 (180−100)÷2＝<b>40°</b>，成立。100° 不能作底角，否则内角和超过 180°。"
    };
    function s3Show(key) {
      var trs = s3Pick.parentNode.querySelectorAll("tr[data-row]");
      for (var i = 0; i < trs.length; i++) {
        trs[i].classList.toggle("is-hot", trs[i].getAttribute("data-row") === key);
        trs[i].classList.toggle("is-bad", trs[i].getAttribute("data-row") === "leg3");
      }
      $("caseReadout").innerHTML = s3Text[key];
    }
    var s3Btns = s3Pick.querySelectorAll("button[data-case]");
    for (var s3i = 0; s3i < s3Btns.length; s3i++) {
      s3Btns[s3i].addEventListener("click", function () {
        for (var j = 0; j < s3Btns.length; j++) s3Btns[j].classList.remove("is-on");
        this.classList.add("is-on");
        s3Show(this.getAttribute("data-case"));
      });
    }
    s3Show("leg3");
  }
})();
"""

MIS = mis_block([
    ("分类漏情况", "已知两边时，两条边都可能当腰，必须两种情况都算；已知一角时，这个角可能作顶角也可能作底角。"),
    ("不检验三边关系", "算出三边后要检查「任意两边之和大于第三边」，3、3、7 就是典型反例。"),
    ("三线合一用错对象", "三线合一只在等腰三角形中成立，一般三角形没有这个性质。"),
    ("顶角、底角混用", "100° 只能作顶角；把 100° 当底角会算出负的顶角。"),
])

SECTIONS = SECTIONS.replace("__MIS__", MIS).replace("__QUIZ__", quiz_block(_QUIZ))
