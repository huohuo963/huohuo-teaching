# -*- coding: utf-8 -*-
"""15.3.2 等边三角形（3 屏：性质 / 判定 / 含 30° 角的直角三角形）"""

from geo import GEO_CSS, GEO_JS
from _base import quiz_block, mis_block

TITLE = "等边三角形"
SUBTITLE = "三边相等、三个角都是 60°；有一个角是 60° 的等腰三角形就是等边三角形；30° 角所对的直角边等于斜边的一半。"

GOAL = "本节把等边三角形的性质、三种判定和含 30° 角的直角三角形连起来：等边三角形沿高剪开，正好得到两个 30°-60°-90° 的三角形。对应课本 p82–85。"

EXTRA_CSS = GEO_CSS + r"""
  .ratio-table { width: 100%; border-collapse: collapse; margin-top: 10px; font-size: 13.5px; }
  .ratio-table th, .ratio-table td { border: 1px solid var(--line); padding: 8px 9px; text-align: center; }
  .ratio-table th { background: #f7f1e4; color: var(--brand-deep); }
  .ratio-table td.hot { background: #fbf5e8; font-weight: 600; }
"""

_QUIZ = [
    {
        "stem": "等边三角形的每一个内角都等于（　）",
        "opts": [
            ("30°", False),
            ("45°", False),
            ("60°", True),
            ("90°", False),
        ],
        "fb": "三边相等 ⇒ 三角相等，内角和 180° ⇒ 每个角 180÷3＝60°。",
    },
    {
        "stem": "下列条件中，不能判定三角形是等边三角形的是（　）",
        "opts": [
            ("三边相等", False),
            ("三个角都相等", False),
            ("有一个角是 60° 的等腰三角形", False),
            ("有一个角是 60° 的三角形", True),
        ],
        "fb": "只有「有一个角是 60°」还不够，必须加上「等腰三角形」这个前提；一般三角形有一个 60° 角，另外两个角可以是 50° 和 70°。",
    },
    {
        "stem": "在 Rt△ABC 中，∠C＝90°，∠A＝30°，AB＝8，则 BC＝（　）",
        "opts": [
            ("4", True),
            ("8", False),
            ("4√3", False),
            ("2", False),
        ],
        "fb": "30° 角所对的直角边是斜边的一半：BC 是∠A 所对的边，所以 BC＝AB÷2＝4。",
    },
    {
        "stem": "在 Rt△ABC 中，∠C＝90°，∠A＝30°，AB＝6，则 AC＝（　）",
        "opts": [
            ("3", False),
            ("3√3", True),
            ("6", False),
            ("6√3", False),
        ],
        "fb": "BC＝3，AC＝√(AB²−BC²)＝√(36−9)＝3√3；也可用 AC＝AB·cos30°＝3√3。",
    },
    {
        "stem": "等边三角形的边长为 4，则它的一条高为（　）",
        "opts": [
            ("2", False),
            ("2√3", True),
            ("4", False),
            ("4√3", False),
        ],
        "fb": "高把等边三角形分成两个 30°-60°-90° 三角形，高＝边长×√3/2＝4×√3/2＝2√3。",
    },
]

