# -*- coding: utf-8 -*-
"""13.3.1 三角形的内角（3 屏：内角和 / 辅助线证明 / 直角三角形互余）"""

from geo import GEO_CSS, GEO_JS

TITLE = "三角形的内角"
SUBTITLE = "量出来是 180°，只能让你相信；把三个角搬到一条直线上，才算证明。"

GOAL = "本节做三件事：拖动顶点，看三个内角怎么分这 180°；用「过顶点作对边平行线」把三个角搬到一个平角上，写出有依据的证明；最后看直角三角形的两个锐角互余，以及反过来怎样判定直角三角形。对应课本 p11–14。"

EXTRA_CSS = GEO_CSS + r"""
  .sum-big { margin-top: 12px; padding: 14px 16px; border: 1px solid rgba(163,84,31,.28); border-radius: 10px; background: #fbf5e8; text-align: center; font-family: var(--serif); font-size: 26px; color: var(--brand-deep); }
  .sum-big small { display: block; margin-top: 4px; font-family: var(--sans); font-size: 12.5px; color: var(--ink2); }
  .rt-two { display: grid; grid-template-columns: 1fr 1fr; gap: 12px; margin-top: 12px; }
  @media (max-width: 760px) { .rt-two { grid-template-columns: 1fr; } }
"""

