# -*- coding: utf-8 -*-
"""14.3.1 角平分线的性质（2 屏：性质探究 / 应用与书写）"""

from geo import GEO_CSS, GEO_JS

TITLE = "角平分线的性质"
SUBTITLE = "角平分线上的点到角两边的距离相等；这里的「距离」必须是垂线段的长度。"

GOAL = "本节做两件事：拖动角平分线上的点，看它到两边的垂线段始终相等；再用 AAS 把这条性质证一遍，并在三角形里用它求距离。对应课本 p48–50。"

EXTRA_CSS = GEO_CSS + r"""
  .proof3 { width: 100%; border-collapse: collapse; margin-top: 10px; font-size: 13.5px; }
  .proof3 th, .proof3 td { border: 1px solid var(--line); padding: 8px 9px; text-align: left; vertical-align: top; }
  .proof3 th { background: #f7f1e4; color: var(--brand-deep); }
  .proof3 td:nth-child(1) { width: 40%; }
  .proof3 td:nth-child(2) { width: 28%; }
"""

SECTIONS = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>平分线上的点，到两边一样远</h2></div>
    <p class="sec-sub">OP 是 ∠AOB 的平分线，P 可以在 OP 上拖动。PM⊥OA，PN⊥OB，看 PM 与 PN 的长度。</p>
    <div class="card">
      <div class="stage"><svg id="bisStage" viewBox="0 0 680 420" role="img" aria-label="角平分线上的点到两边距离相等"></svg></div>
      <div class="readout" id="bisReadout"></div>
      <p class="note"><b>课本 p48：</b>角的平分线上的点到角的两边的距离相等。注意「距离」是<b>垂线段</b>的长度，PM、PN 都必须垂直于角的两边。</p>
    </div>
  </section>

  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>用 AAS 证性质，再拿它求距离</h2></div>
    <p class="sec-sub">AD 平分 ∠BAC，DE⊥AB，DF⊥AC。先证 △AED≌△AFD，再得 DE＝DF。</p>
    <div class="card">
      <div class="stage"><svg id="triStage" viewBox="0 0 680 420" role="img" aria-label="三角形中角平分线的性质"></svg></div>
      <div class="readout" id="triReadout"></div>
      <table class="proof3">
        <thead><tr><th>因为（条件）</th><th>所以（结论）</th><th>依据</th></tr></thead>
        <tbody>
          <tr><td>∠AED＝∠AFD＝90°；∠EAD＝∠FAD；AD＝AD</td><td>△AED≌△AFD</td><td>AAS</td></tr>
          <tr><td>△AED≌△AFD</td><td>DE＝DF</td><td>全等三角形的对应边相等</td></tr>
        </tbody>
      </table>
      <p class="note"><b>书写：</b>∵AD 平分 ∠BAC，DE⊥AB，DF⊥AC，∴DE＝DF（角平分线的性质）。三个条件缺一不可：平分角、两条垂线、点在平分线上。</p>
    </div>
  </section>

  <section id="s03">
    <div class="sec-head"><span class="sec-no">03</span><h2>四个常见错误</h2></div>
    <div class="mis-grid">
      <div class="mis"><div class="mis__wrong">错误 01</div><h3>不作垂线就用</h3><p>「距离」必须是垂线段。随便连一条线，长度不一定相等。</p></div>
      <div class="mis"><div class="mis__wrong">错误 02</div><h3>点在角外也用</h3><p>性质的适用对象是角平分线上的点；角外的点即使到两边垂线段相等，也要用判定定理另说。</p></div>
      <div class="mis"><div class="mis__wrong">错误 03</div><h3>把角平分线画成射线</h3><p>三角形的角平分线是线段，从顶点到对边；角的平分线是射线。作图时端点不同。</p></div>
      <div class="mis"><div class="mis__wrong">错误 04</div><h3>证明跳步</h3><p>不能只写「DE＝DF」，要写清 △AED≌△AFD 的三个条件与依据。</p></div>
    </div>
  </section>

  <section id="s04">
    <div class="sec-head"><span class="sec-no">04</span><h2>小结与中考连接</h2></div>
    <div class="conclusion">
      三句话：<b>角平分线上的点到角两边的距离相等</b>；<b>距离是垂线段，不是任意连线</b>；<b>用 AAS 证明，再由全等得边相等</b>。
      <p class="transfer"><b>最容易丢分：</b>不作垂线；把距离画成斜线；证明跳步；角平分线端点画错。</p>
      <div class="exam">
        <b>长春真题回看：</b>2021 年第 7 题、2023 年第 7 题都涉及尺规作角平分线；2024 年第 18 题、2025 年第 23 题的直角背景中，也常用角平分线上的点到两边距离相等来转化线段。<br>
        <b>教材复习题原型：</b>用角平分线的性质求距离；证明两条垂线段相等；在三角形中作角平分线并度量。
      </div>
    </div>
  </section>

  <section id="quizSec">
    <div class="sec-head"><span class="sec-no">05</span><h2>当堂检测：5 题</h2></div>
    <p class="sec-sub">选中即判对错，下面有解析。做完可重做；不计入任何记录。</p>
    <div class="quiz" id="quiz">
      <div class="q">
        <p class="q__stem">1. 点 P 在 ∠AOB 的平分线上，PM⊥OA，PN⊥OB，则（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="1">A. PM＝PN</button>
          <button type="button" data-ok="0">B. PM＞PN</button>
          <button type="button" data-ok="0">C. PM＜PN</button>
          <button type="button" data-ok="0">D. 无法确定</button>
        </div>
        <div class="q__fb"><b>解析：</b>角平分线上的点到角两边的距离相等，PM、PN 都是垂线段，所以相等。</div>
      </div>
      <div class="q">
        <p class="q__stem">2. 在 △ABC 中，AD 平分 ∠BAC，DE⊥AB 于 E，DF⊥AC 于 F。若 DE＝3，则 DF＝（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="1">A. 3</button>
          <button type="button" data-ok="0">B. 6</button>
          <button type="button" data-ok="0">C. 1.5</button>
          <button type="button" data-ok="0">D. 无法确定</button>
        </div>
        <div class="q__fb"><b>解析：</b>D 在 ∠BAC 的平分线上，DE、DF 分别垂直两边，所以 DF＝DE＝3。</div>
      </div>
      <div class="q">
        <p class="q__stem">3. 用 AAS 证明 △AED≌△AFD，下列条件正确的是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="1">A. ∠AED＝∠AFD＝90°，∠EAD＝∠FAD，AD＝AD</button>
          <button type="button" data-ok="0">B. AE＝AF，∠EAD＝∠FAD，AD＝AD</button>
          <button type="button" data-ok="0">C. DE＝DF，∠AED＝∠AFD，AD＝AD</button>
          <button type="button" data-ok="0">D. ∠AED＝∠AFD，∠ADE＝∠ADF，DE＝DF</button>
        </div>
        <div class="q__fb"><b>解析：</b>A 中两角及其中一角的对边（AD 对着 ∠AED/∠AFD），是 AAS；B 是 SAS；C 是 SSA，不行；D 的三条件对应关系不对。</div>
      </div>
      <div class="q">
        <p class="q__stem">4. 下列说法正确的是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="1">A. 角平分线上的点到角两边的距离相等</button>
          <button type="button" data-ok="0">B. 到角两边距离相等的点一定在角平分线上，不用管在不在角内</button>
          <button type="button" data-ok="0">C. 角平分线上的点到角两边的任意连线都相等</button>
          <button type="button" data-ok="0">D. 三角形的角平分线是射线</button>
        </div>
        <div class="q__fb"><b>解析：</b>A 是性质；B 漏了「角的内部」；C 必须是垂线段；D 三角形的角平分线是线段。</div>
      </div>
      <div class="q">
        <p class="q__stem">5. 在 △ABC 中，AD 平分 ∠BAC，DE⊥AB，DF⊥AC。若 AB＝8，AC＝6，DE＝2，则 △ABD 与 △ACD 的面积比为（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="1">A. 4∶3</button>
          <button type="button" data-ok="0">B. 3∶4</button>
          <button type="button" data-ok="0">C. 1∶1</button>
          <button type="button" data-ok="0">D. 2∶3</button>
        </div>
        <div class="q__fb"><b>解析：</b>两个三角形的高都是 DE＝DF＝2，面积比等于底 AB∶AC＝8∶6＝4∶3。</div>
      </div>
    </div>
    <div class="quiz__bar">
      <span id="quizStat">已答 0 / 5 · 答对 0</span>
      <button class="btn" type="button" id="quizReset">重做</button>
    </div>
  </section>
