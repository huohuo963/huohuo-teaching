# -*- coding: utf-8 -*-
"""13.3.2 三角形的外角（3 屏：外角定义 / 外角性质 / 外角大小与外角和）"""

from geo import GEO_CSS, GEO_JS

TITLE = "三角形的外角"
SUBTITLE = "外角不是随便一个外面的角：必须是一条边与另一条边的延长线夹成的角。"

GOAL = "本节做三件事：把三角形的一边延长，认清外角是哪两个角夹成的，每个顶点处为什么有两个外角；用平角与内角和推出「外角等于与它不相邻的两个内角的和」；最后比较外角与不相邻内角的大小，并验证三个外角的和是 360°。对应课本 p15–17。"

EXTRA_CSS = GEO_CSS + r"""
  .cmp-row { display: grid; grid-template-columns: repeat(3, 1fr); gap: 8px; margin-top: 10px; }
  .cmp-row.is-four { grid-template-columns: repeat(4, 1fr); }
  .cmp-row .cell { padding: 9px 10px; border: 1px solid var(--line); border-radius: 8px; background: #fff; text-align: center; }
  .cmp-row small { display: block; font-size: 11.5px; color: var(--ink3); }
  .cmp-row b { display: block; margin-top: 2px; font-family: var(--serif); font-size: 19px; color: var(--brand-deep); }
  .cmp-row .cell.is-big { border-color: var(--brand); background: #fbf5e8; }
  @media (max-width: 760px) { .cmp-row { grid-template-columns: repeat(3, 1fr); } .cmp-row.is-four { grid-template-columns: repeat(2, 1fr); } .cmp-row b { font-size: 16px; } }
"""

