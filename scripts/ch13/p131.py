# -*- coding: utf-8 -*-
"""13.1 三角形的概念（2 屏：三点共线 / 按角与按边分类）"""

from geo import GEO_CSS, GEO_JS

TITLE = "三角形的概念"
SUBTITLE = "三条线段要首尾顺次相接，三个顶点还不能在同一条直线上——少一个条件，都不是三角形。"

GOAL = "本节做两件事：拖动三个顶点，看三点共线时为什么围不成三角形；再切换「按角分类」和「按边分类」，看同一个三角形在两种标准下各归哪一类，等腰三角形的腰、底边、顶角、底角分别在哪。对应课本 p2–4 的定义、表示与分类。"

EXTRA_CSS = GEO_CSS + r"""
  .defbox { margin-top: 12px; padding: 14px 16px; border-left: 3px solid var(--brand); background: #fbf5e8; font-family: var(--serif); font-size: 19px; line-height: 1.9; }
  .defbox mark { background: #f3dfc0; color: var(--brand-deep); padding: 0 3px; }
"""

SECTIONS = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>三点共线，就围不成三角形</h2></div>
    <p class="sec-sub">拖动 A、B、C 三个顶点；也可以点下面的按钮，让三点排到一条直线上。</p>
    <div class="card">
      <div class="stage"><svg id="conceptStage" viewBox="0 0 680 380" role="img" aria-label="可拖动的三点与三角形"></svg></div>
      <div class="preset-row">
        <button class="btn" type="button" id="collinearBtn">让三点共线</button>
        <button class="btn" type="button" id="openCA">把 CA 断开</button>
        <button class="btn" type="button" id="conceptReset">恢复三角形</button>
      </div>
      <div class="readout" id="conceptReadout"></div>
      <div class="defbox">由<mark>不在同一条直线上</mark>的三条线段<mark>首尾顺次相接</mark>所组成的图形叫做三角形。</div>
      <p class="note"><b>课本 p2：</b>三角形 ABC 记作 <b>△ABC</b>；顶点 A 所对的边 BC 记作 <b>a</b>，CA 记作 b，AB 记作 c；相邻两边组成的角叫三角形的<b>内角</b>。两个条件缺一不可：共线时围不成，断开时接不上。</p>
    </div>
  </section>

  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>按角分、按边分，各归各的类</h2></div>
    <p class="sec-sub">拖动顶点改变形状，再切换分类标准。同一个三角形，两种标准下的名字可能不一样。</p>
    <div class="card">
      <div class="chiprow" id="classMode">
        <button class="chip is-on" type="button" data-mode="angle">按角分类</button>
        <button class="chip" type="button" data-mode="side">按边分类</button>
      </div>
      <div class="stage"><svg id="classStage" viewBox="0 0 680 380" role="img" aria-label="可拖动并分类的三角形"></svg></div>
      <div class="preset-row" id="classPresets">
        <button class="btn" type="button" data-tri="acute">锐角三角形</button>
        <button class="btn" type="button" data-tri="right">直角三角形</button>
        <button class="btn" type="button" data-tri="obtuse">钝角三角形</button>
        <button class="btn" type="button" data-tri="iso">等腰三角形</button>
        <button class="btn" type="button" data-tri="equi">等边三角形</button>
      </div>
      <div class="readout" id="classReadout"></div>
      <p class="note" id="classNote"><b>课本 p3–4：</b>按角分，三角形分为锐角三角形、直角三角形、钝角三角形；按边分，分为三边都不相等的三角形和等腰三角形，等腰三角形里再分出等边三角形。</p>
      <div class="venn">
        <span>包含关系：</span>
        <div class="box"><b>三角形</b>按边分</div>
        <span>⊃</span>
        <div class="box box--in"><b>等腰三角形</b>两边相等</div>
        <span>⊃</span>
        <div class="box box--in"><b>等边三角形</b>三边相等</div>
        <span>等边三角形是特殊的等腰三角形</span>
      </div>
    </div>
  </section>

  <section id="s03">
    <div class="sec-head"><span class="sec-no">03</span><h2>四个常见错误</h2></div>
    <div class="mis-grid">
      <div class="mis"><div class="mis__wrong">错误 01</div><h3>三点共线也叫三角形</h3><p>三个点在同一条直线上时，三条线段虽然首尾相接，但围成的面积是 0，不是三角形。定义里的「不在同一条直线上」不能漏。</p></div>
      <div class="mis"><div class="mis__wrong">错误 02</div><h3>忘记「首尾顺次相接」</h3><p>三条线段随便摆着，端点没有依次接上，也不是三角形。三角形的三条边必须首尾顺次相接、围成封闭图形。</p></div>
      <div class="mis"><div class="mis__wrong">错误 03</div><h3>等边三角形不算等腰</h3><p>等边三角形三边相等，当然满足「两边相等」，它是特殊的等腰三角形。按边分类时不能把它排除在等腰之外。</p></div>
      <div class="mis"><div class="mis__wrong">错误 04</div><h3>按角分类看错角</h3><p>判断锐角三角形要看<b>最大角</b>是否小于 90°，不是看有没有一个锐角——任何三角形至少有两个锐角。</p></div>
    </div>
  </section>

  <section id="s04">
    <div class="sec-head"><span class="sec-no">04</span><h2>小结与中考连接</h2></div>
    <div class="conclusion">
      三句话：<b>不共线＋首尾顺次相接，才是三角形</b>；<b>按角看最大角，按边看有没有两边相等</b>；<b>等边三角形是特殊的等腰三角形</b>。
      <p class="transfer"><b>最容易丢分：</b>判断三角形时漏掉「不共线」；把等边三角形排除在等腰三角形之外；按角分类时只看到一个锐角就下结论。</p>
      <div class="exam">
        <b>长春真题回看：</b>本章概念很少单独命题，但 2022 年第 7 题、2023 年第 7 题的尺规作图判断，第一步都要先认出「这是一个三角形」，再分清边与角；2025 年第 7 题把直角三角形纸片折叠，判断结论时用的就是本节「按角分类」与「内角」的语言。<br>
        <b>教材复习题原型：</b>判断给出的三条线段能否组成三角形；指出三角形的边与对角；按角、按边给三角形分类；说明等边三角形与等腰三角形的关系。
      </div>
    </div>
  </section>

  <section id="quizSec">
    <div class="sec-head"><span class="sec-no">05</span><h2>当堂检测：5 题</h2></div>
    <p class="sec-sub">选中即判对错，下面有解析。做完可重做；不计入任何记录。</p>
    <div class="quiz" id="quiz">
      <div class="q">
        <p class="q__stem">1. 下列图形中，一定是三角形的是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 由三条线段组成的图形</button>
          <button type="button" data-ok="0">B. 由三个点确定的图形</button>
          <button type="button" data-ok="1">C. 由不在同一直线上的三条线段首尾顺次相接组成的图形</button>
          <button type="button" data-ok="0">D. 由三条线段围成的图形</button>
        </div>
        <div class="q__fb"><b>解析：</b>定义有两个关键条件：三条线段不在同一直线上，并且首尾顺次相接。A、D 没说不共线，B 只有点没有线段。</div>
      </div>
      <div class="q">
        <p class="q__stem">2. 在 △ABC 中，顶点 A 所对的边是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. AB</button>
          <button type="button" data-ok="1">B. BC</button>
          <button type="button" data-ok="0">C. CA</button>
          <button type="button" data-ok="0">D. ∠A</button>
        </div>
        <div class="q__fb"><b>解析：</b>顶点 A 所对的边是不经过 A 的那条边，即 BC，习惯记作 a。AB、CA 都是经过 A 的边。</div>
      </div>
      <div class="q">
        <p class="q__stem">3. 一个三角形的两个内角分别是 40° 和 60°，这个三角形是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="1">A. 锐角三角形</button>
          <button type="button" data-ok="0">B. 直角三角形</button>
          <button type="button" data-ok="0">C. 钝角三角形</button>
          <button type="button" data-ok="0">D. 无法确定</button>
        </div>
        <div class="q__fb"><b>解析：</b>第三个角是 180°−40°−60°＝80°，最大角 80°＜90°，所以是锐角三角形。判断按角分类要看最大角。</div>
      </div>
      <div class="q">
        <p class="q__stem">4. 等腰三角形 ABC 中，AB＝AC。下列说法正确的是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. BC 是腰</button>
          <button type="button" data-ok="1">B. ∠B 与 ∠C 是底角</button>
          <button type="button" data-ok="0">C. ∠A 是底角</button>
          <button type="button" data-ok="0">D. AB 是底边</button>
        </div>
        <div class="q__fb"><b>解析：</b>相等的两边 AB、AC 叫腰，另一边 BC 叫底边；两腰的夹角 ∠A 叫顶角，腰与底边的夹角 ∠B、∠C 叫底角。</div>
      </div>
      <div class="q">
        <p class="q__stem">5. 关于等边三角形与等腰三角形的关系，正确的是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 等边三角形不是等腰三角形</button>
          <button type="button" data-ok="1">B. 等边三角形是特殊的等腰三角形</button>
          <button type="button" data-ok="0">C. 等腰三角形一定是等边三角形</button>
          <button type="button" data-ok="0">D. 两者没有关系</button>
        </div>
        <div class="q__fb"><b>解析：</b>等边三角形三边相等，任取两边都相等，满足等腰三角形的条件，所以它是特殊的等腰三角形；反过来，等腰三角形不一定三边相等。</div>
      </div>
    </div>
    <div class="quiz__bar">
      <span id="quizStat">已答 0 / 5 · 答对 0</span>
      <button class="btn" type="button" id="quizReset">重做</button>
    </div>
  </section>
