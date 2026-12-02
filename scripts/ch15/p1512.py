# -*- coding: utf-8 -*-
"""15.1.2 线段的垂直平分线（2 屏：性质与判定 / 尺规作图）"""

from geo import GEO_CSS, GEO_JS
from _base import quiz_block, mis_block

TITLE = "线段的垂直平分线"
SUBTITLE = "垂直平分线上的点到线段两端距离相等；反过来，到两端距离相等的点也在这条垂直平分线上。"

GOAL = "本节把「性质」和「判定」成对讲清：先用拖动验证 PA＝PB，再反过来由 PA＝PB 找点；最后用尺规把这条线真正作出来，并说明半径为什么必须大于 AB 的一半。对应课本 p67–71。"

EXTRA_CSS = GEO_CSS + r"""
  .proof3 { width: 100%; border-collapse: collapse; margin-top: 10px; font-size: 13.5px; }
  .proof3 th, .proof3 td { border: 1px solid var(--line); padding: 8px 9px; text-align: left; vertical-align: top; }
  .proof3 th { background: #f7f1e4; color: var(--brand-deep); }
  .proof3 td:nth-child(1) { width: 38%; }
  .proof3 td:nth-child(2) { width: 34%; }
"""

_QUIZ = [
    {
        "stem": "线段 AB 的垂直平分线 l 上有一点 P，则（　）",
        "opts": [
            ("PA＞PB", False),
            ("PA＝PB", True),
            ("PA＜PB", False),
            ("无法确定", False),
        ],
        "fb": "垂直平分线的性质：线段垂直平分线上的点到线段两端的距离相等。",
    },
    {
        "stem": "下列条件中，能判定点 P 在线段 AB 的垂直平分线上的是（　）",
        "opts": [
            ("PA＝PB", True),
            ("P 是 AB 的中点", False),
            ("∠PAB＝∠PBA", False),
            ("P 到 AB 的距离等于 AB 的一半", False),
        ],
        "fb": "判定：到线段两端距离相等的点在线段的垂直平分线上。P 是中点只说明在 AB 上，不一定垂直。",
    },
    {
        "stem": "用尺规作线段 AB 的垂直平分线，两弧的半径 r 必须满足（　）",
        "opts": [
            ("r＜AB/2", False),
            ("r＝AB/2", False),
            ("r＞AB/2", True),
            ("r 任意", False),
        ],
        "fb": "半径等于 AB/2 时两弧相切，只有一个交点；小于 AB/2 时两弧不相交；必须大于 AB/2 才能得到两个交点。",
    },
    {
        "stem": "到三角形三个顶点距离相等的点是（　）",
        "opts": [
            ("三条中线的交点", False),
            ("三条角平分线的交点", False),
            ("三条垂直平分线的交点", True),
            ("三条高的交点", False),
        ],
        "fb": "到 A、B 距离相等 ⇒ 在 AB 的垂直平分线上；到 B、C 距离相等 ⇒ 在 BC 的垂直平分线上；两条的交点就是外心。",
    },
    {
        "stem": "在 △ABC 中，AB 的垂直平分线交 BC 于点 D，若 AC＝5，BC＝8，则 △ACD 的周长是（　）",
        "opts": [
            ("13", True),
            ("8", False),
            ("18", False),
            ("无法确定", False),
        ],
        "fb": "D 在 AB 的垂直平分线上 ⇒ DA＝DB，所以 △ACD 周长＝AC＋CD＋DA＝AC＋CD＋DB＝AC＋BC＝5＋8＝13。",
    },
]

