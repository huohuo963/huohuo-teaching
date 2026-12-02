# -*- coding: utf-8 -*-
"""14.2.1 用 SAS 判定（3 屏：两边夹角 / 找条件 / SSA 反例）"""

from geo import GEO_CSS, GEO_JS

TITLE = "用 SAS 判定三角形全等"
SUBTITLE = "两边和它们的夹角分别相等，两个三角形就全等；角必须是两边的夹角，差一个字都不行。"

GOAL = "本节做三件事：拖动夹角，看第三边怎样被「两边 + 夹角」锁死；用一张四步表找出证明里缺的那个条件；最后把 SSA 的两个解画出来，看清「两边及其中一边的对角」为什么不能判定全等。对应课本 p32–34。"

EXTRA_CSS = GEO_CSS + r"""
  .find-table { width: 100%; border-collapse: collapse; margin-top: 10px; font-size: 13.5px; }
  .find-table th, .find-table td { border: 1px solid var(--line); padding: 8px 9px; text-align: left; vertical-align: top; }
  .find-table th { background: #f7f1e4; color: var(--brand-deep); font-weight: 600; }
  .find-table td:first-child { width: 64px; white-space: nowrap; }
  .tag { display: inline-block; padding: 1px 6px; border-radius: 5px; font-size: 11.5px; margin-right: 4px; }
  .tag--given { background: #eef2f8; color: #35507a; }
  .tag--hide { background: #eef5e9; color: #4f6b3a; }
  .tag--miss { background: #fbeee9; color: #a33b24; }
  .tag--done { background: #f7f1e4; color: #8a5a1f; }
  .ssa-key { display: flex; gap: 14px; flex-wrap: wrap; margin-top: 8px; font-size: 13px; color: var(--ink2); }
  .ssa-key span { display: inline-flex; align-items: center; gap: 5px; }
  .ssa-key i { display: inline-block; width: 22px; height: 4px; border-radius: 2px; }
  .proof3 { width: 100%; border-collapse: collapse; margin-top: 10px; font-size: 13.5px; }
  .proof3 th, .proof3 td { border: 1px solid var(--line); padding: 8px 9px; text-align: left; vertical-align: top; }
  .proof3 th { background: #f7f1e4; color: var(--brand-deep); }
  .proof3 td:nth-child(1) { width: 42%; }
  .proof3 td:nth-child(2) { width: 30%; }
  .proof3 tr.is-dim { opacity: .32; }
"""

