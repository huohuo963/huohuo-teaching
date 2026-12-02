# -*- coding: utf-8 -*-
"""13.2.2 三角形的中线、角平分线、高（3 屏：三种线段 / 钝角的高 / 三线共点）"""

from geo import GEO_CSS, GEO_JS

TITLE = "三角形的中线、角平分线、高"
SUBTITLE = "三条线段都从顶点出发，但一个取中点、一个平分角、一个垂直对边——定义差一点，图形差很远。"

GOAL = "本节做三件事：切换中线、角平分线、高，看三种线段的定义各自落在哪；把三角形拖成钝角，看两条高为什么跑到形外；最后切换三组线，验证三条中线交于重心、三条角平分线交于一点、三条高所在直线交于一点。对应课本 p7–10。"

EXTRA_CSS = GEO_CSS + r"""
  .seg-key { display: flex; gap: 14px; flex-wrap: wrap; margin-top: 8px; font-size: 13px; color: var(--ink2); }
  .seg-key span { display: inline-flex; align-items: center; gap: 5px; }
  .seg-key i { display: inline-block; width: 22px; height: 4px; border-radius: 2px; }
"""

SECTIONS = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>三种线段，定义各不同</h2></div>
    <p class="sec-sub">都从顶点 A 出发，画到对边 BC。切换三种线，看落点 D 是怎么定的。</p>
    <div class="card">
      <div class="chiprow" id="segMode">
        <button class="chip is-on" type="button" data-seg="median">中线</button>
        <button class="chip" type="button" data-seg="bisector">角平分线</button>
        <button class="chip" type="button" data-seg="alt">高</button>
      </div>
      <div class="stage"><svg id="segStage" viewBox="0 0 680 400" role="img" aria-label="三角形的中线、角平分线与高"></svg></div>
      <div class="readout" id="segReadout"></div>
      <div class="seg-key">
        <span><i style="background:#a3541f"></i>中线：D 是 BC 中点</span>
        <span><i style="background:#b9863c"></i>角平分线：∠BAD＝∠DAC</span>
        <span><i style="background:#cd6a2e"></i>高：AD⊥BC</span>
      </div>
      <p class="note"><b>课本 p7–8：</b>连接三角形顶点与它对边中点的线段，叫三角形的<b>中线</b>；平分三角形内角、交对边于一点的线段，叫三角形的<b>角平分线</b>；从顶点向对边所在直线作垂线，顶点与垂足之间的线段，叫三角形的<b>高</b>。注意高是「对边所在直线」，不一定是线段本身。</p>
    </div>
  </section>

  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>钝角三角形的高，跑到形外去了</h2></div>
    <p class="sec-sub">把三角形拖成钝角，或者直接点下面的预设。看三条高分别落在哪里。</p>
    <div class="card">
      <div class="stage"><svg id="altStage" viewBox="0 0 680 440" role="img" aria-label="钝角三角形的三条高"></svg></div>
      <div class="preset-row">
        <button class="btn" type="button" data-alt="acute">锐角三角形</button>
        <button class="btn" type="button" data-alt="right">直角三角形</button>
        <button class="btn" type="button" data-alt="obtuse">钝角三角形</button>
      </div>
      <div class="readout" id="altReadout"></div>
      <p class="note"><b>课本 p8：</b>高是「从顶点向<b>对边所在直线</b>作垂线」。钝角三角形中，夹钝角的两条边上的高，垂足落在对边的<b>延长线</b>上，所以高在形外；这不是画错，是定义允许的。</p>
    </div>
  </section>

  <section id="s03">
    <div class="sec-head"><span class="sec-no">03</span><h2>三条线，各自交于一点</h2></div>
    <p class="sec-sub">切换三组线，拖动顶点。点 H 是三条线的公共点，读数会给出第三条线到它的距离。</p>
    <div class="card">
      <div class="chiprow" id="concMode">
        <button class="chip is-on" type="button" data-conc="median">三条中线</button>
        <button class="chip" type="button" data-conc="bisector">三条角平分线</button>
        <button class="chip" type="button" data-conc="alt">三条高</button>
      </div>
      <div class="stage"><svg id="concStage" viewBox="0 0 680 440" role="img" aria-label="三条中线、角平分线或高交于一点"></svg></div>
      <div class="readout" id="concReadout"></div>
      <p class="note"><b>课本 p8–10：</b>三条中线交于一点，这点叫三角形的<b>重心</b>；三条角平分线交于一点；三条高所在直线交于一点。重心、角平分线的交点始终在形内；高的交点可能在形内、直角顶点上或形外。</p>
    </div>
  </section>

  <section id="s04">
    <div class="sec-head"><span class="sec-no">04</span><h2>四个常见错误</h2></div>
    <div class="mis-grid">
      <div class="mis"><div class="mis__wrong">错误 01</div><h3>中线画成垂线</h3><p>中线只要求 D 是 BC 中点，不要求 AD⊥BC。只有等腰三角形底边上的中线才恰好也是高，一般三角形不是。</p></div>
      <div class="mis"><div class="mis__wrong">错误 02</div><h3>把角的平分线当成三角形的角平分线</h3><p>三角形的角平分线是<b>线段</b>，从顶点出发、交对边于一点；角的平分线是<b>射线</b>，可以无限延伸。两者端点不同。</p></div>
      <div class="mis"><div class="mis__wrong">错误 03</div><h3>钝角三角形的高画在形内</h3><p>夹钝角的两条边上的高，垂足在对边的延长线上，高在形外。只有钝角顶点出发的那条高落在形内。</p></div>
      <div class="mis"><div class="mis__wrong">错误 04</div><h3>把三条高的交点都画在形内</h3><p>锐角三角形的垂心在形内，直角三角形的垂心是直角顶点，钝角三角形的垂心在形外。位置随三角形形状变。</p></div>
    </div>
  </section>

  <section id="s05">
    <div class="sec-head"><span class="sec-no">05</span><h2>小结与中考连接</h2></div>
    <div class="conclusion">
      三句话：<b>中线取中点，角平分线平分角，高垂直对边所在直线</b>；<b>钝角三角形有两条高在形外</b>；<b>三条中线交于重心，三条角平分线交于一点，三条高所在直线交于一点</b>。
      <p class="transfer"><b>最容易丢分：</b>把中线当高；把角平分线画成射线；钝角三角形的高硬画在形内；以为垂心一定在形内。</p>
      <div class="exam">
        <b>长春真题回看：</b>2023 年第 7 题尺规作角平分线、2022 年第 7 题尺规作图判断，考的都是角平分线的概念与作图痕迹；2021 年第 11 题由平行线与外角求角，图形里也常出现高与中线。<br>
        <b>教材复习题原型：</b>识别中线、角平分线、高；画钝角三角形的三条高；用中线把三角形分成面积相等的两部分；指出重心、垂心的位置。
      </div>
    </div>
  </section>

  <section id="quizSec">
    <div class="sec-head"><span class="sec-no">06</span><h2>当堂检测：5 题</h2></div>
    <p class="sec-sub">选中即判对错，下面有解析。做完可重做；不计入任何记录。</p>
    <div class="quiz" id="quiz">
      <div class="q">
        <p class="q__stem">1. 在 △ABC 中，AD 是中线，BD＝4，则 BC＝（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 2</button>
          <button type="button" data-ok="1">B. 8</button>
          <button type="button" data-ok="0">C. 4</button>
          <button type="button" data-ok="0">D. 无法确定</button>
        </div>
        <div class="q__fb"><b>解析：</b>中线 AD 的端点 D 是 BC 的中点，所以 BD＝DC＝4，BC＝8。</div>
      </div>
      <div class="q">
        <p class="q__stem">2. 钝角三角形的三条高中，在三角形外部的有（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 0 条</button>
          <button type="button" data-ok="0">B. 1 条</button>
          <button type="button" data-ok="1">C. 2 条</button>
          <button type="button" data-ok="0">D. 3 条</button>
        </div>
        <div class="q__fb"><b>解析：</b>钝角顶点出发的高落在形内；另外两个锐角顶点出发的高，垂足在对边的延长线上，落在形外，共 2 条。</div>
      </div>
      <div class="q">
        <p class="q__stem">3. AD 是 △ABC 的中线，则下列结论正确的是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="1">A. △ABD 与 △ACD 的面积相等</button>
          <button type="button" data-ok="0">B. AD⊥BC</button>
          <button type="button" data-ok="0">C. ∠BAD＝∠DAC</button>
          <button type="button" data-ok="0">D. AB＝AC</button>
        </div>
        <div class="q__fb"><b>解析：</b>BD＝DC，两个三角形的高相同（A 到 BC 的距离），所以面积相等。中线不一定垂直，也不一定平分角。</div>
      </div>
      <div class="q">
        <p class="q__stem">4. 在 △ABC 中，∠A＝60°，∠B＝50°，AD 平分 ∠A 交 BC 于 D，则 ∠ADB＝（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="1">A. 100°</button>
          <button type="button" data-ok="0">B. 90°</button>
          <button type="button" data-ok="0">C. 80°</button>
          <button type="button" data-ok="0">D. 110°</button>
        </div>
        <div class="q__fb"><b>解析：</b>AD 平分 ∠A，所以 ∠BAD＝30°。在 △ABD 中，∠ADB＝180°−50°−30°＝100°。</div>
      </div>
      <div class="q">
        <p class="q__stem">5. 三角形的重心是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 三条高的交点</button>
          <button type="button" data-ok="0">B. 三条角平分线的交点</button>
          <button type="button" data-ok="1">C. 三条中线的交点</button>
          <button type="button" data-ok="0">D. 三条边的垂直平分线的交点</button>
        </div>
        <div class="q__fb"><b>解析：</b>三条中线的交点叫重心。三条高的交点是垂心，三条角平分线的交点是内心，三条边垂直平分线的交点是外心。</div>
      </div>
    </div>
    <div class="quiz__bar">
      <span id="quizStat">已答 0 / 5 · 答对 0</span>
      <button class="btn" type="button" id="quizReset">重做</button>
    </div>
  </section>