SECTIONS = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>三个角都在变，和不变</h2></div>
    <p class="sec-sub">拖动 A、B、C 改变形状。三个角的度数一直在变，但加起来始终是 180°。</p>
    <div class="card">
      <div class="stage"><svg id="sumStage" viewBox="0 0 680 400" role="img" aria-label="可拖动的三角形与三个内角"></svg></div>
      <div class="angle-grid" id="sumAngles"></div>
      <div class="sum-big" id="sumTotal"></div>
      <p class="note"><b>课本 p11：</b>三角形三个内角的和等于 <b>180°</b>。拖动只能改变三个角各占多少，不能改变总和；但「拖动看到 180°」不是证明，下一页才给出证明。</p>
    </div>
  </section>

  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>把三个角搬到一条直线上</h2></div>
    <p class="sec-sub">过顶点 A 作一条平行于 BC 的直线 DE，用内错角把 ∠B、∠C 搬到 A 点，三个角就拼成一个平角。</p>
    <div class="card">
      <div class="stage"><svg id="proofStage" viewBox="0 0 680 400" role="img" aria-label="内角和定理的辅助线证明"></svg></div>
      <div class="preset-row">
        <button class="btn btn--primary" type="button" id="proofNext">下一步</button>
        <button class="btn" type="button" id="proofReset">重置</button>
      </div>
      <div class="readout" id="proofReadout"></div>
      <div class="proofbox" id="proofRows">
        <div class="prow is-dim" data-step="1"><div class="pno">①</div><div class="pbody">过点 A 作直线 DE，使 DE∥BC。<span class="pbasis">辅助线作法：经过直线外一点，有且只有一条直线与已知直线平行</span></div></div>
        <div class="prow is-dim" data-step="2"><div class="pno">②</div><div class="pbody">∵ DE∥BC，∴ ∠DAB＝∠B，∠EAC＝∠C。<span class="pbasis">两直线平行，内错角相等</span></div></div>
        <div class="prow is-dim" data-step="3"><div class="pno">③</div><div class="pbody">∠DAB＋∠BAC＋∠EAC＝180°。<span class="pbasis">平角定义：点 D、A、E 在同一条直线上</span></div></div>
        <div class="prow is-dim" data-step="3"><div class="pno">④</div><div class="pbody">∴ ∠B＋∠BAC＋∠C＝180°。<span class="pbasis">等量代换：把 ② 中的两个角换进去</span></div></div>
      </div>
      <p class="note"><b>不要这样写：</b>「因为三角形内角和是 180°，所以三角形内角和是 180°」——这是循环论证。<b>也不要写</b>「量得三个角相加为 180°」——度量只能提供线索，不能代替推理。</p>
    </div>
  </section>

  <section id="s03">
    <div class="sec-head"><span class="sec-no">03</span><h2>直角三角形：两锐角互余，反过来也成立</h2></div>
    <p class="sec-sub">拖动 B 改变两条直角边，看两个锐角怎么此消彼长；它们的和始终是 90°。</p>
    <div class="card">
      <div class="stage"><svg id="rtStage" viewBox="0 0 680 400" role="img" aria-label="直角三角形两锐角互余"></svg></div>
      <div class="readout" id="rtReadout"></div>
      <div class="rt-two">
        <div class="proofbox">
          <div class="prow"><div class="pno">性质</div><div class="pbody">∵ ∠C＝90°，∠A＋∠B＋∠C＝180°（内角和定理）<span class="pbasis">∴ ∠A＋∠B＝90°，即两锐角互余</span></div></div>
        </div>
        <div class="proofbox">
          <div class="prow"><div class="pno">判定</div><div class="pbody">∵ ∠A＋∠B＝90°，∠A＋∠B＋∠C＝180°（内角和定理）<span class="pbasis">∴ ∠C＝90°，△ABC 是直角三角形</span></div></div>
        </div>
      </div>
      <p class="note"><b>易错：</b>判定「有两个角互余的三角形是直角三角形」时，依据必须是<b>三角形内角和定理</b>；不能拿「直角三角形的两个锐角互余」来反推，那是把性质当判定用，属于循环论证。</p>
    </div>
  </section>

  <section id="s04">
    <div class="sec-head"><span class="sec-no">04</span><h2>四个常见错误</h2></div>
    <div class="mis-grid">
      <div class="mis"><div class="mis__wrong">错误 01</div><h3>用量角器代替证明</h3><p>「我量了三个角，加起来 180°」只是对这一个三角形、这一次作图的观察，不能说明所有三角形都成立。</p></div>
      <div class="mis"><div class="mis__wrong">错误 02</div><h3>用内角和证内角和</h3><p>证明过程中写「根据三角形内角和定理」，等于把要证的结论当条件用，是循环论证。</p></div>
      <div class="mis"><div class="mis__wrong">错误 03</div><h3>判定与性质混用</h3><p>「两锐角互余 ⇒ 直角三角形」是判定；「直角三角形 ⇒ 两锐角互余」是性质。判定要由内角和推出，不能引用性质。</p></div>
      <div class="mis"><div class="mis__wrong">错误 04</div><h3>辅助线作法写不全</h3><p>只写「作 DE∥BC」不够，要写清「过点 A 作直线 DE，使 DE∥BC」，否则不知道这条线过哪个点。</p></div>
    </div>
  </section>

  <section id="s05">
    <div class="sec-head"><span class="sec-no">05</span><h2>小结与中考连接</h2></div>
    <div class="conclusion">
      三句话：<b>三角形内角和等于 180°</b>；<b>证明靠「平行线＋平角」，不靠度量</b>；<b>直角三角形两锐角互余，反过来可用于判定</b>。
      <p class="transfer"><b>最容易丢分：</b>用度量代替证明；证明中循环引用内角和；把判定写成性质；辅助线不写清过哪个点。</p>
      <div class="exam">
        <b>长春真题回看：</b>2021 年第 11 题三角板与平行线求角、2023 年第 13 题正五边形折叠求 ∠AFB′、2024 年第 7 题尺规作图判断，最后一步都要回到三角形内角和；2022 年第 7 题、2025 年第 7 题则直接用「直角三角形两锐角互余」。<br>
        <b>教材复习题原型：</b>已知两角求第三角；用内角和证明两角相等；判断直角三角形；补全内角和定理的证明过程。
      </div>
    </div>
  </section>

  <section id="quizSec">
    <div class="sec-head"><span class="sec-no">06</span><h2>当堂检测：5 题</h2></div>
    <p class="sec-sub">选中即判对错，下面有解析。做完可重做；不计入任何记录。</p>
    <div class="quiz" id="quiz">
      <div class="q">
        <p class="q__stem">1. 在 △ABC 中，∠A＝50°，∠B＝60°，则 ∠C＝（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 60°</button>
          <button type="button" data-ok="1">B. 70°</button>
          <button type="button" data-ok="0">C. 80°</button>
          <button type="button" data-ok="0">D. 110°</button>
        </div>
        <div class="q__fb"><b>解析：</b>∠C＝180°−50°−60°＝70°，依据是三角形内角和定理。</div>
      </div>
      <div class="q">
        <p class="q__stem">2. 直角三角形的一个锐角是 35°，另一个锐角是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 35°</button>
          <button type="button" data-ok="0">B. 45°</button>
          <button type="button" data-ok="1">C. 55°</button>
          <button type="button" data-ok="0">D. 65°</button>
        </div>
        <div class="q__fb"><b>解析：</b>直角三角形两锐角互余，另一个锐角＝90°−35°＝55°。</div>
      </div>
      <div class="q">
        <p class="q__stem">3. 在 △ABC 中，∠A＝40°，∠B＝50°，则 △ABC 是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="1">A. 直角三角形</button>
          <button type="button" data-ok="0">B. 锐角三角形</button>
          <button type="button" data-ok="0">C. 钝角三角形</button>
          <button type="button" data-ok="0">D. 无法确定</button>
        </div>
        <div class="q__fb"><b>解析：</b>∠A＋∠B＝90°，由内角和得 ∠C＝180°−90°＝90°，所以是直角三角形。这里用的是判定，依据是内角和定理。</div>
      </div>
      <div class="q">
        <p class="q__stem">4. 证明三角形内角和定理时，过顶点作对边的平行线，主要作用是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 把三角形分成两个小三角形</button>
          <button type="button" data-ok="1">B. 把三个内角转化为一个平角</button>
          <button type="button" data-ok="0">C. 量出三个角的度数</button>
          <button type="button" data-ok="0">D. 证明三角形全等</button>
        </div>
        <div class="q__fb"><b>解析：</b>作平行线后，用内错角把 ∠B、∠C 分别换成 ∠DAB、∠EAC，三个角正好拼成以 A 为顶点的平角，从而得到 180°。</div>
      </div>
      <div class="q">
        <p class="q__stem">5. 在 △ABC 中，∠A∶∠B∶∠C＝2∶3∶4，则最大角是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 60°</button>
          <button type="button" data-ok="1">B. 80°</button>
          <button type="button" data-ok="0">C. 90°</button>
          <button type="button" data-ok="0">D. 100°</button>
        </div>
        <div class="q__fb"><b>解析：</b>设三个角为 2x、3x、4x，由 2x＋3x＋4x＝180° 得 x＝20°，最大角 4x＝80°。</div>
      </div>
    </div>
    <div class="quiz__bar">
      <span id="quizStat">已答 0 / 5 · 答对 0</span>
      <button class="btn" type="button" id="quizReset">重做</button>
    </div>
  </section>
