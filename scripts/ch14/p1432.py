# -*- coding: utf-8 -*-
"""14.3.2 角平分线的判定（3 屏：判定探究 / 性质与判定互逆 / 三条平分线交于一点）"""

from geo import GEO_CSS, GEO_JS

TITLE = "角平分线的判定"
SUBTITLE = "在角的内部，到角两边距离相等的点，在这个角的平分线上。它与性质互为逆命题，用的时候先看方向。"
 
GOAL = "本节做三件事：拖动角内的点，看「距离相等」怎样把它逼到平分线上；把性质与判定摆在一起分清方向；最后看三角形三条角平分线为什么交于一点。对应课本 p51–53。"

EXTRA_CSS = GEO_CSS + r"""
  .proof3 { width: 100%; border-collapse: collapse; margin-top: 10px; font-size: 13.5px; }
  .proof3 th, .proof3 td { border: 1px solid var(--line); padding: 8px 9px; text-align: left; vertical-align: top; }
  .proof3 th { background: #f7f1e4; color: var(--brand-deep); }
  .proof3 td:nth-child(1) { width: 40%; }
  .proof3 td:nth-child(2) { width: 28%; }
  .cmp-table { width: 100%; border-collapse: collapse; margin-top: 10px; font-size: 13.5px; }
  .cmp-table th, .cmp-table td { border: 1px solid var(--line); padding: 9px 10px; text-align: left; vertical-align: top; }
  .cmp-table th { background: #f7f1e4; color: var(--brand-deep); }
  .cmp-table td:first-child { width: 88px; font-weight: 600; color: var(--brand-deep); white-space: nowrap; }
  .cmp-table tr.is-key td { background: #fbf5e8; }
  .chiprow { display: flex; gap: 8px; flex-wrap: wrap; }
  .chip { padding: 7px 13px; border: 1px solid var(--line); border-radius: 999px; background: #fff; font-size: 13px; cursor: pointer; min-height: 38px; }
  .chip.is-on { border-color: var(--brand); background: #fbf5e8; color: var(--brand-deep); font-weight: 600; }
"""