"""

TEACHER = r"""
  <h2>教师模式 · 13.2.2 三角形的中线、角平分线、高</h2>
  <p>2024 人教版八上第十三章 13.2.2（p7–10），教材 1 课时。核对日期 2026-12-02。</p>

  <h3>本节目标</h3>
  <p>能说出中线、角平分线、高的定义并准确作图；知道钝角三角形有两条高在形外；知道三条中线交于重心、三条角平分线交于一点、三条高所在直线交于一点。</p>

  <h3>3 分钟开场（可直接念）</h3>
  <p>「同样是从顶点 A 画一条线到对边，为什么有的叫中线、有的叫角平分线、有的叫高？差别就在落点 D 是怎么定的。今天先把三种线画准，再去看钝角三角形里那两条『跑出去』的高。」</p>

  <h3>5 个追问</h3>
  <ol>
    <li>「中线一定是高吗？」期望：不一定，只有等腰三角形底边上的中线才恰好是高。</li>
    <li>「三角形的角平分线是射线还是线段？」期望：线段，从顶点到对边。</li>
    <li>「钝角三角形有几条高在形外？」期望：2 条，夹钝角的两边上的高。</li>
    <li>「三条高的交点一定在形内吗？」期望：不一定，钝角在形外，直角在直角顶点。</li>
    <li>「重心是三条什么线的交点？」期望：三条中线。</li>
  </ol>

  <h3>3 个预设场景</h3>
  <div class="preset-row">
    <button class="tool-btn" type="button" data-preset="seg" data-target="s01" data-note="三种线：依次切中线、角平分线、高，看 D 的落点。">三种线段</button>
    <button class="tool-btn" type="button" data-preset="alt" data-target="s02" data-note="钝角的高：点「钝角三角形」，看两条高在形外。">钝角的高</button>
    <button class="tool-btn" type="button" data-preset="conc" data-target="s03" data-note="三线共点：切三组线，看交点 H 的位置。">三线共点</button>
  </div>
  <p id="presetNote">三种线段：落点不同；钝角的高：垂足在延长线上；三线共点：重心、内心、垂心位置不同。</p>

  <h3>常见学生反应</h3>
  <ol>
    <li>「高怎么画到外面去了？」→ 回到定义：向对边<b>所在直线</b>作垂线，垂足可以在延长线上。</li>
    <li>「中线把角也平分了吧？」→ 拖动成一般三角形，看两个角不相等。</li>
    <li>「三条角平分线交于一点，那交点叫什么？」→ 内心，本章不要求名称，但要知道它总在形内。</li>
  </ol>

  <h3>与板书、题单的衔接</h3>
  <p>板书三行：中线——中点；角平分线——平分内角；高——垂直对边所在直线。三线共点：重心（中线）、内心（角平分线）、垂心（高）。题单 6 题：识别三种线、画钝角三角形的高、中线分面积、角平分线算角、重心概念、判断正误。</p>

  <h3>课后 1 题</h3>
  <p>画一个钝角三角形，作出它的三条高，并指出垂心在哪。答：从钝角顶点出发的高在形内，另外两条高落在对边延长线上；三条高所在直线交于形外一点。</p>

  <h3>长春落点</h3>
  <p>2022 年第 7 题、2023 年第 7 题都考尺规作角平分线后的结论判断；2021 年第 11 题的三角板与平行线图形中，也常用到高与中线。本节把三种线的定义与位置关系打牢，后面全等、轴对称才不混。</p>

  <h3>离线使用</h3>
  <p>本页单文件，无网络请求；手机竖屏可用，投影模式在右上角，按 T 开教师模式。</p>