"""

TEACHER = r"""
  <h2>教师模式 · 13.1 三角形的概念</h2>
  <p>2024 人教版八上第十三章 13.1（p2–4），教材 1 课时。核对日期 2026-12-02。</p>

  <h3>本节目标</h3>
  <p>能说出三角形的定义与两个条件；会用 △ABC 表示，指出顶点、边、内角及对边；能按角和按边给三角形分类；说清等腰三角形的腰、底边、顶角、底角；知道等边三角形是特殊的等腰三角形。</p>

  <h3>3 分钟开场（可直接念）</h3>
  <p>「随便画三个点，再把它们两两连起来，一定得到三角形吗？不一定。今天先动手拖一拖：什么时候三条线段围不成三角形？围成之后，又该给它起什么名字？」</p>

  <h3>5 个追问</h3>
  <ol>
    <li>「三个点在同一条直线上，三条线段不是也接上了吗？」期望：接上了但围成的面积是 0，不叫三角形。</li>
    <li>「定义里哪个词最容易被漏掉？」期望：不在同一条直线上。</li>
    <li>「一个三角形至少有几个锐角？」期望：至少两个；所以判断按角分类只看最大角。</li>
    <li>「等边三角形算不算等腰三角形？」期望：算，是特殊的等腰三角形。</li>
    <li>「AB＝AC 时，哪条边是底边，哪个角是顶角？」期望：BC 是底边，∠A 是顶角。</li>
  </ol>

  <h3>3 个预设场景</h3>
  <div class="preset-row">
    <button class="tool-btn" type="button" data-preset="line" data-target="s01" data-note="共线：点「让三点共线」，看面积读数为 0。">三点共线</button>
    <button class="tool-btn" type="button" data-preset="open" data-target="s01" data-note="断开：点「把 CA 断开」，看首尾还能不能接上。">断开一边</button>
    <button class="tool-btn" type="button" data-preset="class" data-target="s02" data-note="分类：切到按边分类，再点「等腰三角形」。">两种分类</button>
  </div>
  <p id="presetNote">三点共线：面积 0，不是三角形；断开一边：首尾没有顺次相接；两种分类：同一个三角形可以同时是等腰和钝角。</p>

  <h3>常见学生反应</h3>
  <ol>
    <li>「连起来就是三角形。」→ 让他把三点拖到一条直线上，读面积。</li>
    <li>「等边三角形三边都相等，怎么能叫等腰？」→ 回到定义：有没有两边相等。</li>
    <li>「有一个锐角就是锐角三角形。」→ 拖出一个钝角三角形，指出它也有两个锐角。</li>
  </ol>

  <h3>与板书、题单的衔接</h3>
  <p>板书三行：定义＝不共线＋首尾顺次相接；表示 △ABC，对边 a、b、c；分类＝按角（最大角）／按边（两边是否相等）。题单 6 题：判定义、指对边、按角分类、按边分类、等腰各部分名称、等边与等腰关系。</p>

  <h3>课后 1 题</h3>
  <p>画一个等腰直角三角形，指出它的腰、底边、顶角、底角，并按角、按边各给它一个名字。答：两直角边是腰，斜边是底边，直角是顶角，两个 45° 角是底角；它既是直角三角形，也是等腰三角形。</p>

  <h3>长春落点</h3>
  <p>近五年长春卷没有单独考「三角形定义」的大题，但 2022 年第 7 题、2023 年第 7 题的尺规作图判断、2025 年第 7 题的折叠判断，都要先认三角形、分边角。本节是这些题的语言底座。</p>

  <h3>离线使用</h3>
  <p>本页单文件，无网络请求；手机竖屏可用，投影模式在右上角，按 T 开教师模式。</p>