SECTIONS = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>距离相等，就落在平分线上</h2></div>
    <p class="sec-sub">P 在 ∠AOB 的内部。PM⊥OA，PN⊥OB。拖动 P，只有 PM＝PN 时，P 才在∠AOB 的平分线上。</p>
    <div class="card">
      <div class="stage"><svg id="convStage" viewBox="0 0 680 420" role="img" aria-label="到角两边距离相等的点在角平分线上"></svg></div>
      <div class="readout" id="convReadout"></div>
      <div class="preset-row">
        <button class="btn" type="button" id="snapBis">放到平分线上</button>
        <button class="btn" type="button" id="offBis">偏一点试试</button>
      </div>
      <p class="note"><b>课本 p51：</b>角的内部到角的两边的距离相等的点在角的平分线上。两个条件缺一不可：<b>在角的内部</b>、<b>距离相等（是垂线段）</b>。</p>
    </div>
  </section>

  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>性质与判定，方向不能反</h2></div>
    <p class="sec-sub">两句话的条件和结论正好互换。做题时先问：题目给的是「点在平分线上」，还是「到两边距离相等」？</p>
    <div class="card">
      <table class="cmp-table">
        <thead><tr><th></th><th>条件</th><th>结论</th><th>什么时候用</th></tr></thead>
        <tbody>
          <tr class="is-key"><td>性质</td><td>点在角的平分线上</td><td>到两边的距离相等</td><td>已知平分线，要得线段相等</td></tr>
          <tr class="is-key"><td>判定</td><td>在角的内部，到两边的距离相等</td><td>点在角的平分线上</td><td>已知距离相等，要证平分线</td></tr>
        </tbody>
      </table>
      <table class="proof3">
        <thead><tr><th>因为（条件）</th><th>所以（结论）</th><th>依据</th></tr></thead>
        <tbody>
          <tr><td>DE⊥AB，DF⊥AC，DE＝DF，D 在 ∠BAC 的内部</td><td>AD 平分 ∠BAC</td><td>角平分线的判定</td></tr>
          <tr><td>AD 平分 ∠BAC，DE⊥AB，DF⊥AC</td><td>DE＝DF</td><td>角平分线的性质</td></tr>
        </tbody>
      </table>
      <p class="note"><b>易错：</b>判定里漏掉「在角的内部」，角外到两边距离相等的点落在邻补角的平分线上；性质里漏掉「垂直」，距离就不成立。</p>
    </div>
  </section>

  <section id="s03">
    <div class="sec-head"><span class="sec-no">03</span><h2>三条角平分线，为什么交于一点</h2></div>
    <p class="sec-sub">AD、BE、CF 是 △ABC 的三条角平分线。它们交于 I，I 到三边的距离相等。</p>
    <div class="card">
      <div class="stage"><svg id="inStage" viewBox="0 0 680 420" role="img" aria-label="三角形三条角平分线交于一点"></svg></div>
      <div class="readout" id="inReadout"></div>
      <p class="note"><b>推理链：</b>I 在 AD 上 ⇒ I 到 AB、AC 距离相等；I 也在 BE 上 ⇒ I 到 AB、BC 距离相等；所以 I 到三边距离都相等，即 I 到 AC、BC 距离相等，由判定知 I 也在 CF 上。三条平分线因此交于同一点。</p>
    </div>
  </section>

  <section id="s04">
    <div class="sec-head"><span class="sec-no">04</span><h2>四个常见错误</h2></div>
    <div class="mis-grid">
      <div class="mis"><div class="mis__wrong">错误 01</div><h3>判定漏「角的内部」</h3><p>角外到两边距离相等的点，在邻补角的平分线上，不在原角的平分线上。</p></div>
      <div class="mis"><div class="mis__wrong">错误 02</div><h3>把性质当判定用</h3><p>已知距离相等却去写「因为点在平分线上」，方向反了，属于循环论证。</p></div>
      <div class="mis"><div class="mis__wrong">错误 03</div><h3>距离不是垂线段</h3><p>随便连一条线量长度，即使碰巧相等也不能用判定。</p></div>
      <div class="mis"><div class="mis__wrong">错误 04</div><h3>交点性质记混</h3><p>三条角平分线的交点到三边距离相等；三条垂直平分线的交点到三个顶点距离相等，别混。</p></div>
    </div>
  </section>

  <section id="s05">
    <div class="sec-head"><span class="sec-no">05</span><h2>小结与中考连接</h2></div>
    <div class="conclusion">
      三句话：<b>性质是「点在平分线上 ⇒ 距离相等」</b>；<b>判定是「距离相等（且在角内）⇒ 点在平分线上」</b>；<b>三角形三条角平分线交于一点，这点到三边距离相等</b>。
      <p class="transfer"><b>最容易丢分：</b>判定漏「角的内部」；性质与判定方向反；距离画成斜线；与垂直平分线的交点性质混淆。</p>
      <div class="exam">
        <b>长春真题回看：</b>2021 年第 7 题、2023 年第 7 题考尺规作角平分线，本质就是「到两边距离相等」；2024 年第 18 题、2025 年第 23 题的直角背景中，常由距离相等反推点在平分线上。<br>
        <b>教材复习题原型：</b>判断点是否在角平分线上；证明某条线是角平分线；找三角形内到三边距离相等的点。
      </div>
    </div>
  </section>

  <section id="quizSec">
    <div class="sec-head"><span class="sec-no">06</span><h2>当堂检测：5 题</h2></div>
    <p class="sec-sub">选中即判对错，下面有解析。做完可重做；不计入任何记录。</p>
    <div class="quiz" id="quiz">
      <div class="q">
        <p class="q__stem">1. 点 P 在 ∠AOB 的内部，PM⊥OA，PN⊥OB，且 PM＝PN，则（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="1">A. P 在 ∠AOB 的平分线上</button>
          <button type="button" data-ok="0">B. P 在 ∠AOB 的外部</button>
          <button type="button" data-ok="0">C. P 一定在 OA 上</button>
          <button type="button" data-ok="0">D. 无法判断</button>
        </div>
        <div class="q__fb"><b>解析：</b>在角的内部且到两边距离相等，由判定定理，P 在角平分线上。</div>
      </div>
      <div class="q">
        <p class="q__stem">2. 在 △ABC 中，DE⊥AB 于 E，DF⊥AC 于 F，DE＝DF，且 D 在 ∠BAC 的内部，则（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="1">A. AD 平分 ∠BAC</button>
          <button type="button" data-ok="0">B. AD⊥BC</button>
          <button type="button" data-ok="0">C. BD＝CD</button>
          <button type="button" data-ok="0">D. AB＝AC</button>
        </div>
        <div class="q__fb"><b>解析：</b>D 到 AB、AC 的距离相等且在角内，由判定得 D 在 ∠BAC 的平分线上，即 AD 平分 ∠BAC。</div>
      </div>
      <div class="q">
        <p class="q__stem">3. 已知 AD 平分 ∠BAC，DE⊥AB，DF⊥AC，直接得到 DE＝DF，用的是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="1">A. 角平分线的性质</button>
          <button type="button" data-ok="0">B. 角平分线的判定</button>
          <button type="button" data-ok="0">C. 全等三角形的判定</button>
          <button type="button" data-ok="0">D. 垂直平分线的性质</button>
        </div>
        <div class="q__fb"><b>解析：</b>已知点在平分线上，推出到两边距离相等，是性质；反方向才是判定。</div>
      </div>
      <div class="q">
        <p class="q__stem">4. 三角形三条角平分线的交点，一定（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="1">A. 到三边距离相等</button>
          <button type="button" data-ok="0">B. 到三个顶点距离相等</button>
          <button type="button" data-ok="0">C. 在三角形的外部</button>
          <button type="button" data-ok="0">D. 是某条边上的点</button>
        </div>
        <div class="q__fb"><b>解析：</b>交点同时在三条平分线上，由性质到三边距离相等；到三顶点距离相等的是三条垂直平分线的交点（外心）。</div>
      </div>
      <div class="q">
        <p class="q__stem">5. 在 △ABC 中，∠B、∠C 的平分线交于点 I。若 I 到 BC 的距离为 2，则 I 到 AB 的距离为（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="1">A. 2</button>
          <button type="button" data-ok="0">B. 4</button>
          <button type="button" data-ok="0">C. 1</button>
          <button type="button" data-ok="0">D. 无法确定</button>
        </div>
        <div class="q__fb"><b>解析：</b>I 在 ∠B 的平分线上，到 BA、BC 距离相等，所以到 AB 的距离也是 2。</div>
      </div>
    </div>
    <div class="quiz__bar">
      <span id="quizStat">已答 0 / 5 · 答对 0</span>
      <button class="btn" type="button" id="quizReset">重做</button>
    </div>
  </section>