"""

SCRIPT = GEO_JS + r"""
(function () {
  "use strict";
  var $ = C6.$;
  function clampPt(p) { return [C6.clamp(p.x, 45, 635), C6.clamp(p.y, 55, 385)]; }
  function setLine(node, P, Q) {
    node.setAttribute("x1", P[0]); node.setAttribute("y1", P[1]);
    node.setAttribute("x2", Q[0]); node.setAttribute("y2", Q[1]);
  }
  function setTxt(node, P, s) {
    node.setAttribute("x", P[0]); node.setAttribute("y", P[1]);
    node.textContent = s;
  }

  /* ================= 01 三种线段 ================= */
  var svg1 = $("segStage");
  if (svg1) {
    var A = [330, 80], B = [130, 330], C = [560, 330];
    var mode = "median";
    var poly = C6.svg("polygon", { fill: "rgba(163,84,31,.10)", stroke: "#a3541f", "stroke-width": 2.2 }, svg1);
    var cev = G.line(svg1, A, A, { stroke: "#a3541f", "stroke-width": 2.8 });
    var ext = G.line(svg1, B, C, { stroke: "#96886f", "stroke-width": 1.8, "stroke-dasharray": "6 5", opacity: 0 });
    var dotD = G.circle(svg1, [0, 0], 4.5, { fill: "#83401a" });
    var labD = G.txt(svg1, [0, 0], "D", { "font-size": 15, "font-weight": 600 });
    var right = C6.svg("path", { fill: "none", stroke: "#cd6a2e", "stroke-width": 2 }, svg1);
    var tick1 = C6.svg("line", { stroke: "#4f6b3a", "stroke-width": 3.2, opacity: 0 }, svg1);
    var tick2 = C6.svg("line", { stroke: "#4f6b3a", "stroke-width": 3.2, opacity: 0 }, svg1);
    var arc1 = C6.svg("path", { fill: "none", stroke: "#b9863c", "stroke-width": 2 }, svg1);
    var arc2 = C6.svg("path", { fill: "none", stroke: "#b9863c", "stroke-width": 2 }, svg1);
    var lab1 = G.txt(svg1, [0, 0], "", { "font-size": 12.5, fill: "#8a6425" });
    var lab2 = G.txt(svg1, [0, 0], "", { "font-size": 12.5, fill: "#8a6425" });
    var vA = G.txt(svg1, [0, 0], "A", { "font-size": 17, "font-weight": 600 });
    var vB = G.txt(svg1, [0, 0], "B", { "font-size": 17, "font-weight": 600 });
    var vC = G.txt(svg1, [0, 0], "C", { "font-size": 17, "font-weight": 600 });
    var hitA = G.circle(svg1, A, 18, { fill: "rgba(163,84,31,0.001)", cursor: "grab" });
    var hitB = G.circle(svg1, B, 18, { fill: "rgba(163,84,31,0.001)", cursor: "grab" });
    var hitC = G.circle(svg1, C, 18, { fill: "rgba(163,84,31,0.001)", cursor: "grab" });

    function draw1() {
      var cent = [(A[0] + B[0] + C[0]) / 3, (A[1] + B[1] + C[1]) / 3];
      poly.setAttribute("points", A.join(",") + " " + B.join(",") + " " + C.join(","));
      [[vA, A, "A"], [vB, B, "B"], [vC, C, "C"]].forEach(function (row) {
        var u = G.sub(row[1], cent);
        if (G.len(u) < 1e-6) u = [0, -1];
        setTxt(row[0], G.add(row[1], G.mul(G.unit(u), 22)), row[2]);
      });
      hitA.setAttribute("cx", A[0]); hitA.setAttribute("cy", A[1]);
      hitB.setAttribute("cx", B[0]); hitB.setAttribute("cy", B[1]);
      hitC.setAttribute("cx", C[0]); hitC.setAttribute("cy", C[1]);

      var D, col;
      if (mode === "median") {
        D = G.mid(B, C); col = "#a3541f";
      } else if (mode === "bisector") {
        D = G.bisFoot(A, B, C).p; col = "#b9863c";
      } else {
        D = G.foot(A, B, C).p; col = "#cd6a2e";
      }
      setLine(cev, A, D);
      cev.setAttribute("stroke", col);
      dotD.setAttribute("cx", D[0]); dotD.setAttribute("cy", D[1]);
      setTxt(labD, G.add(D, [0, 22]), "D");

      var showTick = mode === "median";
      tick1.setAttribute("opacity", showTick ? 1 : 0);
      tick2.setAttribute("opacity", showTick ? 1 : 0);
      if (showTick) {
        [[tick1, B, D], [tick2, D, C]].forEach(function (row) {
          var m = G.mid(row[1], row[2]), u = G.unit(G.sub(row[2], row[1])), n = [-u[1], u[0]];
          var p1 = G.add(m, G.mul(n, -7)), p2 = G.add(m, G.mul(n, 7));
          row[0].setAttribute("x1", p1[0]); row[0].setAttribute("y1", p1[1]);
          row[0].setAttribute("x2", p2[0]); row[0].setAttribute("y2", p2[1]);
        });
      }

      var showBis = mode === "bisector";
      [arc1, arc2, lab1, lab2].forEach(function (n) { n.setAttribute("opacity", showBis ? 1 : 0); });
      if (showBis) {
        arc1.setAttribute("d", G.arc(A, B, D, 44));
        arc2.setAttribute("d", G.arc(A, D, C, 44));
        setTxt(lab1, G.arcLabel(A, B, D, 44), C6.fmt(G.angle(A, B, D)) + "°");
        setTxt(lab2, G.arcLabel(A, D, C, 44), C6.fmt(G.angle(A, D, C)) + "°");
      }

      var showRight = mode === "alt";
      right.setAttribute("opacity", showRight ? 1 : 0);
      ext.setAttribute("opacity", 0);
      if (showRight) {
        var f = G.foot(A, B, C);
        var u = G.unit(G.sub(C, B)), v = G.unit(G.sub(A, f.p));
        right.setAttribute("d", G.rightMark(f.p, u, v, 13));
        if (f.t < 0) {
          setLine(ext, B, f.p);
          ext.setAttribute("opacity", 1);
        } else if (f.t > 1) {
          setLine(ext, C, f.p);
          ext.setAttribute("opacity", 1);
        }
      }

      var out = $("segReadout");
      if (mode === "median") {
        out.classList.remove("is-bad");
        out.innerHTML = "D 是 BC 的中点，所以 BD＝DC" +
          "<small>连接顶点 A 与对边中点 D 的线段 AD，叫 △ABC 的中线。中线只保证「中点」，不保证垂直。</small>";
      } else if (mode === "bisector") {
        out.classList.remove("is-bad");
        out.innerHTML = "AD 平分 ∠BAC：∠BAD＝∠DAC＝" + C6.fmt(G.angle(A, B, D)) + "°" +
          "<small>平分三角形内角、交对边于 D 的线段 AD，叫三角形的角平分线。它是线段，不是射线。</small>";
      } else {
        var f2 = G.foot(A, B, C);
        var where = f2.t < 0 || f2.t > 1 ? "垂足 D 落在边 BC 的延长线上" : "垂足 D 落在边 BC 上";
        out.classList.toggle("is-bad", f2.t < 0 || f2.t > 1);
        out.innerHTML = "AD⊥BC，∠ADC＝90°；" + where +
          "<small>高是从顶点向对边<b>所在直线</b>作的垂线段。垂足可以在边的延长线上，这时高在三角形外。</small>";
      }
    }
    G.drag(svg1, hitA, function (p) { A = clampPt(p); draw1(); });
    G.drag(svg1, hitB, function (p) { B = clampPt(p); draw1(); });
    G.drag(svg1, hitC, function (p) { C = clampPt(p); draw1(); });
    $("segMode").addEventListener("click", function (ev) {
      var b = ev.target.closest("button[data-seg]");
      if (!b) return;
      mode = b.getAttribute("data-seg");
      Array.prototype.forEach.call($("segMode").querySelectorAll("button"), function (x) {
        x.classList.toggle("is-on", x === b);
      });
      draw1();
    });
    draw1();
  }

  /* ================= 02 钝角三角形的高 ================= */
  var svg2 = $("altStage");
  if (svg2) {
    var P = [[330, 90], [150, 340], [540, 340]];
    var altPoly = C6.svg("polygon", { fill: "rgba(163,84,31,.07)", stroke: "#a3541f", "stroke-width": 2.2 }, svg2);
    var names = ["A", "B", "C"];
    var colors = ["#a3541f", "#b9863c", "#cd6a2e"];
    var altLines = [], altExts = [], altToH = [], altRights = [], altDots = [], altLabs = [];
    for (var i = 0; i < 3; i++) {
      altLines.push(G.line(svg2, P[0], P[0], { stroke: colors[i], "stroke-width": 2.4 }));
      altExts.push(G.line(svg2, P[0], P[0], { stroke: "#c9b892", "stroke-width": 1.6, "stroke-dasharray": "6 5", opacity: 0 }));
      altToH.push(G.line(svg2, P[0], P[0], { stroke: colors[i], "stroke-width": 1.8, "stroke-dasharray": "6 5", opacity: 0 }));
      altRights.push(C6.svg("path", { fill: "none", stroke: colors[i], "stroke-width": 1.8 }, svg2));
      altDots.push(G.circle(svg2, [0, 0], 4, { fill: colors[i] }));
      altLabs.push(G.txt(svg2, [0, 0], ["D", "E", "F"][i], { "font-size": 14, "font-weight": 600, fill: colors[i] }));
    }
    var hDot = G.circle(svg2, [0, 0], 5.5, { fill: "#83401a", opacity: 0 });
    var hLab = G.txt(svg2, [0, 0], "H", { "font-size": 15, "font-weight": 600, opacity: 0 });
    var vLabels = [];
    var vHits = [];
    [0, 1, 2].forEach(function (k) {
      vLabels.push(G.txt(svg2, [0, 0], names[k], { "font-size": 17, "font-weight": 600 }));
      vHits.push(G.circle(svg2, P[k], 18, { fill: "rgba(163,84,31,0.001)", cursor: "grab" }));
    });

    function draw2() {
      var cent = [(P[0][0] + P[1][0] + P[2][0]) / 3, (P[0][1] + P[1][1] + P[2][1]) / 3];
      altPoly.setAttribute("points", P.map(function (p) { return p.join(","); }).join(" "));
      var H = G.ortho(P[0], P[1], P[2]);
      var hOk = H && H[0] > -20 && H[0] < 700 && H[1] > -20 && H[1] < 460;
      var outside = 0;
      var info = [];
      for (var k = 0; k < 3; k++) {
        var V = P[k], Q1 = P[(k + 1) % 3], Q2 = P[(k + 2) % 3];
        var f = G.foot(V, Q1, Q2);
        setLine(altLines[k], V, f.p);
        altDots[k].setAttribute("cx", f.p[0]); altDots[k].setAttribute("cy", f.p[1]);
        var u = G.unit(G.sub(Q2, Q1)), vv = G.unit(G.sub(V, f.p));
        altRights[k].setAttribute("d", G.rightMark(f.p, u, vv, 11));
        if (f.t < 0) {
          setLine(altExts[k], Q1, f.p);
          altExts[k].setAttribute("opacity", 1);
          outside += 1;
        } else if (f.t > 1) {
          setLine(altExts[k], Q2, f.p);
          altExts[k].setAttribute("opacity", 1);
          outside += 1;
        } else {
          altExts[k].setAttribute("opacity", 0);
        }
        var n = G.unit([-(Q2[1] - Q1[1]), Q2[0] - Q1[0]]);
        if (G.dot(n, G.sub(V, f.p)) > 0) n = G.mul(n, -1);
        var lp = G.add(f.p, G.mul(n, 17));
        setTxt(altLabs[k], lp, ["D", "E", "F"][k]);
        info.push(["A", "B", "C"][k] + " 的高垂足 " + ["D", "E", "F"][k] + (f.t < 0 || f.t > 1 ? "（延长线上）" : "（边上）"));

        /* 高所在的直线要延伸到 H，才能看出三条线共点 */
        altToH[k].setAttribute("opacity", 0);
        if (hOk) {
          var vf = G.sub(f.p, V);
          var tH = G.dot(G.sub(H, V), vf) / (G.dot(vf, vf) || 1);
          if (tH > 1.001) {
            setLine(altToH[k], f.p, H);
            altToH[k].setAttribute("opacity", 1);
          } else if (tH < -0.001) {
            setLine(altToH[k], V, H);
            altToH[k].setAttribute("opacity", 1);
          }
        }
      }
      var ang = [G.angle(P[0], P[1], P[2]), G.angle(P[1], P[2], P[0]), G.angle(P[2], P[0], P[1])];
      var maxI = 0;
      if (ang[1] > ang[maxI]) maxI = 1;
      if (ang[2] > ang[maxI]) maxI = 2;
      var kind = ang[maxI] > 90.5 ? "钝角三角形" : (ang[maxI] < 89.5 ? "锐角三角形" : "直角三角形");
      var showH = hOk;
      hDot.setAttribute("opacity", showH ? 1 : 0);
      hLab.setAttribute("opacity", showH ? 1 : 0);
      if (showH) {
        hDot.setAttribute("cx", H[0]); hDot.setAttribute("cy", H[1]);
        setTxt(hLab, G.add(H, [12, -10]), "H");
      }
      [0, 1, 2].forEach(function (k) {
        var u = G.sub(P[k], cent);
        if (G.len(u) < 1e-6) u = [0, -1];
        setTxt(vLabels[k], G.add(P[k], G.mul(G.unit(u), 22)), names[k]);
        vHits[k].setAttribute("cx", P[k][0]); vHits[k].setAttribute("cy", P[k][1]);
      });

      var loc = ang[maxI] > 90.5 ? "形外" : (ang[maxI] < 89.5 ? "形内" : "直角顶点上");
      var out = $("altReadout");
      out.classList.toggle("is-bad", outside > 0);
      out.innerHTML = "这是" + kind + "，∠" + ["A", "B", "C"][maxI] + " ≈ " + C6.fmt(ang[maxI]) + "°；有 " + outside + " 条高的垂足在延长线上" +
        "<small>" + info.join("；") + "。三条高所在直线交于垂心 H，现在 H 在" + loc + "。钝角三角形的高的确会跑到形外。</small>";
      out.scrollTop = 0;
    }
    G.drag(svg2, vHits[0], function (p) { P[0] = clampPt(p); draw2(); });
    G.drag(svg2, vHits[1], function (p) { P[1] = clampPt(p); draw2(); });
    G.drag(svg2, vHits[2], function (p) { P[2] = clampPt(p); draw2(); });
    $("s02").addEventListener("click", function (ev) {
      var b = ev.target.closest("button[data-alt]");
      if (!b) return;
      var key = b.getAttribute("data-alt");
      if (key === "acute") P = [[330, 90], [150, 340], [540, 340]];
      if (key === "right") P = [[200, 340], [540, 340], [200, 100]];
      if (key === "obtuse") P = [[340, 200], [150, 340], [530, 340]];
      draw2();
    });
    draw2();
  }

  /* ================= 03 三线共点 ================= */
  var svg3 = $("concStage");
  if (svg3) {
    var Q = [[330, 90], [140, 340], [540, 340]];
    var concPoly = C6.svg("polygon", { fill: "rgba(163,84,31,.07)", stroke: "#a3541f", "stroke-width": 2.2 }, svg3);
    var cmode = "median";
    var cevs = [], cexts = [], cpts = [], cptLabs = [];
    var ccol = ["#a3541f", "#b9863c", "#cd6a2e"];
    for (var j = 0; j < 3; j++) {
      cevs.push(G.line(svg3, Q[0], Q[0], { stroke: ccol[j], "stroke-width": 2.2 }));
      cexts.push(G.line(svg3, Q[0], Q[0], { stroke: ccol[j], "stroke-width": 1.8, "stroke-dasharray": "6 5", opacity: 0 }));
      cpts.push(G.circle(svg3, [0, 0], 4, { fill: ccol[j] }));
      cptLabs.push(G.txt(svg3, [0, 0], ["D", "E", "F"][j], { "font-size": 13, fill: ccol[j] }));
    }
    var hD = G.circle(svg3, [0, 0], 6, { fill: "#83401a" });
    var hL = G.txt(svg3, [0, 0], "H", { "font-size": 16, "font-weight": 600 });
    var qLabels = [];
    var qHits = [];
    [0, 1, 2].forEach(function (k) {
      qLabels.push(G.txt(svg3, [0, 0], ["A", "B", "C"][k], { "font-size": 17, "font-weight": 600 }));
      qHits.push(G.circle(svg3, Q[k], 18, { fill: "rgba(163,84,31,0.001)", cursor: "grab" }));
    });

    function distToLine(Pt, V, D) {
      return Math.abs(G.cross(G.sub(D, V), G.sub(Pt, V))) / (G.dist(V, D) || 1);
    }

    function draw3() {
      var cent = [(Q[0][0] + Q[1][0] + Q[2][0]) / 3, (Q[0][1] + Q[1][1] + Q[2][1]) / 3];
      concPoly.setAttribute("points", Q.map(function (p) { return p.join(","); }).join(" "));
      var pts = [], H, hasH = true;
      if (cmode === "median") {
        for (var i = 0; i < 3; i++) pts.push(G.mid(Q[(i + 1) % 3], Q[(i + 2) % 3]));
        H = G.centroid(Q[0], Q[1], Q[2]);
      } else if (cmode === "bisector") {
        for (var m = 0; m < 3; m++) pts.push(G.bisFoot(Q[m], Q[(m + 1) % 3], Q[(m + 2) % 3]).p);
        H = G.incenter(Q[0], Q[1], Q[2]);
      } else {
        for (var n = 0; n < 3; n++) pts.push(G.foot(Q[n], Q[(n + 1) % 3], Q[(n + 2) % 3]).p);
        H = G.ortho(Q[0], Q[1], Q[2]);
        if (!H) { hasH = false; H = cent; }
      }
      var hOk = hasH && H[0] > -10 && H[0] < 690 && H[1] > -10 && H[1] < 450;
      for (var k = 0; k < 3; k++) {
        setLine(cevs[k], Q[k], pts[k]);
        cpts[k].setAttribute("cx", pts[k][0]); cpts[k].setAttribute("cy", pts[k][1]);
        var u = G.unit(G.sub(pts[k], cent));
        if (G.len(u) < 1e-6) u = [0, 1];
        setTxt(cptLabs[k], G.add(pts[k], G.mul(u, 15)), ["D", "E", "F"][k]);
        cexts[k].setAttribute("opacity", 0);
        if (cmode === "alt" && hOk) {
          var vf = G.sub(pts[k], Q[k]);
          var t = G.dot(G.sub(H, Q[k]), vf) / (G.dot(vf, vf) || 1);
          if (t > 1.001) {
            setLine(cexts[k], pts[k], H);
            cexts[k].setAttribute("opacity", 1);
          } else if (t < -0.001) {
            setLine(cexts[k], Q[k], H);
            cexts[k].setAttribute("opacity", 1);
          }
        }
      }
      hD.setAttribute("opacity", hOk ? 1 : 0);
      hL.setAttribute("opacity", hOk ? 1 : 0);
      hD.setAttribute("cx", H[0]); hD.setAttribute("cy", H[1]);
      setTxt(hL, G.add(H, [12, -10]), "H");
      [0, 1, 2].forEach(function (k) {
        var u = G.sub(Q[k], cent);
        if (G.len(u) < 1e-6) u = [0, -1];
        setTxt(qLabels[k], G.add(Q[k], G.mul(G.unit(u), 22)), ["A", "B", "C"][k]);
        qHits[k].setAttribute("cx", Q[k][0]); qHits[k].setAttribute("cy", Q[k][1]);
      });

      var dev = distToLine(H, Q[2], pts[2]);
      var ang = [G.angle(Q[0], Q[1], Q[2]), G.angle(Q[1], Q[2], Q[0]), G.angle(Q[2], Q[0], Q[1])];
      var maxAng = Math.max(ang[0], ang[1], ang[2]);
      var out = $("concReadout");
      out.classList.remove("is-bad");
      if (!hasH) {
        out.classList.add("is-bad");
        out.innerHTML = "三点接近共线，三角形退化，三条高不相交于一点<small>把顶点拖回去，让面积大一些。</small>";
        return;
      }
      if (cmode === "median") {
        out.innerHTML = "三条中线交于重心 G（图中记作 H）<small>重心始终在形内，且把每条中线分成 2∶1 两段（顶点到重心较长）。第三条中线到交点的计算偏差 " + dev.toFixed(3) + "。</small>";
      } else if (cmode === "bisector") {
        out.innerHTML = "三条角平分线交于一点（内心）<small>这个交点始终在形内，到三边的距离相等。第三条角平分线到交点的计算偏差 " + dev.toFixed(3) + "。</small>";
      } else {
        var loc = maxAng > 90.5 ? "形外" : (maxAng < 89.5 ? "形内" : "直角顶点上");
        out.innerHTML = "三条高所在直线交于垂心 H，现在 H 在" + loc +
          "<small>当前最大角 ≈ " + C6.fmt(maxAng) + "°。锐角三角形垂心在形内，直角三角形的垂心就是直角顶点，钝角三角形的垂心在形外。第三条高所在直线到交点的计算偏差 " + dev.toFixed(3) + "。</small>";
      }
    }
    G.drag(svg3, qHits[0], function (p) { Q[0] = clampPt(p); draw3(); });
    G.drag(svg3, qHits[1], function (p) { Q[1] = clampPt(p); draw3(); });
    G.drag(svg3, qHits[2], function (p) { Q[2] = clampPt(p); draw3(); });
    $("concMode").addEventListener("click", function (ev) {
      var b = ev.target.closest("button[data-conc]");
      if (!b) return;
      cmode = b.getAttribute("data-conc");
      Array.prototype.forEach.call($("concMode").querySelectorAll("button"), function (x) {
        x.classList.toggle("is-on", x === b);
      });
      draw3();
    });
    draw3();
  }
})();
"""
