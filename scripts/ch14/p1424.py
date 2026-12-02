# -*- coding: utf-8 -*-
"""14.2.4 用 HL 判定直角三角形全等（3 屏：HL / 书写与找条件 / 五种判定总表）"""

from geo import GEO_CSS, GEO_JS

TITLE = "用 HL 判定直角三角形全等"
SUBTITLE = "斜边和一条直角边分别相等的两个直角三角形全等。HL 只适用于直角三角形，书写时先点明 Rt△。"

GOAL = "本节做三件事：拖动斜边，看「斜边 + 直角边」怎样把直角三角形锁死；用一张四步表写全 HL 的证明；最后把 SSS、SAS、ASA、AAS、HL 放在一张表里，分清适用对象与书写要点。对应课本 p42–45。"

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
  .judge-table { width: 100%; border-collapse: collapse; margin-top: 10px; font-size: 13px; }
  .judge-table th, .judge-table td { border: 1px solid var(--line); padding: 8px; text-align: left; vertical-align: top; }
  .judge-table th { background: #f7f1e4; color: var(--brand-deep); }
  .judge-table td:first-child { font-family: var(--serif); font-size: 16px; color: var(--brand-deep); white-space: nowrap; }
  .bad-card { border: 1px solid rgba(163,59,36,.35); background: #fbeee9; border-radius: 10px; padding: 10px 12px; font-size: 13.5px; color: #7a2d1a; }
  .bad-card b { display: block; margin-bottom: 4px; }
  .proof3 { width: 100%; border-collapse: collapse; margin-top: 10px; font-size: 13.5px; }
  .proof3 th, .proof3 td { border: 1px solid var(--line); padding: 8px 9px; text-align: left; vertical-align: top; }
  .proof3 th { background: #f7f1e4; color: var(--brand-deep); }
  .proof3 td:nth-child(1) { width: 44%; }
  .proof3 td:nth-child(2) { width: 28%; }
  .proof3 tr.is-dim { opacity: .32; }
"""

SECTIONS = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>斜边 + 直角边，直角三角形被锁死</h2></div>
    <p class="sec-sub">两条直角边中的一条固定为 180，拖动斜边。另一条直角边由直角关系唯一确定。</p>
    <div class="card">
      <div class="slider-row">
        <label for="hlH">斜边 AB</label>
        <input id="hlH" type="range" min="220" max="320" step="1" value="250">
        <span class="slider-val" id="hlHVal">250</span>
      </div>
      <div class="stage"><svg id="hlStage" viewBox="0 0 680 420" role="img" aria-label="斜边和一条直角边确定的直角三角形"></svg></div>
      <div class="readout" id="hlReadout"></div>
      <p class="note"><b>课本 p42：</b>斜边和一条直角边分别相等的两个直角三角形全等，简写成「斜边、直角边」或 <b>HL</b>。因为直角已经已知，普通三角形的 SSA 在直角三角形里退化为 HL。</p>
    </div>
  </section>

  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>HL 书写与找条件</h2></div>
    <p class="sec-sub">AB⊥BC，DC⊥BC，AC＝DB。要证 △ABC≌△DCB，先看斜边、直角边分别是谁。</p>
    <div class="card">
      <div class="chiprow" id="hlStep">
        <button class="chip is-on" type="button" data-step="1">① 已知</button>
        <button class="chip" type="button" data-step="2">② 加隐含</button>
        <button class="chip" type="button" data-step="3">③ 补齐证明</button>
      </div>
      <div class="stage"><svg id="hlCase" viewBox="0 0 680 400" role="img" aria-label="HL 判定的典型图形"></svg></div>
      <table class="find-table" id="hlTable">
        <thead><tr><th>步骤</th><th>内容</th><th>依据 / 来源</th></tr></thead>
        <tbody>
          <tr data-row="1"><td>① 已知</td><td>AC＝DB（两条斜边）</td><td><span class="tag tag--given">已知</span></td></tr>
          <tr data-row="2"><td>② 隐含</td><td>BC＝CB（公共边）；∠ABC＝∠DCB＝90°</td><td><span class="tag tag--hide">公共边</span><span class="tag tag--hide">垂直定义</span></td></tr>
          <tr data-row="3"><td>③ 还缺</td><td>没有缺：斜边和一条直角边已齐</td><td><span class="tag tag--done">可以写 HL</span></td></tr>
          <tr data-row="4"><td>④ 结论</td><td>Rt△ABC≌Rt△DCB（HL）</td><td><span class="tag tag--miss">对应顶点：A↔D，B↔C，C↔B</span></td></tr>
        </tbody>
      </table>
      <table class="proof3" id="hlProof">
        <thead><tr><th>因为（条件）</th><th>所以（结论）</th><th>依据</th></tr></thead>
        <tbody>
          <tr class="prow" data-prow="1"><td>∠ABC＝∠DCB＝90°</td><td>△ABC、△DCB 都是直角三角形</td><td>直角三角形的定义</td></tr>
          <tr class="prow" data-prow="2"><td>AC＝DB</td><td>——</td><td>已知（斜边）</td></tr>
          <tr class="prow" data-prow="3"><td>BC＝CB</td><td>——</td><td>公共边（直角边）</td></tr>
          <tr class="prow" data-prow="4"><td>在 Rt△ABC 和 Rt△DCB 中，AC＝DB，BC＝CB</td><td>Rt△ABC≌Rt△DCB</td><td>HL</td></tr>
        </tbody>
      </table>
      <p class="note"><b>书写要点：</b>HL 不写「∠B＝∠C」作为第三个条件，而是在开头写「在 <b>Rt△</b>ABC 和 <b>Rt△</b>DCB 中」，再列斜边、直角边。全等符号里 A↔D、B↔C、C↔B，不能写成 △ABC≌△DBC。</p>
    </div>
  </section>

  <section id="s03">
    <div class="sec-head"><span class="sec-no">03</span><h2>五种判定，一张表分清</h2></div>
    <p class="sec-sub">先看有没有直角，再看已知是边还是角。两边必须找夹角，两角必须找夹边或对边。</p>
    <div class="card">
      <table class="judge-table">
        <thead><tr><th>判定</th><th>需要的条件</th><th>适用对象</th><th>书写要点</th></tr></thead>
        <tbody>
          <tr><td>SSS</td><td>三边分别相等</td><td>任意三角形</td><td>三组边写齐</td></tr>
          <tr><td>SAS</td><td>两边及其夹角</td><td>任意三角形</td><td>角写在两边中间</td></tr>
          <tr><td>ASA</td><td>两角及其夹边</td><td>任意三角形</td><td>边写在两角中间</td></tr>
          <tr><td>AAS</td><td>两角及一角对边</td><td>任意三角形</td><td>先用内角和转 ASA</td></tr>
          <tr><td>HL</td><td>斜边和一条直角边</td><td><b>仅直角三角形</b></td><td>开头写「在 Rt△… 和 Rt△… 中」</td></tr>
        </tbody>
      </table>
      <div class="mis-grid" style="margin-top:12px">
        <div class="bad-card"><b>SSA ✗</b>两边及其中一边的对角，可能出现两个三角形。只有直角三角形中，这个角是 90° 时才退化为 HL。</div>
        <div class="bad-card"><b>AAA ✗</b>三个角相等只能保证形状相同，边可以放大缩小，大小不一定相同。</div>
      </div>
      <p class="note"><b>选择顺序：</b>① 有没有直角？有 → 可考虑 HL；② 已知是边还是角？两边 → 找夹角（SAS）；两角 → 找夹边（ASA）或对边（AAS）；三边 → SSS。条件不够时，先找公共边、公共角、对顶角、中点、垂直。</p>
    </div>
  </section>

  <section id="s04">
    <div class="sec-head"><span class="sec-no">04</span><h2>四个常见错误</h2></div>
    <div class="mis-grid">
      <div class="mis"><div class="mis__wrong">错误 01</div><h3>HL 用在非直角三角形</h3><p>HL 的前提是两个三角形都是直角三角形。普通三角形不能写 HL。</p></div>
      <div class="mis"><div class="mis__wrong">错误 02</div><h3>不写 Rt△</h3><p>直接写「在 △ABC 和 △DEF 中」再写 HL，格式不完整。必须先点明 Rt△。</p></div>
      <div class="mis"><div class="mis__wrong">错误 03</div><h3>把直角当第三个条件</h3><p>HL 只需斜边、直角边两组条件；直角是前提，不是再列一条边或角。</p></div>
      <div class="mis"><div class="mis__wrong">错误 04</div><h3>斜边、直角边找错</h3><p>直角所对的边才是斜边。不要把一条直角边当斜边。</p></div>
    </div>
  </section>

  <section id="s05">
    <div class="sec-head"><span class="sec-no">05</span><h2>小结与中考连接</h2></div>
    <div class="conclusion">
      三句话：<b>斜边和一条直角边分别相等的两个直角三角形全等（HL）</b>；<b>HL 只适用于直角三角形，书写先写 Rt△</b>；<b>SSS、SAS、ASA、AAS 对直角三角形同样适用</b>。
      <p class="transfer"><b>最容易丢分：</b>HL 用在普通三角形；不写 Rt△；把直角当第三个条件；斜边找错。</p>
      <div class="exam">
        <b>长春真题回看：</b>2023 年第 18 题在直角三角形与三角板的旋转中证全等；2024 年第 18 题用 ASA 证矩形，但图形里同时出现直角，选择判定时要先排除 HL 的误用；2025 年第 23 题等腰直角三角形旋转，证明 △ADE≌△BEF 用的是 AAS。长春卷常在直角背景下考查「选哪种判定」。<br>
        <b>教材复习题原型：</b>判断能否用 HL；补条件使两个直角三角形全等；用 HL 证明线段、角相等；比较五种判定。
      </div>
    </div>
  </section>

  <section id="quizSec">
    <div class="sec-head"><span class="sec-no">06</span><h2>当堂检测：5 题</h2></div>
    <p class="sec-sub">选中即判对错，下面有解析。做完可重做；不计入任何记录。</p>
    <div class="quiz" id="quiz">
      <div class="q">
        <p class="q__stem">1. 下列条件中，能用 HL 判定两个直角三角形全等的是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="1">A. 斜边和一条直角边分别相等</button>
          <button type="button" data-ok="0">B. 两条直角边分别相等</button>
          <button type="button" data-ok="0">C. 两个锐角分别相等</button>
          <button type="button" data-ok="0">D. 斜边和一个锐角分别相等</button>
        </div>
        <div class="q__fb"><b>解析：</b>HL 是「斜边 + 一条直角边」。B 是 SAS，C 是 AAA（不行），D 是 AAS。</div>
      </div>
      <div class="q">
        <p class="q__stem">2. 用 HL 证明两个直角三角形全等，书写时开头应写（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 在 △ABC 和 △DEF 中</button>
          <button type="button" data-ok="1">B. 在 Rt△ABC 和 Rt△DEF 中</button>
          <button type="button" data-ok="0">C. 在 ∠ABC 和 ∠DEF 中</button>
          <button type="button" data-ok="0">D. 在边 AB 和边 DE 中</button>
        </div>
        <div class="q__fb"><b>解析：</b>HL 只适用于直角三角形，必须先写「在 Rt△… 和 Rt△… 中」。</div>
      </div>
      <div class="q">
        <p class="q__stem">3. 在 Rt△ABC 和 Rt△DEF 中，∠C＝∠F＝90°，AB＝DE，AC＝DF，则（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="1">A. Rt△ABC≌Rt△DEF（HL）</button>
          <button type="button" data-ok="0">B. Rt△ABC≌Rt△DEF（SSS）</button>
          <button type="button" data-ok="0">C. 不能判定全等</button>
          <button type="button" data-ok="0">D. 只有 BC＝EF 时才能全等</button>
        </div>
        <div class="q__fb"><b>解析：</b>AB、DE 是斜边，AC、DF 是直角边，正好满足 HL。</div>
      </div>
      <div class="q">
        <p class="q__stem">4. 下列说法正确的是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. HL 可以判定任意两个三角形全等</button>
          <button type="button" data-ok="1">B. 直角三角形也可以用 SAS、ASA、AAS、SSS 判定全等</button>
          <button type="button" data-ok="0">C. 两个直角三角形有两边相等，一定能用 HL</button>
          <button type="button" data-ok="0">D. HL 需要三个条件：两个直角和一条斜边</button>
        </div>
        <div class="q__fb"><b>解析：</b>HL 只适用于直角三角形；直角三角形同样可以用一般判定；C 中「两边」不一定包含斜边和直角边；HL 需要斜边、直角边两组条件，直角是前提。</div>
      </div>
      <div class="q">
        <p class="q__stem">5. 在 Rt△ABC 和 Rt△DEF 中，∠B＝∠E＝90°，AC＝DF，BC＝EF，则（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="1">A. Rt△ABC≌Rt△DEF（HL）</button>
          <button type="button" data-ok="0">B. 不能判定全等</button>
          <button type="button" data-ok="0">C. 只能用 SSS，不能用 HL</button>
          <button type="button" data-ok="0">D. 必须再给 ∠A＝∠D</button>
        </div>
        <div class="q__fb"><b>解析：</b>AC、DF 是斜边，BC、EF 是直角边，满足 HL。</div>
      </div>
    </div>
    <div class="quiz__bar">
      <span id="quizStat">已答 0 / 5 · 答对 0</span>
      <button class="btn" type="button" id="quizReset">重做</button>
    </div>
  </section>
"""

TEACHER = r"""
  <h2>教师模式 · 14.2.4 用 HL 判定直角三角形全等</h2>
  <p>2024 人教版八上第十四章 14.2（p42–45），教材 1 课时。核对日期 2026-12-02。</p>

  <h3>本节目标</h3>
  <p>掌握 HL 基本事实；能规范书写 HL 证明；知道 HL 只适用于直角三角形；能把五种判定放在一起选择。</p>

  <h3>3 分钟开场（可直接念）</h3>
  <p>「普通三角形给两边和一个非夹角，可能有两个解，这是 SSA。可如果这个三角形是直角三角形，90° 已经知道了，SSA 就变成了 HL。今天我们把这条特殊判定用准。」</p>

  <h3>5 个追问</h3>
  <ol>
    <li>「HL 需要几个条件？」期望：斜边、一条直角边，共两组；直角是前提。</li>
    <li>「HL 能用在普通三角形吗？」期望：不能。</li>
    <li>「书写时先写什么？」期望：在 Rt△… 和 Rt△… 中。</li>
    <li>「直角所对的边叫什么？」期望：斜边。</li>
    <li>「直角三角形还能用什么判定？」期望：SSS、SAS、ASA、AAS 都可以。</li>
  </ol>

  <h3>3 个预设场景</h3>
  <div class="preset-row">
    <button class="tool-btn" type="button" data-preset="hl" data-target="s01" data-note="HL：拖斜边，看另一条直角边随之确定。">HL</button>
    <button class="tool-btn" type="button" data-preset="write" data-target="s02" data-note="书写：逐步展开斜边、公共边、结论。">HL 书写</button>
    <button class="tool-btn" type="button" data-preset="table" data-target="s03" data-note="五种判定：对照表与选择顺序。">判定总表</button>
  </div>
  <p id="presetNote">HL：斜边 + 直角边；书写：先写 Rt△；总表：先看直角，再看边角。</p>

  <h3>常见学生反应</h3>
  <ol>
    <li>「HL 是不是三个条件？」→ 直角是前提，实际列两组：斜边、直角边。</li>
    <li>「两个直角三角形两边相等，不就能 HL 吗？」→ 要看是不是斜边和直角边；两条直角边相等是 SAS。</li>
    <li>「为什么不写 ∠B＝∠C？」→ HL 的格式不把直角再列一遍，开头点明 Rt△ 即可。</li>
  </ol>

  <h3>与板书、题单的衔接</h3>
  <p>板书：HL——斜边 + 直角边，仅 Rt△；书写——在 Rt△… 和 Rt△… 中；总表五行。题单 6 题：识别 HL、补条件、规范书写、判断误用、与 SAS 比较、简单证明。</p>

  <h3>课后 1 题</h3>
  <p>如图，AB⊥BC，DC⊥BC，AC＝DB。求证 Rt△ABC≌Rt△DCB。答：在 Rt△ABC 和 Rt△DCB 中，AC＝DB，BC＝CB，∴Rt△ABC≌Rt△DCB（HL）。</p>

  <h3>长春落点</h3>
  <p>2023 年第 18 题、2024 年第 18 题、2025 年第 23 题都在直角背景下考全等。关键不是背 HL，而是先判断「有没有直角、已知是不是斜边和直角边」。</p>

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

  /* ================= 01 HL ================= */
  var svg1 = $("hlStage");
  if (svg1) {
    var A1 = [120, 330], C1 = [300, 330], A2 = [400, 330], C2 = [580, 330];
    var leg = 180, H = 250;
    var tri1 = C6.svg("polygon", { fill: "rgba(163,84,31,.08)", stroke: "#a3541f", "stroke-width": 2.2 }, svg1);
    var tri2 = C6.svg("polygon", { fill: "rgba(47,111,143,.08)", stroke: "#2f6f8f", "stroke-width": 2.2 }, svg1);
    var sAC = G.line(svg1, A1, C1, { stroke: "#a3541f", "stroke-width": 3 });
    var sCB = G.line(svg1, C1, C1, { stroke: "#4f6b3a", "stroke-width": 3 });
    var sBA = G.line(svg1, C1, A1, { stroke: "#2f6f8f", "stroke-width": 3 });
    var sAC2 = G.line(svg1, A2, C2, { stroke: "#a3541f", "stroke-width": 3 });
    var sCB2 = G.line(svg1, C2, C2, { stroke: "#4f6b3a", "stroke-width": 3 });
    var sBA2 = G.line(svg1, C2, A2, { stroke: "#2f6f8f", "stroke-width": 3 });
    var rm1 = C6.svg("path", { d: "", fill: "none", stroke: "#a3541f", "stroke-width": 1.6 }, svg1);
    var rm2 = C6.svg("path", { d: "", fill: "none", stroke: "#a3541f", "stroke-width": 1.6 }, svg1);
    var labA = G.txt(svg1, [0, 0], "A", { "font-size": 15, "font-weight": 600 });
    var labB = G.txt(svg1, [0, 0], "B", { "font-size": 15, "font-weight": 600 });
    var labC = G.txt(svg1, [0, 0], "C", { "font-size": 15, "font-weight": 600 });
    var labA2 = G.txt(svg1, [0, 0], "A′", { "font-size": 15, "font-weight": 600 });
    var labB2 = G.txt(svg1, [0, 0], "B′", { "font-size": 15, "font-weight": 600 });
    var labC2 = G.txt(svg1, [0, 0], "C′", { "font-size": 15, "font-weight": 600 });
    var markAC = G.txt(svg1, [0, 0], "", { "font-size": 12.5, fill: "#a3541f" });
    var markBC = G.txt(svg1, [0, 0], "", { "font-size": 12.5, fill: "#4f6b3a" });
    var markAB = G.txt(svg1, [0, 0], "", { "font-size": 12.5, fill: "#2f6f8f" });
    var markAC2 = G.txt(svg1, [0, 0], "", { "font-size": 12.5, fill: "#a3541f" });
    var markBC2 = G.txt(svg1, [0, 0], "", { "font-size": 12.5, fill: "#4f6b3a" });
    var markAB2 = G.txt(svg1, [0, 0], "", { "font-size": 12.5, fill: "#2f6f8f" });

    function draw() {
      var h = Math.sqrt(H * H - leg * leg);
      var B = [C1[0], C1[1] - h], B2 = [C2[0], C2[1] - h];
      tri1.setAttribute("points", A1.join(",") + " " + B.join(",") + " " + C1.join(","));
      tri2.setAttribute("points", A2.join(",") + " " + B2.join(",") + " " + C2.join(","));
      setLine(sAC, A1, C1); setLine(sCB, C1, B); setLine(sBA, B, A1);
      setLine(sAC2, A2, C2); setLine(sCB2, C2, B2); setLine(sBA2, B2, A2);
      rm1.setAttribute("d", G.rightMark(C1, [-1, 0], [0, -1], 12));
      rm2.setAttribute("d", G.rightMark(C2, [-1, 0], [0, -1], 12));
      setT(labA, [A1[0] - 4, A1[1] + 22], "A"); setT(labB, [B[0] - 4, B[1] - 12], "B"); setT(labC, [C1[0] + 16, C1[1] + 20], "C");
      setT(labA2, [A2[0] - 4, A2[1] + 22], "A′"); setT(labB2, [B2[0] - 4, B2[1] - 12], "B′"); setT(labC2, [C2[0] + 16, C2[1] + 20], "C′");
      setT(markAC, [G.mid(A1, C1)[0], C1[1] + 20], "直角边 " + fmt(leg));
      setT(markBC, [C1[0] + 18, G.mid(C1, B)[1]], "另边 " + fmt(h));
      setT(markAB, [G.mid(A1, B)[0] - 34, G.mid(A1, B)[1]], "斜边 " + fmt(H));
      setT(markAC2, [G.mid(A2, C2)[0], C2[1] + 20], "直角边 " + fmt(leg));
      setT(markBC2, [C2[0] + 18, G.mid(C2, B2)[1]], "另边 " + fmt(h));
      setT(markAB2, [G.mid(A2, B2)[0] + 10, G.mid(A2, B2)[1]], "斜边 " + fmt(H));
      $("hlReadout").innerHTML = "<b>已知：</b>两条直角边中的一条为 " + fmt(leg) + "，斜边为 " + fmt(H) +
        "。由直角关系，另一条直角边只能是 " + fmt(h) + "。两组量分别相等，所以 Rt△ABC≌Rt△A′B′C′（HL）。";
    }
    $("hlH").addEventListener("input", function () { H = +this.value; $("hlHVal").textContent = this.value; draw(); });
    draw();
  }

  /* ================= 02 HL 书写 ================= */
  var svg2 = $("hlCase");
  if (svg2) {
    var A = [180, 130], B = [180, 320], C = [460, 320], D = [460, 130];
    var poly = C6.svg("polygon", { fill: "rgba(163,84,31,.04)", stroke: "#a3541f", "stroke-width": 2 }, svg2);
    poly.setAttribute("points", A.join(",") + " " + B.join(",") + " " + C.join(",") + " " + D.join(","));
    var ab = G.line(svg2, A, B, { stroke: "#a3541f", "stroke-width": 3 });
    var dc = G.line(svg2, D, C, { stroke: "#a3541f", "stroke-width": 3 });
    var bc = G.line(svg2, B, C, { stroke: "#4f6b3a", "stroke-width": 3 });
    var ac = G.line(svg2, A, C, { stroke: "#2f6f8f", "stroke-width": 3 });
    var db = G.line(svg2, D, B, { stroke: "#2f6f8f", "stroke-width": 3 });
    var rmB = C6.svg("path", { d: G.rightMark(B, [0, -1], [1, 0], 12), fill: "none", stroke: "#a3541f", "stroke-width": 1.6 }, svg2);
    var rmC = C6.svg("path", { d: G.rightMark(C, [0, -1], [-1, 0], 12), fill: "none", stroke: "#a3541f", "stroke-width": 1.6 }, svg2);
    G.txt(svg2, [A[0] - 18, A[1] - 6], "A", { "font-size": 15, "font-weight": 600 });
    G.txt(svg2, [B[0] - 18, B[1] + 20], "B", { "font-size": 15, "font-weight": 600 });
    G.txt(svg2, [C[0] + 14, C[1] + 20], "C", { "font-size": 15, "font-weight": 600 });
    G.txt(svg2, [D[0] + 14, D[1] - 6], "D", { "font-size": 15, "font-weight": 600 });
    var uAC = G.unit(G.sub(C, A)), nAC = [-uAC[1], uAC[0]];
    var uDB = G.unit(G.sub(B, D)), nDB = [-uDB[1], uDB[0]];
    var lAC = G.txt(svg2, G.add(G.lerp(A, C, 0.3), G.mul(nAC, -16)), "", { "font-size": 12, fill: "#2f6f8f" });
    var lDB = G.txt(svg2, G.add(G.lerp(D, B, 0.3), G.mul(nDB, -16)), "", { "font-size": 12, fill: "#2f6f8f" });
    var lBC = G.txt(svg2, [G.mid(B, C)[0], B[1] + 20], "", { "font-size": 12.5, fill: "#4f6b3a" });
    var lAB = G.txt(svg2, [A[0] - 40, G.mid(A, B)[1]], "", { "font-size": 12, fill: "#a3541f" });
    var lDC = G.txt(svg2, [D[0] + 20, G.mid(D, C)[1]], "", { "font-size": 12, fill: "#a3541f" });

    var step = 1;
    var chips = $("hlStep").querySelectorAll("button");
    function rows() {
      var trs = $("hlTable").querySelectorAll("tbody tr");
      for (var i = 0; i < trs.length; i++) {
        var n = +trs[i].getAttribute("data-row");
        trs[i].style.opacity = (step >= 3 || n <= step + 1) ? "1" : ".28";
      }
      var prs = $("hlProof").querySelectorAll(".prow");
      for (var j = 0; j < prs.length; j++) {
        var k = +prs[j].getAttribute("data-prow");
        prs[j].classList.toggle("is-dim", k > (step === 1 ? 2 : step === 2 ? 3 : 4));
      }
      var given = step >= 1, hidden = step >= 2;
      ac.setAttribute("stroke-width", given ? 5 : 3);
      db.setAttribute("stroke-width", given ? 5 : 3);
      bc.setAttribute("stroke-width", hidden ? 5 : 3);
      lAC.textContent = given ? "斜边 AC" : "";
      lDB.textContent = given ? "斜边 DB" : "";
      lBC.textContent = hidden ? "公共边 BC" : "";
      lAB.textContent = "AB⊥BC"; lDC.textContent = "DC⊥BC";
    }
    for (var k = 0; k < chips.length; k++) {
      chips[k].addEventListener("click", function () {
        for (var j = 0; j < chips.length; j++) chips[j].classList.remove("is-on");
        this.classList.add("is-on");
        step = +this.getAttribute("data-step");
        rows();
      });
    }
    rows();
  }
})();
"""