SECTIONS = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>性质与判定：到两端距离相等</h2></div>
    <p class="sec-sub">拖动点 P。它在 l 上时 PA＝PB；离开 l 后立刻不相等。先看现象，再看下面的三段证明。</p>
    <div class="card">
      <div class="stage"><svg id="bisStage" viewBox="0 0 680 400" role="img" aria-label="垂直平分线上的点到线段两端距离相等"></svg></div>
      <div class="readout" id="bisReadout"></div>
      <div class="preset-row">
        <button class="btn" type="button" data-case="on">线上一点</button>
        <button class="btn" type="button" data-case="off">线外一点</button>
        <button class="btn" type="button" data-case="seg">线段上一点</button>
      </div>
      <table class="proof3">
        <thead><tr><th>因为（条件）</th><th>所以（结论）</th><th>依据</th></tr></thead>
        <tbody>
          <tr><td>P 在 AB 的垂直平分线 l 上，l 交 AB 于 M</td><td>PM⊥AB，AM＝BM</td><td>垂直平分线的定义</td></tr>
          <tr><td>PM＝PM，∠PMA＝∠PMB＝90°，AM＝BM</td><td>△PMA≌△PMB</td><td>SAS</td></tr>
          <tr><td>△PMA≌△PMB</td><td>PA＝PB</td><td>全等三角形的对应边相等</td></tr>
          <tr><td>反过来：PA＝PB，PM⊥AB 于 M</td><td>Rt△PMA≌Rt△PMB</td><td>HL（斜边 PA＝PB，直角边 PM 公共）</td></tr>
          <tr><td>Rt△PMA≌Rt△PMB</td><td>AM＝BM，即 l 垂直平分 AB</td><td>对应边相等</td></tr>
        </tbody>
      </table>
      <p class="note"><b>课本 p67–68：</b>性质——线段垂直平分线上的点到线段两端的距离相等；判定——到线段两端距离相等的点在线段的垂直平分线上。两者是互逆关系，但证明方法不同：性质用 SAS，判定用 HL。</p>
    </div>
  </section>

  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>尺规作图：作线段的垂直平分线</h2></div>
    <p class="sec-sub">半径滑杆变化时盯住两弧：半径太小不相交，等于 AB 的一半时相切，只有大于一半才有两个交点。</p>
    <div class="card">
      <div class="slider-row">
        <label for="arcR">两弧半径 r</label>
        <input id="arcR" type="range" min="80" max="220" step="1" value="180">
        <span class="slider-val" id="arcRVal">180</span>
      </div>
      <div class="stage"><svg id="arcStage" viewBox="0 0 680 420" role="img" aria-label="尺规作线段的垂直平分线"></svg></div>
      <div class="readout" id="arcReadout"></div>
      <div class="chiprow" id="arcSteps">
        <button class="chip is-on" type="button" data-step="1">① 以 A 为圆心画弧</button>
        <button class="chip" type="button" data-step="2">② 以 B 为圆心画弧</button>
        <button class="chip" type="button" data-step="3">③ 两弧交于 M、N</button>
        <button class="chip" type="button" data-step="4">④ 作直线 MN</button>
      </div>
      <p class="note"><b>课本 p69：</b>分别以 A、B 为圆心，大于 AB 一半的长为半径画弧，两弧交于 M、N，作直线 MN，则 MN 就是 AB 的垂直平分线。<b>依据：</b>MA＝MB、NA＝NB，到两端距离相等的点都在 AB 的垂直平分线上，两点确定一条直线。</p>
    </div>
  </section>

  <section id="s03">
    <div class="sec-head"><span class="sec-no">03</span><h2>四个常见错误</h2></div>
    __MIS__
  </section>

  <section id="s04">
    <div class="sec-head"><span class="sec-no">04</span><h2>小结与中考连接</h2></div>
    <div class="conclusion">
      三句话：<b>垂直平分线上的点，到两端距离相等</b>；<b>到两端距离相等的点，在垂直平分线上</b>；<b>尺规作图的半径必须大于 AB 的一半</b>。
      <p class="transfer"><b>最容易丢分：</b>性质与判定方向写反；作图半径取成 AB 的一半；只画弧不标交点 M、N；把垂直平分线画成线段。</p>
      <div class="exam">
        <b>长春真题回看：</b>2021 年第 7 题用尺规在 BC 上找点使 △ACD 为等腰，判断作法正误；2025 年第 22 题尺规作平面图形的最小覆盖圆，关键就是作两条垂直平分线定圆心。<br>
        <b>教材复习题原型：</b>用垂直平分线证明线段相等；在直线上找一点使到两定点距离相等；作轴对称图形的对称轴。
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
  <h2>教师模式 · 15.1.2 线段的垂直平分线</h2>
  <p>2024 人教版八上第十五章 15.1（p67–71），教材约 2 课时。核对日期 2026-12-02。</p>

  <h3>本节目标</h3>
  <p>掌握垂直平分线的性质与判定，能区分二者的条件和结论；会用尺规作线段的垂直平分线，并说明作图依据；知道外心是三条垂直平分线的交点。</p>

  <h3>3 分钟开场</h3>
  <p>在黑板上画线段 AB，问：到 A、B 距离相等的点在哪里？先让学生猜，再用两根等长的绳子演示，最后落到「垂直平分线」这条直线上。</p>

  <h3>板书提纲</h3>
  <ol>
    <li>性质：P 在 l 上 ⇒ PA＝PB（SAS 证明）。</li>
    <li>判定：PA＝PB ⇒ P 在 l 上（HL 证明）。</li>
    <li>尺规：半径 r＞AB/2，两弧交于 M、N，直线 MN 即为所求。</li>
    <li>应用：外心、作对称轴、找到两定点等距的点。</li>
  </ol>

  <h3>易错点</h3>
  <ol>
    <li>把判定当性质用，条件和结论写反。</li>
    <li>半径取 AB/2，两弧相切只有一个交点。</li>
    <li>两弧交点不标字母，直接连线，过程不完整。</li>
    <li>把「垂直平分线」画成一条线段。</li>
  </ol>

  <h3>与中考的衔接</h3>
  <p>长春卷的尺规作图题常把垂直平分线藏在等腰、外接圆背景里：2021 第 7 题判断作法，2025 第 22 题作最小覆盖圆。教学时要求学生每画一步都说依据。</p>

  <h3>课后 1 题</h3>
  <p>在 △ABC 中，AB＝AC，AB 的垂直平分线交 AC 于 D。若 AB＝10，BC＝6，求 △BCD 的周长。答：DA＝DB，周长＝BC＋CD＋DB＝BC＋AC＝6＋10＝16。</p>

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

  /* ================= 01 性质与判定 ================= */
  var s1Svg = $("bisStage");
  if (s1Svg) {
    var s1A = [160, 300], s1B = [520, 300], s1M = [340, 300], s1L = 340;
    var s1P = [430, 170];
    var s1HitP = G.circle(s1Svg, s1P, 13, { fill: "transparent" });
    var s1DotP = G.circle(s1Svg, s1P, 6, { fill: "#cd6a2e" });
    var s1LineAB = G.line(s1Svg, s1A, s1B, { stroke: "#a3541f", "stroke-width": 3 });
    var s1LineL = G.line(s1Svg, [s1L, 60], [s1L, 372], { stroke: "#2f6f8f", "stroke-width": 2, "stroke-dasharray": "8 6" });
    var s1PA = G.line(s1Svg, s1P, s1A, { stroke: "#4f6b3a", "stroke-width": 2 });
    var s1PB = G.line(s1Svg, s1P, s1B, { stroke: "#4f6b3a", "stroke-width": 2 });
    var s1TickA = G.circle(s1Svg, s1M, 4, { fill: "#a3541f" });
    var s1RM = C6.svg("path", { d: "", fill: "none", stroke: "#83401a", "stroke-width": 1.6 }, s1Svg);
    var s1LabA = G.txt(s1Svg, [0, 0], "A", { "font-size": 15, "font-weight": 600 });
    var s1LabB = G.txt(s1Svg, [0, 0], "B", { "font-size": 15, "font-weight": 600 });
    var s1LabM = G.txt(s1Svg, [0, 0], "M", { "font-size": 14, "font-weight": 600 });
    var s1LabP = G.txt(s1Svg, [0, 0], "P", { "font-size": 15, "font-weight": 600, fill: "#cd6a2e" });
    var s1LabL = G.txt(s1Svg, [s1L + 12, 74], "l", { "font-size": 16, "font-weight": 600, fill: "#2f6f8f" });
    var s1LenA = G.txt(s1Svg, [0, 0], "", { "font-size": 12.5, fill: "#4f6b3a" });
    var s1LenB = G.txt(s1Svg, [0, 0], "", { "font-size": 12.5, fill: "#4f6b3a" });

    function s1Draw() {
      var P = s1P;
      setLine(s1PA, P, s1A); setLine(s1PB, P, s1B);
      s1DotP.setAttribute("cx", P[0]); s1DotP.setAttribute("cy", P[1]);
      s1HitP.setAttribute("cx", P[0]); s1HitP.setAttribute("cy", P[1]);
      setT(s1LabP, [P[0] + 13, P[1] - 10], "P");
      setT(s1LabA, [s1A[0] - 20, s1A[1] + 6], "A");
      setT(s1LabB, [s1B[0] + 20, s1B[1] + 6], "B");
      setT(s1LabM, [s1M[0] + 8, s1M[1] + 20], "M");
      setT(s1LenA, [G.mid(P, s1A)[0] - 12, G.mid(P, s1A)[1] - 8], "PA=" + fmt(G.dist(P, s1A)));
      setT(s1LenB, [G.mid(P, s1B)[0] + 14, G.mid(P, s1B)[1] - 8], "PB=" + fmt(G.dist(P, s1B)));
      s1RM.setAttribute("d", G.rightMark(s1M, [1, 0], [0, -1], 12));
      var d1 = G.dist(P, s1A), d2 = G.dist(P, s1B);
      var onLine = Math.abs(P[0] - s1L) < 3;
      var col = onLine ? "#4f6b3a" : "#a33b24";
      s1PA.setAttribute("stroke", col); s1PB.setAttribute("stroke", col);
      $("bisReadout").innerHTML = "<b>读数：</b>PA＝" + fmt(d1) + "，PB＝" + fmt(d2) + "，差＝" + fmt(Math.abs(d1 - d2)) +
        (onLine ? "。<b>P 在 l 上，PA＝PB。</b>" : "。<b>P 不在 l 上，PA≠PB。</b>");
    }
    G.drag(s1Svg, s1HitP, function (p) {
      s1P = [C6.clamp(p.x, 80, 600), C6.clamp(p.y, 70, 360)];
      s1Draw();
    });
    var s1Btns = document.querySelectorAll("button[data-case]");
    for (var s1i = 0; s1i < s1Btns.length; s1i++) {
      s1Btns[s1i].addEventListener("click", function () {
        var k = this.getAttribute("data-case");
        if (k === "on") s1P = [s1L, 170];
        else if (k === "off") s1P = [430, 170];
        else s1P = [230, 300];
        s1Draw();
      });
    }
    s1Draw();
  }

  /* ================= 02 尺规作图 ================= */
  var s2Svg = $("arcStage");
  if (s2Svg) {
    var s2A = [200, 210], s2B = [480, 210], s2Mid = [340, 210];
    var s2Half = 140;
    var s2R = 180;
    var s2ArcA = G.circle(s2Svg, s2A, s2R, { fill: "none", stroke: "#a3541f", "stroke-width": 1.8, "stroke-dasharray": "6 5" });
    var s2ArcB = G.circle(s2Svg, s2B, s2R, { fill: "none", stroke: "#2f6f8f", "stroke-width": 1.8, "stroke-dasharray": "6 5" });
    var s2LineMN = G.line(s2Svg, [0, 0], [0, 0], { stroke: "#4f6b3a", "stroke-width": 2.6 });
    var s2SegAB = G.line(s2Svg, s2A, s2B, { stroke: "#83401a", "stroke-width": 3.2 });
    var s2DotM = G.circle(s2Svg, [0, 0], 5, { fill: "#4f6b3a" });
    var s2DotN = G.circle(s2Svg, [0, 0], 5, { fill: "#4f6b3a" });
    var s2LabA = G.txt(s2Svg, [0, 0], "A", { "font-size": 15, "font-weight": 600 });
    var s2LabB = G.txt(s2Svg, [0, 0], "B", { "font-size": 15, "font-weight": 600 });
    var s2LabM = G.txt(s2Svg, [0, 0], "M", { "font-size": 15, "font-weight": 600, fill: "#4f6b3a" });
    var s2LabN = G.txt(s2Svg, [0, 0], "N", { "font-size": 15, "font-weight": 600, fill: "#4f6b3a" });
    var s2LabR = G.txt(s2Svg, [0, 0], "", { "font-size": 12.5, fill: "#a3541f" });
    var s2Step = 1;

    setT(s2LabA, [s2A[0] - 20, s2A[1] + 20], "A");
    setT(s2LabB, [s2B[0] + 20, s2B[1] + 20], "B");

    function s2Draw() {
      var r = s2R;
      s2ArcA.setAttribute("r", r); s2ArcB.setAttribute("r", r);
      var dy2 = r * r - s2Half * s2Half;
      var ok = dy2 > 0.01;
      var dy = ok ? Math.sqrt(dy2) : 0;
      var M = [340, 210 - dy], N = [340, 210 + dy];
      var showArcsA = s2Step >= 1 ? 1 : 0;
      var showArcsB = s2Step >= 2 ? 1 : 0;
      s2ArcA.setAttribute("opacity", showArcsA);
      s2ArcB.setAttribute("opacity", showArcsB);
      var showPts = s2Step >= 3 && ok ? 1 : 0;
      s2DotM.setAttribute("opacity", showPts); s2DotN.setAttribute("opacity", showPts);
      s2LabM.setAttribute("opacity", showPts); s2LabN.setAttribute("opacity", showPts);
      s2DotM.setAttribute("cx", M[0]); s2DotM.setAttribute("cy", M[1]);
      s2DotN.setAttribute("cx", N[0]); s2DotN.setAttribute("cy", N[1]);
      setT(s2LabM, [M[0] + 16, M[1] - 8], "M");
      setT(s2LabN, [N[0] + 16, N[1] + 16], "N");
      var showLine = s2Step >= 4 && ok ? 1 : 0;
      s2LineMN.setAttribute("opacity", showLine);
      setLine(s2LineMN, [340, 30], [340, 392]);
      setT(s2LabR, [s2A[0] + 14, s2A[1] - 14], "r=" + fmt(r));
      $("arcRVal").textContent = fmt(r);
      var msg;
      if (dy2 < -0.5) {
        msg = "<b>r＝" + fmt(r) + "＜AB/2＝140：</b>两弧不相交，找不到交点 M、N，作不出垂直平分线。把半径调大。";
      } else if (Math.abs(dy2) <= 0.5) {
        msg = "<b>r＝AB/2＝140：</b>两弧相切，只有一个交点，仍然不能确定一条直线。半径必须<b>大于</b> AB 的一半。";
      } else {
        msg = "<b>r＝" + fmt(r) + "＞140：</b>两弧交于 M(340," + fmt(M[1]) + ")、N(340," + fmt(N[1]) + ")，" +
          "MA＝MB＝NA＝NB，所以直线 MN 是 AB 的垂直平分线。";
      }
      $("arcReadout").innerHTML = msg;
    }
    var s2Range = $("arcR");
    s2Range.addEventListener("input", function () { s2R = +this.value; s2Draw(); });
    var s2Chips = $("arcSteps").querySelectorAll("button[data-step]");
    for (var s2i = 0; s2i < s2Chips.length; s2i++) {
      s2Chips[s2i].addEventListener("click", function () {
        for (var j = 0; j < s2Chips.length; j++) s2Chips[j].classList.remove("is-on");
        this.classList.add("is-on");
        s2Step = +this.getAttribute("data-step");
        s2Draw();
      });
    }
    s2Draw();
  }
})();
"""

MIS = mis_block([
    ("性质与判定写反", "性质是「在线上 ⇒ 距离相等」，判定是「距离相等 ⇒ 在线上」。条件和结论不能互换着写。"),
    ("半径取成 AB 的一半", "此时两弧相切只有一个交点，确定不了直线。必须<b>大于</b> AB 的一半。"),
    ("只画弧不标交点", "两弧交点要标 M、N，最后写「直线 MN 即为所求」，否则作图过程不完整。"),
    ("把垂直平分线画成线段", "垂直平分线是<b>直线</b>，要画出线段 AB 的两侧，通常上下都出头。"),
])

SECTIONS = SECTIONS.replace("__MIS__", MIS).replace("__QUIZ__", quiz_block(_QUIZ))