"""

SCRIPT = GEO_JS + r"""
(function () {
  "use strict";
  var $ = C6.$;

  function clampPt(p) {
    return [C6.clamp(p.x, 45, 635), C6.clamp(p.y, 55, 345)];
  }

  /* ================= 01 三点共线 ================= */
  var svg1 = $("conceptStage");
  if (svg1) {
    var A = [150, 300], B = [520, 300], C = [330, 80];
    var open = false;

    var fill = C6.svg("polygon", { fill: "rgba(163,84,31,.12)", stroke: "none" }, svg1);
    var eAB = G.line(svg1, A, B, { "stroke-width": 2.6 });
    var eBC = G.line(svg1, B, C, { "stroke-width": 2.6 });
    var eCA = G.line(svg1, C, A, { "stroke-width": 2.6 });
    var sideA = G.txt(svg1, [0, 0], "a", { "font-size": 14, fill: "#96886f" });
    var sideB = G.txt(svg1, [0, 0], "b", { "font-size": 14, fill: "#96886f" });
    var sideC = G.txt(svg1, [0, 0], "c", { "font-size": 14, fill: "#96886f" });
    var arcA = C6.svg("path", { fill: "none", stroke: "#a3541f", "stroke-width": 1.8 }, svg1);
    var arcB = C6.svg("path", { fill: "none", stroke: "#a3541f", "stroke-width": 1.8 }, svg1);
    var arcC = C6.svg("path", { fill: "none", stroke: "#a3541f", "stroke-width": 1.8 }, svg1);
    var labA = G.txt(svg1, [0, 0], "", { "font-size": 12.5 });
    var labB = G.txt(svg1, [0, 0], "", { "font-size": 12.5 });
    var labC = G.txt(svg1, [0, 0], "", { "font-size": 12.5 });
    var vA = G.txt(svg1, [0, 0], "A", { "font-size": 17, "font-weight": 600 });
    var vB = G.txt(svg1, [0, 0], "B", { "font-size": 17, "font-weight": 600 });
    var vC = G.txt(svg1, [0, 0], "C", { "font-size": 17, "font-weight": 600 });
    var hitOpt = { fill: "rgba(163,84,31,0.001)", stroke: "none", cursor: "grab" };
    var hitA = G.circle(svg1, A, 18, hitOpt);
    var hitB = G.circle(svg1, B, 18, hitOpt);
    var hitC = G.circle(svg1, C, 18, hitOpt);

    function put(node, p) {
      node.setAttribute("cx", p[0]);
      node.setAttribute("cy", p[1]);
    }
    function setTxt(node, p, s) {
      node.setAttribute("x", p[0]);
      node.setAttribute("y", p[1]);
      node.textContent = s;
    }

    function draw() {
      var area = G.area2(A, B, C);
      var bad = area < 2;
      var cent = [(A[0] + B[0] + C[0]) / 3, (A[1] + B[1] + C[1]) / 3];

      fill.setAttribute("points", A.join(",") + " " + B.join(",") + " " + C.join(","));
      fill.setAttribute("opacity", (bad || open) ? 0 : 1);
      eAB.setAttribute("x1", A[0]); eAB.setAttribute("y1", A[1]);
      eAB.setAttribute("x2", B[0]); eAB.setAttribute("y2", B[1]);
      eBC.setAttribute("x1", B[0]); eBC.setAttribute("y1", B[1]);
      eBC.setAttribute("x2", C[0]); eBC.setAttribute("y2", C[1]);
      eCA.setAttribute("x1", C[0]); eCA.setAttribute("y1", C[1]);
      eCA.setAttribute("x2", A[0]); eCA.setAttribute("y2", A[1]);
      eCA.setAttribute("opacity", open ? 0 : 1);

      function sideLab(node, P, Q, name) {
        var m = G.mid(P, Q), d = G.sub(m, cent);
        if (G.len(d) < 1e-6) d = [0, -1];
        d = G.unit(d);
        var pos = G.add(m, G.mul(d, 18));
        node.setAttribute("x", pos[0]);
        node.setAttribute("y", pos[1]);
        node.textContent = name;
      }
      sideLab(sideA, B, C, "a");
      sideLab(sideB, C, A, "b");
      sideLab(sideC, A, B, "c");
      sideB.setAttribute("opacity", (open || bad) ? 0 : 1);
      sideA.setAttribute("opacity", bad ? 0 : 1);
      sideC.setAttribute("opacity", bad ? 0 : 1);

      var angA = G.angle(A, B, C), angB = G.angle(B, C, A), angC = G.angle(C, A, B);
      var showAng = !bad && !open;
      [[arcA, labA, A, B, C, angA], [arcB, labB, B, C, A, angB], [arcC, labC, C, A, B, angC]].forEach(function (row) {
        var arc = row[0], lab = row[1];
        arc.setAttribute("opacity", showAng ? 1 : 0);
        lab.setAttribute("opacity", showAng ? 1 : 0);
        if (!showAng) return;
        arc.setAttribute("d", G.arc(row[2], row[3], row[4], 27));
        var pos = G.arcLabel(row[2], row[3], row[4], 27);
        lab.setAttribute("x", pos[0]);
        lab.setAttribute("y", pos[1]);
        lab.textContent = C6.fmt(row[5]) + "°";
      });

      [[vA, A, "A"], [vB, B, "B"], [vC, C, "C"]].forEach(function (row) {
        var pos;
        if (bad) {
          pos = G.add(row[1], [0, row[2] === "C" ? 26 : -26]);
        } else {
          pos = G.add(row[1], G.mul(G.unit(G.sub(row[1], cent)), 20));
        }
        setTxt(row[0], pos, row[2]);
      });
      put(hitA, A); put(hitB, B); put(hitC, C);

      var out = $("conceptReadout");
      out.classList.toggle("is-bad", bad || open);
      if (open) {
        out.innerHTML = "不是三角形：三条线段没有首尾顺次相接<small>把 CA 接回去，再看三点是否共线。</small>";
      } else if (bad) {
        out.innerHTML = "三点在同一直线上，不是三角形（面积 = 0）<small>三条线段虽然接上了，但没有围成图形；定义要求三个顶点不在同一条直线上。</small>";
      } else {
        out.innerHTML = "能围成 △ABC" +
          "<small>三条线段首尾顺次相接，三个顶点不在同一直线上；拖动顶点，三个内角也会跟着变。</small>";
      }
    }

    G.drag(svg1, hitA, function (p) { A = clampPt(p); draw(); });
    G.drag(svg1, hitB, function (p) { B = clampPt(p); draw(); });
    G.drag(svg1, hitC, function (p) { C = clampPt(p); draw(); });
    $("collinearBtn").addEventListener("click", function () {
      A = [130, 230]; B = [550, 230]; C = [340, 230];
      open = false;
      draw();
    });
    $("openCA").addEventListener("click", function () {
      open = !open;
      $("openCA").textContent = open ? "把 CA 接回去" : "把 CA 断开";
      draw();
    });
    $("conceptReset").addEventListener("click", function () {
      A = [150, 300]; B = [520, 300]; C = [330, 80];
      open = false;
      $("openCA").textContent = "把 CA 断开";
      draw();
    });
    draw();
  }

  /* ================= 02 按角、按边分类 ================= */
  var svg2 = $("classStage");
  if (svg2) {
    var A2 = [150, 300], B2 = [530, 300], C2 = [300, 90];
    var mode = "angle";

    var fill2 = C6.svg("polygon", { stroke: "none" }, svg2);
    var eAB2 = G.line(svg2, A2, B2, { "stroke-width": 2.6 });
    var eBC2 = G.line(svg2, B2, C2, { "stroke-width": 2.6 });
    var eCA2 = G.line(svg2, C2, A2, { "stroke-width": 2.6 });
    var tickA = C6.svg("line", { stroke: "#4f6b3a", "stroke-width": 3.4, opacity: 0 }, svg2);
    var tickB = C6.svg("line", { stroke: "#4f6b3a", "stroke-width": 3.4, opacity: 0 }, svg2);
    var tickC = C6.svg("line", { stroke: "#4f6b3a", "stroke-width": 3.4, opacity: 0 }, svg2);
    var sideA2 = G.txt(svg2, [0, 0], "", { "font-size": 13.5, fill: "#96886f" });
    var sideB2 = G.txt(svg2, [0, 0], "", { "font-size": 13.5, fill: "#96886f" });
    var sideC2 = G.txt(svg2, [0, 0], "", { "font-size": 13.5, fill: "#96886f" });
    var arcA2 = C6.svg("path", { fill: "none", stroke: "#a3541f", "stroke-width": 1.8 }, svg2);
    var arcB2 = C6.svg("path", { fill: "none", stroke: "#a3541f", "stroke-width": 1.8 }, svg2);
    var arcC2 = C6.svg("path", { fill: "none", stroke: "#a3541f", "stroke-width": 1.8 }, svg2);
    var labA2 = G.txt(svg2, [0, 0], "", { "font-size": 12.5 });
    var labB2 = G.txt(svg2, [0, 0], "", { "font-size": 12.5 });
    var labC2 = G.txt(svg2, [0, 0], "", { "font-size": 12.5 });
    var vA2 = G.txt(svg2, [0, 0], "A", { "font-size": 17, "font-weight": 600 });
    var vB2 = G.txt(svg2, [0, 0], "B", { "font-size": 17, "font-weight": 600 });
    var vC2 = G.txt(svg2, [0, 0], "C", { "font-size": 17, "font-weight": 600 });
    var hitA2 = G.circle(svg2, A2, 18, { fill: "rgba(163,84,31,0.001)", cursor: "grab" });
    var hitB2 = G.circle(svg2, B2, 18, { fill: "rgba(163,84,31,0.001)", cursor: "grab" });
    var hitC2 = G.circle(svg2, C2, 18, { fill: "rgba(163,84,31,0.001)", cursor: "grab" });

    function setLine(node, P, Q) {
      node.setAttribute("x1", P[0]); node.setAttribute("y1", P[1]);
      node.setAttribute("x2", Q[0]); node.setAttribute("y2", Q[1]);
    }
    function setNodeTxt(node, P, s) {
      node.setAttribute("x", P[0]); node.setAttribute("y", P[1]);
      node.textContent = s;
    }

    function draw2() {
      var a = G.dist(B2, C2), b = G.dist(C2, A2), c = G.dist(A2, B2);
      var angA = G.angle(A2, B2, C2), angB = G.angle(B2, C2, A2), angC = G.angle(C2, A2, B2);
      var angs = [{ v: "A", deg: angA, node: arcA2, lab: labA2, V: A2, P: B2, Q: C2 },
                  { v: "B", deg: angB, node: arcB2, lab: labB2, V: B2, P: C2, Q: A2 },
                  { v: "C", deg: angC, node: arcC2, lab: labC2, V: C2, P: A2, Q: B2 }];
      var maxI = 0;
      if (angB > angs[maxI].deg) maxI = 1;
      if (angC > angs[maxI].deg) maxI = 2;
      var maxAng = angs[maxI].deg;

      var eq = [];
      if (Math.abs(a - b) <= 2) eq.push(0);
      if (Math.abs(b - c) <= 2) eq.push(1);
      if (Math.abs(c - a) <= 2) eq.push(2);
      var equi = Math.abs(a - b) <= 2 && Math.abs(b - c) <= 2;
      var iso = !equi && eq.length >= 1;
      var isoPair = -1;
      if (iso) {
        var diffs = [Math.abs(a - b), Math.abs(b - c), Math.abs(c - a)];
        isoPair = eq[0];
        for (var qi = 1; qi < eq.length; qi++) {
          if (diffs[eq[qi]] < diffs[isoPair]) isoPair = eq[qi];
        }
      }

      var fillColor = mode === "angle"
        ? (maxAng < 89.5 ? "rgba(79,107,58,.14)" : (maxAng > 90.5 ? "rgba(205,106,46,.16)" : "rgba(185,134,60,.18)"))
        : (equi ? "rgba(163,84,31,.20)" : (iso ? "rgba(163,84,31,.13)" : "rgba(150,136,111,.10)"));
      fill2.setAttribute("points", A2.join(",") + " " + B2.join(",") + " " + C2.join(","));
      fill2.setAttribute("fill", fillColor);
      setLine(eAB2, A2, B2); setLine(eBC2, B2, C2); setLine(eCA2, C2, A2);

      var cent = [(A2[0] + B2[0] + C2[0]) / 3, (A2[1] + B2[1] + C2[1]) / 3];
      function outPos(P, Q, d) {
        var m = G.mid(P, Q);
        var u = G.sub(m, cent);
        if (G.len(u) < 1e-6) u = [0, -1];
        return G.add(m, G.mul(G.unit(u), d));
      }
      var baseIdx = iso ? [2, 0, 1][isoPair] : -1;
      var sideNames = ["a", "b", "c"];
      if (mode === "side" && iso && !equi) {
        sideNames[baseIdx] = "底边";
        for (var si = 0; si < 3; si++) if (si !== baseIdx) sideNames[si] = "腰";
      } else if (mode === "side" && equi) {
        sideNames = ["边", "边", "边"];
      }
      setNodeTxt(sideA2, outPos(B2, C2, 19), sideNames[0]);
      setNodeTxt(sideB2, outPos(C2, A2, 19), sideNames[1]);
      setNodeTxt(sideC2, outPos(A2, B2, 19), sideNames[2]);

      angs.forEach(function (row, i) {
        row.node.setAttribute("d", G.arc(row.V, row.P, row.Q, 28));
        var pos = G.arcLabel(row.V, row.P, row.Q, 28);
        setNodeTxt(row.lab, pos, C6.fmt(row.deg) + "°");
        var hot = mode === "angle" && i === maxI;
        row.node.setAttribute("stroke-width", hot ? 3.2 : 1.8);
        row.node.setAttribute("stroke", hot ? "#cd6a2e" : "#a3541f");
        row.lab.setAttribute("fill", hot ? "#cd6a2e" : "#83401a");
        row.lab.setAttribute("font-weight", hot ? 700 : 400);
      });

      [[vA2, A2, "A"], [vB2, B2, "B"], [vC2, C2, "C"]].forEach(function (row) {
        var u = G.sub(row[1], cent);
        if (G.len(u) < 1e-6) u = [0, -1];
        setNodeTxt(row[0], G.add(row[1], G.mul(G.unit(u), 22)), row[2]);
      });

      /* 等腰的等边记号：相等的边上画一道短横 */
      function tick(node, P, Q) {
        var m = G.mid(P, Q), u = G.unit(G.sub(Q, P)), n = [-u[1], u[0]];
        var p1 = G.add(m, G.mul(n, -7)), p2 = G.add(m, G.mul(n, 7));
        node.setAttribute("x1", p1[0]); node.setAttribute("y1", p1[1]);
        node.setAttribute("x2", p2[0]); node.setAttribute("y2", p2[1]);
        node.setAttribute("opacity", 1);
      }
      tickA.setAttribute("opacity", 0);
      tickB.setAttribute("opacity", 0);
      tickC.setAttribute("opacity", 0);
      function tickSide(si) {
        if (si === 0) tick(tickC, B2, C2);
        if (si === 1) tick(tickB, C2, A2);
        if (si === 2) tick(tickA, A2, B2);
      }
      if (mode === "side" && equi) {
        tickSide(0); tickSide(1); tickSide(2);
      } else if (mode === "side" && iso) {
        var pairSides = [[0, 1], [1, 2], [2, 0]][isoPair];
        tickSide(pairSides[0]); tickSide(pairSides[1]);
      }

      putNode(hitA2, A2); putNode(hitB2, B2); putNode(hitC2, C2);

      var out = $("classReadout");
      if (mode === "angle") {
        var kind = maxAng < 89.5 ? "锐角三角形" : (maxAng > 90.5 ? "钝角三角形" : "直角三角形");
        var cmp = maxAng < 89.5 ? "＜ 90°" : (maxAng > 90.5 ? "＞ 90°" : "＝ 90°");
        out.innerHTML = "最大角 ∠" + angs[maxI].v + " = " + C6.fmt(maxAng) + "° " + cmp + "，所以是<b>" + kind + "</b>" +
          "<small>三个角：" + angs.map(function (r) { return "∠" + r.v + " = " + C6.fmt(r.deg) + "°"; }).join("，") +
          "。按角分类只看最大角；另外两个一定都是锐角。</small>";
      } else {
        var label;
        if (equi) {
          label = "三边相等，是<b>等边三角形</b>，它也是等腰三角形";
        } else if (iso) {
          label = "有两边相等，是<b>等腰三角形</b>；相等的两边是腰，" + ["BC", "CA", "AB"][baseIdx] + " 是底边";
        } else {
          label = "三边都不相等，是<b>三边都不相等的三角形</b>";
        }
        out.innerHTML = label + "<small>三边（图上读数，只用于比较长短）：a = BC = " + C6.fmt(Math.round(a)) + "，b = CA = " + C6.fmt(Math.round(b)) +
          "，c = AB = " + C6.fmt(Math.round(c)) + "。按边分类只看边是否相等，与角的大小无关。</small>";
      }
    }
    function putNode(node, p) { node.setAttribute("cx", p[0]); node.setAttribute("cy", p[1]); }

    G.drag(svg2, hitA2, function (p) { A2 = clampPt(p); draw2(); });
    G.drag(svg2, hitB2, function (p) { B2 = clampPt(p); draw2(); });
    G.drag(svg2, hitC2, function (p) { C2 = clampPt(p); draw2(); });

    $("classMode").addEventListener("click", function (ev) {
      var b = ev.target.closest("button[data-mode]");
      if (!b) return;
      mode = b.getAttribute("data-mode");
      Array.prototype.forEach.call($("classMode").querySelectorAll("button"), function (x) {
        x.classList.toggle("is-on", x === b);
      });
      draw2();
    });

    var PRESETS = {
      acute: [[170, 300], [530, 300], [330, 100]],
      right: [[180, 300], [540, 300], [180, 110]],
      obtuse: [[260, 300], [520, 300], [150, 180]],
      iso: [[340, 90], [170, 310], [510, 310]],
      equi: [[340, 60], [190, 320], [490, 320]]
    };
    $("classPresets").addEventListener("click", function (ev) {
      var b = ev.target.closest("button[data-tri]");
      if (!b) return;
      var p = PRESETS[b.getAttribute("data-tri")];
      A2 = p[0].slice(); B2 = p[1].slice(); C2 = p[2].slice();
      draw2();
    });
    draw2();
  }
})();
"""