SECTIONS = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>两边一夹角，第三边被锁死</h2></div>
    <p class="sec-sub">左右两个三角形的两边都是 150、160。右边夹角固定 70°，拖动左边的夹角，比较第三边 BC。</p>
    <div class="card">
      <div class="slider-row">
        <label for="sasTheta">左边夹角 θ</label>
        <input id="sasTheta" type="range" min="30" max="150" step="1" value="60">
        <span class="slider-val" id="sasThetaVal">60°</span>
      </div>
      <div class="stage"><svg id="sasStage" viewBox="0 0 680 420" role="img" aria-label="两边及夹角确定第三边"></svg></div>
      <div class="readout" id="sasReadout"></div>
      <div class="preset-row">
        <button class="btn" type="button" data-theta="60">θ = 60°</button>
        <button class="btn" type="button" data-theta="70">θ = 70°</button>
        <button class="btn" type="button" data-theta="110">θ = 110°</button>
      </div>
      <p class="note"><b>课本 p32：</b>只给两边，第三边会随夹角改变；给<b>两边和它们的夹角</b>，第三边就唯一确定。两边和它们的夹角分别相等的两个三角形全等，简写成「边角边」或「SAS」。</p>
    </div>
  </section>

  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>找条件：已知、隐含、还缺什么</h2></div>
    <p class="sec-sub">已知 AB∥CD，AB＝CD。要证 △ABC≌△CDA，还缺哪些条件？点下面的按钮逐步展开。</p>
    <div class="card">
      <div class="chiprow" id="findStep">
        <button class="chip is-on" type="button" data-step="1">① 已知</button>
        <button class="chip" type="button" data-step="2">② 加隐含</button>
        <button class="chip" type="button" data-step="3">③ 补齐证明</button>
      </div>
      <div class="stage"><svg id="findStage" viewBox="0 0 680 400" role="img" aria-label="平行四边形中的全等三角形"></svg></div>
      <table class="find-table" id="findTable">
        <thead><tr><th>步骤</th><th>内容</th><th>依据 / 来源</th></tr></thead>
        <tbody>
          <tr data-row="1"><td>① 已知</td><td>AB∥CD，AB＝CD</td><td><span class="tag tag--given">已知</span></td></tr>
          <tr data-row="2"><td>② 隐含</td><td>AC＝CA；∠BAC＝∠DCA</td><td><span class="tag tag--hide">公共边</span><span class="tag tag--hide">两直线平行，内错角相等</span></td></tr>
          <tr data-row="3"><td>③ 还缺</td><td>没有缺：两边及夹角已经齐了</td><td><span class="tag tag--done">可以写结论</span></td></tr>
          <tr data-row="4"><td>④ 结论</td><td>△ABC≌△CDA（SAS）</td><td><span class="tag tag--miss">对应顶点：A↔C，B↔D，C↔A</span></td></tr>
        </tbody>
      </table>
      <table class="proof3" id="findProof">
        <thead><tr><th>因为（条件）</th><th>所以（结论）</th><th>依据</th></tr></thead>
        <tbody>
          <tr class="prow" data-prow="1"><td>AB＝CD</td><td>——</td><td>已知</td></tr>
          <tr class="prow" data-prow="2"><td>AB∥CD</td><td>∠BAC＝∠DCA</td><td>两直线平行，内错角相等</td></tr>
          <tr class="prow" data-prow="3"><td>AC＝CA</td><td>——</td><td>公共边</td></tr>
          <tr class="prow" data-prow="4"><td>AB＝CD，∠BAC＝∠DCA，AC＝CA</td><td>△ABC≌△CDA</td><td>SAS</td></tr>
          <tr class="prow" data-prow="5"><td>△ABC≌△CDA</td><td>∠B＝∠D，BC＝DA</td><td>全等三角形的对应角、对应边相等</td></tr>
        </tbody>
      </table>
      <p class="note"><b>书写要点：</b>SAS 的三个条件按「边—角—边」排列，<b>夹角写在中间</b>；全等符号里 A↔C、B↔D、C↔A，不能写成 △ABC≌△ACD。</p>
    </div>
  </section>

  <section id="s03">
    <div class="sec-head"><span class="sec-no">03</span><h2>SSA 为什么不行</h2></div>
    <p class="sec-sub">AB＝8，AC＝5，∠B＝30°。以 A 为圆心、5 为半径画弧，与射线有两个交点 C₁、C₂。</p>
    <div class="card">
      <div class="stage"><svg id="ssaStage" viewBox="0 0 680 400" role="img" aria-label="SSA 的两个解"></svg></div>
      <div class="readout" id="ssaReadout"></div>
      <div class="ssa-key">
        <span><i style="background:#a3541f"></i>△ABC₁</span>
        <span><i style="background:#2f6f8f"></i>△ABC₂</span>
        <span><i style="background:#b9863c"></i>以 A 为圆心、AC 为半径的弧</span>
      </div>
      <p class="note"><b>课本 p32 探究：</b>两边和其中一边的对角分别相等时，符合条件的三角形<b>可能有两个</b>。图中两个三角形都满足 AB＝8、AC＝5、∠B＝30°，但 BC 不同，所以 SSA 不能判定全等。</p>
    </div>
  </section>

  <section id="s04">
    <div class="sec-head"><span class="sec-no">04</span><h2>四个常见错误</h2></div>
    <div class="mis-grid">
      <div class="mis"><div class="mis__wrong">错误 01</div><h3>把 SSA 当 SAS</h3><p>「两边及其中一边的对角」不是夹角，可能出现两个三角形。角必须夹在两条边之间。</p></div>
      <div class="mis"><div class="mis__wrong">错误 02</div><h3>漏写公共边</h3><p>两个三角形共一条边时，这条边要在两个三角形里各写一次，依据写「公共边」。</p></div>
      <div class="mis"><div class="mis__wrong">错误 03</div><h3>夹角找错</h3><p>写 SAS 前先看角的两边是不是题目给的两条边；不是夹角就不能用 SAS。</p></div>
      <div class="mis"><div class="mis__wrong">错误 04</div><h3>全等符号顺序错</h3><p>△ABC≌△CDA 中 A↔C、B↔D；写成 △ABC≌△ACD 就把对应关系写反了。</p></div>
    </div>
  </section>

  <section id="s05">
    <div class="sec-head"><span class="sec-no">05</span><h2>小结与中考连接</h2></div>
    <div class="conclusion">
      三句话：<b>两边和它们的夹角分别相等，两个三角形全等（SAS）</b>；<b>角必须夹在两条边之间</b>；<b>SSA 不能判定全等</b>。
      <p class="transfer"><b>最容易丢分：</b>把 SSA 当 SAS；漏写公共边；夹角找错；全等符号顶点顺序写反。</p>
      <div class="exam">
        <b>长春真题回看：</b>2023 年第 7 题用卡钳量零件内径，直接考「两边及其夹角分别相等的两个三角形全等（SAS）」这一基本事实；2021 年第 22 题、2023 年第 18 题的折叠与旋转图形中，第一步都要先找夹角。<br>
        <b>教材复习题原型：</b>补一个条件使 △ABC≌△DEF（SAS）；用 SAS 证明线段相等、角相等；判断 SSA 能否判定全等。
      </div>
    </div>
  </section>

  <section id="quizSec">
    <div class="sec-head"><span class="sec-no">06</span><h2>当堂检测：5 题</h2></div>
    <p class="sec-sub">选中即判对错，下面有解析。做完可重做；不计入任何记录。</p>
    <div class="quiz" id="quiz">
      <div class="q">
        <p class="q__stem">1. 下列条件中，能用 SAS 判定 △ABC≌△DEF 的是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. AB＝DE，BC＝EF，∠A＝∠D</button>
          <button type="button" data-ok="1">B. AB＝DE，∠B＝∠E，BC＝EF</button>
          <button type="button" data-ok="0">C. AB＝DE，BC＝EF，∠C＝∠F</button>
          <button type="button" data-ok="0">D. ∠A＝∠D，∠B＝∠E，AB＝DE</button>
        </div>
        <div class="q__fb"><b>解析：</b>SAS 要求角是两边的夹角。B 中 ∠B 是 AB 与 BC 的夹角；A、C 的角不是夹角，D 是 ASA。</div>
      </div>
      <div class="q">
        <p class="q__stem">2. 已知 AB＝AD，∠BAC＝∠DAC，要证 △ABC≌△ADC，还需补充（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. ∠B＝∠D</button>
          <button type="button" data-ok="0">B. BC＝DC</button>
          <button type="button" data-ok="1">C. AC＝AC</button>
          <button type="button" data-ok="0">D. 不需要补充</button>
        </div>
        <div class="q__fb"><b>解析：</b>已有 AB＝AD、∠BAC＝∠DAC，夹角的两边是 AB、AC 与 AD、AC，还缺公共边 AC＝AC，用 SAS。</div>
      </div>
      <div class="q">
        <p class="q__stem">3. 下列条件中，<b>不能</b>判定两个三角形全等的是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 两边及其夹角分别相等</button>
          <button type="button" data-ok="1">B. 两边及其中一边的对角分别相等</button>
          <button type="button" data-ok="0">C. 两角及其夹边分别相等</button>
          <button type="button" data-ok="0">D. 三边分别相等</button>
        </div>
        <div class="q__fb"><b>解析：</b>B 就是 SSA，可能出现两个不同的三角形，不能判定全等。</div>
      </div>
      <div class="q">
        <p class="q__stem">4. 用 SAS 证明 △ABC≌△DEF，下列书写顺序最规范的是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="1">A. AB＝DE，∠B＝∠E，BC＝EF，∴△ABC≌△DEF（SAS）</button>
          <button type="button" data-ok="0">B. AB＝DE，BC＝EF，∠B＝∠E，∴△ABC≌△DEF（SAS）</button>
          <button type="button" data-ok="0">C. ∠B＝∠E，AB＝DE，BC＝EF，∴△ABC≌△DEF（SAS）</button>
          <button type="button" data-ok="0">D. AB＝DE，BC＝EF，∠A＝∠D，∴△ABC≌△DEF（SAS）</button>
        </div>
        <div class="q__fb"><b>解析：</b>SAS 按「边—角—边」排列，夹角写在中间；D 的角不是夹角。</div>
      </div>
      <div class="q">
        <p class="q__stem">5. 在 △ABC 和 △DEF 中，AB＝DE＝5，∠B＝∠E＝60°，BC＝EF＝8，则（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="1">A. △ABC≌△DEF（SAS）</button>
          <button type="button" data-ok="0">B. △ABC≌△DEF（SSS）</button>
          <button type="button" data-ok="0">C. 不能判定全等</button>
          <button type="button" data-ok="0">D. 只有 ∠A＝∠D 时才能全等</button>
        </div>
        <div class="q__fb"><b>解析：</b>AB＝DE，∠B＝∠E 是 AB、BC 与 DE、EF 的夹角，BC＝EF，正好满足 SAS。</div>
      </div>
    </div>
    <div class="quiz__bar">
      <span id="quizStat">已答 0 / 5 · 答对 0</span>
      <button class="btn" type="button" id="quizReset">重做</button>
    </div>
  </section>