SECTIONS = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>外角是「一边＋另一边的延长线」</h2></div>
    <p class="sec-sub">选择顶点，把一条边延长。看清外角的两条边分别是什么。</p>
    <div class="card">
      <div class="chiprow" id="vertPick">
        <button class="chip is-on" type="button" data-v="2">看顶点 C</button>
        <button class="chip" type="button" data-v="0">看顶点 A</button>
        <button class="chip" type="button" data-v="1">看顶点 B</button>
      </div>
      <div class="stage"><svg id="extStage" viewBox="0 0 680 400" role="img" aria-label="三角形的外角定义"></svg></div>
      <div class="preset-row">
        <button class="btn" type="button" id="wrongToggle">看看错误说法</button>
      </div>
      <div class="readout" id="extReadout"></div>
      <p class="note"><b>课本 p15：</b>三角形的一边与另一边的延长线组成的角，叫做三角形的外角。每个顶点处有<b>两个</b>外角，它们互为对顶角，大小相等；外角与相邻的内角互补。</p>
    </div>
  </section>

  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>外角等于不相邻两内角的和</h2></div>
    <p class="sec-sub">拖动顶点，看 ∠ACD、∠A、∠B 三个读数：外角始终等于两个不相邻内角的和。</p>
    <div class="card">
      <div class="stage"><svg id="extSumStage" viewBox="0 0 680 400" role="img" aria-label="外角等于不相邻两内角之和"></svg></div>
      <div class="readout" id="extSumReadout"></div>
      <div class="proofbox">
        <div class="prow"><div class="pno">①</div><div class="pbody">∠ACD＋∠ACB＝180°<span class="pbasis">平角定义：B、C、D 在同一条直线上</span></div></div>
        <div class="prow"><div class="pno">②</div><div class="pbody">∠A＋∠B＋∠ACB＝180°<span class="pbasis">三角形内角和定理</span></div></div>
        <div class="prow"><div class="pno">③</div><div class="pbody">∴ ∠ACD＝∠A＋∠B<span class="pbasis">同角的补角相等：两个式子都等于 180°−∠ACB</span></div></div>
      </div>
      <p class="note"><b>书写要求：</b>不能只写「由图可知 ∠ACD＝∠A＋∠B」。依据要落到<b>平角定义</b>、<b>内角和定理</b>、<b>同角的补角相等</b>这三步上。图上读数保留一位小数，直接相加可能出现 0.1° 的显示误差。</p>
    </div>
  </section>

  <section id="s03">
    <div class="sec-head"><span class="sec-no">03</span><h2>外角比不相邻内角大；三个外角和 360°</h2></div>
    <p class="sec-sub">先比较一个外角与两个不相邻内角，再把三个顶点处各取一个外角加起来。</p>
    <div class="card">
      <div class="chiprow" id="extMode">
        <button class="chip is-on" type="button" data-ext="cmp">比较大小</button>
        <button class="chip" type="button" data-ext="sum">三个外角</button>
      </div>
      <div class="stage"><svg id="extAllStage" viewBox="0 0 680 400" role="img" aria-label="外角比较与三个外角和"></svg></div>
      <div class="cmp-row" id="extCmp"></div>
      <div class="readout" id="extAllReadout"></div>
      <p class="note"><b>课本 p16–17：</b>三角形的一个外角大于任何一个与它不相邻的内角；三角形的外角和等于 <b>360°</b>（每个顶点处取一个外角）。三个外角的和＝3×180°−180°＝360°，用的仍是内角和定理。读数保留一位小数，相加可能出现 0.1° 的显示误差。</p>
    </div>
  </section>

  <section id="s04">
    <div class="sec-head"><span class="sec-no">04</span><h2>四个常见错误</h2></div>
    <div class="mis-grid">
      <div class="mis"><div class="mis__wrong">错误 01</div><h3>把任意外面的角叫外角</h3><p>外角必须由三角形的一条边和另一条边的延长线组成。两条边都延长后夹成的角，不是三角形的外角（它与内角是对顶角）。</p></div>
      <div class="mis"><div class="mis__wrong">错误 02</div><h3>外角性质少写「不相邻」</h3><p>外角等于与它<b>不相邻</b>的两个内角的和；外角与相邻内角是互补关系，不是相加关系。</p></div>
      <div class="mis"><div class="mis__wrong">错误 03</div><h3>外角大于所有内角</h3><p>外角只大于与它<b>不相邻</b>的内角，与它相邻的内角可能比它大。例如外角 70°，相邻内角 110°。</p></div>
      <div class="mis"><div class="mis__wrong">错误 04</div><h3>外角和按 6 个外角算</h3><p>每个顶点处有两个外角，但「外角和 360°」是指每个顶点各取<b>一个</b>外角。取 6 个会算成 720°。</p></div>
    </div>
  </section>

  <section id="s05">
    <div class="sec-head"><span class="sec-no">05</span><h2>小结与中考连接</h2></div>
    <div class="conclusion">
      三句话：<b>外角＝一边＋另一边的延长线</b>；<b>外角＝不相邻两内角之和</b>；<b>外角大于任一不相邻内角，三个外角和 360°</b>。
      <p class="transfer"><b>最容易丢分：</b>外角找错；性质漏写「不相邻」；把「大于不相邻内角」说成「大于所有内角」；外角和按 6 个角算。</p>
      <div class="exam">
        <b>长春真题回看：</b>2021 年第 11 题把三角板按平行线摆放，先由同位角得 45°，再用三角形外角求角——这是外角性质最典型的 3 分考法；2024 年第 7 题尺规作图中的角度判断，也常把外角与平行线性质放在一起。<br>
        <b>教材复习题原型：</b>识别外角；由两内角求外角；用外角性质求角；证明外角大于不相邻内角；求三个外角的和。
      </div>
    </div>
  </section>

  <section id="quizSec">
    <div class="sec-head"><span class="sec-no">06</span><h2>当堂检测：5 题</h2></div>
    <p class="sec-sub">选中即判对错，下面有解析。做完可重做；不计入任何记录。</p>
    <div class="quiz" id="quiz">
      <div class="q">
        <p class="q__stem">1. 下列角中，是 △ABC 的外角的是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="1">A. 边 BC 与 CA 的延长线在顶点 C 处夹成的角</button>
          <button type="button" data-ok="0">B. 边 AB 与 BC 的延长线在顶点 B 处夹成的角</button>
          <button type="button" data-ok="0">C. 三角形内部的一个角</button>
          <button type="button" data-ok="0">D. 两条边都延长后夹成的角</button>
        </div>
        <div class="q__fb"><b>解析：</b>外角由三角形的一边和另一条边的延长线组成。B 项虽然也沾边，但「AB 与 BC 的延长线」在 B 处夹的是内角 ∠ABC 的对顶角，需看清是哪条边延长；A 项符合定义。两条边都延长夹成的角不是外角。</div>
      </div>
      <div class="q">
        <p class="q__stem">2. 在 △ABC 中，∠A＝50°，∠B＝60°，则顶点 C 处的一个外角等于（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 70°</button>
          <button type="button" data-ok="1">B. 110°</button>
          <button type="button" data-ok="0">C. 120°</button>
          <button type="button" data-ok="0">D. 130°</button>
        </div>
        <div class="q__fb"><b>解析：</b>∠C＝180°−50°−60°＝70°，C 处外角＝180°−70°＝110°；也可直接用外角性质：110°＝50°＋60°。</div>
      </div>
      <div class="q">
        <p class="q__stem">3. 关于三角形的外角，下列说法正确的是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 外角大于与它相邻的内角</button>
          <button type="button" data-ok="1">B. 外角大于任何一个与它不相邻的内角</button>
          <button type="button" data-ok="0">C. 外角等于两个内角的和</button>
          <button type="button" data-ok="0">D. 外角一定小于 90°</button>
        </div>
        <div class="q__fb"><b>解析：</b>外角大于任何一个与它<b>不相邻</b>的内角；与相邻内角互补，可能比它小。外角等于不相邻两内角之和，不是任意两个内角。</div>
      </div>
      <div class="q">
        <p class="q__stem">4. 三角形的三个外角中，有两个分别是 120° 和 130°，第三个外角是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 100°</button>
          <button type="button" data-ok="1">B. 110°</button>
          <button type="button" data-ok="0">C. 120°</button>
          <button type="button" data-ok="0">D. 130°</button>
        </div>
        <div class="q__fb"><b>解析：</b>三角形的外角和是 360°，第三个外角＝360°−120°−130°＝110°。</div>
      </div>
      <div class="q">
        <p class="q__stem">5. 在 △ABC 中，顶点 C 处的外角 ∠ACD＝120°，∠A＝50°，则 ∠B＝（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 50°</button>
          <button type="button" data-ok="1">B. 70°</button>
          <button type="button" data-ok="0">C. 60°</button>
          <button type="button" data-ok="0">D. 120°</button>
        </div>
        <div class="q__fb"><b>解析：</b>由外角性质，∠ACD＝∠A＋∠B，所以 ∠B＝120°−50°＝70°。</div>
      </div>
    </div>
    <div class="quiz__bar">
      <span id="quizStat">已答 0 / 5 · 答对 0</span>
      <button class="btn" type="button" id="quizReset">重做</button>
    </div>
  </section>
