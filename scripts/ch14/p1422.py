# -*- coding: utf-8 -*-
"""14.2.2 用 ASA、AAS 判定（3 屏：ASA 与 AAS / 找条件 / AAA 反例）"""

from geo import GEO_CSS, GEO_JS

TITLE = "用 ASA、AAS 判定三角形全等"
SUBTITLE = "两角一夹边是 ASA；两角一对边要先用内角和转成 ASA。夹边和对边，位置不能换。"

GOAL = "本节做三件事：拖动夹边，看两个角和它的夹边怎样定住三角形；用 2024 年长春第 18 题的图形走一遍「已知—隐含—还缺—推出」；最后用两个大小不同的三角形说明 AAA 为什么不行。对应课本 p35–36。"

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
  .proof3 { width: 100%; border-collapse: collapse; margin-top: 10px; font-size: 13.5px; }
  .proof3 th, .proof3 td { border: 1px solid var(--line); padding: 8px 9px; text-align: left; vertical-align: top; }
  .proof3 th { background: #f7f1e4; color: var(--brand-deep); }
  .proof3 td:nth-child(1) { width: 42%; }
  .proof3 td:nth-child(2) { width: 30%; }
  .proof3 tr.is-dim { opacity: .32; }
"""

SECTIONS = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>两角一夹边，三角形被定住</h2></div>
    <p class="sec-sub">∠B＝55°、∠C＝65° 固定，拖动夹边 BC 的长度。A 是两条射线的交点，位置唯一。</p>
    <div class="card">
      <div class="slider-row">
        <label for="asaSide">夹边 BC</label>
        <input id="asaSide" type="range" min="240" max="360" step="1" value="300">
        <span class="slider-val" id="asaSideVal">300</span>
      </div>
      <div class="chiprow" id="asaMode">
        <button class="chip is-on" type="button" data-asa="asa">已知两角及夹边（ASA）</button>
        <button class="chip" type="button" data-asa="aas">已知两角及一角对边（AAS）</button>
      </div>
      <div class="stage"><svg id="asaStage" viewBox="0 0 680 420" role="img" aria-label="两角及夹边确定三角形"></svg></div>
      <div class="readout" id="asaReadout"></div>
      <p class="note"><b>课本 p35–36：</b>两角和它们的夹边分别相等的两个三角形全等（ASA）。两角分别相等且其中一组等角的对边相等，也能判定全等（AAS）——先用三角形内角和算出第三个角，把「对边」转化成「夹边」，再用 ASA。</p>
    </div>
  </section>

  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>找条件：2024 年长春第 18 题</h2></div>
    <p class="sec-sub">四边形 ABCD 中，∠A＝∠B＝90°，O 是 AB 的中点，∠AOD＝∠BOC。要证 ABCD 是矩形，先证哪两个三角形全等？</p>
    <div class="card">
      <div class="chiprow" id="rectStep">
        <button class="chip is-on" type="button" data-step="1">① 已知</button>
        <button class="chip" type="button" data-step="2">② 加隐含</button>
        <button class="chip" type="button" data-step="3">③ 补齐证明</button>
      </div>
      <div class="stage"><svg id="rectStage" viewBox="0 0 680 400" role="img" aria-label="矩形判定中的 ASA 全等"></svg></div>
      <table class="find-table" id="rectTable">
        <thead><tr><th>步骤</th><th>内容</th><th>依据 / 来源</th></tr></thead>
        <tbody>
          <tr data-row="1"><td>① 已知</td><td>∠A＝∠B＝90°；∠AOD＝∠BOC</td><td><span class="tag tag--given">已知</span></td></tr>
          <tr data-row="2"><td>② 隐含</td><td>AO＝BO</td><td><span class="tag tag--hide">O 是 AB 的中点</span></td></tr>
          <tr data-row="3"><td>③ 还缺</td><td>没有缺：两角及夹边 AO/BO 已齐</td><td><span class="tag tag--done">可以写 ASA</span></td></tr>
          <tr data-row="4"><td>④ 结论</td><td>△AOD≌△BOC（ASA），进而 AD＝BC，ABCD 是矩形</td><td><span class="tag tag--miss">全等 → 对应边相等 → 平行四边形 → 矩形</span></td></tr>
        </tbody>
      </table>
      <table class="proof3" id="rectProof">
        <thead><tr><th>因为（条件）</th><th>所以（结论）</th><th>依据</th></tr></thead>
        <tbody>
          <tr class="prow" data-prow="1"><td>∠A＝∠B＝90°</td><td>——</td><td>已知</td></tr>
          <tr class="prow" data-prow="2"><td>O 是 AB 的中点</td><td>AO＝BO</td><td>中点的定义</td></tr>
          <tr class="prow" data-prow="3"><td>∠AOD＝∠BOC</td><td>——</td><td>已知</td></tr>
          <tr class="prow" data-prow="4"><td>∠A＝∠B，AO＝BO，∠AOD＝∠BOC</td><td>△AOD≌△BOC</td><td>ASA</td></tr>
          <tr class="prow" data-prow="5"><td>△AOD≌△BOC</td><td>AD＝BC</td><td>全等三角形的对应边相等</td></tr>
          <tr class="prow" data-prow="6"><td>∠A＝∠B＝90°</td><td>∠A＋∠B＝180°，AD∥BC</td><td>同旁内角互补，两直线平行</td></tr>
          <tr class="prow" data-prow="7"><td>AD∥BC，AD＝BC</td><td>四边形 ABCD 是平行四边形</td><td>一组对边平行且相等的四边形是平行四边形</td></tr>
          <tr class="prow" data-prow="8"><td>平行四边形 ABCD 中，∠A＝90°</td><td>ABCD 是矩形</td><td>有一个角是直角的平行四边形是矩形</td></tr>
        </tbody>
      </table>
      <p class="note"><b>书写要点：</b>ASA 的三个条件按「角—边—角」排列，<b>夹边写在两个角中间</b>。本题 AO 是 ∠A 与 ∠AOD 的夹边，BO 是 ∠B 与 ∠BOC 的夹边，所以用 ASA，不是 AAS。</p>
    </div>
  </section>

  <section id="s03">
    <div class="sec-head"><span class="sec-no">03</span><h2>AAA 为什么不行</h2></div>
    <p class="sec-sub">两个三角形的三个角都是 50°、60°、70°，但大小不同。它们形状相同，却不一定全等。</p>
    <div class="card">
      <div class="stage"><svg id="aaaStage" viewBox="0 0 680 400" role="img" aria-label="AAA 反例：等角不等边"></svg></div>
      <div class="readout" id="aaaReadout"></div>
      <p class="note"><b>课本提示：</b>三个角分别相等，只能说明两个三角形<b>形状相同</b>；边可以按比例放大或缩小，大小不一定相同。所以 AAA 不能判定全等。</p>
    </div>
  </section>

  <section id="s04">
    <div class="sec-head"><span class="sec-no">04</span><h2>四个常见错误</h2></div>
    <div class="mis-grid">
      <div class="mis"><div class="mis__wrong">错误 01</div><h3>ASA 与 AAS 混用</h3><p>「夹边」必须在两个角之间；「对边」只对着其中一个角。位置不同，写法不同。</p></div>
      <div class="mis"><div class="mis__wrong">错误 02</div><h3>把 AAS 当基本事实</h3><p>AAS 要先用内角和说明第三个角相等，转化为 ASA，不能直接当基本事实背。</p></div>
      <div class="mis"><div class="mis__wrong">错误 03</div><h3>漏对顶角、公共角</h3><p>两直线相交成对顶角；两个三角形共用一个角时，这个角要在两个三角形里各写一次。</p></div>
      <div class="mis"><div class="mis__wrong">错误 04</div><h3>AAA 当判定</h3><p>三个角相等只保证形状相同，不保证大小相同，不能判定全等。</p></div>
    </div>
  </section>

  <section id="s05">
    <div class="sec-head"><span class="sec-no">05</span><h2>小结与中考连接</h2></div>
    <div class="conclusion">
      三句话：<b>两角和它们的夹边分别相等，两个三角形全等（ASA）</b>；<b>两角及一角对边相等，先用内角和转成 ASA（AAS）</b>；<b>AAA 不能判定全等</b>。
      <p class="transfer"><b>最容易丢分：</b>ASA 与 AAS 混淆；夹边找错；漏对顶角、公共角；AAA 当判定。</p>
      <div class="exam">
        <b>长春真题回看：</b>2024 年第 18 题就是本节找条件屏的原型：∠A＝∠B＝90°，O 是 AB 中点，∠AOD＝∠BOC，用 ASA 证 △AOD≌△BOC，再证矩形；2023 年第 18 题两个含 30° 的三角板，先证 △ACB≌△DFE；2025 年第 23 题等腰直角三角形旋转后证 △ADE≌△BEF，用的是 AAS。<br>
        <b>教材复习题原型：</b>补条件使 △ABC≌△DEF（ASA 或 AAS）；用 ASA/AAS 证明线段、角相等；判断 AAA 能否判定全等。
      </div>
    </div>
  </section>

  <section id="quizSec">
    <div class="sec-head"><span class="sec-no">06</span><h2>当堂检测：5 题</h2></div>
    <p class="sec-sub">选中即判对错，下面有解析。做完可重做；不计入任何记录。</p>
    <div class="quiz" id="quiz">
      <div class="q">
        <p class="q__stem">1. 下列条件中，能用 ASA 判定 △ABC≌△DEF 的是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. ∠A＝∠D，∠B＝∠E，BC＝EF</button>
          <button type="button" data-ok="1">B. ∠A＝∠D，AB＝DE，∠B＝∠E</button>
          <button type="button" data-ok="0">C. ∠A＝∠D，∠B＝∠E，AC＝DF</button>
          <button type="button" data-ok="0">D. AB＝DE，BC＝EF，CA＝FD</button>
        </div>
        <div class="q__fb"><b>解析：</b>ASA 要求边是两个角的夹边。B 中 AB 是 ∠A 与 ∠B 的夹边；A、C 是对边（AAS），D 是 SSS。</div>
      </div>
      <div class="q">
        <p class="q__stem">2. 已知 ∠A＝∠D，∠B＝∠E，要证 △ABC≌△DEF（AAS），还需补充（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. AB＝DE</button>
          <button type="button" data-ok="0">B. BC＝EF</button>
          <button type="button" data-ok="1">C. AC＝DF</button>
          <button type="button" data-ok="0">D. 不需要补充</button>
        </div>
        <div class="q__fb"><b>解析：</b>AAS 的边是其中一组等角的对边。AC 对着 ∠B，DF 对着 ∠E，且 ∠B＝∠E，所以补 AC＝DF。AB 是夹边，补 AB＝DE 是 ASA。</div>
      </div>
      <div class="q">
        <p class="q__stem">3. 下列说法正确的是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="1">A. 两角及一角对边分别相等，可以判定全等</button>
          <button type="button" data-ok="0">B. 三个角分别相等，可以判定全等</button>
          <button type="button" data-ok="0">C. 两角及一边分别相等，一定可以判定全等</button>
          <button type="button" data-ok="0">D. AAS 是基本事实，不需要证明</button>
        </div>
        <div class="q__fb"><b>解析：</b>A 是 AAS；B 是 AAA，不行；C 没说边是夹边还是对边，不能一概而论；D 中 AAS 由 ASA 推出。</div>
      </div>
      <div class="q">
        <p class="q__stem">4. 四边形 ABCD 中，∠A＝∠B＝90°，O 是 AB 中点，∠AOD＝∠BOC。用 ASA 证 △AOD≌△BOC，三个条件是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="1">A. ∠A＝∠B，AO＝BO，∠AOD＝∠BOC</button>
          <button type="button" data-ok="0">B. ∠A＝∠B，AD＝BC，∠AOD＝∠BOC</button>
          <button type="button" data-ok="0">C. AO＝BO，OD＝OC，∠AOD＝∠BOC</button>
          <button type="button" data-ok="0">D. ∠A＝∠B，∠ADO＝∠BCO，AD＝BC</button>
        </div>
        <div class="q__fb"><b>解析：</b>AO 是 ∠A 与 ∠AOD 的夹边，BO 是 ∠B 与 ∠BOC 的夹边，所以三个条件是两角及夹边，用 ASA。</div>
      </div>
      <div class="q">
        <p class="q__stem">5. 两个三角形有三个角分别相等，但边长不同，则它们（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 一定全等</button>
          <button type="button" data-ok="1">B. 不一定全等</button>
          <button type="button" data-ok="0">C. 一定不全等</button>
          <button type="button" data-ok="0">D. 无法判断</button>
        </div>
        <div class="q__fb"><b>解析：</b>三个角相等只说明形状相同，边可以按比例放大或缩小，所以不一定全等。AAA 不能判定全等。</div>
      </div>
    </div>
    <div class="quiz__bar">
      <span id="quizStat">已答 0 / 5 · 答对 0</span>
      <button class="btn" type="button" id="quizReset">重做</button>
    </div>
  </section>
"""

TEACHER = r"""
  <h2>教师模式 · 14.2.2 用 ASA、AAS 判定三角形全等</h2>
  <p>2024 人教版八上第十四章 14.2（p35–36），教材 1 课时。核对日期 2026-12-02。</p>

  <h3>本节目标</h3>
  <p>掌握 ASA 基本事实；理解 AAS 由内角和转化为 ASA；能区分夹边与对边；知道 AAA 不能判定全等。</p>

  <h3>3 分钟开场（可直接念）</h3>
  <p>「两个角一定，第三个角就定了。可边该放在哪？放在两个角中间，是 ASA；对着其中一个角，是 AAS。差一个位置，写法就不一样。」</p>

  <h3>5 个追问</h3>
  <ol>
    <li>「两角一定，第三个角是多少？」期望：180° 减另外两个角。</li>
    <li>「ASA 的边在哪？」期望：两个角的夹边。</li>
    <li>「AAS 的边在哪？」期望：其中一组等角的对边。</li>
    <li>「AAS 为什么能变成 ASA？」期望：先由内角和得第三角相等，对边就变成夹边。</li>
    <li>「AAA 行不行？」期望：不行，大小可以不同。</li>
  </ol>

  <h3>3 个预设场景</h3>
  <div class="preset-row">
    <button class="tool-btn" type="button" data-preset="asa" data-target="s01" data-note="ASA：拖夹边，A 始终是两射线交点。">ASA</button>
    <button class="tool-btn" type="button" data-preset="aas" data-target="s01" data-note="AAS：改看对边 AC，先算第三角再转 ASA。">AAS</button>
    <button class="tool-btn" type="button" data-preset="rect" data-target="s02" data-note="2024 长春第 18 题：按四步找条件。">找条件</button>
  </div>
  <p id="presetNote">ASA：两角夹边；AAS：两角对边；找条件：已知、隐含、还缺、推出。</p>

  <h3>常见学生反应</h3>
  <ol>
    <li>「边在两个角中间还是旁边？」→ 看角的顶点，边必须同时挨着这两个角。</li>
    <li>「AAS 不是可以直接用吗？」→ 可以，但要先写「由内角和得 ∠A＝∠D」，再写 ASA。</li>
    <li>「三个角一样，不就像同一个三角形吗？」→ 看 AAA 屏，大小不同。</li>
  </ol>

  <h3>与板书、题单的衔接</h3>
  <p>板书：ASA——角、边、角；AAS——角、角、边（对边）→ 内角和 → ASA；AAA——不行。题单 6 题：识别 ASA/AAS、补条件、写证明、判断 AAA、实际应用、与 SAS 比较。</p>

  <h3>课后 1 题</h3>
  <p>已知 ∠B＝∠E，∠C＝∠F，BC＝EF。求证 △ABC≌△DEF。答：∠B＝∠E（已知），BC＝EF（已知），∠C＝∠F（已知），∴△ABC≌△DEF（ASA）。</p>

  <h3>长春落点</h3>
  <p>2024 年第 18 题是本节找条件屏的原型；2023 年第 18 题、2025 年第 23 题分别用 ASA、AAS 证全等。长春卷喜欢把全等放在第 18 题，要求写全条件与依据。</p>

  <h3>离线使用</h3>
  <p>本页单文件，无网络请求；手机竖屏可用，投影模式在右上角，按 T 开教师模式。</p>
"""

SCRIPT = GEO_JS + r"""
(function () {
  "use strict";
  var $ = C6.$;
  function setT(n, P, s) { n.setAttribute("x", P[0]); n.setAttribute("y", P[1]); n.textContent = s; }
  function fmt(v) { return C6.fmt(v); }

  /* ================= 01 ASA / AAS ================= */
  var svg1 = $("asaStage");
  if (svg1) {
    var B = [120, 340], C = [420, 340];
    var angB = 55, angC = 65, angA = 180 - angB - angC;
    var side = 300, mode = "asa";
    var tri = C6.svg("polygon", { fill: "rgba(163,84,31,.08)", stroke: "#a3541f", "stroke-width": 2.2 }, svg1);
    var sAB = G.line(svg1, B, [0, 0], { stroke: "#a3541f", "stroke-width": 3 });
    var sBC = G.line(svg1, B, C, { stroke: "#4f6b3a", "stroke-width": 3 });
    var sCA = G.line(svg1, C, [0, 0], { stroke: "#2f6f8f", "stroke-width": 3 });
    var tA = G.txt(svg1, [0, 0], "A", { "font-size": 15, "font-weight": 600 });
    var tB = G.txt(svg1, [0, 0], "B", { "font-size": 15, "font-weight": 600 });
    var tC = G.txt(svg1, [0, 0], "C", { "font-size": 15, "font-weight": 600 });
    var mB = G.txt(svg1, [0, 0], "", { "font-size": 12, fill: "#a3541f" });
    var mC = G.txt(svg1, [0, 0], "", { "font-size": 12, fill: "#a3541f" });
    var mA = G.txt(svg1, [0, 0], "", { "font-size": 12, fill: "#a3541f" });
    var tag = G.txt(svg1, [340, 36], "", { "font-size": 13.5, "font-weight": 600, fill: "#4f6b3a" });
    var hi = G.line(svg1, [0, 0], [0, 0], { stroke: "#a33b24", "stroke-width": 5.5 });
    var arcB = C6.svg("path", { d: "", fill: "none", stroke: "#a3541f", "stroke-width": 1.8 }, svg1);
    var arcC = C6.svg("path", { d: "", fill: "none", stroke: "#a3541f", "stroke-width": 1.8 }, svg1);
    var arcA = C6.svg("path", { d: "", fill: "none", stroke: "#a3541f", "stroke-width": 1.8 }, svg1);

    function draw() {
      var Cx = B[0] + side;
      var AB = side * Math.sin(angC * Math.PI / 180) / Math.sin(angA * Math.PI / 180);
      var A = [B[0] + AB * Math.cos(angB * Math.PI / 180), B[1] - AB * Math.sin(angB * Math.PI / 180)];
      tri.setAttribute("points", A.join(",") + " " + B.join(",") + " " + Cx + "," + B[1]);
      sAB.setAttribute("x1", B[0]); sAB.setAttribute("y1", B[1]); sAB.setAttribute("x2", A[0]); sAB.setAttribute("y2", A[1]);
      sBC.setAttribute("x1", B[0]); sBC.setAttribute("y1", B[1]); sBC.setAttribute("x2", Cx); sBC.setAttribute("y2", B[1]);
      sCA.setAttribute("x1", Cx); sCA.setAttribute("y1", B[1]); sCA.setAttribute("x2", A[0]); sCA.setAttribute("y2", A[1]);
      setT(tA, [A[0], A[1] - 14], "A"); setT(tB, [B[0] - 16, B[1] + 22], "B"); setT(tC, [Cx + 16, B[1] + 22], "C");
      arcB.setAttribute("d", G.arc(B, Cx === B[0] ? A : [Cx, B[1]], A, 36));
      arcC.setAttribute("d", G.arc([Cx, B[1]], B, A, 36));
      arcA.setAttribute("d", G.arc(A, B, [Cx, B[1]], 34));
      setT(mB, G.arcLabel(B, [Cx, B[1]], A, 36), "55°");
      setT(mC, G.arcLabel([Cx, B[1]], B, A, 36), "65°");
      setT(mA, G.arcLabel(A, B, [Cx, B[1]], 34), fmt(angA) + "°");
      var acLen = G.dist(A, [Cx, B[1]]), abLen = G.dist(A, B);
      if (mode === "asa") {
        hi.setAttribute("x1", B[0]); hi.setAttribute("y1", B[1]); hi.setAttribute("x2", Cx); hi.setAttribute("y2", B[1]);
        tag.textContent = "两角 + 夹边 BC ⇒ ASA";
        $("asaReadout").innerHTML = "<b>ASA：</b>∠B＝55°，∠C＝65°，夹边 BC＝" + fmt(side) + "，∠A＝" + fmt(angA) +
          "°。两条射线只有一个交点 A，三角形唯一，所以 △ABC 的形状、大小都被定住。";
      } else {
        hi.setAttribute("x1", A[0]); hi.setAttribute("y1", A[1]); hi.setAttribute("x2", Cx); hi.setAttribute("y2", B[1]);
        tag.textContent = "两角 + 对边 AC ⇒ 先转 ASA";
        $("asaReadout").innerHTML = "<b>AAS：</b>已知 ∠B＝55°，∠C＝65°，对边 AC＝" + fmt(acLen) + "。由内角和得 ∠A＝180°−55°−65°＝" +
          fmt(angA) + "°，于是 ∠A、∠C 和它们的夹边 AC 都已知，转化为 ASA。AB＝" + fmt(abLen) + "，BC＝" + fmt(side) + "。";
      }
    }
    var slider = $("asaSide");
    slider.addEventListener("input", function () { side = +this.value; $("asaSideVal").textContent = side; draw(); });
    var chips = $("asaMode").querySelectorAll("button");
    for (var i = 0; i < chips.length; i++) {
      chips[i].addEventListener("click", function () {
        for (var j = 0; j < chips.length; j++) chips[j].classList.remove("is-on");
        this.classList.add("is-on");
        mode = this.getAttribute("data-asa");
        draw();
      });
    }
    draw();
  }

  /* ================= 02 2024 长春 18 题 ================= */
  var svg2 = $("rectStage");
  if (svg2) {
    var A = [150, 300], B2 = [490, 300], O = [320, 300], D = [150, 140], C2 = [490, 140];
    var poly = C6.svg("polygon", { fill: "rgba(163,84,31,.05)", stroke: "#a3541f", "stroke-width": 2 }, svg2);
    poly.setAttribute("points", A.join(",") + " " + B2.join(",") + " " + C2.join(",") + " " + D.join(","));
    var od = G.line(svg2, O, D, { stroke: "#2f6f8f", "stroke-width": 2.4 });
    var oc = G.line(svg2, O, C2, { stroke: "#2f6f8f", "stroke-width": 2.4 });
    var ad = G.line(svg2, A, D, { stroke: "#a3541f", "stroke-width": 3 });
    var bc = G.line(svg2, B2, C2, { stroke: "#a3541f", "stroke-width": 3 });
    var ab = G.line(svg2, A, B2, { stroke: "#4f6b3a", "stroke-width": 3 });
    var dc = G.line(svg2, D, C2, { stroke: "#4f6b3a", "stroke-width": 2 });
    var rmA = C6.svg("path", { d: G.rightMark(A, [1, 0], [0, -1], 12), fill: "none", stroke: "#a3541f", "stroke-width": 1.6 }, svg2);
    var rmB = C6.svg("path", { d: G.rightMark(B2, [-1, 0], [0, -1], 12), fill: "none", stroke: "#a3541f", "stroke-width": 1.6 }, svg2);
    G.txt(svg2, [A[0] - 18, A[1] + 18], "A", { "font-size": 15, "font-weight": 600 });
    G.txt(svg2, [B2[0] + 16, B2[1] + 18], "B", { "font-size": 15, "font-weight": 600 });
    G.txt(svg2, [O[0] - 4, O[1] + 24], "O", { "font-size": 15, "font-weight": 600 });
    G.txt(svg2, [D[0] - 10, D[1] - 12], "D", { "font-size": 15, "font-weight": 600 });
    G.txt(svg2, [C2[0] + 14, C2[1] - 10], "C", { "font-size": 15, "font-weight": 600 });
    var arcO1 = C6.svg("path", { d: G.arc(O, A, D, 40), fill: "none", stroke: "transparent", "stroke-width": 2 }, svg2);
    var arcO2 = C6.svg("path", { d: G.arc(O, B2, C2, 40), fill: "none", stroke: "transparent", "stroke-width": 2 }, svg2);
    var l1 = G.txt(svg2, G.arcLabel(O, A, D, 40), "∠AOD", { "font-size": 11.5, fill: "transparent" });
    var l2 = G.txt(svg2, G.arcLabel(O, B2, C2, 40), "∠BOC", { "font-size": 11.5, fill: "transparent" });
    var tickAO = G.txt(svg2, [G.mid(A, O)[0], A[1] - 10], "", { "font-size": 12, fill: "#4f6b3a" });
    var tickBO = G.txt(svg2, [G.mid(O, B2)[0], B2[1] - 10], "", { "font-size": 12, fill: "#4f6b3a" });
    var parallelogram = G.txt(svg2, [320, 220], "", { "font-size": 13.5, "font-weight": 600, fill: "#4f6b3a" });

    var step = 1;
    var chips2 = $("rectStep").querySelectorAll("button");
    function rows() {
      var trs = $("rectTable").querySelectorAll("tbody tr");
      for (var i = 0; i < trs.length; i++) {
        var n = +trs[i].getAttribute("data-row");
        trs[i].style.opacity = (step >= 3 || n <= step + 1) ? "1" : ".28";
      }
      var prs = $("rectProof").querySelectorAll(".prow");
      for (var j = 0; j < prs.length; j++) {
        var k = +prs[j].getAttribute("data-prow");
        prs[j].classList.toggle("is-dim", k > (step === 1 ? 2 : step === 2 ? 4 : 9));
      }
      var on = step >= 2;
      arcO1.setAttribute("stroke", on ? "#a33b24" : "transparent");
      arcO2.setAttribute("stroke", on ? "#a33b24" : "transparent");
      l1.setAttribute("fill", on ? "#a33b24" : "transparent");
      l2.setAttribute("fill", on ? "#a33b24" : "transparent");
      tickAO.textContent = on ? "AO=BO" : "";
      tickBO.textContent = "";
      parallelogram.textContent = step >= 3 ? "AD＝BC，AD∥BC ⇒ 平行四边形" : "";
      ad.setAttribute("stroke-width", step >= 3 ? 5 : 3);
      bc.setAttribute("stroke-width", step >= 3 ? 5 : 3);
    }
    for (var k = 0; k < chips2.length; k++) {
      chips2[k].addEventListener("click", function () {
        for (var j = 0; j < chips2.length; j++) chips2[j].classList.remove("is-on");
        this.classList.add("is-on");
        step = +this.getAttribute("data-step");
        rows();
      });
    }
    rows();
  }

  /* ================= 03 AAA 反例 ================= */
  var svg3 = $("aaaStage");
  if (svg3) {
    function build(Bx, By, base, k) {
      var AB = base * Math.sin(70 * Math.PI / 180) / Math.sin(60 * Math.PI / 180);
      var A = [Bx + AB * Math.cos(50 * Math.PI / 180), By - AB * Math.sin(50 * Math.PI / 180)];
      var C = [Bx + base, By];
      var p = C6.svg("polygon", { fill: "rgba(163,84,31,.07)", stroke: "#a3541f", "stroke-width": 2 }, svg3);
      p.setAttribute("points", A.join(",") + " " + Bx + "," + By + " " + C.join(","));
      G.txt(svg3, [A[0], A[1] - 12], "A" + (k || ""), { "font-size": 15, "font-weight": 600 });
      G.txt(svg3, [Bx - 14, By + 18], "B" + (k || ""), { "font-size": 15, "font-weight": 600 });
      G.txt(svg3, [Math.min(C[0] + 8, 660), C[1] + 26], "C" + (k || ""), { "font-size": 15, "font-weight": 600 });
      G.angleMark(svg3, A, [Bx, By], C, 26, "60°", "#a3541f", 11.5);
      G.angleMark(svg3, [Bx, By], C, A, 30, "50°", "#a3541f", 11.5);
      G.angleMark(svg3, C, [Bx, By], A, 26, "70°", "#a3541f", 11.5);
      return { A: A, B: [Bx, By], C: C };
    }
    var t1 = build(60, 240, 220, "");
    var t2 = build(360, 370, 300, "′");
    $("aaaReadout").innerHTML = "<b>两个三角形：</b>三个角都是 50°、60°、70°，但 BC＝" + fmt(G.dist(t1.B, t1.C)) +
      "，B′C′＝" + fmt(G.dist(t2.B, t2.C)) + "，大小不同。三个角相等只能保证形状相同，不能保证全等，所以 AAA 不能判定。";
  }
})();
"""