"""

TEACHER = r"""
  <h2>教师模式 · 14.3.1 角平分线的性质</h2>
  <p>2024 人教版八上第十四章 14.3（p48–50），教材 1 课时。核对日期 2026-12-02。</p>

  <h3>本节目标</h3>
  <p>掌握角平分线的性质；理解「距离」是垂线段；能用 AAS 证明性质，并用它求距离、比较面积。</p>

  <h3>3 分钟开场（可直接念）</h3>
  <p>「角平分线上随便取一点，它到角的两边一样远吗？注意，是垂直的距离，不是随便连一条线。今天先量一量，再用 AAS 证一遍。」</p>

  <h3>5 个追问</h3>
  <ol>
    <li>「点到直线的距离怎么画？」期望：过点作垂线，垂线段的长度。</li>
    <li>「P 在平分线上，PM、PN 为什么相等？」期望：AAS 证 △OPM≌△OPN。</li>
    <li>「不垂直行不行？」期望：不行，那就不是距离。</li>
    <li>「三角形的角平分线是射线吗？」期望：不是，是线段。</li>
    <li>「面积比怎么用这条性质？」期望：高相等，面积比等于底之比。</li>
  </ol>

  <h3>3 个预设场景</h3>
  <div class="preset-row">
    <button class="tool-btn" type="button" data-preset="bis" data-target="s01" data-note="性质：拖 P，看 PM、PN 同步变化且相等。">性质探究</button>
    <button class="tool-btn" type="button" data-preset="tri" data-target="s02" data-note="应用：三角形中两条垂线段相等。">三角形应用</button>
    <button class="tool-btn" type="button" data-preset="proof" data-target="s02" data-note="证明：按三列读 AAS。">AAS 证明</button>
  </div>
  <p id="presetNote">性质：距离相等；应用：DE＝DF；证明：两角及一角对边。</p>

  <h3>常见学生反应</h3>
  <ol>
    <li>「我连 PB、PC，为什么不相等？」→ 那不是到边的距离，必须垂直。</li>
    <li>「证明能不能直接写 DE＝DF？」→ 不行，要先证两个直角三角形全等。</li>
    <li>「面积比为什么是底之比？」→ 高相同，面积比等于底之比。</li>
  </ol>

  <h3>与板书、题单的衔接</h3>
  <p>板书：性质——平分线上的点到两边距离相等；证明——AAS；应用——DE＝DF、面积比。题单 6 题：找垂线段、求距离、证相等、面积比、判断正误、简单作图。</p>

  <h3>课后 1 题</h3>
  <p>在 △ABC 中，AD 平分 ∠BAC，DE⊥AB，DF⊥AC，DE＝4。若 AB＝10，AC＝8，求 △ABD 与 △ACD 的面积比。答：高相同，面积比＝10∶8＝5∶4。</p>

  <h3>长春落点</h3>
  <p>2021 年第 7 题、2023 年第 7 题考尺规作角平分线；2024 年第 18 题、2025 年第 23 题的直角背景中，常用角平分线性质转化线段。性质与判定的方向不能混。</p>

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

  /* ================= 01 性质 ================= */
  var svg1 = $("bisStage");
  if (svg1) {
    var O = [140, 330], A = [620, 330];
    var ang = 50;
    var B = [O[0] + 340 * Math.cos(ang * Math.PI / 180), O[1] - 340 * Math.sin(ang * Math.PI / 180)];
    var dir = [Math.cos(25 * Math.PI / 180), -Math.sin(25 * Math.PI / 180)];
    var tP = 230;
    var P = G.add(O, G.mul(dir, tP));
    var M = G.foot(P, O, A).p;
    var N = G.foot(P, O, B).p;
    var oa = G.line(svg1, O, A, { stroke: "#a3541f", "stroke-width": 2.6 });
    var ob = G.line(svg1, O, B, { stroke: "#a3541f", "stroke-width": 2.6 });
    var op = G.line(svg1, O, P, { stroke: "#4f6b3a", "stroke-width": 2.4, "stroke-dasharray": "6 4" });
    var pm = G.line(svg1, P, M, { stroke: "#2f6f8f", "stroke-width": 2.6 });
    var pn = G.line(svg1, P, N, { stroke: "#2f6f8f", "stroke-width": 2.6 });
    var rmM = C6.svg("path", { d: G.rightMark(M, [1, 0], [0, -1], 10), fill: "none", stroke: "#2f6f8f", "stroke-width": 1.5 }, svg1);
    var rmN = C6.svg("path", { d: G.rightMark(N, G.unit(G.sub(O, B)), G.unit(G.sub(P, N)), 10), fill: "none", stroke: "#2f6f8f", "stroke-width": 1.5 }, svg1);
    var arcO = C6.svg("path", { d: G.arc(O, A, B, 62), fill: "none", stroke: "#b9863c", "stroke-width": 1.6 }, svg1);
    var labO = G.txt(svg1, [O[0] - 16, O[1] + 22], "O", { "font-size": 15, "font-weight": 600 });
    var labA = G.txt(svg1, [A[0] + 8, A[1] + 20], "A", { "font-size": 15, "font-weight": 600 });
    var labB = G.txt(svg1, [B[0] + 10, B[1] - 14], "B", { "font-size": 15, "font-weight": 600 });
    var labP = G.txt(svg1, [0, 0], "P", { "font-size": 15, "font-weight": 600, fill: "#4f6b3a" });
    var labM = G.txt(svg1, [0, 0], "M", { "font-size": 14, "font-weight": 600, fill: "#2f6f8f" });
    var labN = G.txt(svg1, [0, 0], "N", { "font-size": 14, "font-weight": 600, fill: "#2f6f8f" });
    var lPM = G.txt(svg1, [0, 0], "", { "font-size": 12.5, fill: "#2f6f8f" });
    var lPN = G.txt(svg1, [0, 0], "", { "font-size": 12.5, fill: "#2f6f8f" });
    var hit = G.circle(svg1, P, 19, { fill: "transparent", cursor: "grab" });
    var dot = G.circle(svg1, P, 6, { fill: "#4f6b3a" });

    function draw() {
      P = G.add(O, G.mul(dir, tP));
      M = G.foot(P, O, A).p; N = G.foot(P, O, B).p;
      setLine(op, O, P); setLine(pm, P, M); setLine(pn, P, N);
      rmM.setAttribute("d", G.rightMark(M, [1, 0], [0, -1], 10));
      rmN.setAttribute("d", G.rightMark(N, G.unit(G.sub(O, B)), G.unit(G.sub(P, N)), 10));
      hit.setAttribute("cx", P[0]); hit.setAttribute("cy", P[1]);
      dot.setAttribute("cx", P[0]); dot.setAttribute("cy", P[1]);
      setT(labP, [P[0] + 12, P[1] - 10], "P");
      setT(labM, [M[0] - 10, M[1] + 20], "M");
      setT(labN, [N[0] + 10, N[1] - 8], "N");
      setT(lPM, [G.mid(P, M)[0] + 12, G.mid(P, M)[1]], "PM=" + fmt(G.dist(P, M)));
      setT(lPN, [G.mid(P, N)[0] + 12, G.mid(P, N)[1]], "PN=" + fmt(G.dist(P, N)));
      $("bisReadout").innerHTML = "<b>读数：</b>PM＝" + fmt(G.dist(P, M)) + "，PN＝" + fmt(G.dist(P, N)) +
        "，两者相等。<b>证明：</b>∠OMP＝∠ONP＝90°，∠MOP＝∠NOP，OP＝OP，所以 △OPM≌△OPN（AAS），从而 PM＝PN。";
    }
    G.drag(svg1, hit, function (p) {
      var dx = p[0] - O[0], dy = p[1] - O[1];
      tP = C6.clamp(dx * dir[0] + dy * dir[1], 60, 300);
      draw();
    });
    draw();
  }

  /* ================= 02 三角形应用 ================= */
  var svg2 = $("triStage");
  if (svg2) {
    var A2 = [340, 70], B2 = [150, 320], C2 = [540, 320];
    var D = G.bisFoot(A2, B2, C2).p;
    var E = G.foot(D, A2, B2).p, F = G.foot(D, A2, C2).p;
    var tri = C6.svg("polygon", { fill: "rgba(163,84,31,.07)", stroke: "#a3541f", "stroke-width": 2.2 }, svg2);
    tri.setAttribute("points", A2.join(",") + " " + B2.join(",") + " " + C2.join(","));
    var ad = G.line(svg2, A2, D, { stroke: "#4f6b3a", "stroke-width": 2.6, "stroke-dasharray": "6 4" });
    var de = G.line(svg2, D, E, { stroke: "#2f6f8f", "stroke-width": 2.8 });
    var df = G.line(svg2, D, F, { stroke: "#2f6f8f", "stroke-width": 2.8 });
    var rE = C6.svg("path", { d: G.rightMark(E, G.unit(G.sub(A2, B2)), G.unit(G.sub(D, E)), 10), fill: "none", stroke: "#2f6f8f", "stroke-width": 1.5 }, svg2);
    var rF = C6.svg("path", { d: G.rightMark(F, G.unit(G.sub(A2, C2)), G.unit(G.sub(D, F)), 10), fill: "none", stroke: "#2f6f8f", "stroke-width": 1.5 }, svg2);
    G.txt(svg2, [A2[0] - 4, A2[1] - 12], "A", { "font-size": 15, "font-weight": 600 });
    G.txt(svg2, [B2[0] - 18, B2[1] + 20], "B", { "font-size": 15, "font-weight": 600 });
    G.txt(svg2, [C2[0] + 14, C2[1] + 20], "C", { "font-size": 15, "font-weight": 600 });
    G.txt(svg2, [D[0], D[1] + 22], "D", { "font-size": 15, "font-weight": 600 });
    G.txt(svg2, [E[0] - 18, E[1] - 4], "E", { "font-size": 14, "font-weight": 600, fill: "#2f6f8f" });
    G.txt(svg2, [F[0] + 10, F[1] - 4], "F", { "font-size": 14, "font-weight": 600, fill: "#2f6f8f" });
    var lDe = G.txt(svg2, [0, 0], "", { "font-size": 12.5, fill: "#2f6f8f" });
    var lDf = G.txt(svg2, [0, 0], "", { "font-size": 12.5, fill: "#2f6f8f" });
    setT(lDe, [G.mid(D, E)[0] - 14, G.mid(D, E)[1]], "DE=" + fmt(G.dist(D, E)));
    setT(lDf, [G.mid(D, F)[0] + 8, G.mid(D, F)[1]], "DF=" + fmt(G.dist(D, F)));
    $("triReadout").innerHTML = "<b>读数：</b>AD 平分 ∠BAC，DE⊥AB，DF⊥AC，量得 DE＝" + fmt(G.dist(D, E)) +
      "，DF＝" + fmt(G.dist(D, F)) + "，DE＝DF。若 DE＝3，则 DF＝3；两个三角形的面积比等于 AB∶AC。";
  }
})();
"""