"""

TEACHER = r"""
  <h2>教师模式 · 13.3.2 三角形的外角</h2>
  <p>2024 人教版八上第十三章 13.3.2（p15–17），教材 1 课时。核对日期 2026-12-02。</p>

  <h3>本节目标</h3>
  <p>理解外角的定义，能准确指出每个顶点处的两个外角；掌握外角性质并能写出三步证明；知道外角大于任一不相邻内角；知道三个外角的和是 360°。</p>

  <h3>3 分钟开场（可直接念）</h3>
  <p>「把三角形的一条边延长出去，外面就多出一个角。这个角为什么等于里面两个角的和？今天不靠量，靠平角和内角和把它推出来。先看清一件事：外角到底是哪两条边夹的。」</p>

  <h3>5 个追问</h3>
  <ol>
    <li>「把两条边都延长，夹成的角算外角吗？」期望：不算，只有一边是边、另一边是延长线才是。</li>
    <li>「一个顶点处有几个外角？」期望：两个，互为对顶角，相等。</li>
    <li>「外角与相邻内角什么关系？」期望：互补，和 180°。</li>
    <li>「外角一定比相邻内角大吗？」期望：不一定，互补时可能更小。</li>
    <li>「三个外角和为什么是 360°？」期望：每个外角＝180°−内角，三角和＝540°−180°。</li>
  </ol>

  <h3>3 个预设场景</h3>
  <div class="preset-row">
    <button class="tool-btn" type="button" data-preset="def" data-target="s01" data-note="外角定义：切顶点，点「看看错误说法」。">外角定义</button>
    <button class="tool-btn" type="button" data-preset="sum" data-target="s02" data-note="外角性质：拖顶点，看三个读数。">外角性质</button>
    <button class="tool-btn" type="button" data-preset="all" data-target="s03" data-note="外角和：切「三个外角」，看和 360°。">外角和</button>
  </div>
  <p id="presetNote">外角定义：一边＋另一边的延长线；外角性质：等于不相邻两内角之和；外角和：360°。</p>

  <h3>常见学生反应</h3>
  <ol>
    <li>「外面那个角不就是外角吗？」→ 用错误说法按钮，指出两条边都延长时夹的是对顶角。</li>
    <li>「外角等于两个内角和，哪两个都行？」→ 必须是不相邻的两个。</li>
    <li>「外角一定比内角大。」→ 举外角 70°、相邻内角 110° 的反例。</li>
  </ol>

  <h3>与板书、题单的衔接</h3>
  <p>板书三行：外角＝一边＋另一边的延长线；∠ACD＝∠A＋∠B（平角＋内角和＋同角的补角）；外角＞不相邻内角，外角和 360°。题单 6 题：识别外角、求外角、用外角求内角、比较大小、求外角和、综合证明。</p>

  <h3>课后 1 题</h3>
  <p>在 △ABC 中，∠A＝40°，∠B＝70°，求顶点 C 处的外角，并用两种方法验证。答：∠C＝70°，外角＝110°；也可由外角性质 40°＋70°＝110°。</p>

  <h3>长春落点</h3>
  <p>2021 年第 11 题是外角性质最典型的考法：三角板与平行线摆放，先用同位角，再用外角。2024 年第 7 题的尺规作图判断也常把外角与平行线性质结合。本节要把「外角＝不相邻两内角和」练成条件反射。</p>

  <h3>离线使用</h3>
  <p>本页单文件，无网络请求；手机竖屏可用，投影模式在右上角，按 T 开教师模式。</p>