"""

TEACHER = r"""
  <h2>教师模式 · 13.3.1 三角形的内角</h2>
  <p>2024 人教版八上第十三章 13.3.1（p11–14），教材 2 课时。核对日期 2026-12-02。</p>

  <h3>本节目标</h3>
  <p>掌握三角形内角和定理，能写出用平行线作辅助线的证明；知道直角三角形两锐角互余，能用内角和判定直角三角形；分清性质与判定，避免循环论证。</p>

  <h3>3 分钟开场（可直接念）</h3>
  <p>「小学我们就知道三角形内角和是 180°，很多同学还量过。可量一百个三角形，也不能说明第一百零一个。今天我们要做一件更重要的事：用一条辅助线，把三个角搬到一起，让 180° 变成推理的结果。」</p>

  <h3>5 个追问</h3>
  <ol>
    <li>「量出来 180° 为什么不算证明？」期望：只验证了有限个例子，没有覆盖所有三角形。</li>
    <li>「辅助线为什么过 A 作 BC 的平行线？」期望：用内错角把 ∠B、∠C 搬到 A 点。</li>
    <li>「∠DAB＝∠B 的依据是什么？」期望：两直线平行，内错角相等。</li>
    <li>「判定直角三角形时能不能写『因为两锐角互余』？」期望：不能，判定要由内角和推出。</li>
    <li>「三个角能同时大于 60° 吗？」期望：不能，和会超过 180°。</li>
  </ol>

  <h3>3 个预设场景</h3>
  <div class="preset-row">
    <button class="tool-btn" type="button" data-preset="sum" data-target="s01" data-note="内角和：拖动顶点，三个角变，总和不变。">内角和</button>
    <button class="tool-btn" type="button" data-preset="proof" data-target="s02" data-note="证明：连点「下一步」，看三个角搬到 A 点。">辅助线证明</button>
    <button class="tool-btn" type="button" data-preset="rt" data-target="s03" data-note="互余：拖 B，两锐角此消彼长，和是 90°。">两锐角互余</button>
  </div>
  <p id="presetNote">内角和：总和 180°；辅助线证明：平行线→内错角→平角；两锐角互余：性质与判定方向相反。</p>

  <h3>常见学生反应</h3>
  <ol>
    <li>「我已经量过了，还用证吗？」→ 量是归纳，证明是演绎；数学要的是后者。</li>
    <li>「作平行线不是多此一举吗？」→ 没有平行线，三个角分散在三处，没法相加。</li>
    <li>「判定和性质不是一样吗？」→ 方向相反：一个由直角得互余，一个由互余得直角。</li>
  </ol>

  <h3>与板书、题单的衔接</h3>
  <p>板书三行：内角和 180°；证明：过 A 作 DE∥BC→内错角→平角；直角三角形：性质与判定。题单 6 题：求第三角、求锐角、判定直角三角形、补全证明依据、比例分配、综合计算。</p>

  <h3>课后 1 题</h3>
  <p>在 △ABC 中，∠A 比 ∠B 大 20°，∠C＝50°，求 ∠A、∠B。答：∠A＋∠B＝130°，又 ∠A−∠B＝20°，解得 ∠A＝75°，∠B＝55°。</p>

  <h3>长春落点</h3>
  <p>2021 年第 11 题、2023 年第 13 题、2024 年第 7 题都要回到内角和；2022 年第 7 题、2025 年第 7 题直接用「直角三角形两锐角互余」。本节是这些 3 分题的共同底座。</p>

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

  /* ================= 01 内角和 ================= */
  var svg1 = $("sumStage");
  if (svg1) {
    var A = [330, 80], B = [130, 330], C = [560, 330];
    var poly = C6.svg("polygon", { fill: "rgba(163,84,31,.10)", stroke: "#a3541f", "stroke-width": 2.4 }, svg1);
    var arcs = [], labs = [], vtx = [], hits = [];
    var cols = ["#a3541f", "#b9863c", "#cd6a2e"];
    [0, 1, 2].forEach(function (i) {
      arcs.push(C6.svg("path", { fill: "none", stroke: cols[i], "stroke-width": 2 }, svg1));
      labs.push(G.txt(svg1, [0, 0], "", { "font-size": 13.5, fill: cols[i], "font-weight": 600 }));
      vtx.push(G.txt(svg1, [0, 0], ["A", "B", "C"][i], { "font-size": 17, "font-weight": 600 }));
    });
    [0, 1, 2].forEach(function (i) {
      hits.push(G.circle(svg1, [A, B, C][i], 18, { fill: "rgba(163,84,31,0.001)", cursor: "grab" }));
    });

    function draw1() {
      var pts = [A, B, C];
      var cent = [(A[0] + B[0] + C[0]) / 3, (A[1] + B[1] + C[1]) / 3];
      poly.setAttribute("points", A.join(",") + " " + B.join(",") + " " + C.join(","));
      var angs = [G.angle(A, B, C), G.angle(B, C, A), G.angle(C, A, B)];
      [0, 1, 2].forEach(function (i) {
        var V = pts[i], P1 = pts[(i + 1) % 3], P2 = pts[(i + 2) % 3];
        arcs[i].setAttribute("d", G.arc(V, P1, P2, 30));
        setTxt(labs[i], G.arcLabel(V, P1, P2, 30), C6.fmt(angs[i]) + "°");
        var u = G.sub(V, cent);
        if (G.len(u) < 1e-6) u = [0, -1];
        setTxt(vtx[i], G.add(V, G.mul(G.unit(u), 24)), ["A", "B", "C"][i]);
        hits[i].setAttribute("cx", V[0]); hits[i].setAttribute("cy", V[1]);
      });
      var total = angs[0] + angs[1] + angs[2];
      $("sumAngles").innerHTML = angs.map(function (d, i) {
        return '<div class="cell"><small>∠' + ["A", "B", "C"][i] + "</small><b>" + C6.fmt(d) + "°</b></div>";
      }).join("");
      $("sumTotal").innerHTML = "∠A＋∠B＋∠C＝" + C6.fmt(total) + "°" +
        "<small>无论怎么拖，三个角都在重新分配这 180°，总和不变；这不是巧合，下一页给出证明。读数保留一位小数，相加可能有 0.1° 显示误差。</small>";
    }
    G.drag(svg1, hits[0], function (p) { A = clampPt(p); draw1(); });
    G.drag(svg1, hits[1], function (p) { B = clampPt(p); draw1(); });
    G.drag(svg1, hits[2], function (p) { C = clampPt(p); draw1(); });
    draw1();
  }

  /* ================= 02 辅助线证明 ================= */
  var svg2 = $("proofStage");
  if (svg2) {
    var PA = [330, 135], PB = [150, 330], PC = [540, 330];
    var step = 0;
    var uBC = G.unit(G.sub(PC, PB));
    var PD = G.add(PA, G.mul(uBC, -205));
    var PE = G.add(PA, G.mul(uBC, 205));

    function draw2() {
      svg2.innerHTML = "";
      var cent = [(PA[0] + PB[0] + PC[0]) / 3, (PA[1] + PB[1] + PC[1]) / 3];
      C6.svg("polygon", {
        points: PA.join(",") + " " + PB.join(",") + " " + PC.join(","),
        fill: "rgba(163,84,31,.08)", stroke: "#a3541f", "stroke-width": 2.4
      }, svg2);

      if (step >= 1) {
        G.line(svg2, PD, PE, { stroke: "#4f6b3a", "stroke-width": 2, "stroke-dasharray": "7 5" });
        G.txt(svg2, G.add(PD, [-14, -6]), "D", { "font-size": 15, "font-weight": 600, fill: "#4f6b3a" });
        G.txt(svg2, G.add(PE, [14, -6]), "E", { "font-size": 15, "font-weight": 600, fill: "#4f6b3a" });
      }
      /* 三角形内部角 */
      var angA = G.angle(PA, PB, PC), angB = G.angle(PB, PC, PA), angC = G.angle(PC, PA, PB);
      G.angleMark(svg2, PA, PB, PC, 34, C6.fmt(angA) + "°", "#a3541f");
      G.angleMark(svg2, PB, PC, PA, 30, C6.fmt(angB) + "°", step >= 2 ? "#4f6b3a" : "#83401a");
      G.angleMark(svg2, PC, PA, PB, 30, C6.fmt(angC) + "°", step >= 2 ? "#cd6a2e" : "#83401a");

      if (step >= 1) {
        /* ∠DAB 与 ∠B 同色；∠EAC 与 ∠C 同色 */
        var r = 46;
        C6.svg("path", { d: G.arc(PA, PD, PB, r), fill: "none", stroke: "#4f6b3a", "stroke-width": 2.4 }, svg2);
        C6.svg("path", { d: G.arc(PA, PC, PE, r), fill: "none", stroke: "#cd6a2e", "stroke-width": 2.4 }, svg2);
        if (step >= 2) {
          G.txt(svg2, G.arcLabel(PA, PD, PB, r), "∠DAB", { "font-size": 12, fill: "#4f6b3a" });
          G.txt(svg2, G.arcLabel(PA, PC, PE, r), "∠EAC", { "font-size": 12, fill: "#cd6a2e" });
          G.txt(svg2, [238, 178], "∠DAB＝∠B", { "font-size": 13, fill: "#4f6b3a" });
          G.txt(svg2, [432, 178], "∠EAC＝∠C", { "font-size": 13, fill: "#cd6a2e" });
        }
      }
      if (step >= 3) {
        G.txt(svg2, [340, 58], "∠DAB＋∠BAC＋∠EAC＝180°（平角）", { "font-size": 14, fill: "#83401a" });
      }
      [[PA, "A"], [PB, "B"], [PC, "C"]].forEach(function (row) {
        var u = G.sub(row[0], cent);
        if (G.len(u) < 1e-6) u = [0, -1];
        G.txt(svg2, G.add(row[0], G.mul(G.unit(u), 24)), row[1], { "font-size": 17, "font-weight": 600 });
      });

      var rows = $("proofRows").querySelectorAll(".prow");
      Array.prototype.forEach.call(rows, function (row) {
        var need = +row.getAttribute("data-step");
        row.classList.toggle("is-dim", step < need);
        row.classList.toggle("is-on", step === need);
      });
      var out = $("proofReadout");
      if (step === 0) {
        out.innerHTML = "三角形已经画好。点「下一步」，过 A 作 BC 的平行线。" +
          "<small>先想：要把 ∠B、∠C 搬到 A 点，需要一条什么样的辅助线？</small>";
      } else if (step === 1) {
        out.innerHTML = "① 过点 A 作直线 DE，使 DE∥BC" +
          "<small>这条线与 AB、AC 在 A 点形成两个新角 ∠DAB、∠EAC，它们就是 ∠B、∠C 的「搬运目标」。</small>";
      } else if (step === 2) {
        out.innerHTML = "② DE∥BC ⇒ ∠DAB＝∠B，∠EAC＝∠C" +
          "<small>依据是「两直线平行，内错角相等」。注意内错角是由截线 AB、AC 形成的，不要找错角。</small>";
      } else {
        out.innerHTML = "③④ 三个角拼成平角，所以 ∠A＋∠B＋∠C＝180°" +
          "<small>∠DAB＋∠BAC＋∠EAC＝180°（平角定义），再用等量代换把 ∠DAB、∠EAC 换回 ∠B、∠C。证明完成。</small>";
      }
    }
    $("proofNext").addEventListener("click", function () {
      step = step >= 3 ? 0 : step + 1;
      $("proofNext").textContent = step >= 3 ? "再看一遍" : "下一步";
      draw2();
    });
    $("proofReset").addEventListener("click", function () {
      step = 0;
      $("proofNext").textContent = "下一步";
      draw2();
    });
    draw2();
  }

  /* ================= 03 直角三角形 ================= */
  var svg3 = $("rtStage");
  if (svg3) {
    var RC = [460, 300], RA = [220, 300], RB = [460, 120];
    var rPoly = C6.svg("polygon", { fill: "rgba(185,134,60,.13)", stroke: "#a3541f", "stroke-width": 2.4 }, svg3);
    var rRight = C6.svg("path", { fill: "none", stroke: "#cd6a2e", "stroke-width": 2.2 }, svg3);
    var rArcA = C6.svg("path", { fill: "none", stroke: "#a3541f", "stroke-width": 2 }, svg3);
    var rArcB = C6.svg("path", { fill: "none", stroke: "#b9863c", "stroke-width": 2 }, svg3);
    var rLabA = G.txt(svg3, [0, 0], "", { "font-size": 13.5, fill: "#a3541f", "font-weight": 600 });
    var rLabB = G.txt(svg3, [0, 0], "", { "font-size": 13.5, fill: "#8a6425", "font-weight": 600 });
    var rV = [0, 1, 2].map(function (i) {
      return G.txt(svg3, [0, 0], ["A", "B", "C"][i], { "font-size": 17, "font-weight": 600 });
    });
    var rHitB = G.circle(svg3, RB, 22, { fill: "rgba(163,84,31,0.001)", cursor: "grab" });

    function draw3() {
      var cent = [(RA[0] + RB[0] + RC[0]) / 3, (RA[1] + RB[1] + RC[1]) / 3];
      rPoly.setAttribute("points", RA.join(",") + " " + RB.join(",") + " " + RC.join(","));
      var uCA = G.unit(G.sub(RA, RC)), uCB = G.unit(G.sub(RB, RC));
      rRight.setAttribute("d", G.rightMark(RC, uCA, uCB, 16));
      var angA = G.angle(RA, RB, RC), angB = G.angle(RB, RC, RA);
      rArcA.setAttribute("d", G.arc(RA, RB, RC, 34));
      rArcB.setAttribute("d", G.arc(RB, RC, RA, 30));
      setTxt(rLabA, G.arcLabel(RA, RB, RC, 34), C6.fmt(angA) + "°");
      setTxt(rLabB, G.arcLabel(RB, RC, RA, 30), C6.fmt(angB) + "°");
      var pts = [RA, RB, RC];
      [0, 1, 2].forEach(function (i) {
        var u = G.sub(pts[i], cent);
        if (G.len(u) < 1e-6) u = [0, -1];
        setTxt(rV[i], G.add(pts[i], G.mul(G.unit(u), 24)), ["A", "B", "C"][i]);
      });
      rHitB.setAttribute("cx", RB[0]); rHitB.setAttribute("cy", RB[1]);
      $("rtReadout").innerHTML = "∠C＝90°，∠A＝" + C6.fmt(angA) + "°，∠B＝" + C6.fmt(angB) + "°，∠A＋∠B＝" + C6.fmt(angA + angB) + "°" +
        "<small>拖 B 改变直角边：∠A 变大时 ∠B 就变小，和始终是 90°。这叫「直角三角形的两个锐角互余」。</small>";
    }
    G.drag(svg3, rHitB, function (p) {
      var h = C6.clamp(RC[1] - p.y, 55, 235);
      RB = [RC[0], RC[1] - h];
      draw3();
    });
    draw3();
  }
})();
"""