"""

TEACHER = r"""
  <h2>教师模式 · 14.3.2 角平分线的判定</h2>
  <p>2024 人教版八上第十四章 14.3（p51–53），教材 1 课时。核对日期 2026-12-02。</p>

  <h3>本节目标</h3>
  <p>掌握角平分线的判定；分清性质与判定的方向；理解三角形三条角平分线交于一点，且这点到三边距离相等。</p>

  <h3>3 分钟开场（可直接念）</h3>
  <p>「上一节是：在平分线上，距离就相等。反过来问一句：到两边距离相等的点，一定在平分线上吗？注意，必须在这个角的内部。今天拖一拖、证一证。」</p>

  <h3>5 个追问</h3>
  <ol>
    <li>「判定和性质，条件和结论怎么换的？」期望：正好互换。</li>
    <li>「为什么必须强调在角的内部？」期望：角外的点在邻补角的平分线上。</li>
    <li>「距离相等指什么？」期望：两条垂线段相等。</li>
    <li>「三条角平分线为什么交于一点？」期望：由性质得距离相等，再由判定得第三条也过该点。</li>
    <li>「交点到三边距离相等，那到三顶点呢？」期望：不一定；那是垂直平分线交点的性质。</li>
  </ol>

  <h3>3 个预设场景</h3>
  <div class="preset-row">
    <button class="tool-btn" type="button" data-preset="conv" data-target="s01" data-note="判定：拖 P，只有 PM＝PN 时才落在平分线上。">判定探究</button>
    <button class="tool-btn" type="button" data-preset="cmp" data-target="s02" data-note="互逆：对照表看方向。">性质与判定</button>
    <button class="tool-btn" type="button" data-preset="in" data-target="s03" data-note="三线共点：I 到三边距离相等。">三条平分线</button>
  </div>
  <p id="presetNote">判定：距离相等且在角内；互逆：方向相反；三线共点：到三边距离相等。</p>

  <h3>常见学生反应</h3>
  <ol>
    <li>「我画到两边一样远，为什么不在平分线上？」→ 可能在角外，落到邻补角的平分线上了。</li>
    <li>「性质与判定能不能混着写？」→ 不能，条件结论相反，混用就是循环论证。</li>
    <li>「交点为什么不叫外心？」→ 外心是垂直平分线交点，到顶点距离相等。</li>
  </ol>

  <h3>与板书、题单的衔接</h3>
  <p>板书：判定——角内 + 距离相等 ⇒ 在平分线上；互逆表；三线共点推理链。题单 6 题：判断、证平分线、求距离、三线共点、与垂直平分线辨析、简单作图。</p>

  <h3>课后 1 题</h3>
  <p>在 △ABC 中，∠B、∠C 的平分线交于 I，I 到 BC 的距离为 3。求 I 到 AB、AC 的距离。答：都是 3。</p>

  <h3>长春落点</h3>
  <p>2021 年第 7 题、2023 年第 7 题考尺规作角平分线，本质是到两边距离相等；2024 年第 18 题、2025 年第 23 题的直角背景中常由距离相等反推角平分线。性质与判定方向不能混。</p>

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

  /* ================= 01 判定 ================= */
  var svg1 = $("convStage");
  if (svg1) {
    var O = [130, 340], A = [630, 340];
    var angB = 46;
    var B = [O[0] + 360 * Math.cos(angB * Math.PI / 180), O[1] - 360 * Math.sin(angB * Math.PI / 180)];
    var half = angB / 2;
    var bisDir = [Math.cos(half * Math.PI / 180), -Math.sin(half * Math.PI / 180)];
    var rP = 250, thP = half - 12;
    var P = [O[0] + rP * Math.cos(thP * Math.PI / 180), O[1] - rP * Math.sin(thP * Math.PI / 180)];
    var M = G.foot(P, O, A).p, N = G.foot(P, O, B).p;

    /* 角的两边 */
    G.line(svg1, O, A, { stroke: "#a3541f", "stroke-width": 2.6 });
    G.line(svg1, O, B, { stroke: "#a3541f", "stroke-width": 2.6 });
    var arcO = C6.svg("path", { d: G.arc(O, A, B, 64), fill: "none", stroke: "#b9863c", "stroke-width": 1.6 }, svg1);
    G.txt(svg1, G.arcLabel(O, A, B, 64), "46°", { "font-size": 12.5, fill: "#b9863c" });
    /* 平分线（虚线） */
    var bisEnd = G.add(O, G.mul(bisDir, 380));
    var bisLine = G.line(svg1, O, bisEnd, { stroke: "#8a7a5c", "stroke-width": 1.8, "stroke-dasharray": "7 6" });
    var bisLab = G.txt(svg1, G.add(O, G.mul(bisDir, 395)), "平分线", { "font-size": 12, fill: "#8a7a5c" });

    var pm = G.line(svg1, P, M, { stroke: "#2f6f8f", "stroke-width": 2.6 });
    var pn = G.line(svg1, P, N, { stroke: "#2f6f8f", "stroke-width": 2.6 });
    var rmM = C6.svg("path", { d: G.rightMark(M, [1, 0], [0, -1], 10), fill: "none", stroke: "#2f6f8f", "stroke-width": 1.5 }, svg1);
    var rmN = C6.svg("path", { d: G.rightMark(N, G.unit(G.sub(O, B)), G.unit(G.sub(P, N)), 10), fill: "none", stroke: "#2f6f8f", "stroke-width": 1.5 }, svg1);
    var dot = G.circle(svg1, P, 6, { fill: "#cd6a2e" });
    var hit = G.circle(svg1, P, 20, { fill: "transparent", cursor: "grab" });
    var labP = G.txt(svg1, [0, 0], "P", { "font-size": 15, "font-weight": 600, fill: "#cd6a2e" });
    var labM = G.txt(svg1, [0, 0], "M", { "font-size": 14, "font-weight": 600, fill: "#2f6f8f" });
    var labN = G.txt(svg1, [0, 0], "N", { "font-size": 14, "font-weight": 600, fill: "#2f6f8f" });
    var lPM = G.txt(svg1, [0, 0], "", { "font-size": 12.5, fill: "#2f6f8f" });
    var lPN = G.txt(svg1, [0, 0], "", { "font-size": 12.5, fill: "#2f6f8f" });
    var onBis = false;

    function draw() {
      P = [O[0] + rP * Math.cos(thP * Math.PI / 180), O[1] - rP * Math.sin(thP * Math.PI / 180)];
      M = G.foot(P, O, A).p; N = G.foot(P, O, B).p;
      setLine(pm, P, M); setLine(pn, P, N);
      rmM.setAttribute("d", G.rightMark(M, [1, 0], [0, -1], 10));
      rmN.setAttribute("d", G.rightMark(N, G.unit(G.sub(O, B)), G.unit(G.sub(P, N)), 10));
      dot.setAttribute("cx", P[0]); dot.setAttribute("cy", P[1]);
      hit.setAttribute("cx", P[0]); hit.setAttribute("cy", P[1]);
      setT(labP, [P[0] + 13, P[1] - 10], "P");
      setT(labM, [M[0] - 10, M[1] + 20], "M");
      setT(labN, [N[0] + 10, N[1] - 8], "N");
      setT(lPM, [G.mid(P, M)[0] + 12, G.mid(P, M)[1]], "PM=" + fmt(G.dist(P, M)));
      setT(lPN, [G.mid(P, N)[0] + 12, G.mid(P, N)[1]], "PN=" + fmt(G.dist(P, N)));
      var d1 = G.dist(P, M), d2 = G.dist(P, N);
      onBis = Math.abs(d1 - d2) < 2.2;
      dot.setAttribute("fill", onBis ? "#4f6b3a" : "#cd6a2e");
      labP.setAttribute("fill", onBis ? "#4f6b3a" : "#cd6a2e");
      $("convReadout").innerHTML = "<b>读数：</b>PM＝" + fmt(d1) + "，PN＝" + fmt(d2) + "，差＝" + fmt(Math.abs(d1 - d2)) +
        (onBis ? "。<b>PM＝PN，P 在平分线上。</b>" : "。<b>PM≠PN，P 不在平分线上。</b>");
    }
    G.drag(svg1, hit, function (p) {
      var dx = p[0] - O[0], dy = p[1] - O[1];
      var r = Math.sqrt(dx * dx + dy * dy);
      var th = Math.atan2(-dy, dx) * 180 / Math.PI;
      rP = C6.clamp(r, 80, 300);
      thP = C6.clamp(th, 4, angB - 4);
      draw();
    });
    var snapBtn = $("snapBis"), offBtn = $("offBis");
    if (snapBtn) snapBtn.addEventListener("click", function () { thP = half; rP = 250; draw(); });
    if (offBtn) offBtn.addEventListener("click", function () { thP = half - 14; rP = 240; draw(); });
    draw();
  }

  /* ================= 03 三条角平分线 ================= */
  var svg3 = $("inStage");
  if (svg3) {
    var A3 = [340, 70], B3 = [140, 330], C3 = [560, 330];
    var I = G.incenter(A3, B3, C3);
    var D3 = G.bisFoot(A3, B3, C3).p;
    var E3 = G.bisFoot(B3, A3, C3).p;
    var F3 = G.bisFoot(C3, A3, B3).p;
    var Pbc = G.foot(I, B3, C3).p, Pca = G.foot(I, C3, A3).p, Pab = G.foot(I, A3, B3).p;

    C6.svg("polygon", { points: A3.join(",") + " " + B3.join(",") + " " + C3.join(","), fill: "rgba(163,84,31,.07)", stroke: "#a3541f", "stroke-width": 2.2 }, svg3);
    G.line(svg3, A3, D3, { stroke: "#4f6b3a", "stroke-width": 2.2 });
    G.line(svg3, B3, E3, { stroke: "#8a5a1f", "stroke-width": 2.2 });
    G.line(svg3, C3, F3, { stroke: "#2f6f8f", "stroke-width": 2.2 });
    G.line(svg3, I, Pbc, { stroke: "#a33b24", "stroke-width": 2, "stroke-dasharray": "5 4" });
    G.line(svg3, I, Pca, { stroke: "#a33b24", "stroke-width": 2, "stroke-dasharray": "5 4" });
    G.line(svg3, I, Pab, { stroke: "#a33b24", "stroke-width": 2, "stroke-dasharray": "5 4" });
    C6.svg("path", { d: G.rightMark(Pbc, G.unit(G.sub(C3, B3)), G.unit(G.sub(I, Pbc)), 9), fill: "none", stroke: "#a33b24", "stroke-width": 1.4 }, svg3);
    C6.svg("path", { d: G.rightMark(Pca, G.unit(G.sub(A3, C3)), G.unit(G.sub(I, Pca)), 9), fill: "none", stroke: "#a33b24", "stroke-width": 1.4 }, svg3);
    C6.svg("path", { d: G.rightMark(Pab, G.unit(G.sub(B3, A3)), G.unit(G.sub(I, Pab)), 9), fill: "none", stroke: "#a33b24", "stroke-width": 1.4 }, svg3);
    G.circle(svg3, I, 5, { fill: "#a33b24" });
    G.txt(svg3, [I[0] + 12, I[1] - 8], "I", { "font-size": 16, "font-weight": 600, fill: "#a33b24" });
    G.txt(svg3, [A3[0] - 4, A3[1] - 12], "A", { "font-size": 15, "font-weight": 600 });
    G.txt(svg3, [B3[0] - 20, B3[1] + 20], "B", { "font-size": 15, "font-weight": 600 });
    G.txt(svg3, [C3[0] + 14, C3[1] + 20], "C", { "font-size": 15, "font-weight": 600 });
    G.txt(svg3, [D3[0] + 8, D3[1] + 20], "D", { "font-size": 14, "font-weight": 600, fill: "#4f6b3a" });
    G.txt(svg3, [E3[0] - 16, E3[1] - 4], "E", { "font-size": 14, "font-weight": 600, fill: "#8a5a1f" });
    G.txt(svg3, [F3[0] + 8, F3[1] + 4], "F", { "font-size": 14, "font-weight": 600, fill: "#2f6f8f" });

    var dbc = G.dist(I, Pbc), dca = G.dist(I, Pca), dab = G.dist(I, Pab);
    $("inReadout").innerHTML = "<b>读数：</b>I 到 BC 的距离＝" + fmt(dbc) + "，到 CA 的距离＝" + fmt(dca) +
      "，到 AB 的距离＝" + fmt(dab) + "，三者相等。这个交点就是三角形的内心，距离就是内切圆半径。";
  }
})();
"""