"""

SCRIPT = GEO_JS + r"""
(function () {
  "use strict";
  var $ = C6.$;
  function clampPt(p) { return [C6.clamp(p.x, 45, 635), C6.clamp(p.y, 55, 375)]; }
  function setTxt(node, P, s) {
    node.setAttribute("x", P[0]); node.setAttribute("y", P[1]);
    node.textContent = s;
  }
  function setLine(node, P, Q) {
    node.setAttribute("x1", P[0]); node.setAttribute("y1", P[1]);
    node.setAttribute("x2", Q[0]); node.setAttribute("y2", Q[1]);
  }
  var NAMES = ["A", "B", "C"];

  /* ================= 01 外角定义 ================= */
  var svg1 = $("extStage");
  if (svg1) {
    var A = [330, 90], B = [140, 330], C = [550, 330];
    var vi = 2, wrong = false;
    var poly = C6.svg("polygon", { fill: "rgba(163,84,31,.09)", stroke: "#a3541f", "stroke-width": 2.4 }, svg1);
    var ext1 = G.line(svg1, C, C, { stroke: "#96886f", "stroke-width": 2.2 });
    var ext2 = G.line(svg1, C, C, { stroke: "#c9b892", "stroke-width": 1.8, "stroke-dasharray": "6 5" });
    var dDot = G.circle(svg1, [0, 0], 4, { fill: "#96886f" });
    var eDot = G.circle(svg1, [0, 0], 4, { fill: "#c9b892" });
    var dLab = G.txt(svg1, [0, 0], "D", { "font-size": 15, "font-weight": 600, fill: "#6f6350" });
    var eLab = G.txt(svg1, [0, 0], "E", { "font-size": 15, "font-weight": 600, fill: "#96886f" });
    var arc1 = C6.svg("path", { fill: "none", stroke: "#a3541f", "stroke-width": 2.4 }, svg1);
    var arc2 = C6.svg("path", { fill: "none", stroke: "#b9863c", "stroke-width": 2 }, svg1);
    var arcIn = C6.svg("path", { fill: "none", stroke: "#96886f", "stroke-width": 1.8 }, svg1);
    var arcW = C6.svg("path", { fill: "none", stroke: "#a33b24", "stroke-width": 2.2, "stroke-dasharray": "6 4", opacity: 0 }, svg1);
    var lab1 = G.txt(svg1, [0, 0], "", { "font-size": 14, fill: "#a3541f", "font-weight": 600 });
    var lab2 = G.txt(svg1, [0, 0], "", { "font-size": 12.5, fill: "#8a6425" });
    var labIn = G.txt(svg1, [0, 0], "", { "font-size": 12, fill: "#6f6350" });
    var labW = G.txt(svg1, [0, 0], "", { "font-size": 12.5, fill: "#a33b24", opacity: 0 });
    var vLabels = [0, 1, 2].map(function (i) {
      return G.txt(svg1, [0, 0], NAMES[i], { "font-size": 17, "font-weight": 600 });
    });
    var hits = [0, 1, 2].map(function (i) {
      return G.circle(svg1, [A, B, C][i], 18, { fill: "rgba(163,84,31,0.001)", cursor: "grab" });
    });

    function draw1() {
      var pts = [A, B, C];
      var V = pts[vi], P = pts[(vi + 1) % 3], Q = pts[(vi + 2) % 3];
      var D = G.ray(V, G.sub(V, P), 70);
      var E = G.ray(V, G.sub(V, Q), 70);
      poly.setAttribute("points", A.join(",") + " " + B.join(",") + " " + C.join(","));
      setLine(ext1, V, D); setLine(ext2, V, E);
      dDot.setAttribute("cx", D[0]); dDot.setAttribute("cy", D[1]);
      eDot.setAttribute("cx", E[0]); eDot.setAttribute("cy", E[1]);
      setTxt(dLab, G.add(D, G.mul(G.unit(G.sub(D, V)), 15)), "D");
      setTxt(eLab, G.add(E, G.mul(G.unit(G.sub(E, V)), 15)), "E");

      var extA = G.angle(V, Q, D);
      var extB = G.angle(V, P, E);
      var inner = G.angle(V, P, Q);
      arc1.setAttribute("d", G.arc(V, Q, D, 38));
      arc2.setAttribute("d", G.arc(V, P, E, 25));
      arcIn.setAttribute("d", G.arc(V, P, Q, 18));
      setTxt(lab1, G.arcLabel(V, Q, D, 38), C6.fmt(extA) + "°");
      setTxt(lab2, G.arcLabel(V, P, E, 25), C6.fmt(extB) + "°");
      setTxt(labIn, G.arcLabel(V, P, Q, 18), C6.fmt(inner) + "°");

      arcW.setAttribute("opacity", wrong ? 1 : 0);
      labW.setAttribute("opacity", wrong ? 1 : 0);
      if (wrong) {
        arcW.setAttribute("d", G.arc(V, D, E, 52));
        setTxt(labW, G.arcLabel(V, D, E, 52), "不是外角");
      }

      [0, 1, 2].forEach(function (i) {
        setTxt(vLabels[i], G.vertexSpot(pts[i], pts[(i + 1) % 3], pts[(i + 2) % 3], 38), NAMES[i]);
        hits[i].setAttribute("cx", pts[i][0]); hits[i].setAttribute("cy", pts[i][1]);
      });

      var vn = NAMES[vi], pn = NAMES[(vi + 1) % 3], qn = NAMES[(vi + 2) % 3];
      var out = $("extReadout");
      out.classList.remove("is-bad");
      out.innerHTML = "∠" + qn + vn + "D＝" + C6.fmt(extA) + "° 与 ∠" + pn + vn + "E＝" + C6.fmt(extB) + "° 都是顶点 " + vn + " 处的外角" +
        "<small>一个由边 " + vn + qn + " 与 " + pn + vn + " 的延长线夹成，另一个由边 " + vn + pn + " 与 " + qn + vn +
        " 的延长线夹成；它们互为对顶角，相等。外角与相邻内角 ∠" + pn + vn + qn + "＝" + C6.fmt(inner) + "° 互补：" +
        C6.fmt(extA) + "°＋" + C6.fmt(inner) + "°＝180°。</small>";
      if (wrong) {
        out.classList.add("is-bad");
        out.innerHTML = "红色这个角不是外角：它的两条边都是延长线" +
          "<small>外角必须由三角形的一条边和另一条边的延长线组成。两条边都延长，夹成的是内角的对顶角，不是外角。</small>";
      }
    }
    G.drag(svg1, hits[0], function (p) { A = clampPt(p); draw1(); });
    G.drag(svg1, hits[1], function (p) { B = clampPt(p); draw1(); });
    G.drag(svg1, hits[2], function (p) { C = clampPt(p); draw1(); });
    $("vertPick").addEventListener("click", function (ev) {
      var b = ev.target.closest("button[data-v]");
      if (!b) return;
      vi = +b.getAttribute("data-v");
      Array.prototype.forEach.call($("vertPick").querySelectorAll("button"), function (x) {
        x.classList.toggle("is-on", x === b);
      });
      draw1();
    });
    $("wrongToggle").addEventListener("click", function () {
      wrong = !wrong;
      $("wrongToggle").textContent = wrong ? "收起错误说法" : "看看错误说法";
      draw1();
    });
    draw1();
  }

  /* ================= 02 外角性质 ================= */
  var svg2 = $("extSumStage");
  if (svg2) {
    var SA = [330, 100], SB = [150, 330], SC = [550, 330];
    var sPoly = C6.svg("polygon", { fill: "rgba(163,84,31,.09)", stroke: "#a3541f", "stroke-width": 2.4 }, svg2);
    var sExt = G.line(svg2, SC, SC, { stroke: "#96886f", "stroke-width": 2.2 });
    var sDot = G.circle(svg2, [0, 0], 4, { fill: "#96886f" });
    var sLabD = G.txt(svg2, [0, 0], "D", { "font-size": 15, "font-weight": 600, fill: "#6f6350" });
    var sArcExt = C6.svg("path", { fill: "none", stroke: "#a3541f", "stroke-width": 2.4 }, svg2);
    var sArcInt = C6.svg("path", { fill: "none", stroke: "#96886f", "stroke-width": 1.8 }, svg2);
    var sArcA = C6.svg("path", { fill: "none", stroke: "#b9863c", "stroke-width": 2 }, svg2);
    var sArcB = C6.svg("path", { fill: "none", stroke: "#b9863c", "stroke-width": 2 }, svg2);
    var sLabExt = G.txt(svg2, [0, 0], "", { "font-size": 14, fill: "#a3541f", "font-weight": 600 });
    var sLabInt = G.txt(svg2, [0, 0], "", { "font-size": 12, fill: "#6f6350" });
    var sLabA = G.txt(svg2, [0, 0], "", { "font-size": 13.5, fill: "#8a6425" });
    var sLabB = G.txt(svg2, [0, 0], "", { "font-size": 13.5, fill: "#8a6425" });
    var sV = [0, 1, 2].map(function (i) {
      return G.txt(svg2, [0, 0], NAMES[i], { "font-size": 17, "font-weight": 600 });
    });
    var sHits = [0, 1, 2].map(function (i) {
      return G.circle(svg2, [SA, SB, SC][i], 18, { fill: "rgba(163,84,31,0.001)", cursor: "grab" });
    });

    function draw2() {
      var pts = [SA, SB, SC];
      var V = SC, P = SB, Q = SA;
      var D = G.ray(V, G.sub(V, P), 105);
      sPoly.setAttribute("points", SA.join(",") + " " + SB.join(",") + " " + SC.join(","));
      setLine(sExt, V, D);
      sDot.setAttribute("cx", D[0]); sDot.setAttribute("cy", D[1]);
      setTxt(sLabD, G.add(D, G.mul(G.unit(G.sub(D, V)), 15)), "D");

      var ext = G.angle(V, Q, D), inner = G.angle(V, P, Q);
      var angA = G.angle(SA, SB, SC), angB = G.angle(SB, SC, SA);
      sArcExt.setAttribute("d", G.arc(V, Q, D, 40));
      sArcInt.setAttribute("d", G.arc(V, P, Q, 20));
      sArcA.setAttribute("d", G.arc(SA, SB, SC, 32));
      sArcB.setAttribute("d", G.arc(SB, SC, SA, 32));
      setTxt(sLabExt, G.arcLabel(V, Q, D, 40), C6.fmt(ext) + "°");
      setTxt(sLabInt, G.arcLabel(V, P, Q, 20), C6.fmt(inner) + "°");
      setTxt(sLabA, G.arcLabel(SA, SB, SC, 32), C6.fmt(angA) + "°");
      setTxt(sLabB, G.arcLabel(SB, SC, SA, 32), C6.fmt(angB) + "°");
      [0, 1, 2].forEach(function (i) {
        setTxt(sV[i], G.vertexSpot(pts[i], pts[(i + 1) % 3], pts[(i + 2) % 3], 38), NAMES[i]);
        sHits[i].setAttribute("cx", pts[i][0]); sHits[i].setAttribute("cy", pts[i][1]);
      });
      $("extSumReadout").innerHTML = "∠ACD＝" + C6.fmt(ext) + "°，∠A＝" + C6.fmt(angA) + "°，∠B＝" + C6.fmt(angB) + "°；∠ACD＝∠A＋∠B" +
        "<small>两者精确相等。∠ACD＝180°−∠ACB，∠A＋∠B＝180°−∠ACB，都等于同一个角的补角，所以相等。图上读数保留一位小数，直接相加可能差 0.1°。</small>";
    }
    G.drag(svg2, sHits[0], function (p) { SA = clampPt(p); draw2(); });
    G.drag(svg2, sHits[1], function (p) { SB = clampPt(p); draw2(); });
    G.drag(svg2, sHits[2], function (p) { SC = clampPt(p); draw2(); });
    draw2();
  }

  /* ================= 03 外角比较与外角和 ================= */
  var svg3 = $("extAllStage");
  if (svg3) {
    var TA = [330, 100], TB = [150, 330], TC = [550, 330];
    var emode = "cmp";
    var tPoly = C6.svg("polygon", { fill: "rgba(163,84,31,.09)", stroke: "#a3541f", "stroke-width": 2.4 }, svg3);
    var tExts = [], tArcs = [], tLabs = [];
    for (var i = 0; i < 3; i++) {
      tExts.push(G.line(svg3, TA, TA, { stroke: "#c9b892", "stroke-width": 1.8, "stroke-dasharray": "6 5" }));
      tArcs.push(C6.svg("path", { fill: "none", stroke: "#a3541f", "stroke-width": 2.2 }, svg3));
      tLabs.push(G.txt(svg3, [0, 0], "", { "font-size": 13, fill: "#a3541f" }));
    }
    var tExtC = C6.svg("path", { fill: "none", stroke: "#a3541f", "stroke-width": 2.6 }, svg3);
    var tLabExtC = G.txt(svg3, [0, 0], "", { "font-size": 14, fill: "#a3541f", "font-weight": 600 });
    var tLabD = G.txt(svg3, [0, 0], "D", { "font-size": 15, "font-weight": 600, fill: "#6f6350" });
    var tArcA = C6.svg("path", { fill: "none", stroke: "#b9863c", "stroke-width": 2 }, svg3);
    var tArcB = C6.svg("path", { fill: "none", stroke: "#b9863c", "stroke-width": 2 }, svg3);
    var tLabA = G.txt(svg3, [0, 0], "", { "font-size": 13.5, fill: "#8a6425" });
    var tLabB = G.txt(svg3, [0, 0], "", { "font-size": 13.5, fill: "#8a6425" });
    var tV = [0, 1, 2].map(function (i) {
      return G.txt(svg3, [0, 0], NAMES[i], { "font-size": 17, "font-weight": 600 });
    });
    var tHits = [0, 1, 2].map(function (i) {
      return G.circle(svg3, [TA, TB, TC][i], 18, { fill: "rgba(163,84,31,0.001)", cursor: "grab" });
    });

    function draw3() {
      var pts = [TA, TB, TC];
      tPoly.setAttribute("points", TA.join(",") + " " + TB.join(",") + " " + TC.join(","));
      [0, 1, 2].forEach(function (k) {
        var V = pts[k], P = pts[(k + 1) % 3], Q = pts[(k + 2) % 3];
        var D = G.ray(V, G.sub(V, P), 78);
        setLine(tExts[k], V, D);
        var ext = G.angle(V, Q, D);
        tArcs[k].setAttribute("d", G.arc(V, Q, D, 34));
        setTxt(tLabs[k], G.arcLabel(V, Q, D, 34), C6.fmt(ext) + "°");
        tExts[k].setAttribute("opacity", emode === "sum" ? 1 : 0);
        tArcs[k].setAttribute("opacity", emode === "sum" ? 1 : 0);
        tLabs[k].setAttribute("opacity", emode === "sum" ? 1 : 0);
      });

      var angA = G.angle(TA, TB, TC), angB = G.angle(TB, TC, TA), angC = G.angle(TC, TA, TB);
      var extC = 180 - angC;
      var V3 = TC, P3 = TA, Q3 = TB;
      var D3 = G.ray(V3, G.sub(V3, P3), 95);
      setLine(tExts[2], V3, D3);
      tExtC.setAttribute("d", G.arc(V3, Q3, D3, 40));
      setTxt(tLabExtC, G.arcLabel(V3, Q3, D3, 40), C6.fmt(extC) + "°");
      setTxt(tLabD, G.add(D3, G.mul(G.unit(G.sub(D3, V3)), 15)), "D");
      tLabD.setAttribute("opacity", emode === "cmp" ? 1 : 0);
      tArcA.setAttribute("d", G.arc(TA, TB, TC, 32));
      tArcB.setAttribute("d", G.arc(TB, TC, TA, 32));
      setTxt(tLabA, G.arcLabel(TA, TB, TC, 32), C6.fmt(angA) + "°");
      setTxt(tLabB, G.arcLabel(TB, TC, TA, 32), C6.fmt(angB) + "°");
      tExtC.setAttribute("opacity", emode === "cmp" ? 1 : 0);
      tLabExtC.setAttribute("opacity", emode === "cmp" ? 1 : 0);
      tArcA.setAttribute("opacity", emode === "cmp" ? 1 : 0);
      tArcB.setAttribute("opacity", emode === "cmp" ? 1 : 0);
      tLabA.setAttribute("opacity", emode === "cmp" ? 1 : 0);
      tLabB.setAttribute("opacity", emode === "cmp" ? 1 : 0);

      [0, 1, 2].forEach(function (k) {
        setTxt(tV[k], G.vertexSpot(pts[k], pts[(k + 1) % 3], pts[(k + 2) % 3], 38), NAMES[k]);
        tHits[k].setAttribute("cx", pts[k][0]); tHits[k].setAttribute("cy", pts[k][1]);
      });

      var cmp = $("extCmp");
      if (emode === "cmp") {
        tExts[2].setAttribute("opacity", 1);
        cmp.classList.remove("is-four");
        cmp.innerHTML =
          '<div class="cell is-big"><small>∠BCD（外角）</small><b>' + C6.fmt(extC) + "°</b></div>" +
          '<div class="cell"><small>∠A（不相邻）</small><b>' + C6.fmt(angA) + "°</b></div>" +
          '<div class="cell"><small>∠B（不相邻）</small><b>' + C6.fmt(angB) + "°</b></div>";
        $("extAllReadout").innerHTML = "∠BCD＝" + C6.fmt(extC) + "°，分别大于 ∠A＝" + C6.fmt(angA) + "°、∠B＝" + C6.fmt(angB) + "°" +
          "<small>因为 ∠BCD＝∠A＋∠B，而 ∠A、∠B 都是正角，所以外角严格大于任何一个与它不相邻的内角。相邻内角 ∠C＝" + C6.fmt(angC) + "°，外角与它互补，不参与比较。</small>";
      } else {
        cmp.classList.add("is-four");
        cmp.innerHTML =
          '<div class="cell"><small>顶点 A 处外角</small><b>' + C6.fmt(180 - angA) + "°</b></div>" +
          '<div class="cell"><small>顶点 B 处外角</small><b>' + C6.fmt(180 - angB) + "°</b></div>" +
          '<div class="cell"><small>顶点 C 处外角</small><b>' + C6.fmt(extC) + "°</b></div>" +
          '<div class="cell is-big"><small>三个外角和</small><b>360°</b></div>';
        $("extAllReadout").innerHTML = "三个外角的和恒为 360°（精确值）" +
          "<small>图中三个读数保留一位小数，相加可能差 0.1°。证明：每个顶点处的外角＝180°−对应内角，三项相加得 540°−(∠A＋∠B＋∠C)＝540°−180°＝360°。</small>";
      }
    }
    G.drag(svg3, tHits[0], function (p) { TA = clampPt(p); draw3(); });
    G.drag(svg3, tHits[1], function (p) { TB = clampPt(p); draw3(); });
    G.drag(svg3, tHits[2], function (p) { TC = clampPt(p); draw3(); });
    $("extMode").addEventListener("click", function (ev) {
      var b = ev.target.closest("button[data-ext]");
      if (!b) return;
      emode = b.getAttribute("data-ext");
      Array.prototype.forEach.call($("extMode").querySelectorAll("button"), function (x) {
        x.classList.toggle("is-on", x === b);
      });
      draw3();
    });
    draw3();
  }
})();
"""