"""

TEACHER = r"""
  <h2>教师模式 · 14.2.1 用 SAS 判定三角形全等</h2>
  <p>2024 人教版八上第十四章 14.2（p32–34），教材 1 课时。核对日期 2026-12-02。</p>

  <h3>本节目标</h3>
  <p>掌握基本事实「两边和它们的夹角分别相等的两个三角形全等（SAS）」；能按「边—角—边」的顺序规范书写；知道 SSA 不能判定全等，并能画出反例。</p>

  <h3>3 分钟开场（可直接念）</h3>
  <p>「给你两根小棒，长度固定，再告诉你它们之间的夹角，这个三角形的第三边就定了。可如果夹角不告诉我，只告诉我其中一根对着的角，还能定吗？今天就把这件事说清楚。」</p>

  <h3>5 个追问</h3>
  <ol>
    <li>「只给两边，能确定三角形吗？」期望：不能，夹角变了第三边就变。</li>
    <li>「SAS 的角必须是夹角吗？」期望：必须，否则是 SSA。</li>
    <li>「SSA 为什么不行？」期望：可能有两个交点、两个三角形。</li>
    <li>「公共边在证明里怎么写？」期望：在两个三角形中各写一次，依据「公共边」。</li>
    <li>「△ABC≌△CDA 中 A 与谁对应？」期望：C。</li>
  </ol>

  <h3>3 个预设场景</h3>
  <div class="preset-row">
    <button class="tool-btn" type="button" data-preset="theta" data-target="s01" data-note="夹角：拖到 70° 与右边重合，看 BC 相等。">两边夹角</button>
    <button class="tool-btn" type="button" data-preset="find" data-target="s02" data-note="找条件：逐步展开已知、隐含、证明。">找条件</button>
    <button class="tool-btn" type="button" data-preset="ssa" data-target="s03" data-note="SSA：看两个交点 C₁、C₂。">SSA 反例</button>
  </div>
  <p id="presetNote">两边夹角：夹角定第三边；找条件：公共边、内错角；SSA：两解，不能判定。</p>

  <h3>常见学生反应</h3>
  <ol>
    <li>「两边相等、一个角相等，不就行了吗？」→ 看 SSA 屏，两个三角形都满足，但不全等。</li>
    <li>「夹角是哪两条边的夹角？」→ 用手指沿角的两边描一遍，看是不是题目给的两条边。</li>
    <li>「公共边为什么要写？」→ 不写就少一个条件，SAS 凑不齐。</li>
  </ol>

  <h3>与板书、题单的衔接</h3>
  <p>板书：SAS——两边 + 夹角；书写——边、角、边；反例——SSA 两解。题单 6 题：识别 SAS、补条件、判断 SSA、规范书写、简单证明、实际测量。</p>

  <h3>课后 1 题</h3>
  <p>如图，AB＝AD，∠BAC＝∠DAC。求证 △ABC≌△ADC。答：AB＝AD（已知），∠BAC＝∠DAC（已知），AC＝AC（公共边），∴△ABC≌△ADC（SAS）。</p>

  <h3>长春落点</h3>
  <p>2023 年第 7 题直接考 SAS 基本事实的辨认；2021 年第 22 题、2023 年第 18 题的折叠、旋转图形中，第一步都是找两边及夹角。</p>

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

  /* ================= 01 两边夹角 ================= */
  var svg1 = $("sasStage");
  if (svg1) {
    var B1 = [120, 350], A1 = [280, 350];
    var A2 = [470, 350], B2 = [630, 350];
    var b = 150, cSide = 160, theta2 = 70;
    var theta = 60;
    var tri1a = C6.svg("polygon", { fill: "rgba(163,84,31,.08)", stroke: "#a3541f", "stroke-width": 2.2 }, svg1);
    var tri2a = C6.svg("polygon", { fill: "rgba(47,111,143,.08)", stroke: "#2f6f8f", "stroke-width": 2.2 }, svg1);
    var side1a = G.line(svg1, A1, B1, { stroke: "#a3541f", "stroke-width": 3 });
    var side1b = G.line(svg1, A1, [0, 0], { stroke: "#4f6b3a", "stroke-width": 3 });
    var side1c = G.line(svg1, B1, [0, 0], { stroke: "#2f6f8f", "stroke-width": 3 });
    var side2a = G.line(svg1, A2, B2, { stroke: "#a3541f", "stroke-width": 3 });
    var side2b = G.line(svg1, A2, [0, 0], { stroke: "#4f6b3a", "stroke-width": 3 });
    var side2c = G.line(svg1, B2, [0, 0], { stroke: "#2f6f8f", "stroke-width": 3 });
    var arc1 = C6.svg("path", { d: "", fill: "none", stroke: "#b9863c", "stroke-width": 1.6, "stroke-dasharray": "4 4" }, svg1);
    var arc2 = C6.svg("path", { d: "", fill: "none", stroke: "#b9863c", "stroke-width": 1.6, "stroke-dasharray": "4 4" }, svg1);
    var tA1 = G.txt(svg1, [0, 0], "A", { "font-size": 15, "font-weight": 600 });
    var tB1 = G.txt(svg1, [0, 0], "B", { "font-size": 15, "font-weight": 600 });
    var tC1 = G.txt(svg1, [0, 0], "C", { "font-size": 15, "font-weight": 600 });
    var tA2 = G.txt(svg1, [0, 0], "A′", { "font-size": 15, "font-weight": 600 });
    var tB2 = G.txt(svg1, [0, 0], "B′", { "font-size": 15, "font-weight": 600 });
    var tC2 = G.txt(svg1, [0, 0], "C′", { "font-size": 15, "font-weight": 600 });
    var ang1 = G.txt(svg1, [0, 0], "", { "font-size": 12, fill: "#b9863c" });
    var len1 = G.txt(svg1, [0, 0], "", { "font-size": 12.5, fill: "#2f6f8f" });
    var len2 = G.txt(svg1, [0, 0], "", { "font-size": 12.5, fill: "#2f6f8f" });
    var badge = G.txt(svg1, [340, 40], "", { "font-size": 13.5, "font-weight": 600, fill: "#4f6b3a" });

    function Cof(A, ang) { var r = ang * Math.PI / 180; return [A[0] + b * Math.cos(r), A[1] - b * Math.sin(r)]; }

    function draw() {
      var C1 = Cof(A1, 180 - theta), C2 = Cof(A2, theta2);
      tri1a.setAttribute("points", A1.join(",") + " " + B1.join(",") + " " + C1.join(","));
      tri2a.setAttribute("points", A2.join(",") + " " + B2.join(",") + " " + C2.join(","));
      setLine(side1a, A1, B1); setLine(side1b, A1, C1); setLine(side1c, B1, C1);
      setLine(side2a, A2, B2); setLine(side2b, A2, C2); setLine(side2c, B2, C2);
      arc1.setAttribute("d", G.arc(A1, B1, C1, 34));
      arc2.setAttribute("d", G.arc(A2, B2, C2, 34));
      setT(tA1, [A1[0] - 18, A1[1] + 6], "A"); setT(tB1, [B1[0] - 18, B1[1] + 22], "B");
      setT(tC1, [C1[0], C1[1] - 12], "C");
      setT(tA2, [A2[0] - 18, A2[1] + 6], "A′"); setT(tB2, [B2[0] + 14, B2[1] + 22], "B′");
      setT(tC2, [C2[0], C2[1] - 12], "C′");
      setT(ang1, G.arcLabel(A1, B1, C1, 34), fmt(theta) + "°");
      var bc1 = G.dist(B1, C1), bc2 = G.dist(B2, C2);
      setT(len1, [G.mid(B1, C1)[0], G.mid(B1, C1)[1] + 20], "BC=" + fmt(bc1));
      setT(len2, [G.mid(B2, C2)[0], G.mid(B2, C2)[1] + 20], "B′C′=" + fmt(bc2));
      var same = Math.abs(bc1 - bc2) < 0.05;
      badge.textContent = same ? "两边及夹角分别相等 ⇒ SAS 全等" : "夹角不同，第三边不同";
      badge.setAttribute("fill", same ? "#4f6b3a" : "#a33b24");
      $("sasReadout").innerHTML = "<b>左边：</b>AB＝" + fmt(cSide) + "，AC＝" + fmt(b) + "，θ＝" + fmt(theta) + "°，BC＝" + fmt(bc1) +
        "。<b>右边：</b>A′B′＝" + fmt(cSide) + "，A′C′＝" + fmt(b) + "，θ′＝70°，B′C′＝" + fmt(bc2) + "。" +
        (same ? "两边和它们的夹角分别相等，两个三角形全等。" : "两边相等但夹角不同，第三边不相等，不能全等。");
    }
    var slider = $("sasTheta");
    slider.addEventListener("input", function () {
      theta = +this.value;
      $("sasThetaVal").textContent = theta + "°";
      draw();
    });
    var btns = document.querySelectorAll("button[data-theta]");
    for (var i = 0; i < btns.length; i++) {
      btns[i].addEventListener("click", function () {
        theta = +this.getAttribute("data-theta");
        slider.value = theta;
        $("sasThetaVal").textContent = theta + "°";
        draw();
      });
    }
    draw();
  }

  /* ================= 02 找条件 ================= */
  var svg2 = $("findStage");
  if (svg2) {
    var A = [140, 100], B = [440, 100], C = [530, 310], D = [230, 310];
    var poly = C6.svg("polygon", { fill: "rgba(163,84,31,.06)", stroke: "#a3541f", "stroke-width": 2 }, svg2);
    poly.setAttribute("points", A.join(",") + " " + B.join(",") + " " + C.join(",") + " " + D.join(","));
    var ac = G.line(svg2, A, C, { stroke: "#2f6f8f", "stroke-width": 2.4 });
    var ab = G.line(svg2, A, B, { stroke: "#a3541f", "stroke-width": 3.2 });
    var cd = G.line(svg2, C, D, { stroke: "#a3541f", "stroke-width": 3.2 });
    var bc = G.line(svg2, B, C, { stroke: "#4f6b3a", "stroke-width": 2 });
    var da = G.line(svg2, D, A, { stroke: "#4f6b3a", "stroke-width": 2 });
    var lb = G.txt(svg2, [0, 0], "", { "font-size": 12.5, fill: "#a33b24" });
    var ld = G.txt(svg2, [0, 0], "", { "font-size": 12.5, fill: "#a33b24" });
    setT(lb, G.arcLabel(A, B, C, 46), "∠BAC");
    setT(ld, G.arcLabel(C, D, A, 46), "∠DCA");
    var arcB2 = C6.svg("path", { d: G.arc(A, B, C, 46), fill: "none", stroke: "transparent", "stroke-width": 2 }, svg2);
    var arcD = C6.svg("path", { d: G.arc(C, D, A, 46), fill: "none", stroke: "transparent", "stroke-width": 2 }, svg2);
    G.txt(svg2, [A[0] - 18, A[1] + 4], "A", { "font-size": 15, "font-weight": 600 });
    G.txt(svg2, [B[0] + 14, B[1] + 4], "B", { "font-size": 15, "font-weight": 600 });
    G.txt(svg2, [C[0] + 14, C[1] + 4], "C", { "font-size": 15, "font-weight": 600 });
    G.txt(svg2, [D[0] - 18, D[1] + 4], "D", { "font-size": 15, "font-weight": 600 });
    G.txt(svg2, [G.mid(A, B)[0], A[1] - 12], "AB", { "font-size": 12, fill: "#a3541f" });
    G.txt(svg2, [G.mid(C, D)[0], C[1] + 20], "CD", { "font-size": 12, fill: "#a3541f" });

    var step = 1;
    var chips = $("findStep").querySelectorAll("button");
    function rows() {
      var trs = $("findTable").querySelectorAll("tbody tr");
      for (var i = 0; i < trs.length; i++) {
        var n = +trs[i].getAttribute("data-row");
        trs[i].style.opacity = (step >= 3 || n <= step + 1) ? "1" : ".28";
      }
      var prs = $("findProof").querySelectorAll(".prow");
      for (var j = 0; j < prs.length; j++) {
        var k = +prs[j].getAttribute("data-prow");
        prs[j].classList.toggle("is-dim", step >= 3 ? false : k > step + 1);
      }
      arcB2.setAttribute("stroke", step >= 2 ? "#a33b24" : "transparent");
      arcD.setAttribute("stroke", step >= 2 ? "#a33b24" : "transparent");
      lb.setAttribute("fill", step >= 2 ? "#a33b24" : "transparent");
      ld.setAttribute("fill", step >= 2 ? "#a33b24" : "transparent");
      ab.setAttribute("stroke-width", step >= 1 ? 4 : 2);
      cd.setAttribute("stroke-width", step >= 1 ? 4 : 2);
    }
    for (var c = 0; c < chips.length; c++) {
      chips[c].addEventListener("click", function () {
        for (var j = 0; j < chips.length; j++) chips[j].classList.remove("is-on");
        this.classList.add("is-on");
        step = +this.getAttribute("data-step");
        rows();
      });
    }
    rows();
  }

  /* ================= 03 SSA ================= */
  var svg3 = $("ssaStage");
  if (svg3) {
    var B = [150, 340], A = [470, 340], u = 40;
    var ang = 30;
    var dir = [Math.cos(ang * Math.PI / 180), -Math.sin(ang * Math.PI / 180)];
    var dAB = 8 * u, rAC = 5 * u;
    var proj = dAB * Math.cos(ang * Math.PI / 180);
    var h = dAB * Math.sin(ang * Math.PI / 180);
    var half = Math.sqrt(rAC * rAC - h * h);
    var t1 = proj - half, t2 = proj + half;
    var C1 = [B[0] + dir[0] * t1, B[1] + dir[1] * t1];
    var C2 = [B[0] + dir[0] * t2, B[1] + dir[1] * t2];

    var ray = G.line(svg3, B, [B[0] + dir[0] * 560, B[1] + dir[1] * 560], { stroke: "#b9863c", "stroke-width": 1.6, "stroke-dasharray": "6 5" });
    var segAB = G.line(svg3, A, B, { stroke: "#a3541f", "stroke-width": 3 });
    var tri1 = C6.svg("polygon", { fill: "rgba(163,84,31,.09)", stroke: "#a3541f", "stroke-width": 2.2 }, svg3);
    tri1.setAttribute("points", A.join(",") + " " + B.join(",") + " " + C1.join(","));
    var tri2 = C6.svg("polygon", { fill: "rgba(47,111,143,.08)", stroke: "#2f6f8f", "stroke-width": 2.2, "stroke-dasharray": "7 4" }, svg3);
    tri2.setAttribute("points", A.join(",") + " " + B.join(",") + " " + C2.join(","));
    var arc = C6.svg("path", { d: G.arc(A, C1, C2, rAC), fill: "none", stroke: "#b9863c", "stroke-width": 1.8, "stroke-dasharray": "5 4" }, svg3);
    var c1dot = G.circle(svg3, C1, 5, { fill: "#a3541f" });
    var c2dot = G.circle(svg3, C2, 5, { fill: "#2f6f8f" });
    var arcB = C6.svg("path", { d: G.arc(B, A, C1, 32), fill: "none", stroke: "#a3541f", "stroke-width": 1.6 }, svg3);
    G.txt(svg3, [A[0] + 16, A[1] + 20], "A", { "font-size": 15, "font-weight": 600 });
    G.txt(svg3, [B[0] - 18, B[1] + 22], "B", { "font-size": 15, "font-weight": 600 });
    G.txt(svg3, [C1[0] - 22, C1[1] + 18], "C₁", { "font-size": 15, "font-weight": 600, fill: "#a3541f" });
    G.txt(svg3, [C2[0] + 20, C2[1] - 6], "C₂", { "font-size": 15, "font-weight": 600, fill: "#2f6f8f" });
    G.txt(svg3, [G.mid(A, B)[0], A[1] + 22], "AB=8", { "font-size": 12.5, fill: "#a3541f" });
    G.txt(svg3, G.arcLabel(B, A, C1, 32), "30°", { "font-size": 12, fill: "#a3541f" });
    function perpLab(P, Q, s, col) {
      var m = G.mid(P, Q), d = G.sub(Q, P), n = G.unit([-d[1], d[0]]);
      return G.txt(svg3, G.add(m, G.mul(n, 14)), s, { "font-size": 12, fill: col });
    }
    perpLab(A, C1, "AC=5", "#a3541f");
    perpLab(A, C2, "AC=5", "#2f6f8f");

    var bc1 = G.dist(B, C1) / u, bc2 = G.dist(B, C2) / u;
    $("ssaReadout").innerHTML = "<b>两个解：</b>△ABC₁ 中 BC₁＝" + C6.fmt(bc1) + "；△ABC₂ 中 BC₂＝" + C6.fmt(bc2) +
      "。两个三角形都满足 AB＝8、AC＝5、∠B＝30°，但第三边不同，形状不同，所以 SSA 不能判定全等。";
  }
})();
"""