SECTIONS = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>等边三角形的性质</h2></div>
    <p class="sec-sub">拖动边长滑杆，三边始终相等、三个角始终是 60°。三条虚线是三条对称轴，也是三线合一。</p>
    <div class="card">
      <div class="slider-row">
        <label for="eqSide">边长 a</label>
        <input id="eqSide" type="range" min="120" max="300" step="1" value="220">
        <span class="slider-val" id="eqSideVal">220</span>
      </div>
      <div class="stage"><svg id="eqStage" viewBox="0 0 680 400" role="img" aria-label="等边三角形的性质"></svg></div>
      <div class="readout" id="eqReadout"></div>
      <p class="note"><b>课本 p82：</b>等边三角形的三个内角都相等，并且每一个角都等于 60°；等边三角形是轴对称图形，有三条对称轴。</p>
    </div>
  </section>

  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>判定：有一个角是 60° 的等腰三角形</h2></div>
    <p class="sec-sub">AB＝AC 固定，拖动顶角。顶角调到 60° 时，三个角都成了 60°，三边也相等。</p>
    <div class="card">
      <div class="slider-row">
        <label for="apexA">顶角 ∠A</label>
        <input id="apexA" type="range" min="20" max="140" step="1" value="80">
        <span class="slider-val" id="apexAVal">80°</span>
      </div>
      <div class="stage"><svg id="apexStage" viewBox="0 0 680 400" role="img" aria-label="有一个角是 60 度的等腰三角形"></svg></div>
      <div class="readout" id="apexReadout"></div>
      <div class="preset-row">
        <button class="btn" type="button" data-theta="60">顶角 60°</button>
        <button class="btn" type="button" data-theta="90">顶角 90°</button>
        <button class="btn" type="button" data-theta="120">顶角 120°</button>
      </div>
      <p class="note"><b>课本 p83：</b>三个角都相等的三角形是等边三角形；<b>有一个角是 60° 的等腰三角形</b>是等边三角形。注意「等腰」这个前提不能丢。</p>
    </div>
  </section>

  <section id="s03">
    <div class="sec-head"><span class="sec-no">03</span><h2>含 30° 角的直角三角形</h2></div>
    <p class="sec-sub">斜边 AB 滑杆变化，30° 角所对的直角边 BC 始终是 AB 的一半，另一直角边 AC 始终是 AB 的 √3/2 倍。</p>
    <div class="card">
      <div class="slider-row">
        <label for="hypAB">斜边 AB</label>
        <input id="hypAB" type="range" min="160" max="360" step="1" value="300">
        <span class="slider-val" id="hypABVal">300</span>
      </div>
      <div class="stage"><svg id="r30Stage" viewBox="0 0 680 400" role="img" aria-label="含30度角的直角三角形"></svg></div>
      <div class="readout" id="r30Readout"></div>
      <table class="ratio-table">
        <thead><tr><th>边</th><th>与斜边的关系</th><th>当前长度</th></tr></thead>
        <tbody>
          <tr><td>BC（30° 所对）</td><td>AB ÷ 2</td><td id="bcCell">150</td></tr>
          <tr><td>AC（60° 所对）</td><td>AB × √3/2</td><td id="acCell">259.8</td></tr>
          <tr><td>AB（斜边）</td><td>—</td><td id="abCell">300</td></tr>
        </tbody>
      </table>
      <p class="note"><b>课本 p84–85：</b>在直角三角形中，如果一个锐角等于 30°，那么它所对的直角边等于斜边的一半。把等边三角形沿一条高剪开，正好得到两个这样的三角形。</p>
    </div>
  </section>

  <section id="s04">
    <div class="sec-head"><span class="sec-no">04</span><h2>四个常见错误</h2></div>
    __MIS__
  </section>

  <section id="s05">
    <div class="sec-head"><span class="sec-no">05</span><h2>小结与中考连接</h2></div>
    <div class="conclusion">
      三句话：<b>等边三角形三边相等、三角都是 60°</b>；<b>有一个角是 60° 的等腰三角形是等边三角形</b>；<b>30° 角所对的直角边等于斜边的一半</b>。
      <p class="transfer"><b>最容易丢分：</b>判定「有一个角是 60°」前面漏掉「等腰」；30° 角所对的边找错；把「斜边的一半」记成「直角边的一半」。</p>
      <div class="exam">
        <b>长春真题回看：</b>2025 年第 23 题在等腰直角三角形中研究动线段，2024 年第 23 题在等腰三角形中求最小值，都会用到 30° 或 60° 的特殊角；2023 年第 13 题折叠正五边形，考的也是特殊角计算。<br>
        <b>教材复习题原型：</b>证明一个三角形是等边三角形；用 30° 角性质求线段长；等边三角形与直角三角形综合计算。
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
  <h2>教师模式 · 15.3.2 等边三角形</h2>
  <p>2024 人教版八上第十五章 15.3（p82–85），教材约 2 课时。核对日期 2026-12-02。</p>

  <h3>本节目标</h3>
  <p>掌握等边三角形的性质与三种判定；掌握含 30° 角的直角三角形的边角关系；理解等边三角形与 30°-60°-90° 三角形的联系。</p>

  <h3>3 分钟开场</h3>
  <p>把等边三角形沿一条高剪开，得到两个什么三角形？量一量 30° 角所对的边和斜边，猜一猜数量关系，再证明。</p>

  <h3>板书提纲</h3>
  <ol>
    <li>性质：三边相等，三角都是 60°，三条对称轴。</li>
    <li>判定：三边相等；三角相等；有一个角是 60° 的等腰三角形。</li>
    <li>30° 角所对的直角边＝斜边的一半。</li>
    <li>三边比：1 : √3 : 2（30°、60°、90° 所对）。</li>
  </ol>

  <h3>易错点</h3>
  <ol>
    <li>「有一个角是 60°」漏掉等腰前提。</li>
    <li>30° 角所对的边找错，把邻边当对边。</li>
    <li>把「斜边的一半」记成「直角边的一半」。</li>
    <li>等边三角形的高算成边长的一半。</li>
  </ol>

  <h3>与中考的衔接</h3>
  <p>长春卷常用特殊角构造计算：2025 第 23 题等腰直角三角形、2024 第 23 题最小值、2023 第 13 题正五边形折叠，都要求对 30°、60°、45° 的边角关系很熟。</p>

  <h3>课后 1 题</h3>
  <p>等边三角形边长为 6，求高和面积。答：高＝3√3，面积＝½×6×3√3＝9√3。</p>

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

  /* ================= 01 等边三角形性质 ================= */
  var s1Svg = $("eqStage");
  if (s1Svg) {
    var s1Side = 220, s1BaseY = 340;
    var s1Tri = C6.svg("polygon", { fill: "rgba(163,84,31,.07)", stroke: "#a3541f", "stroke-width": 2.6 }, s1Svg);
    var s1MedA = G.line(s1Svg, [0, 0], [0, 0], { stroke: "#2f6f8f", "stroke-width": 1.5, "stroke-dasharray": "6 5" });
    var s1MedB = G.line(s1Svg, [0, 0], [0, 0], { stroke: "#2f6f8f", "stroke-width": 1.5, "stroke-dasharray": "6 5" });
    var s1MedC = G.line(s1Svg, [0, 0], [0, 0], { stroke: "#2f6f8f", "stroke-width": 1.5, "stroke-dasharray": "6 5" });
    var s1LabA = G.txt(s1Svg, [0, 0], "A", { "font-size": 15, "font-weight": 600 });
    var s1LabB = G.txt(s1Svg, [0, 0], "B", { "font-size": 15, "font-weight": 600 });
    var s1LabC = G.txt(s1Svg, [0, 0], "C", { "font-size": 15, "font-weight": 600 });
    var s1AngA = G.txt(s1Svg, [0, 0], "60°", { "font-size": 12, fill: "#4f6b3a" });
    var s1AngB = G.txt(s1Svg, [0, 0], "60°", { "font-size": 12, fill: "#4f6b3a" });
    var s1AngC = G.txt(s1Svg, [0, 0], "60°", { "font-size": 12, fill: "#4f6b3a" });
    var s1LenAB = G.txt(s1Svg, [0, 0], "", { "font-size": 12, fill: "#a3541f" });
    var s1LenBC = G.txt(s1Svg, [0, 0], "", { "font-size": 12, fill: "#a3541f" });
    var s1LenCA = G.txt(s1Svg, [0, 0], "", { "font-size": 12, fill: "#a3541f" });
    function s1Draw() {
      var a = s1Side, h = a * Math.sqrt(3) / 2;
      var A = [340, s1BaseY - h], B = [340 - a / 2, s1BaseY], C = [340 + a / 2, s1BaseY];
      s1Tri.setAttribute("points", A.join(",") + " " + B.join(",") + " " + C.join(","));
      setLine(s1MedA, A, G.mid(B, C)); setLine(s1MedB, B, G.mid(A, C)); setLine(s1MedC, C, G.mid(A, B));
      setT(s1LabA, [A[0], A[1] - 16], "A");
      setT(s1LabB, [B[0] - 18, B[1] + 8], "B");
      setT(s1LabC, [C[0] + 18, C[1] + 8], "C");
      setT(s1AngA, G.arcLabel(A, B, C, 34), "60°");
      setT(s1AngB, G.arcLabel(B, A, C, 34), "60°");
      setT(s1AngC, G.arcLabel(C, B, A, 34), "60°");
      setT(s1LenAB, [G.mid(A, B)[0] - 18, G.mid(A, B)[1]], "AB=" + fmt(a));
      setT(s1LenBC, [340, s1BaseY + 20], "BC=" + fmt(a));
      setT(s1LenCA, [G.mid(A, C)[0] + 18, G.mid(A, C)[1]], "CA=" + fmt(a));
      $("eqSideVal").textContent = fmt(a);
      $("eqReadout").innerHTML = "<b>读数：</b>AB＝BC＝CA＝" + fmt(a) + "，∠A＝∠B＝∠C＝60°。三条虚线是三条对称轴，" +
        "每一条都同时是中线、高线和角平分线（三线合一）。";
    }
    var s1Range = $("eqSide");
    s1Range.addEventListener("input", function () { s1Side = +this.value; s1Draw(); });
    s1Draw();
  }

  /* ================= 02 判定 ================= */
  var s2Svg = $("apexStage");
  if (s2Svg) {
    var s2L = 200, s2BaseY = 340, s2Apex = 80;
    var s2Tri = C6.svg("polygon", { fill: "rgba(163,84,31,.07)", stroke: "#a3541f", "stroke-width": 2.6 }, s2Svg);
    var s2LabA = G.txt(s2Svg, [0, 0], "A", { "font-size": 15, "font-weight": 600 });
    var s2LabB = G.txt(s2Svg, [0, 0], "B", { "font-size": 15, "font-weight": 600 });
    var s2LabC = G.txt(s2Svg, [0, 0], "C", { "font-size": 15, "font-weight": 600 });
    var s2AngA = G.txt(s2Svg, [0, 0], "", { "font-size": 12, fill: "#b9863c" });
    var s2AngB = G.txt(s2Svg, [0, 0], "", { "font-size": 12, fill: "#4f6b3a" });
    var s2AngC = G.txt(s2Svg, [0, 0], "", { "font-size": 12, fill: "#4f6b3a" });
    var s2Badge = G.txt(s2Svg, [340, 48], "", { "font-size": 14, "font-weight": 600, fill: "#4f6b3a" });
    function s2Draw() {
      var rad = s2Apex / 2 * Math.PI / 180;
      var half = s2L * Math.sin(rad), h = s2L * Math.cos(rad);
      var A = [340, s2BaseY - h], B = [340 - half, s2BaseY], C = [340 + half, s2BaseY];
      s2Tri.setAttribute("points", A.join(",") + " " + B.join(",") + " " + C.join(","));
      var baseAng = (180 - s2Apex) / 2;
      setT(s2LabA, [A[0], A[1] - 16], "A");
      setT(s2LabB, [B[0] - 18, B[1] + 8], "B");
      setT(s2LabC, [C[0] + 18, C[1] + 8], "C");
      setT(s2AngA, G.arcLabel(A, B, C, 32), fmt(s2Apex) + "°");
      setT(s2AngB, G.arcLabel(B, A, C, 34), fmt(baseAng) + "°");
      setT(s2AngC, G.arcLabel(C, B, A, 34), fmt(baseAng) + "°");
      var isEq = Math.abs(s2Apex - 60) < 0.5;
      s2Tri.setAttribute("stroke", isEq ? "#4f6b3a" : "#a3541f");
      s2Badge.textContent = isEq ? "顶角 60° ⇒ 三个角都 60° ⇒ 等边三角形" : "等腰三角形（AB＝AC），还不是等边三角形";
      s2Badge.setAttribute("fill", isEq ? "#4f6b3a" : "#96886f");
      $("apexAVal").textContent = fmt(s2Apex) + "°";
      $("apexReadout").innerHTML = "<b>读数：</b>AB＝AC＝" + fmt(s2L) + "，∠A＝" + fmt(s2Apex) + "°，∠B＝∠C＝" + fmt(baseAng) +
        "°。" + (isEq ? "<b>顶角 60°，两个底角也都是 60°，三个角都相等，所以是等边三角形。</b>"
          : "顶角不是 60°，虽然两腰相等，但三边不全相等，不是等边三角形。");
    }
    var s2Range = $("apexA");
    s2Range.addEventListener("input", function () { s2Apex = +this.value; s2Draw(); });
    var s2Btns = document.querySelectorAll("button[data-theta]");
    for (var s2i = 0; s2i < s2Btns.length; s2i++) {
      s2Btns[s2i].addEventListener("click", function () {
        s2Apex = +this.getAttribute("data-theta");
        s2Range.value = s2Apex;
        s2Draw();
      });
    }
    s2Draw();
  }

  /* ================= 03 含 30° 角的直角三角形 ================= */
  var s3Svg = $("r30Stage");
  if (s3Svg) {
    var s3H = 300;
    var s3Tri = C6.svg("polygon", { fill: "rgba(47,111,143,.07)", stroke: "#2f6f8f", "stroke-width": 2.6 }, s3Svg);
    var s3RM = C6.svg("path", { d: "", fill: "none", stroke: "#83401a", "stroke-width": 1.6 }, s3Svg);
    var s3ArcA = C6.svg("path", { d: "", fill: "none", stroke: "#b9863c", "stroke-width": 1.6 }, s3Svg);
    var s3ArcB = C6.svg("path", { d: "", fill: "none", stroke: "#4f6b3a", "stroke-width": 1.6 }, s3Svg);
    var s3LabA = G.txt(s3Svg, [0, 0], "A", { "font-size": 15, "font-weight": 600 });
    var s3LabB = G.txt(s3Svg, [0, 0], "B", { "font-size": 15, "font-weight": 600 });
    var s3LabC = G.txt(s3Svg, [0, 0], "C", { "font-size": 15, "font-weight": 600 });
    var s3AngA = G.txt(s3Svg, [0, 0], "30°", { "font-size": 12, fill: "#b9863c" });
    var s3AngB = G.txt(s3Svg, [0, 0], "60°", { "font-size": 12, fill: "#4f6b3a" });
    var s3LenBC = G.txt(s3Svg, [0, 0], "", { "font-size": 12, fill: "#2f6f8f" });
    var s3LenAC = G.txt(s3Svg, [0, 0], "", { "font-size": 12, fill: "#a3541f" });
    var s3LenAB = G.txt(s3Svg, [0, 0], "", { "font-size": 12, fill: "#83401a" });
    function s3Draw() {
      var H = s3H, bc = H / 2, ac = H * Math.sqrt(3) / 2;
      var C = [200, 340], B = [200 + bc, 340], A = [200, 340 - ac];
      s3Tri.setAttribute("points", A.join(",") + " " + B.join(",") + " " + C.join(","));
      s3RM.setAttribute("d", G.rightMark(C, [1, 0], [0, -1], 14));
      s3ArcA.setAttribute("d", G.arc(A, B, C, 34));
      s3ArcB.setAttribute("d", G.arc(B, A, C, 34));
      setT(s3LabA, [A[0] - 18, A[1] - 6], "A");
      setT(s3LabB, [B[0] + 18, B[1] + 8], "B");
      setT(s3LabC, [C[0] - 18, C[1] + 16], "C");
      setT(s3AngA, G.arcLabel(A, B, C, 34), "30°");
      setT(s3AngB, G.arcLabel(B, A, C, 34), "60°");
      setT(s3LenBC, [G.mid(B, C)[0], C[1] + 20], "BC=" + fmt(bc));
      setT(s3LenAC, [C[0] - 22, G.mid(A, C)[1]], "AC=" + fmt(ac));
      setT(s3LenAB, [G.mid(A, B)[0] + 22, G.mid(A, B)[1]], "AB=" + fmt(H));
      $("hypABVal").textContent = fmt(H);
      $("bcCell").textContent = fmt(bc);
      $("acCell").textContent = fmt(ac);
      $("abCell").textContent = fmt(H);
      $("r30Readout").innerHTML = "<b>读数：</b>∠A＝30°，∠C＝90°，AB＝" + fmt(H) + "；BC＝" + fmt(bc) + "＝AB÷2，AC＝" +
        fmt(ac) + "≈0.866AB。<b>结论：</b>30° 角所对的直角边等于斜边的一半，三边比为 1 : √3 : 2。";
    }
    var s3Range = $("hypAB");
    s3Range.addEventListener("input", function () { s3H = +this.value; s3Draw(); });
    s3Draw();
  }
})();
"""

MIS = mis_block([
    ("判定漏掉「等腰」", "「有一个角是 60°」必须加上「等腰三角形」这个前提；一般三角形有一个 60° 角不一定是等边。"),
    ("30° 角所对的边找错", "先找 30° 角，它<b>对面</b>的那条直角边才是斜边的一半，不要拿邻边。"),
    ("「斜边的一半」记反", "是<b>30° 角所对的直角边</b>等于斜边的一半，不是任意一条直角边。"),
    ("等边三角形的高算错", "高＝边长×√3/2，不是边长的一半；可以现场用 30°-60°-90° 三角形推一遍。"),
])

SECTIONS = SECTIONS.replace("__MIS__", MIS).replace("__QUIZ__", quiz_block(_QUIZ))
